# 90가지 Better Way 적용 요령

제목은 책의 규칙이고, 화살표 뒤는 코드를 쓸 때 실제로 할 일이다(직접 풀어 쓴 요약).
번호는 개정2판 기준이다. 해당 장의 코드를 쓸 때 이 장을 통째로 읽고 따른다.

## 1장 파이썬답게 생각하기

1. 사용 중인 파이썬의 버전을 알아두라 → `python3 --version`과 프로젝트 설정을 먼저 확인한다.
2. PEP 8 스타일 가이드를 따르라 → 들여쓰기 4칸, 줄 79자 안팎, `snake_case`, `if not x`, `is None`, import는 표준·서드파티·로컬 순.
3. bytes와 str의 차이를 알아두라 → 경계에서만 encode/decode, 파일은 `'rb'`/`'wb'`와 `encoding=` 명시.
4. f-문자열을 사용하라 → `f'{name}: {value:.2f}'`. `%`·`str.format` 금지.
5. 복잡한 식 대신 도우미 함수 → 두세 번 반복되거나 한 줄이 복잡하면 함수로.
6. 인덱스 대신 대입으로 언패킹 → `for rank, (name, cal) in enumerate(items, 1)`.
7. range보다 enumerate → 인덱스가 필요하면 `enumerate(seq, start)`.
8. 나란히 돌 땐 zip → 길이가 다르면 `zip(..., strict=True)`(3.10+)나 `zip_longest`.
9. for/while 뒤 else 금지 → 찾았는지 여부는 도우미 함수의 반환값으로.
10. 대입식으로 반복 피하기 → `if (count := d.get('x', 0)) > 0:`. 읽기 쉬울 때만.

## 2장 리스트와 딕셔너리

11. 슬라이싱 → `a[:n]`, `a[-n:]`. 슬라이스는 새 리스트, `a[:] = b`는 제자리 교체.
12. 스트라이드와 슬라이스를 한 식에 쓰지 말라 → 두 단계로 나누거나 `itertools.islice`. bytes를 `[::-1]`로 뒤집지 않는다.
13. 슬라이싱보다 나머지를 잡는 언패킹 → `oldest, *others = sorted_ages`.
14. 복잡한 정렬은 key → `sort(key=lambda x: (x.weight, -x.price))`.
15. dict 삽입 순서 의존 주의 → 진짜 `dict`일 때만 순서를 믿고, 아니면 타입 검사·애너테이션.
16. in·KeyError보다 get → `counts[k] = counts.get(k, 0) + 1`, 세기는 `Counter`.
17. setdefault보다 defaultdict → `defaultdict(set)`, `defaultdict(list)`.
18. `__missing__` → 키에 따라 기본값이 다르면 dict 하위 클래스에서 만들고 저장.

## 3장 함수

19. 반환값 네 개 이상을 언패킹하지 말라 → `NamedTuple`/`dataclass` 반환.
20. None 반환보다 예외 → 실패는 `raise ValueError(...)`(내부 예외를 바꿔 던짐), 반환 타입은 `-> float`처럼 None 없이, 발생 예외는 독스트링 `Raises:`에 적는다. `(성공, 결과)` 튜플도 `_`로 무시되기 쉬우니 피한다. 호출 쪽은 `try/except/else`의 else에서 결과를 쓴다. None을 꼭 반환하면 `if not x` 말고 `is None`으로 검사.
21. 변수 영역과 클로저 → 클로저 안의 대입은 바깥 변수를 바꾸지 못하고 새 지역 변수를 만든다(영역 지정 버그: 플래그가 계속 False). 간단한 함수에서만 `nonlocal`을 쓰고, 함수가 길거나 선언과 대입이 멀면 상태를 `__call__` 있는 작은 클래스로 감싼다. `global`로 모듈 영역에 쓰지 않는다.
22. 가변 위치 인자로 잡음 줄이기 → 빈 리스트를 넘기게 하지 말고 `def log(msg, *values)`. 개수가 적은 인자에만 쓴다: `*`로 넘긴 값은 튜플로 한꺼번에 모이니 제너레이터나 큰 데이터를 `*`로 풀어 넘기지 않는다. `*args` 함수에는 위치 인자를 앞에 추가하지 말고 키워드 전용 인자로만 확장한다(예전 호출이 에러 없이 틀어짐, BW25).
23. 키워드 인자로 선택 기능 → 새 옵션은 기본값 있는 키워드 인자로 추가해 호출부 호환 유지.
24. None과 독스트링으로 동적 기본값 → `def f(when=None):` 안에서 `if when is None: when = datetime.now()`. 가변 기본값 금지.
25. 위치 전용·키워드 전용 → `def safe_div(n, d, /, *, ignore_zero=False)`.
26. functools.wraps로 데코레이터 → 직접 만드는 데코레이터의 안쪽 wrapper에는 항상 `@wraps(func)`를 붙인다(인자를 받는 데코레이터도 가장 안쪽 wrapper 위). 없으면 이름이 `wrapper`가 되어 `help()`·디버거 같은 인트로스펙션 도구와 `pickle`(multiprocessing 포함)이 깨진다. 인자는 `*args, **kwargs`로 그대로 넘기고 반환값도 그대로 돌려준다.

