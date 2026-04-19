# Task Spec — Session 01: Strategy vs Decorator

## Session Info

- **Methodology**: M1 (Pattern Pair Diagnosis)
- **패턴 쌍**: Strategy vs Decorator
- **언어**: Python
- **시간 가용**: 3~5h (풀 세션)
- **Created**: 2026-04-19

---

## 30초 패턴 설명

**Strategy** (Ep.1)
- 하나의 인터페이스에 여러 구현체를 두고 **하나를 교체**한다.
- 교체 단위는 "전체 알고리즘" — 각 전략이 자기 로직을 모두 소유.
- Force: **Independent Variation** — 정책들이 독립적으로 진화.

**Decorator** (Ep.4)
- 기본 객체 위에 추가 책임을 **순서대로 누적**한다.
- 각 데코레이터는 공유 인터페이스를 구현하며, 래핑된 객체에 위임한 뒤 자기 행동을 덧붙인다.
- Force: **Cardinality & Ordering** — 포함 여부 + 순서 + 개수가 가변.

---

## 도메인 — 간단한 HTTP 클라이언트

외부 API를 호출하는 `HttpClient`. 다음 부가 요구사항을 조합 가능하게 구현한다:

- 기본: URL → 응답 반환
- **Retry**: 실패 시 N번 재시도
- **Logging**: 요청/응답을 기록
- **Caching**: 같은 URL의 응답을 짧게 캐싱
- **Auth**: Bearer 토큰 헤더 추가

> **왜 이 도메인인가**: Strategy로도, Decorator로도 둘 다 자연스럽게 해석 가능. 한쪽에 편향된 도메인(예: 할인 계산=Strategy 편향, 결제 파이프라인=Decorator 편향)을 피해 **두 해석 다 공정하게** 체감하기 위함.

---

## 공통 인터페이스와 유틸

양쪽 version에서 **복사해서 시작**할 공통 코드:

```python
from dataclasses import dataclass
from typing import Protocol


@dataclass
class Response:
    status: int
    body: dict


class Transport(Protocol):
    """실제 HTTP 호출을 대신할 Seam (Ep.2 DI)"""
    def send(self, url: str, headers: dict) -> Response: ...


class FakeTransport:
    """테스트용 — 호출 로그와 응답을 제어"""
    def __init__(self, responses: list[Response]):
        self.responses = list(responses)
        self.calls: list[tuple[str, dict]] = []

    def send(self, url: str, headers: dict) -> Response:
        self.calls.append((url, dict(headers)))
        return self.responses.pop(0)
```

**클라이언트 인터페이스**:

```python
class HttpClient(Protocol):
    def get(self, url: str) -> Response: ...
```

---

## 테스트 통과 기준 (공통)

두 version이 **동일한 5개 테스트**를 통과해야 한다. 각 version의 `tests/` 폴더에 같은 테스트를 두되, fixture만 서로 다른 방식으로 클라이언트를 조립한다.

### T1 — basic
```
given: FakeTransport([Response(200, {"data": "ok"})])
when:  client.get("/api/users")
then:  response.status == 200
       response.body == {"data": "ok"}
       transport.calls == [("/api/users", {})]
```

### T2 — retry (최대 3회)
```
given: FakeTransport([Response(500,{}), Response(500,{}), Response(200,{"ok":1})])
       재시도 활성화된 클라이언트
when:  client.get("/api/users")
then:  response.status == 200
       len(transport.calls) == 3
```

### T3 — logging
```
given: logger = []; 로깅 활성화된 클라이언트
when:  client.get("/api/users")
then:  "GET /api/users" in logger
       "200" in logger  (응답 상태 기록)
```

### T4 — caching
```
given: 캐싱 활성화된 클라이언트, 같은 Transport
when:  client.get("/api/users")  # 1회
       client.get("/api/users")  # 2회
then:  len(transport.calls) == 1  # 실제 호출은 1번만
```

### T5 — combined (retry + logging + auth)
```
given: retry + logging + auth(token="abc") 적용된 클라이언트
       FakeTransport([Response(500,{}), Response(200,{"ok":1})])
when:  client.get("/api/users")
then:  response.status == 200
       len(transport.calls) == 2
       transport.calls[0][1]["Authorization"] == "Bearer abc"
       로그에 재시도와 최종 응답 모두 기록
```

---

## 두 Version의 제약

