# Forces Catalog — Force 신호와 Attractor 패턴

> **이 문서는 세션 단계 1(Forces 사전 진단)에서 사용하는 판단 도구입니다.**
> 출처: Bernstein의 *The Passionate Programmer* 시즌 1~2.

---

## Force란 무엇인가 — 핵심 정의

> **"Force = 변경의 물리학(Physics of Change)"**
> 서로 다른 **시계(clock)**로 움직이는 변동, 독립적으로 진화하는 요구사항, 런타임에만 결정되는 분기 — 이것들이 코드에 작용하는 힘.
> (Ep.1 기반)

**핵심 슬로건**
- "패턴은 적용하는 것이 아니라 Forces가 요구할 때 **도착(arrive)** 한다" (Ep.9, 12)
- "패턴은 Force Field 안의 **Attractor**다 — Forces가 분명하면 패턴이 스스로 드러난다" (Ep.12)
- "Force가 없으면 패턴은 **연극(theater)**이다" (Ep.5, 12)

---

## 8개 Force 신호 (Signal) — 시즌 1 기반

각 신호는 **증상(어떻게 코드에 나타나는가)** 과 **Attractor(어떤 패턴이 도착하려고 하는가)** 로 구성됩니다.

### 1. Independent Variation — 독립적 변동

| | |
|---|---|
| **증상** | 같은 함수 안에 분기 여러 개가 있고, 각 분기가 **다른 이유·다른 주기**로 변한다 |
| **예시** | 할인 규칙: VIP(분기별), 시즌(월별), 쿠폰(주별) — 모두 다른 시계로 변함 |
| **임계점** | 3개+ 분기가 확실히 다른 이유로 진화하기 시작할 때 |
| **Attractor** | **Strategy + Factory** |
| **근거** | Ep.1 (Forces as different clocks), Ep.12 ("Should this be a Strategy? It depends on what varies independently") |

### 2. Structured Variation — 구조적 변동

| | |
|---|---|
| **증상** | 알고리즘의 뼈대가 여러 구현에서 반복되고, 단계 내부만 다르다 |
| **예시** | 보고서 생성기가 매 타입마다 "헤더 → 본문 → 푸터" 구조는 같고, 각 단계 내용만 다름 |
| **임계점** | 복사-붙여넣기된 코드에서 3개 이상의 단계가 함께 변함 |
| **Attractor** | **Template Method** |
| **근거** | Ep.12 (Strategy vs Template Method), Ep.14 (CVA가 공통 뼈대 발견) |
| **Strategy와의 구분** | 단계들이 **함께 변하면** Template Method, **개별적으로 교체되면** Strategy |

### 3. Seam Absence — Seam 부재 (외부 시스템 직접 의존)

| | |
|---|---|
| **증상** | 클래스가 생성자에서 `StripeClient()` 같은 의존성을 **직접 생성**. static 호출, 테스트 시 실제 네트워크 필요 |
| **예시** | `class PaymentService: def __init__(self): self.client = StripeClient()` |
| **임계점** | 테스트 작성을 시도했을 때 외부 시스템에 도달해야만 통과 가능 |
| **Attractor** | **Constructor Injection (DI) + Protocol/ABC** |
| **근거** | Ep.2 — "DI is about Seams, not frameworks" |
| **결합 분리** | Identity Coupling(타입 존재)과 Interface Coupling(메서드 시그니처)을 분리. Identity는 Factory로, Interface는 프로덕션 코드에. |

### 4. Invalid Combinations — 무효한 조합 가능

| | |
|---|---|
| **증상** | 독립 Strategy를 조합할 수 있는 구조인데, **비즈니스상 불가능한 조합**이 기술적으로 허용됨 |
| **예시** | 주문 시스템에서 `currency=Yen + shipping=USPS + slip=German` 조합이 컴파일되고 실행됨 — 의미 없음 |
| **실패 모드** | 크래시가 아니라 **정책 위반(policy violation)**. 단위 테스트는 잡지 못함 |
| **Attractor** | **Abstract Factory** — 유효한 Family 단위로 묶어서 무효 조합을 **구조적으로 불가능**하게 |
| **근거** | Ep.3 — "Strategy optimizes for substitution, not for coherence" |

### 5. Cardinality & Ordering — 순서/개수 가변 단계