## 4장 컴프리헨션과 제너레이터

27. map·filter 대신 컴프리헨션 → `[x**2 for x in a if x % 2 == 0]`, dict·set도 `{k: v for ...}`·`{x for ...}`. `map(lambda…, filter(lambda…))`를 겹치거나 `dict(map(...))`·`set(map(...))`로 감싸지 않는다. 이미 있는 인자 하나짜리 함수를 그대로 쓸 때(`map(int, xs)`)만 map도 괜찮다.
28. 제어 하위 식 셋 이상 금지 → 책 기준: 조건 둘, 루프 둘, 조건 하나+루프 하나까지(같은 수준의 `if` 여럿은 `and`와 같다). 루프 셋이거나 수준마다 `if`가 붙으면(`[[x for x in row if …] for row in m if …]`) 일반 `for`·`if`문으로 풀고 도우미 제너레이터(BW30)로 뺀다. 응용: 여러 줄로 나눠 써야 할 만큼 길어지면 푼다.
29. 컴프리헨션 안 반복은 대입식 → 값과 조건에 같은 호출이 두 번 나오면 조건에서 한 번만: `{k: v for k in order if (v := get(k))}`. 대입식은 조건에만 쓴다(값 식에서 대입하고 조건에서 읽으면 `NameError`). 응용: 조건 쪽 `:=` 변수도 컴프리헨션 밖에 남고 걸러진 원소의 값일 수 있으니, 뒤에서 그 이름을 읽지 않는다.
30. 리스트 반환보다 제너레이터 → 결과를 모아 `append`하는 함수는 `yield`로. 큰 파일은 `for line in f`로 한 줄씩 넘긴다(`readlines()` 금지). 리스트가 필요하면 부르는 쪽에서 `list(...)`. 제너레이터는 한 번만 돌 수 있으니 두 번 돌 곳에는 넘기지 않는다(BW31). 응용: 큰 CSV는 `pd.read_csv(chunksize=...)`.
31. 인자 이터레이션은 방어적으로 → 입력을 두 번 이상 도는 함수(합계 후 비율 등)에 이터레이터가 오면 오류 없이 빈 결과가 나온다. 작은 입력은 `list(...)`로 복사, 큰 파일은 `__iter__`를 제너레이터로 만든 컨테이너(경로를 받아 돌 때마다 연다)를 받는다. 남이 부를 함수에는 `if isinstance(x, collections.abc.Iterator): raise TypeError`. 응용: 열린 파일·`csv.reader`·`map`·`zip`, 판다스 `itertuples()`·`iterrows()`·`read_csv(chunksize=...)`도 한 번만 도는 이터레이터다(Series·DataFrame은 컨테이너라 괜찮다).
32. 긴 리스트 컴프리헨션보다 제너레이터 식 → 큰 입력(파일·스트림)을 한 줄씩 바꿀 때는 `[...]` 대신 `(...)`: `(len(x) for x in f)`. 단계별 처리는 제너레이터 식을 이어 붙인다(`roots = ((x, x**0.5) for x in it)`). 결과는 한 번만 돌 수 있으니 두 번 쓰거나 `len()`·인덱스가 필요하면 리스트로 만든다(BW31). 응용: 함수 인자가 그것 하나면 `sum(len(x) for x in f)`처럼 괄호 한 겹을 생략한다.
33. yield from으로 합성 → 다른 제너레이터 값을 그대로 다시 내보내는 `for x in gen: yield x`는 `yield from gen` 한 줄로(결과 같고, 짧고, 조금 빠름). 여러 파일·하위 폴더처럼 덩어리 여럿을 한 흐름으로 이을 때는 리스트로 합치지 말고 `yield from`으로 잇는다(응용). 이미 만든 제너레이터를 나란히 잇기만 하면 `itertools.chain`도 된다(BW36). 하위 제너레이터의 `return` 값이 필요하면 `result = yield from gen`(응용).
34. send로 주입하지 말라 → 제너레이터에 바깥 값을 넣어야 하면 `x = yield out` + `send` 대신, 값 묶음을 이터레이터 인자로 받아 안에서 `next(it)`로 꺼낸다. send는 첫 호출에 None만 되고, `yield from`과 섞으면 자식이 바뀔 때마다 None이 끼고 입력이 한 칸씩 밀린다. 여러 하위 제너레이터에 같은 이터레이터를 넘기면 이어서 꺼낸다(BW31 상태 공유). 남의 코드의 `x = yield`는 "바깥에서 send로 넣는다"로 읽는다(응용).
35. throw로 상태 변경 말라 → 반복 중 "처음부터 다시"·"건너뛰기" 같은 조작을 `gen.throw(예외)`로 넣지 말고, `__iter__`를 가진 작은 클래스에 상태(`self.current` 등)와 `reset()` 같은 이름 있는 메서드를 두고 평범한 for로 돈다. 예외는 진짜 오류에만 쓴다. 이렇게 고친 뒤에는 같은 입력으로 전후 출력을 비교한다. 상태를 확인하는 시점이 바뀔 수 있다(책 예제도 한 줄 다름, 응용).
36. itertools → 반복 코드가 복잡해지면 먼저 찾는다(연결·거르기·조합). 여러 파일·제너레이터 잇기는 리스트 더하기 대신 `chain.from_iterable`, 제너레이터·파일의 앞 N개는 `list(...)[:n]` 대신 `islice`, 길이 다른 두 목록을 나란히 볼 때는 데이터가 조용히 빠지는 zip 대신 `zip_longest(fillvalue=…)`, 겹친 for로 모든 조합을 돌 때는 `product`(그리드 서치), 누적합·잔액·최고점은 `accumulate`(`max`를 넘기면 최고점). `takewhile`·`dropwhile`은 첫 False에서 멈추니 전체 거르기는 `filter`·`filterfalse`를 쓴다. `cycle`·횟수 없는 `repeat`는 끝이 없으니 zip·islice와 함께 쓴다. 응용: 3.10+ `pairwise`, 3.12+ `batched`(API n개씩 전송). DataFrame이면 `cumsum`·`cummax`, `read_csv(nrows=, comment=)` 쪽을 쓴다.

