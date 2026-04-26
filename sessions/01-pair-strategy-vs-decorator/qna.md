# Q&A — Session 01: Strategy vs Decorator

> 도구·문법·개념 학습 Q&A 누적. force 분석은 `forces-analysis.md`, 비교 결론은 `comparison.md`로 분리.

---

## Mock / Test Doubles (단계 1 안티패턴 실습 중)

### Q1. `MagicMock`은 자유롭게 attribute을 추가할 수 있나?

**A.** 네, 그게 핵심 마법입니다.

`MagicMock()`은 **존재하지 않는 어떤 attribute든 접근하면 즉석에서 또 다른 `MagicMock`을 만들어 반환**합니다. `__getattr__` 매직 메서드를 오버라이드한 결과 — 일반 객체라면 `AttributeError`가 날 자리에 무한 깊이의 속성 접근을 허용.

```python
m = MagicMock()
m.foo            # → 새 MagicMock 자동 생성
m.foo.bar.baz()  # → 호출 결과로 또 MagicMock
m.status = 200   # 임의 대입
m.read.return_value = b'...'  # 호출 시 반환값 설정
```

**`MagicMock` vs `Mock`**:
- `Mock` — 기본형. 매직 메서드(`__enter__`, `__iter__` 등) 자동 지원 안 함.
- `MagicMock` — `Mock` + **모든 매직 메서드 자동 지원**. `with`, `for`, `len()`, `[...]` 등 다 작동.

이번 코드에서 `with urlopen(...) as resp:` 흉내 내려면 `__enter__`/`__exit__` 필요 → `MagicMock`을 쓴 이유.

⚠️ **양날의 검**: 어떤 attribute든 자동 생성되므로 **오타가 있어도 에러 안 나고 조용히 새 MagicMock 생성** → 잘못된 테스트가 통과하는 위험. Bernstein Ep.2가 *"Fake > Mock"*이라고 한 이유 중 하나.

---

### Q2. `cm`이 무엇의 약자인가?

**A.** **Context Manager**. `with X as y:` 구문에서 `X`가 되는 객체를 가리킬 때 관습적으로 쓰는 짧은 이름.

**Context Manager 프로토콜**:
1. `__enter__(self)` — `with` 블록 진입 시 호출. 반환값이 `as resp`의 `resp`.
2. `__exit__(self, exc_type, exc_val, exc_tb)` — 블록 종료 시 호출.

`urlopen(...)`이 반환하는 진짜 객체는 `http.client.HTTPResponse` — context manager 프로토콜 구현. 그래서 `with urlopen(...) as resp:` 동작.

**코드 매핑**:
```python
# 진짜 동작
with urlopen("http://x") as resp:        # urlopen이 cm 반환
    print(resp.status)                    # cm.__enter__() 결과 = resp

# mock 흉내
mock_cm = MagicMock()                            # cm 역할
mock_cm.__enter__.return_value = mock_response   # __enter__()의 반환값
mock_urlopen.return_value = mock_cm              # urlopen() 호출 시 cm 반환
```

`cm`이라는 이름은 **표준 아니라 개발자 관행**. `mock_response_cm`, `mock_resp_ctx` 등 다 가능.

---

### Q3. `patch`가 "가로채는" 원리는? src 스크립트가 run될 때 가로채는 방식?

**A.** **아닙니다. 모듈 namespace 자체를 조작**.

`src.py`의 코드 자체를 수정하지 않습니다. Python의 **module object**를 직접 만집니다:

```python
# src.py 첫 줄: from urllib.request import urlopen
# → 실행 시점에 sys.modules["src"]에 urlopen attribute가 만들어짐
#   (urllib.request.urlopen을 가리키는 참조)

# patch("src.urlopen")이 하는 일:
sys.modules["src"].urlopen = MagicMock()   # 참조를 mock으로 교체
# (테스트 끝나면) sys.modules["src"].urlopen = <원래 urlopen>
```

