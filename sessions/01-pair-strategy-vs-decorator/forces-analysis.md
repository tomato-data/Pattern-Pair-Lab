# Forces Analysis — Session 01: Strategy vs Decorator (v3)

## Session Info

- **Date**: 2026-04-26
- **Methodology**: M1 (Pattern Pair Diagnosis), **workflow v3.0 — 안티패턴 출발 + 코드 동행 진단**
- **Language**: Python (문법 스니펫 최소)
- **Pair**: Strategy vs Decorator (그룹 A #1)
- **Domain**: 간단한 HTTP 클라이언트 (basic + retry)

---

## 진행 로그

이 파일은 **단계 1~3 실시간 Q&A 누적**. Claude가 작성. 사용자 원 발언은 인용 블록(`>`)으로 보존, Claude의 평가는 "좋은 점 / 보완할 점 / 잘못 짚은 점"으로 구분.

각 라운드 형식:
```
### HH:MM — {작업 단위 제목}

**사용자 코드 조각**:
[code block]

**Q&A**:
- Q: "..."
- A: "..."

**평가**:
- 좋은 점: ...
- 보완할 점: ...
- 잘못 짚은 점: ...

**Force 매핑** (감지 시):
- #N {Force 이름}: {증상} / {이 조각에서 어떻게 나타났는가}
```

---

## 단계 0 — 빠른 개념 훑기

### 합의된 30초 정의

- **Strategy**: 하나의 인터페이스 뒤에 여러 알고리즘 → 하나를 골라 교체. Force = Independent Variation.
- **Decorator**: 기본 객체 위에 책임을 순서대로 감싸 누적. Force = Cardinality & Ordering.

### 한 줄 차이

> **"하나를 교체"(Strategy) vs "여러 개를 순서로 누적"(Decorator)**

### 이번 세션 중점

- 그룹 A #1 — Bernstein Ep.1·4 직접 다룬 쌍
- 안티패턴: 한 함수에 retry 분기까지 다 박힌 거대 메서드
- 사고 실험 도메인: logging / caching / auth (단계 4)

---

## 단계 1 — 안티패턴 실습

### 시작 — 2026-04-26

**시나리오 재확인** (task-spec §단계 1):
- 한 클래스, 한 메서드(`get(self, url, mode)`)에 모든 분기 박아넣기
- `Transport` Seam **없이** 시작 — 의존성 직접 생성의 고통도 체감
- 성장 시나리오: basic → retry 분기 → 백오프 → 재시도 가능 status 목록 → (선택) logging 압박

**종료 조건** (모니터링 중):
- "더 못 키우겠다"
- "어디부터 손대야 할지 모르겠다"
- "테스트 짜기가 너무 힘들다"

---

### 라운드 1 — 첫 안티패턴 골격 (16:12)

**사용자 코드** (`anti-pattern/src.py`):

```python
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
import json


class HttpClient:
    def __init__(self, max_retries, base_url, logger):
        self.max_retries = max_retries
        self.base_url = base_url
        self.logger = logger

    def get(self, url, mode):
        if mode == "basic":
            with urlopen(url) as resp:
                return resp.status, json.loads(resp.read())
        elif mode == "retry":
            attempts = 0
            while attempts < self.max_retries:
                try:
                    with urlopen(url) as resp:
                        return resp.status, json.loads(resp.read())
                except (HTTPError, URLError):
                    attempts += 1
        else:
            raise ValueError(...)
```

#### Claude 평가

##### 좋은 점 ⭐

1. **시나리오 충실** — 한 함수에 mode 분기, retry 로직(while + try/except)이 박혀 있음. 안티패턴의 골격이 정확히 의도대로 잡힘.
2. **Transport Seam 없이 시작** — `urlopen`을 직접 호출. Ep.2의 "Seam Absence"가 코드에 그대로 박힌 상태.
3. **`__init__`에서 미리 어색함이 드러남** — `max_retries`, `base_url`, `logger`를 **다 받아야 할지 모르는 상태**로 일단 받아둠. 이 자체가 안티패턴의 증상 (책임 경계가 흐려서 일단 다 가져옴).
4. **반환 타입이 임시로 튜플** — `(resp.status, dict)` 형태. 나중에 `Response` dataclass로 정리될 부분이 의도적으로 거칠게 남음.

##### 보완할 점 (의도적 안티패턴 진행 시 더 강조 가능)

1. **`else: raise ValueError(...)`의 `...`** — 파이썬 문법상 `Ellipsis` 객체가 들어가서 실제로 동작은 함. 다만 의도가 불명확. 안티패턴이라도 "여기 일부러 비워둠" 표시면 `# TODO` 주석 한 줄이 명확함. 큰 문제 아님.
2. **`base_url` 미사용** — `__init__`에서 받았는데 `get()` 안에서 안 씀. 이미 "필요할지 몰라서 받아뒀는데 정작 안 쓰는" 패턴이 등장 — **이것도 안티패턴 특징의 하나** (인터페이스 비대화). 의도된 방향.
3. **`logger` 미사용** — 같음. retry 시 "재시도 1번째 실패" 같은 로그를 찍을 수 있을 텐데, 일단 받아만 두고 안 씀. 이것도 자연스러운 안티패턴.
4. **`mode == "retry"`에서 모든 시도 실패 시 반환값 없음** — `while`이 끝까지 돌면 함수는 `None` 반환. 호출자는 "성공했는지 실패했는지" 알 길이 없음 (status 1xx vs None vs raise를 구분 못 함). **이게 첫 번째 잠재 고통 지점**.
5. **`HTTPError`도 캐치** — `urlopen`은 4xx/5xx에서 `HTTPError`를 raise하므로 5xx에서 정상 retry가 작동. 다만 4xx(클라이언트 오류)에서도 무한정 retry하게 됨. **이것도 잠재 고통 지점** — "어떤 에러는 retry, 어떤 에러는 retry 금지"가 한 줄에 묶여 있음.

##### 잘못 짚은 점

없음. 안티패턴 단계의 첫 골격으로 적절합니다.

---

#### Force 매핑 (잠재) — 아직 명명 보류

> v3 원칙: 사용자가 고통을 **언어화한 후에** 매핑. 지금은 코드에 잠재된 force만 메모.

| 잠재 Force | 코드의 어디에 잠복 |
|----------|----------------|
| #1 Independent Variation | `mode` 분기 — basic과 retry가 다른 시계로 진화할 가능성 |
| #3 Seam Absence | `urlopen` 직접 호출. 테스트 시 진짜 네트워크 필요 |
| #5 Cardinality & Ordering | 아직 안 보임 — 부가 기능 1개뿐 (retry). 더 추가되면 발화 |
| #8 Giant Test | 아직 안 보임 — 테스트가 없음. 짜려는 순간 발화 예정 |
| #9 Identity Coupling Growth | `if mode ==` 분기 — mode 추가 시 함수가 커짐 |
| #10 Scattered Decisions | `__init__`에서 결정(`max_retries`)을 받고, `get`에서 결정(`mode`)을 받고 — 결정의 진입점이 두 곳 |

---

## 단계 1 — 종료 (2026-04-26)

### 진행 요약

- 안티패턴 골격: 한 클래스, 한 메서드(`get(url, mode)`), `mode` 분기 + retry while loop + try/except 직접 박음
- 성장: `_build_url` 헬퍼 추출 (작은 응집도 정리) → retry 모든 시도 실패 시 `raise Exception(...)` 결정 (옵션 d)
- T1 (basic): `httpbin.org` 진짜 네트워크로 통과 — 외부 서비스 의존 압박 체감
- T2 (retry): `unittest.mock.patch + MagicMock + side_effect`로 통과. 도구 학습은 `qna.md` 참조

### 단계 1 종료 신호 (충족)

- 종료 조건 (3가지) 중 다음이 충족되어 Claude가 종료 판단:
  - "테스트 짜기가 너무 힘들다" — Mock 보일러플레이트가 진짜 코드보다 길어짐
- 추가 확인:
  - `__init__`이 비대한 채로 굳어짐 (`max_retries`, `base_url`, `logger` — `logger` 미사용)
  - retry 종료 시 반환 결정 부재 → `raise Exception` 거친 처리로 봉합
  - mock patch 대상 이름이 import 방식에 강결합 — 코드 한 줄 변경에 테스트 깨질 위험

### 손가락 끝에 박힌 Force (catalog 매핑)

상세는 `qna.md` 표 참조. 핵심:
- **#3 Seam Absence** ⭐⭐ — 가장 강하게 발화. Transport Seam 부재로 mock에 강결합된 테스트.
- **#10 Scattered Decisions 전조** — `__init__`이 결정을 "일단 다 받아두는" 자루가 됨.
- **#1 Independent Variation** — `mode` 분기. 아직 2개라 약하지만 곧 발화 후보.
- **#8 Giant Test 잠재** — Mock 셋업이 길어짐. 부가 기능 늘면 폭발 예정.

### 더 키울지 vs 단계 2 진입 — Claude 판단: **단계 2 진입**

근거:
- mock 고통이 명료히 박혔고, `__init__` 비대화 + retry 결정 부재도 체감됨
- 더 키워봐야 (백오프 추가, status code 분기 추가) **같은 종류의 고통 누적**일 뿐 — 학습 한계 효용 체감
- 단계 2(Strategy)에서 `Transport` Protocol + `FakeTransport` 도입으로 **Mock 보일러플레이트가 사라지는 대비**를 손에 잡히게 만나는 게 학습 밀도 최대
- "해소의 순간"이 안티패턴 더 키움보다 더 강한 학습 자산

---

## 단계 2 — Strategy 적용

### 시작 — 2026-04-26

**진입 시 변화점**:
- `Transport` Protocol + `FakeTransport` 도입 (Seam 박기)
- `HttpClient` Protocol 도입
- 안티패턴의 `class HttpClient` 통째 폐기, 두 전략 클래스로 분리
- 테스트는 `FakeTransport`만 주입 — `unittest.mock.patch` 불필요, MagicMock 불필요

### 진행 로그

#### 라운드 1 — `BasicHttpStrategy` + 공통 유틸 도입

**사용자 코드** (`version-a-strategy/src.py`):

`Response`, `Transport`, `FakeTransport`, `HttpClient` Protocol을 task-spec에서 그대로 도입. `BasicHttpStrategy`는 `transport` 주입받아 `_transport.send(url, {})`만 호출.

**처음 짠 버전의 버그**:
- `self._transport = Transport` (대문자 — 클래스 자체 저장) → 호출 시 `TypeError`
- 수정: `self._transport = transport` (소문자 — 인스턴스)

**`base_url` / `_build_url` 처리**:
- 단계 1에서 만든 헬퍼를 일단 주석으로 보존했다가, 이번 단계 핵심 force(retry vs basic)와 무관하므로 제거하기로 결정.
- 향후 단계 4 사고실험에서 "URL 빌드는 어디로 가야 하지?" 다룸.

**테스트 셋업 길이 변화**:
- 단계 1 T2: `patch("src.urlopen")` + MagicMock 두 개 + `__enter__`/`__exit__` 설정 + `side_effect = [HTTPError, HTTPError, mock_cm]` + `HTTPError` 5인자 — 약 25줄
- 단계 2 T1+T2 합계: `FakeTransport([Response(...), ...])` 한 줄 + 주입 한 줄 — 약 13줄
- **`patch` / `MagicMock` / `__enter__` / `__exit__` / `side_effect` / `HTTPError` 다섯 개념이 한 번에 사라짐**

**Force 매핑 (해소)**:
- **#3 Seam Absence** ⭐⭐ — Transport Protocol 도입으로 가장 강하게 해소. mock 보일러플레이트 사라짐.
- **#10 Scattered Decisions 전조** — `__init__` 비대화도 해소. `transport` 1개만 받음.

#### 라운드 2 — `RetryableHttpStrategy`

**사용자 질문 (작성 중)**:
- "transport에 실체가 있어야 if 분기를 할 수 있는 거 아닌가?" — Strategy가 `FakeTransport`를 알아야 하는지 혼동.
- Claude 답변: 분기 대상은 `transport` 자체가 아니라 `transport.send()`의 **반환값(Response)**. Strategy 코드는 `Transport` Protocol 계약과 `Response` 속성만 가정. 실체 결정은 호출자(테스트/main)의 책임.

**최종 코드 (`get` 메서드)**:

```python
def get(self, url: str) -> Response:
    response = self._transport.send(url, {})
    for _ in range(self._max_retries - 1):
        if response.status < 500:
            return response
        response = self._transport.send(url, {})
    return response   # 모든 시도 실패 시 마지막 응답 반환 (옵션 a)
```

**단계 1과의 차이 — "실패 판단"의 위치 변화**:
- 단계 1: `urllib`이 5xx에서 자동으로 `HTTPError` raise → try/except로 retry. **외부 라이브러리 행동에 의존**.
- 단계 2: Transport는 항상 Response를 반환. **Strategy가 직접 `response.status >= 500`으로 실패 판단**. 결정이 명시적으로 Strategy 안으로 들어옴.

**모든 시도 실패 시 결정**:
- 단계 1: `raise Exception("retry failed")` 거친 봉합
- 단계 2: 마지막 응답을 그대로 반환 (옵션 a). 호출자가 status로 일관 처리.

**Force 매핑 (해소 + 잠재)**:
- **결정 부재 해소**: retry 종료 시 반환이 명시적.
- **#1 Independent Variation**: basic vs retry가 별개 클래스로 분리. 두 정책이 독립 진화 가능.

#### Q1, Q2 답변 (사용자 자기 진단)

**Q1. retry while loop 줄 수 단계 1 vs 단계 2** — (사용자 답변 미수령, Claude 추정: 비슷하거나 약간 짧음. mode 분기·try/except 부수 요소 사라진 만큼 본질만 남음)

**Q2. Basic과 Retryable의 공통 코드** — 사용자 답변 ⭐:
> "생성자의 transport와 send를 하는 기능"

**Claude 평가**:
- 정확한 포착. `__init__(self, transport: Transport)` 동일 + `self._transport.send(url, {})` 호출이 두 클래스에 공통.
- 보완: RetryableHttpStrategy의 `send`는 **두 번** 등장 (첫 호출 + retry 시). 같은 호출이 세 곳에 분산.
- **이게 단계 3 Decorator의 force 단서** — "RetryableHttpStrategy = BasicHttpStrategy의 행동 + retry 포장"으로 분해 가능.
- Strategy로는 Basic / Retryable / Logging / RetryableLogging / ... **클래스 폭발 (#7)** 가능. Decorator는 "감싸 누적" 형태로 이 force 해소.

### 종료 (2026-04-26)

**단계 2 종료 신호 충족**:
- 두 Strategy 깔끔하게 작성, T1·T2 통과
- Mock 보일러플레이트 사라짐 — Force #3 해소를 손에 잡힘
- 사용자가 Q2에서 **공통 코드 발견** — 단계 3 진입의 자연스러운 다리

**다음**: 단계 3 — Decorator 적용. 같은 안티패턴 시나리오를 Decorator로 해소하면서 두 패턴의 force 차이를 비교.

---

## 단계 3 — Decorator 적용

### (대기 중 — 사용자 진입 신호)

---

## 단계 3 — Decorator 적용

### (대기 중)

---

## 단계 4 — 실생활 컨텍스트 토론

### (대기 중 — `real-world-contexts.md`로 분리 기록 예정)

---

## 단계 5 — 기록

### (대기 중 — `comparison.md`, `pattern-arrival-log.md`, `retrospective.md` 자동 작성)