## 5장 클래스와 인터페이스

37. 내장 타입 중첩보다 클래스 합성 → dict 안에 dict·긴 tuple을 넣으려는 순간(내포 2단계) 멈추고, 가장 안쪽 값부터 한 단계에 클래스 하나씩 나눈다. 겹친 for는 각 클래스의 메서드로 나눈다. 작은 불변 값은 `namedtuple`, 칸이 4~5개를 넘으면 `dataclass`. 줄 수는 늘어도 된다. 한 번에 읽을 조각이 작아지는지로 판단한다. 응용: 책처럼 `defaultdict(Student)`로 조회하면 오타 난 이름이 빈 객체로 조용히 생기니, 실무에서는 등록과 조회를 나눈다.
38. 간단한 인터페이스는 함수를 받아라 → 훅은 먼저 상태 없는 함수로. 상태를 기억해야 하면 클로저보다 `__call__`이 있는 작은 클래스를 고려한다. 넘길 때는 괄호 없이 함수 자체를 넘긴다.
39. @classmethod 다형성 → 도우미 함수 안에 클래스 이름이 박혀 있으면 `@classmethod`로 옮겨 `cls(...)`로 만들고, 쓸 클래스는 인자로 받는다. 응용: 종류가 하나뿐이면 단순한 함수로 두고, 두 번째 종류가 생길 때 바꾼다.
40. super로 부모 초기화 → 부모 이름을 직접 부르지 말고 인자 없는 `super().__init__(...)`을 쓴다. 공통 조상이 한 번만 불린다. 순서가 헷갈리면 `클래스.mro()`로 확인한다. 다중 상속은 되도록 피한다.
41. 믹스인으로 기능 합성 → 여러 클래스에 같은 기능이 필요하면 메서드만 담은 믹스인으로 뺀다. 자기 값과 `__init__`은 두지 않고, 다르게 할 부분만 오버라이드한다. 응용: 클래스가 하나뿐이거나 함수로 충분하면 만들지 않는다.
42. 비공개보다 공개 애트리뷰트 → 내부 값은 `_이름`으로 두고, 하위 클래스가 바꿔도 되는지 주석으로 적는다. `__이름`은 모르는 사람이 상속할 때의 이름 충돌 방지용만. `_클래스__이름`으로 억지로 접근하지 않는다. 응용: 밑줄은 보안 장치가 아니다.
43. 리스트·딕셔너리에 메서드만 더하면 list·dict를 직접 상속한다. 다른 구조를 컨테이너처럼 쓰게 하려면 collections.abc(Sequence, Set, MutableMapping)를 상속한다 → 빠진 메서드를 객체를 만들 때 알려 주고 index·count 등은 거저 준다. 내 응용: dict의 저장 동작을 바꿀 때도 MutableMapping을 쓴다(dict를 상속하면 생성자가 고친 __setitem__을 거치지 않는다).