| | |
|---|---|
| **증상** | 선택적 단계들이 누적되고, 순서가 정책에 따라 바뀜 |
| **예시** | 결제 파이프라인: normal 모드는 `validate → charge`, secure 모드는 `validate → fraud → encrypt → charge → log` |
| **핵심** | 1차원 변동이 아님. 변동 축 세 가지: **포함 여부 + 순서 + 개수** |
| **Attractor** | **Decorator / Pipeline** (데이터로 표현되는 단계 리스트) |
| **근거** | Ep.4 — "Strategy varies one behavior. Decorator varies many — and their order, and whether they're included" |
| **주의** | 여기서 결정이 **실행 전(Factory)에서** 다 정해지면 Decorator. 실행 중 각 노드가 결정하면 CoR. |

### 6. Runtime Decision — 런타임 결정 불안정

| | |
|---|---|
| **증상** | 각 노드가 "내가 처리할지, 다음으로 넘길지, 전체 중단할지"를 **실행 중에** 결정 |
| **예시** | Validation 체인: fail-fast 모드에서 첫 에러 발생 시 BAIL, collect-all 모드에서는 CONTINUE |
| **핵심** | Decorator와 UML이 같아도 **결정권의 위치가 다르다**. Decorator는 Factory에 집중, CoR은 각 노드에 분산 |
| **Attractor** | **Chain of Responsibility** |
| **근거** | Ep.6 — "Decorator centralizes decision-making before runtime. CoR decentralizes decision-making during runtime" |

### 7. Class Explosion (2^N) — 조합 폭발

| | |
|---|---|
| **증상** | 옵션 N개를 서브클래스로 모델링 → 2^N 서브클래스, 테스트 폭발 |
| **예시** | `PaymentProcessor`, `PaymentProcessorWithLogging`, `PaymentProcessorWithLoggingAndFraud`, … |
| **핵심** | 이것은 설계 실수가 아니라 **신호**다 — "Variation이 Identity에 인코딩되고 있다" |
| **Attractor** | **Variation as Data** — 단계를 데이터(리스트)로 표현. Pipeline + 얕은 Step 계층 |
| **근거** | Ep.8 — "Classes are about who I am. Methods are about what I do. Don't encode 'what I do' into 'who I am'" |

### 8. Giant Test — 거대한 테스트 (Uber Metric)

| | |
|---|---|
| **증상** | 한 단위 테스트가 5개 이상의 assertion을 가지고, 실패 원인이 애매 |
| **예시** | `test_checkout` 하나가 할인, 배송, 세금, VIP 규칙, 최종 계산을 한꺼번에 검증 |
| **핵심** | **테스트가 문제가 아니라 코드가 문제**. 응집도 부족의 거울 |
| **수학** | 5개 결정을 한 함수에 = 2^5 = 32개 경로 테스트 필요. 5개 독립 객체 = 5개 단위 테스트 |
| **Attractor** | **책임 분리 (Extract Class)** — 각 결정을 독립 객체로. 테스트는 각자 "하나의 실패 이유"를 가져야 함 |
| **근거** | Ep.11 — "Testability is the Uber Metric. A unit test is a test of a **unit of behavior**, not a unit of code" |

---

## 보조 Force — 추가로 관찰된 신호

### 9. Identity Coupling Growth — 정체성 결합 성장

| | |
|---|---|
| **증상** | `if type == "X"` 분기가 여러 곳에 퍼져 있음. 새 타입 추가 시 여러 파일 수정 |
| **Attractor** | **Factory로 identity 흡수** (Ep.9의 "30초짜리 핵심 동작") → 이후 Strategy/Template Method로 자연스럽게 진화 |
| **근거** | Ep.9 — "Factory = stability seam. Patterns emerge **below** a stable seam without breaking callers" |

### 10. Scattered Decisions — 결정의 분산

| | |
|---|---|
| **증상** | 비즈니스 결정(정책)이 여러 함수에 흩어져 있음. "이 경우엔 이걸 쓰고, 저 경우엔 저걸 쓰고" |
| **예시** | `checkout()` 안에 할인 선택, 배송 선택, 세금 정책 선택이 모두 섞여 있음 |
| **Attractor** | **Factory로 결정 중앙화 + 두 황금률 적용** |
| **근거** | Ep.10 — "Code isn't rigid because it's complex. It's rigid because decisions are scattered everywhere" |

---

