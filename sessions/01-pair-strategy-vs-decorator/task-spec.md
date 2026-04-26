# Task Spec — Session 01: Strategy vs Decorator (v3.0)

## Session Info

- **Methodology**: M1 (Pattern Pair Diagnosis), **workflow v3.0 — 안티패턴 출발 + 코드 동행 진단**
- **패턴 쌍**: Strategy vs Decorator (그룹 A #1, Bernstein Ep.1·4 직접)
- **언어**: Python (문법 스니펫 최소 정책)
- **시간 가용**: 4~5시간 (풀 세션)
- **Created**: 2026-04-26

---

## 단계 0 — 빠른 개념 훑기 (5~10분)

### 30초 정의

- **Strategy** (Ep.1): 하나의 인터페이스 뒤에 여러 알고리즘. **하나를 골라서 교체**. Force = Independent Variation.
- **Decorator** (Ep.4): 기본 객체 위에 책임을 **순서대로 감싸 누적**. Force = Cardinality & Ordering.

### 두 패턴이 잡는 Force가 어떻게 다른가 (한 줄)

> **"하나를 교체"(Strategy) vs "여러 개를 순서로 누적"(Decorator)**

추가 참조 (필요 시):
- `references/pattern-decision-matrix.md` 의 §2 (Strategy vs Decorator)
- `references/forces-catalog.md` #1 (Independent Variation), #5 (Cardinality & Ordering), #7 (Class Explosion)

---

## 도메인 — 간단한 HTTP 클라이언트

외부 API를 호출하는 `HttpClient`. 부가 기능 1개:

- **기본**: URL → 응답 반환
- **Retry**: 실패 시 N번 재시도

> 단계 4(실생활 컨텍스트 토론)에서 logging/caching/auth가 추가된다면 어떻게 갈리는지 **사고 실험**으로 다룸 (코드는 안 씀).

---

## 단계 1 — 안티패턴 실습 ⭐⭐ (60~90분)

### 안티패턴 시나리오

**한 함수에 모든 것을 박아넣는다.**

- `class HttpClient:` 안에 `def get(self, url, mode):` 같은 단일 메서드
- `mode`로 분기 (`"basic"`, `"retry"`)
- retry 로직(while loop, sleep, max_retries 등)을 **이 함수 안에 직접** 박아넣기
- 외부 의존(network 호출하는 부분)도 **이 클래스가 직접 생성**해서 사용 (DI 없이)
- 테스트는... 가능하다면 한 번 시도해보고 어디가 막히는지 확인

### 성장 시나리오 — 의도적 고통 만들기

기본 anti-pattern을 짠 후, 다음을 **하나씩 추가**해보면서 코드가 어떻게 변하는지 체감:

1. 처음: `mode="basic"` 만 처리
2. 추가 1: `mode="retry"` 분기 추가 — `if/elif` 시작
3. 추가 2: retry 시 백오프(점진 sleep) 도입 — 함수 더 비대
4. 추가 3: "재시도 가능한 status code 목록"이 변동될 수 있다는 가정 — 또 다른 분기/파라미터
5. (선택) 추가 4: 사용자가 "logging도 같이 넣자" 같은 가상 요구사항으로 더 압박

### 단계 1 종료 조건

다음 중 하나를 명시적으로 표현:
- "이 코드 더 이상 못 키우겠다"
- "지금 X 추가하라는 요구가 오면 어디부터 손대야 할지 모르겠다"
- "테스트 한 번 짜기가 너무 힘들다"

이 순간이 단계 2로 넘어갈 신호.

### 폴더
`anti-pattern/` — 자유로운 파일 구성 (`src.py` 한 파일이어도 OK).

### Claude 동행 Q&A (예시)

- "지금 if 추가하면서 어떤 느낌이 들어요?"
- "한 줄 더 추가하면 어디가 가장 거슬릴 것 같아요?"
- "이 코드 테스트하려면 어떤 트릭이 필요할까요?"
- "지금 마케팅팀이 '재시도 정책을 외부 설정으로 빼자'고 하면 어디부터 건드려야 할까요?"

---

## 공통 유틸 (단계 2-3에서 사용)

단계 2로 넘어갈 때 양쪽 version에 공통으로 들어갈 인터페이스/Seam:

```python
from dataclasses import dataclass
from typing import Protocol


@dataclass
class Response:
    status: int
    body: dict


class Transport(Protocol):
    """실제 HTTP 호출 Seam (Ep.2 DI)"""
    def send(self, url: str, headers: dict) -> Response: ...


class FakeTransport:
    """테스트용 — Stub + Spy 혼합"""
    def __init__(self, responses: list[Response]):
        self.responses = list(responses)
        self.calls: list[tuple[str, dict]] = []

    def send(self, url: str, headers: dict) -> Response:
        self.calls.append((url, dict(headers)))
        return self.responses.pop(0)


class HttpClient(Protocol):
    def get(self, url: str) -> Response: ...
```

> **참고**: 단계 1(안티패턴)에는 일부러 `Transport` Seam도 **없이** 시작 — 직접 의존 생성의 고통도 체감하기 위함. 단계 2로 넘어가면서 이 Seam을 도입.

---

## 테스트 (단계 2-3 공통)

두 version이 동일한 2개 테스트 통과:

### T1 — basic
```
given: FakeTransport([Response(200, {"data": "ok"})])
when:  client.get("/api/users")
then:  response.status == 200
       response.body == {"data": "ok"}
       len(transport.calls) == 1
```

### T2 — retry (최대 3회)
```
given: FakeTransport([Response(500,{}), Response(500,{}), Response(200,{"ok":1})])
       재시도 활성화된 클라이언트
when:  client.get("/api/users")
then:  response.status == 200
       len(transport.calls) == 3
```

---

## 단계 2 — 첫 번째 패턴: Strategy (60~90분)

**제약**: `HttpClient` 인터페이스를 구현하는 **여러 전략 클래스**.

- `BasicHttpStrategy` — 기본만
- `RetryableHttpStrategy` — 재시도 포함
- 각 전략이 자기 로직 전부 소유. 조합 필요 시 새 전략 클래스.

**폴더**: `version-a-strategy/`

### Claude 동행 Q&A 예시

- "안티패턴에서 느꼈던 어떤 고통이 해소됐나요?"
- "새로 생긴 비용은요?"
- "테스트가 더 쉬워졌나요? 어떤 식으로?"

---

## 단계 3 — 두 번째 패턴: Decorator (60~90분)

**제약**: `BaseHttpClient` 위에 **데코레이터로 감싸기**.

- `BaseHttpClient(transport)` — 실제 호출
- `RetryDecorator(inner, max_retries=3)` — 재시도
- 조합은 래핑 순서로: `RetryDecorator(BaseHttpClient(transport))`

**폴더**: `version-b-decorator/`

### Claude 동행 Q&A 예시

- "Strategy에서 해소됐던 고통이 여기서는 어떻게 다르게 해소되나요?"
- "Strategy에선 쉬웠는데 여기서 어려운 부분은요? 반대는요?"
- "지금 logging이 추가된다면 두 version에서 각각 어떻게 추가될까요?"

---

## 단계 4 — 실생활 컨텍스트 토론 (20~30분)

다음 중 골라 토론 (Claude가 facilitator):

### 4-1. 사고 실험 (logging/caching/auth 추가 시)
- Logging이 추가된다면 두 version에서 각각 어디를 건드려야?
- Caching은? (같은 URL 2번 호출 시 실제 호출 1번)
- Auth(Bearer 토큰)는?
- 부분 조합 ("로깅만 끄기")은 어느 쪽이 쉬운가?

### 4-2. 본인 경험과 연결
- 본인이 회사/사이드 프로젝트에서 본 비슷한 상황은?
- "내 X 프로젝트의 Y 부분에 이 패턴이 도움될 것 같다"
- "이 패턴이 안 맞았던 상황은?"

### 4-3. Force 강도 도발
- 부가 기능이 Retry 1개뿐이라면 어느 version이 과잉 설계?
- 안티패턴이 정말 안티패턴인가, 아니면 그냥 "단순한 코드"인가?

**산출물**: `real-world-contexts.md` (Claude 기록).

---

## 단계 5 — 기록 + 회고 (30~45분)

Claude가 작성:
1. **`comparison.md`** — `forces-analysis.md` 누적 Q&A 기반 초안
2. **`pattern-arrival-log.md`** 자동 갱신 — Strategy / Decorator 섹션에 한 줄씩 추가
3. **`retrospective.md`** — 가장 인상 깊은 발견, 안티패턴 단계의 고통 vs 해소 차이, 단계 4 토론에서 떠올린 사례

---

## 작업 순서 요약

```
0. 빠른 개념 훑기 (5~10m)         ← 지금 여기 — task-spec 합의 끝
1. 안티패턴 실습 (60~90m)         ⭐ 다음
2. Strategy 적용 (60~90m)
3. Decorator 적용 (60~90m)
4. 실생활 컨텍스트 토론 (20~30m)
5. 기록 + 회고 (30~45m)
```

---

## 시작 신호

사용자가 "단계 1 시작"이라고 하면 Claude는 다음 행동:
1. `forces-analysis.md`에 단계 1 시작 기록 (시간, 안티패턴 시나리오 재확인)
2. 사용자에게 안티패턴 첫 조각 작성을 요청 — "어디서부터 짜고 싶으세요?" 또는 직접 제안
3. 사용자가 한 조각 쓸 때마다 즉시 Q&A 시작