즉 **`src.py`의 `from ... import urlopen` 줄이 만들어준 참조를 일시적으로 바꿔치기**. `urllib.request.urlopen` 본체는 그대로.

**"where it's used, not where it's defined" 규칙**:
- `from urllib.request import urlopen` → `patch("src.urlopen")`
- `import urllib.request` 후 `urllib.request.urlopen()` 호출 → `patch("urllib.request.urlopen")`
- import 방식만 바꿔도 patch 대상 이름 바뀜 → 테스트 깨짐

이게 바로 **mock의 강결합 문제**. 테스트가 *"어디서 어떻게 import했는지"* 라는 **구현 디테일**에 묶임.

---

### Q4. side_effect로 임의 결과를 주면, retry 로직 자체는 진짜 검증되는가?

**A.** **부분적으로만**.

**검증되는 것**:
- 첫 번째 호출 실패 시 `urlopen`이 다시 호출되는가? ✅ (`call_count == 3`)
- max_retries 도달 전 성공이 나오면 즉시 반환되는가? ✅
- `HTTPError`/`URLError` 외 예외 처리는? — 추가 테스트로 검증 가능
- 정확히 `max_retries` 회 후 실패 시 raise되는가? — 별도 테스트로

**검증 안 되는 것**:
- 진짜 네트워크 5xx에서 진짜 `HTTPError`가 raise되는가? — 검증 안 됨. 우리가 `HTTPError`를 직접 만들어 던졌을 뿐.
- 진짜 `urllib.request`가 어떤 상황에서 어떤 예외를 던지는지 가정이 맞나? — 검증 안 됨.
- 네트워크 타임아웃, DNS 실패, SSL 오류 등 **실제 환경에서만 만나는 에러** — 검증 안 됨.

#### 핵심 통찰 ⭐⭐

> **mock 테스트는 "내가 짠 로직의 흐름"은 검증하지만 "내 코드가 외부 세계와 만나는 지점"은 검증하지 않는다.**
>
> **로직 정확성** ≠ **외부 계약 정확성**. 후자는 별도 검증 필요:
> - 통합 테스트 (실제 외부 호출)
> - Contract 테스트 (외부 서비스 응답 명세 기반)

#### Bernstein Ep.2 직결

> *"Fakes are simple implementations you control."*

Mock은 **세부 호출 시퀀스**까지 흉내 (예: `__enter__`, `__exit__` 매번 짜기). Fake는 **단순 동작 흉내**만 (예: `FakeTransport`처럼 응답 큐만).

**인터페이스가 단순할수록 Fake가 쉽고, Mock 의존도 낮아진다.** 안티패턴은 `Transport` Seam이 없어 mock으로만 테스트 가능. 단계 2(Strategy)에서 `Transport` Protocol을 도입하면 `FakeTransport` 하나로 모든 테스트 가능 → MagicMock 보일러플레이트 사라짐. 곧 손가락 끝에서 만남.

---

## 정리 — 단계 1에서 손가락 끝에 박힌 force들

| 손가락 끝 고통 | catalog Force |
|---|---|
| `__init__` 인자 비대 (logger 안 쓰는데 받아둠) | #10 Scattered Decisions 전조 |
| retry 모든 시도 실패 시 반환값 결정 못 함 | 결정 부재 (안티패턴 일반 증상) |
| mock patch 대상 이름 헷갈림 (`src.urlopen` vs `urllib.request.urlopen`) | **#3 Seam Absence** ⭐ |
| MagicMock 두 개 + `__enter__`/`__exit__` 설정 (셋업 비대) | **#3 Seam Absence** ⭐ |
| `side_effect` 리스트 — 읽기 어려움 | Mock 의존의 일반적 부작용 |
| `HTTPError` 생성자 5인자 매번 검색 | 외부 라이브러리 강결합 |
| 테스트가 import 방식 같은 구현 디테일에 강결합 | **#3 Seam Absence** + **#8 Giant Test 잠재** |
| mock은 로직만 검증, 외부 계약은 검증 안 함 | **#3 Seam Absence**의 가장 깊은 의미 |