## Force가 **없을 때** — 패턴을 버리는 판단 기준

> **"Force가 약한데도 패턴이 정당화되는가?"** — 이 질문이 핵심. M3의 도발 질문과 동일.

### Force가 없다는 신호

- 분기 2개, 안정적, 추가 예정 없음 → `if/else`로 충분
- 변동이 있지만 **같은 이유·같은 주기**로 변함 → 굳이 격리할 이유 없음
- 단위 테스트가 5줄로 끝남 → 응집도가 이미 높음

### 쓰지 말아야 할 때 (Ep.1, 5, 12 기반)

| 상황 | 올바른 판단 |
|------|-----------|
| 규칙 2개, 변경 빈도 낮음 | `if/else` (Strategy는 과잉) |
| 단계가 1-2개, 고정 | Decorator 불필요 |
| 조합이 하나뿐 | Abstract Factory 불필요 |
| 외부 의존성이 없거나 완전 내부 로직 | DI 불필요 |

### 리팩토링 전에 묻는 질문 (Ep.5)

1. **어디가 open이어야 하는가?** (현재 확실히 변하고 있는 것)
2. **어디가 closed여야 하는가?** (현재 안정적인 것)
3. **위 두 가지를 식별할 수 있으면** → 최소한의 Seam만 추가하고 멈춘다

> "We added the minimal structure required by the forces we can already see. That is Open-Closed in practice." (Ep.5)

---

## Force Signal → Attractor 매핑표 (한눈에)

| # | Force Signal | 증상 | Attractor |
|---|-------------|------|-----------|
| 1 | Independent Variation | 분기가 독립 주기로 진화 | **Strategy + Factory** |
| 2 | Structured Variation | 단계가 함께 변함, 뼈대 안정 | **Template Method** |
| 3 | Seam Absence | 외부 의존성 직접 생성 | **Constructor DI + Protocol** |
| 4 | Invalid Combinations | 무효 조합이 기술적으로 허용됨 | **Abstract Factory** |
| 5 | Cardinality & Ordering | 포함/순서/개수 가변 | **Decorator / Pipeline** |
| 6 | Runtime Decision | 런타임에 각 노드가 결정 | **Chain of Responsibility** |
| 7 | Class Explosion (2^N) | 옵션 조합이 서브클래스로 폭발 | **Variation as Data** |
| 8 | Giant Test | 한 테스트 5+ assertion | **Extract Class (응집도 분해)** |
| 9 | Identity Coupling Growth | `if type==` 분기가 여러 파일에 | **Factory (stability seam)** |
| 10 | Scattered Decisions | 정책이 여러 곳에 흩어짐 | **Factory 결정 중앙화 + 두 황금률** |

---

## 세션에서 이 표를 쓰는 법

### 단계 1 — Forces 사전 진단 (코드 쓰기 전)

Claude가 사용자에게:
1. "Task spec을 읽고, 이 10개 신호 중 발화된 것은 무엇이라고 보세요?"
2. "그 신호의 **임계점**이 이미 넘어갔나요, 아니면 아직 견딜 만한가요?"
3. "선정된 패턴 쌍이 이 Force를 어떻게 다르게 해석하나요?"

### 단계 4 — 비교 진단 (두 코드 작성 후)

1. "Version A와 B가 **어떤 Force에 반응**하는가?"
2. "Force 강도가 변하면 (예: 신호 1이 약해지고 신호 5가 강해지면) 어느 쪽이 먼저 깨지는가?"
3. "과잉 설계 감지: **Force 강도 없이** 패턴이 적용된 부분은 없는가?"

---

## 참고 — 원본 소스

| 신호 # | 주요 에피소드 |
|-------|--------------|
| 1 (Independent Variation) | Ep.1, 7, 12 |
| 2 (Structured Variation) | Ep.12, 14 |
| 3 (Seam Absence) | Ep.2 |
| 4 (Invalid Combinations) | Ep.3 |
| 5 (Cardinality & Ordering) | Ep.4 |
| 6 (Runtime Decision) | Ep.6 |
| 7 (Class Explosion) | Ep.8 |
| 8 (Giant Test) | Ep.11 |
| 9 (Identity Coupling) | Ep.9, 10 |
| 10 (Scattered Decisions) | Ep.10 |

상세는 Obsidian `600 Content Observatory/604 YouTube/개발/The Passionate Programmer/`.

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
