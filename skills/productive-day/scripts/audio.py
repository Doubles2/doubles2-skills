#!/usr/bin/env python3
"""영·중 스크립트 카드의 소리 파일을 신경망 음성(edge-tts)으로 만든다.

입력은 탭으로 나눈 TSV 한 개다. 한 줄 = `id<TAB>문장[<TAB>소리용 문장]`.
  - id가 s로 시작하면 스크립트 문장(s1, s2 …), 아니면 예상 질문(v1, q1 …)이다.
  - 세 번째 칸이 있으면 그 문장을 읽는다(예: 한글 이름을 뺀 중국어 문장). 비워 두면 그 줄은 소리에서 뺀다.

만드는 파일(<out>/<prefix>-*.m4a):
  shadow-85  스크립트를 85% 속도로, 문장마다 3초 쉼(따라 말하기용)
  full-85    스크립트 전체 85% 속도
  full-100   스크립트 전체 원래 속도
  <질문 id>  질문마다 85% 속도 한 파일

사용:
  audio.py rows.tsv --voice zh-CN-XiaoxiaoNeural --prefix zh --out <스크래치>
  audio.py rows_en.tsv --voice en-US-AndrewNeural --ask-voice en-US-AvaNeural --prefix en --out <스크래치>

속도는 85%(80% 아래로 내리지 않는다). 쉼은 SSML을 못 쓰는 edge-tts 대신 무음을 이어 붙여 넣는다.
필요한 것: uv(uvx로 edge-tts를 실행), macOS afconvert. 인터넷이 필요하다. edge-tts는 비공식 도구라 개인 공부용으로만 쓴다.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

RATE = 24000  # edge-tts 출력 샘플레이트
SLOW = "-15%"  # 85% 속도
SHADOW_GAP = 3.0  # 따라 말하기용 문장 사이 쉼(초)
FULL_GAP = 0.6  # 전체 듣기 문장 사이 쉼(초)


def read_rows(path: Path) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """TSV를 (스크립트, 질문) 두 목록으로 나눈다. 각 항목은 (id, 읽을 문장)."""
    script, questions = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        cols = line.split("\t")
        if len(cols) < 2:
            raise ValueError(f"탭으로 나눈 칸이 2개보다 적다: {line!r}")
        row_id, text = cols[0], cols[1]
        spoken = cols[2] if len(cols) > 2 else text
        if not spoken.strip():
            continue
        (script if row_id.startswith("s") else questions).append((row_id, spoken))
    return script, questions


def speak(voice: str, text: str, mp3: Path, rate: str | None) -> None:
    args = ["uvx", "edge-tts", "--voice", voice, "--text", text, "--write-media", str(mp3)]
    if rate:
        args.insert(4, f"--rate={rate}")  # 음수는 = 로 붙여야 한다
    subprocess.run(args, check=True, capture_output=True)


def to_wav(mp3: Path) -> Path:
    wav_path = mp3.with_suffix(".wav")
    subprocess.run(["afconvert", "-f", "WAVE", "-d", f"LEI16@{RATE}", "-c", "1", str(mp3), str(wav_path)], check=True)
    return wav_path


def to_m4a(wav_path: Path, out: Path) -> None:
    subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", str(wav_path), str(out)], check=True)


def join(wavs: list[Path], out: Path, gap: float) -> None:
    """WAV들을 이어 붙이고, 각 문장 뒤에 gap초 무음을 넣는다."""
    silence = b"\x00\x00" * int(RATE * gap)
    with wave.open(str(out), "wb") as dst:
        dst.setnchannels(1)
        dst.setsampwidth(2)
        dst.setframerate(RATE)
        for path in wavs:
            with wave.open(str(path)) as src:
                dst.writeframes(src.readframes(src.getnframes()))
            dst.writeframes(silence)


def duration(m4a: Path) -> str:
    info = subprocess.run(["afinfo", str(m4a)], capture_output=True, text=True).stdout
    for line in info.splitlines():
        if "estimated duration" in line:
            return f"{float(line.split()[2]):.0f}초"
    return "?"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("rows", type=Path)
    parser.add_argument("--voice", required=True, help="스크립트 목소리 (예: zh-CN-XiaoxiaoNeural)")
    parser.add_argument("--ask-voice", help="질문 목소리. 없으면 --voice")
    parser.add_argument("--prefix", required=True, help="파일 이름 앞부분 (예: zh, en)")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    script, questions = read_rows(args.rows)
    args.out.mkdir(parents=True, exist_ok=True)
    made: list[Path] = []
    with tempfile.TemporaryDirectory() as tmp_name:
        tmp = Path(tmp_name)
        slow, normal = [], []
        for row_id, text in script:
            speak(args.voice, text, tmp / f"{row_id}.mp3", SLOW)
            speak(args.voice, text, tmp / f"{row_id}_100.mp3", None)
            slow.append(to_wav(tmp / f"{row_id}.mp3"))
            normal.append(to_wav(tmp / f"{row_id}_100.mp3"))
        if script:
            for name, wavs, gap in (("shadow-85", slow, SHADOW_GAP), ("full-85", slow, FULL_GAP), ("full-100", normal, FULL_GAP)):
                joined = tmp / f"{name}.wav"
                join(wavs, joined, gap)
                made.append(args.out / f"{args.prefix}-{name}.m4a")
                to_m4a(joined, made[-1])
        for row_id, text in questions:
            mp3 = tmp / f"{row_id}.mp3"
            speak(args.ask_voice or args.voice, text, mp3, SLOW)
            made.append(args.out / f"{args.prefix}-{row_id}.m4a")
            to_m4a(to_wav(mp3), made[-1])
    for path in made:
        print(f"{path}\t{duration(path)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