## 6장 메타클래스와 애트리뷰트

44. 세터·게터 대신 평범한 애트리뷰트(`obj.x = 1`)로 시작한다. 대입할 때 검사·함께 갱신·변경 금지가 필요해지면 `@property`와 setter로 바꾼다. 게터에서는 다른 값을 바꾸지 않는다. 느린 일(I/O, DB)은 프로퍼티 말고 일반 메서드로 만든다.
45. 저장하던 값을 계산하는 값으로 바꿀 때는 이름을 그대로 두고 `@property`로 만든다 → 호출부를 고치지 않아도 된다. `x -= 1`은 게터와 세터를 한 번씩 부른다. @property를 계속 덧붙이고 있으면 클래스를 리팩터링한다. 내 응용: 세터가 새 값만 보고 무슨 일인지 짐작해야 하면 `fill()`·`deduct()` 같은 메서드로 만들고, 세터는 여러 번 이어서 대입해 시험한다.
46. 같은 검증을 여러 애트리뷰트에 쓰면 `@property`를 베끼지 말고 디스크립터(`__get__`/`__set__`)를 만든다. 디스크립터는 클래스에 하나뿐이라 값을 `self._value`에 두면 인스턴스끼리 섞인다 → 인스턴스별로 `WeakKeyDictionary`에 저장한다(보통 dict는 메모리 누수). 내 응용: 검증할 칸이 하나면 `@property`로 끝낸다. `__set_name__`으로 인스턴스에 직접 저장하면 더 간단하다. 인스턴스 두 개로 시험한다.
47. 이름을 미리 정할 수 없는 애트리뷰트는 `__getattr__`로 처음 읽을 때 가져와 `setattr`로 저장한다(없을 때만 불린다). 읽을 때마다 확인해야 할 때만 `__getattribute__`를 쓴다(느리다). `__getattribute__`·`__setattr__` 안에서는 `super()`로 접근해 무한 재귀를 피한다. 없는 이름에는 `AttributeError`를 던진다. 내 응용: 이름을 미리 알면 `functools.cached_property`로 끝낸다. pandas 열은 `df.count` 말고 `df['count']`로 꺼낸다.
48. 하위 클래스가 지킬 규칙은 `__init_subclass__`에서 `super()`를 먼저 부르고 검사한다 → 클래스를 정의할 때 에러가 난다. 메타클래스는 클래스마다 하나뿐이라 피한다. 내 응용: 값이 `None`인지 먼저 확인해 알기 쉬운 에러를 낸다. 혼자 쓰는 클래스 한두 개에는 쓰지 않는다.
49. 이름으로 클래스를 찾는 명단은 `__init_subclass__`에서 자동 등록한다 → 등록을 잊지 않는다. 내 응용: 종류가 두세 개로 고정이면 딕셔너리로 충분하다. 모듈을 임포트해야 등록된다.
50. 디스크립터의 이름은 `__set_name__`으로 받고 값은 인스턴스 딕셔너리에 저장한다 → 이름 중복과 `weakref`가 필요 없다. 내 응용: 클래스를 만든 뒤에 붙이면 불리지 않으니 class 본문에 적는다.
51. 모든 메서드에 같은 기능을 붙이거나 여러 기능을 겹칠 때는 메타클래스보다 클래스 데코레이터를 쓴다. 내 응용: 자식 클래스의 새 메서드에는 적용되지 않으니 꼭 지켜야 하면 `__init_subclass__`를 쓴다.