### Version A — Strategy
**폴더**: `version-a-strategy/`

`HttpClient` 인터페이스를 구현하는 **여러 전략 클래스**를 만든다. 각 전략이 "이 모드에서 무엇을 하는지" 전부 소유.

- 예: `BasicHttpStrategy`, `RetryableHttpStrategy`, `LoggingHttpStrategy`, `CachingHttpStrategy`, `AuthHttpStrategy`, `FullStackHttpStrategy` 등
- 조합이 필요하면 **새 전략 클래스**를 만든다 (예: retry+logging+auth를 같이 쓰려면 그런 전략을 만듦)
- Factory로 "어떤 전략을 반환할지" 결정할 수도 있음

### Version B — Decorator
**폴더**: `version-b-decorator/`

`BaseHttpClient`(Transport를 직접 호출) 위에 **데코레이터를 순서대로 감싸기**.

- `BaseHttpClient(transport)` — 실제 호출
- `RetryDecorator(inner, max_retries=3)` — 재시도
- `LoggingDecorator(inner, logger)` — 로깅
- `CachingDecorator(inner)` — 캐싱
- `AuthDecorator(inner, token)` — 인증 헤더
- 조합은 **래핑 순서**로 표현: `AuthDecorator(LoggingDecorator(RetryDecorator(BaseHttpClient(...))))`

---

## 작업 순서

1. **단계 0** (지금): Task spec 합의
2. **단계 1** (15m): Forces 사전 가설 — Q&A (code 쓰기 전)
3. **단계 2** (45~60m): Version A (Strategy) 작성
4. **단계 3** (45~60m): Version B (Decorator) 작성
5. **단계 4** (30~60m): Side-by-side 비교 진단 + 사고 실험
6. **단계 5** (30m): `comparison.md` 작성
7. **단계 6** (15m): `retrospective.md` 작성

---

## 단계 1 시드 질문 (코드 쓰기 **전** Forces 사전 가설)

다음 세션에서 Claude가 사용자에게 이 질문들을 순서대로 던진다. 사용자는 답을 `forces-analysis.md`에 기록. **코드는 아직 쓰지 않는다.**

1. 이 task에서 **변할 만한 것들**은 무엇이라고 보세요? 3~5개 정도 나열해보세요.
2. 그 변동들이 **독립적**으로 변하나요 (각자 다른 이유/주기), 아니면 **함께** 변하나요?
3. `references/forces-catalog.md`의 10개 Force 신호 중 이 task에서 **발화된** 것은 어느 것들인가요?
4. **Version A (Strategy)**가 주로 잡으려는 Force는 무엇이라고 예상하세요?
5. **Version B (Decorator)**가 주로 잡으려는 Force는 무엇이라고 예상하세요?
6. 두 version 중 어느 쪽이 이 task에서 **더 자연스러울 것 같다**는 사전 직관이 있으신가요? 왜 그렇게 보세요? (나중에 검증)

---

## 사고 실험 시나리오 (단계 4-3에서 던질 질문들)

1. **새 부가 기능 추가**: Metrics(응답 시간 측정)를 추가하려면 두 version에서 각각 어디를 건드리는가?
2. **순서 변경**: 재시도가 로깅보다 **먼저** 실행되어야 한다면 두 version에서 어떻게 표현하는가?
3. **부분 조합**: "이 호출은 로깅만 끄고 싶다"가 들어오면 두 version에서 얼마나 쉬운가?
4. **독립 테스트**: 각 기능을 단독으로 테스트할 수 있는가? 어느 쪽이 더 쉬운가?
5. **Force 강도 도발**: 부가 기능이 1개뿐이었다면 두 version 중 어느 쪽이 과잉 설계인가?

---

## 참조

- [references/forces-catalog.md](../../references/forces-catalog.md) — 매 단계에서 Force 신호 확인
- [references/pattern-decision-matrix.md#2-strategy-vs-decorator](../../references/pattern-decision-matrix.md) — 이 쌍 판단 기준
- [references/emergent-design-playbook.md](../../references/emergent-design-playbook.md) — Step 3 ("30초짜리 Factory")가 version-a/b 모두에 어떻게 다르게 적용되는지 관찰
- [methodology/01-pattern-pair-diagnosis.md](../../methodology/01-pattern-pair-diagnosis.md) — 단계별 진행 규칙