## 7장 동시성과 병렬성

52. 자식 프로세스는 subprocess → `subprocess.run(..., check=True, capture_output=True, timeout=)`.
53. 블로킹 I/O는 스레드, 병렬성은 피하라 → GIL 때문에 CPU 병렬엔 스레드가 효과 없다.
54. 데이터 경합은 Lock → 공유 카운터 갱신은 `with lock:`.
55. 스레드 간 작업 조율은 Queue → 파이프라인은 `queue.Queue` + `task_done`/`join`.
56. 언제 동시성이 필요한지 인식하라 → 팬아웃(fan-out)·팬인(fan-in) 지점을 찾는다.
57. 요구마다 새 스레드를 만들지 말라.
58. Queue로 리팩터링하는 방법 이해.
59. 스레드가 필요하면 ThreadPoolExecutor → `with ThreadPoolExecutor(max_workers=n) as ex: ex.map(...)`.
60. I/O 동시성은 코루틴 → `async def` + `asyncio.gather`.
61. 스레드 I/O를 asyncio로 포팅.
62. 스레드와 코루틴 섞기 → `asyncio.to_thread`, `run_in_executor`.
63. 이벤트 루프를 블록하지 말라 → 루프 안에서 블로킹 호출 금지.
64. 진정한 병렬성은 concurrent.futures → CPU 작업은 `ProcessPoolExecutor`.

## 8장 강건성과 성능

65. try/except/else/finally 각 블록 활용 → `try`엔 실패할 줄만, 성공 후속은 `else`, 정리는 `finally`.
66. contextlib과 with → `@contextmanager`로 재사용 가능한 정리 동작.
67. time보다 datetime → 시간대는 `datetime` + `zoneinfo`(3.9+).
68. copyreg로 pickle 안정화 → 신뢰할 수 없는 데이터는 애초에 unpickle 하지 않는다.
69. 정확도가 중요하면 decimal → 돈 계산은 `Decimal('1.45')`(문자열로 생성), 반올림 명시.
70. 최적화 전 프로파일링 → `cProfile` + `pstats`.
71. 생산자-소비자 큐는 deque → `list.pop(0)` 금지.
72. 정렬된 시퀀스 검색은 bisect.
73. 우선순위 큐는 heapq.
74. bytes 복사 없이 다루기 → `memoryview`, `bytearray`.

## 9장 테스트와 디버깅

75. 디버깅 출력은 repr → `print(f'{x!r}')`, 클래스엔 `__repr__`.
76. TestCase 하위 클래스로 검증 → `assertEqual`, `assertRaises`; 사용자는 pytest도 가능.
77. setUp/tearDown으로 격리 → 임시 디렉터리 등은 테스트마다 새로.
78. 목으로 복잡한 의존성 테스트 → `unittest.mock`, `patch`.
79. 의존 관계를 캡슐화해 모킹 쉽게 → 의존성을 인자로 주입.
80. pdb로 대화형 디버깅 → `breakpoint()`.
81. tracemalloc으로 메모리 이해.

## 10장 협업

82. 커뮤니티 모듈은 PyPI에서 찾는다.
83. 가상 환경으로 의존성 격리 → `python3 -m venv .venv`, `requirements.txt`/`pyproject.toml`.
84. 모든 함수·클래스·모듈에 독스트링 → 첫 줄 요약, 인자·반환·예외 설명.
85. 패키지로 모듈 체계화 → `__init__.py`, `__all__`로 공개 API.
86. 배포 환경 설정은 모듈 영역 코드로.
87. 최상위 Exception 정의 → `class MyLibError(Exception)`을 루트로 하위 예외 계층.
88. 순환 의존성 깨기 → import 재배치, 동적 import, 구조 변경.
89. warning으로 마이그레이션 안내 → `warnings.warn(..., DeprecationWarning, stacklevel=2)`.
90. typing과 정적 분석 → 공개 API에 타입 힌트, `mypy`로 검사.
