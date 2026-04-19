# Pattern Decision Matrix — 패턴 쌍 선택 기준

> **"UML이 같아도 의도가 다르면 다른 패턴이다."** (Ep.6)
> 이 문서는 M1(Pattern Pair Diagnosis) 세션에서 쌍을 선정하거나, 단계 4-2(Force 차이 진단)에서 두 코드의 갈림점을 명확히 하는 데 사용합니다.

---

## 판단의 축 — 4가지 질문

패턴이 혼동될 때 이 네 가지를 먼저 묻습니다 (Ep.6, 10, 12 종합):

1. **결정은 언제 내려지는가?** — 실행 전 (Factory) vs 실행 중 (각 객체)
2. **결정권은 어디에 있는가?** — 중앙 (Factory) vs 분산 (각 노드)
3. **변동은 어떻게 쌓이는가?** — 교체 (Strategy) vs 누적 (Decorator) vs 라우팅 (CoR)
4. **Identity는 어디에 사는가?** — 타입 (서브클래스) vs 데이터 (리스트)

---

## 혼동 쌍별 매트릭스

### 1. Strategy vs Template Method — 독립 vs 구조적 변동

| | Strategy | Template Method |
|---|---|---|
| **Force** | Independent Variation (각 정책이 따로 진화) | Structured Variation (단계들이 함께 변함) |
| **뼈대** | 없음 — 전체를 교체 | 안정적 — 단계만 오버라이드 |
| **단위** | 원자적(atomic) 변동 | 단계 묶음(grouped) 변동 |
| **테스트** | 각 전략 독립 테스트 | 각 구현 클래스가 전체 시나리오 테스트 |
| **선택 질문** | "정책들이 **독립적으로** 변하는가?" | "단계들이 **함께** 변하고 뼈대가 안정적인가?" |

**첫 세션 추천 — 아니다.** 독립 vs 구조 변동의 차이는 미묘함. Strategy vs Decorator가 더 선명.

출처: Ep.12, Ep.14

---

### 2. Strategy vs Decorator ⭐ (M1 첫 세션 추천)

| | Strategy | Decorator |
|---|---|---|
| **Force** | 1차원 변동 (행동을 교체) | 다차원 변동 (순서 + 포함 여부 + 개수) |
| **본질** | "어떻게 할 것인가" (How) 교체 | "무엇을 누적할 것인가" (What to add) 조합 |
| **인터페이스** | 동일 — 하나를 선택 | 동일 — 여러 개를 쌓음 |
| **확장 방식** | 새 전략 추가 | 새 Step 추가 + 리스트 조정 |
| **선택 질문** | "**하나만** 선택하는가?" | "**여러 개를 순서대로** 적용하는가?" |

**Force 차이 — 결정적**:
- Strategy: "할인 방식 중 하나를 고른다" (VIP vs Employee vs Seasonal)
- Decorator: "결제 전에 로깅 + 사기검사 + 암호화를 **순서대로** 추가한다"

**사고 실험 예시** (M1 단계 4-3에서 사용):
- "재시도 로직을 추가해야 한다면?" → Strategy는 재시도 자체를 새 전략으로, Decorator는 RetryStep 추가
- "응답 캐싱을 추가한다면?" → Strategy에서는 각 전략이 캐싱 구현, Decorator에서는 CachingStep 추가

출처: Ep.1, Ep.4, Ep.8, Ep.12

---

### 3. Decorator vs Chain of Responsibility — UML이 같지만 다른 패턴

**Bernstein이 가장 강조한 구분.** 시즌 1 Ep.6 전체 주제.

| | Decorator | Chain of Responsibility |
|---|---|---|
| **의도** | 책임을 **누적** (additive) | 처리자를 **라우팅** (routing) |
| **각 노드** | 항상 참여 | handle / pass / bail / continue 중 선택 |
| **결정 시점** | 실행 **전** (Factory에서) | 실행 **중** (각 노드가) |
| **결정 위치** | Factory에 **집중** | 각 노드에 **분산** |
| **호출자 예측** | 경로 예측 가능 | 경로 예측 불가 |
| **Factory 복잡도** | 복잡 — 조합, 순서, cardinality 결정 | 단순 — 순서대로 조립만 |
| **UML** | Linked list / pipeline | Linked list / pipeline (동일) |

**Ward Cunningham의 정식 구분과 Bernstein의 실전 구분**:
- 형식: "Decorator calls all. CoR calls one." (Ward)
- 실전: "Decorator는 additive. CoR은 각 노드가 local 결정." (Bernstein)

**선택 질문**:
> "이 문제에서 **결정은 언제** 내려지는가?"
> - 실행 전에 다 정해진다 → Decorator (로깅, 메트릭, 캐싱, 변환)
> - 실행 중에 각 노드가 결정한다 → CoR (검증, 인가, 라우팅)

**전형적 도메인**:
- Decorator: 결제 파이프라인, 로깅 체인, 미들웨어
- CoR: Validation (fail-fast / collect-all), 권한 검증, 요청 핸들러

출처: Ep.4, Ep.6

---

### 4. Abstract Factory vs Strategy — 대체 vs 일관성

| | Strategy (단독) | Strategy + Abstract Factory |
|---|---|---|
| **해결하는 문제** | 대체 가능성(Substitution) | 조합 일관성(Coherence) |
| **허용 조합** | 모든 조합 | Family 단위만 |
| **테스트 공간** | N × M × K (조합 폭발) | Family 수만큼 |
| **불변식 검증** | 런타임에 | 생성 시점에 구조적으로 강제 |
| **선택 질문** | "대체만 되면 충분한가?" | "비즈니스상 **무효한 조합**이 존재하는가?" |

**핵심 통찰** (Ep.3):
> "Strategy optimizes for substitution, not for coherence. This is not a flaw — it's a boundary of responsibility."

Strategy는 "how"를, Abstract Factory는 "which"를 담당. 둘은 **보완 관계**지 대체 관계가 아님.

**전형적 도메인**:
- 국가별 규제 (통화 + 배송 + 명세서 언어는 항상 묶여야 함)
- 테넌트별 설정 (플랜 + 한도 + 기능 플래그)

출처: Ep.3

---

### 5. Variation as Data vs Decorator — 같은 결과, 다른 관점

Decorator의 **구현 형태**가 "Variation as Data"다 (Ep.8).

| | "Variation as Data" 관점 | "Decorator 패턴" 관점 |
|---|---|---|
| **초점** | 어디에 Identity를 두는가 (타입 vs 데이터) | 어떻게 책임을 누적하는가 |
| **핵심 물음** | "2^N 서브클래스를 피할 수 있는가?" | "순서 있는 선택적 행동이 있는가?" |
| **구현** | Pipeline + 얕은 Step 계층 + 리스트 | 동일 (linked list 또는 리스트) |

**결론**: 둘은 **같은 해법의 다른 명명**. Ep.8의 "Variation as Data"는 Ep.4의 "Decorator"를 "왜"의 관점에서 재정의한 것.

**M1 쌍으로 쓴다면**:
- Version A: 옵션을 서브클래스로 (Class Explosion 의도적으로 경험)
- Version B: Pipeline + 데이터 리스트
- 사고 실험: "옵션 5개가 되면?"

출처: Ep.4, Ep.8

---

### 6. Procedural vs OO — 클래스로 감쌌다고 OO가 아니다

이 쌍은 **패턴 쌍이 아니라 패러다임 쌍**이지만, M1 세션으로 가치가 큼 (Ep.7).

| | Procedural (class에 싸인) | OO (역할 모델링) |
|---|---|---|
| **Version A** | `def process(method, amount)` 안에 `if method == "card" elif ...` | `PaymentMethod` 인터페이스 + `CardPayment/PayPalPayment` |
| **확장 시** | 이 함수 수정 | 새 클래스 1개, 기존 수정 0 |
| **테스트** | 조합 폭발 | 각 Method 독립 |
| **수정 비용** | 작성의 5배 | 선형 증가 |

**Bernstein의 핵심 관찰**:
> "Class explosion isn't a mistake — it's a signal that variation is being encoded in identity." (Ep.8)
> "Same logic, new syntax. We didn't create a model — we just added a class statement." (Ep.7)

**M1 세션으로서의 가치**:
- 많은 사람이 Version A를 OO라고 착각
- 같은 task에서 "class 감싸기 vs 역할 모델링"의 차이를 손으로 체감

출처: Ep.7, Ep.8

---

## 쌍 선정 전략 — 난이도 순

Bernstein 시리즈에 충실한 순서:

### 초급 — Force가 선명한 쌍

1. **Strategy vs Decorator** (Ep.1, 4 직접 다룸) ⭐ 첫 세션 추천
2. **Procedural vs OO** (Ep.7) — 패러다임 차이 체감
3. **Variation as Data vs 서브클래스** (Ep.8) — 2^N 폭발 직접 경험

### 중급 — Force 구분이 미묘한 쌍

4. **Strategy vs Template Method** (Ep.12, 14) — 독립 vs 구조 변동
5. **Abstract Factory vs Strategy 단독** (Ep.3) — 대체 vs 일관성
6. **Decorator vs CoR** (Ep.6) ⭐⭐ — UML 동일, 의도 다름. Bernstein의 핵심 구분

### 고급 — 시리즈 외부로 확장

7. **State vs Strategy** — 상태 기반 vs 알고리즘 교체
8. **Builder vs Factory** — 단계적 생성 vs 즉시 생성
9. **Observer vs Mediator** — 분산 알림 vs 중앙 조정
10. **Command vs Strategy** — 실행 캡슐화 vs 알고리즘 캡슐화
11. **Memento vs Command** — 상태 스냅샷 vs 행위 스냅샷
12. **Proxy vs Decorator** — 접근 제어 vs 행동 추가
13. **Adapter vs Facade** — 인터페이스 변환 vs 단순화 wrapping

시리즈 내(1-6)는 출처 강해서 권장. 외부(7-13)는 M1 세션이 누적된 후 시도.

---

## 쌍 선정 시 Claude가 묻는 질문

사용자가 "다음 쌍 뭐로 갈까요?"라고 물으면:

1. **어떤 Force를 체감하고 싶으신가요?**
   - 독립 변동? → Strategy vs Decorator
   - 결정권 위치? → Decorator vs CoR
   - 조합 일관성? → Factory 있음 vs 없음
2. **이전 세션에서 어떤 Force가 애매했나요?**
   - 그 Force를 선명하게 만드는 쌍으로 가는 것이 효율적
3. **언어 선택도 결부하나요?**
   - 같은 쌍이라도 Go와 Python은 다른 Force 체감을 줌 (예: Go의 interface는 implicit, Python은 explicit ABC)

---

## 매 세션 comparison.md에 쓰는 형식

이 표에서 추출한 4가지 축을 그대로 써도 좋습니다:

```markdown
## Force 관점 비교

| | Pattern A | Pattern B |
|---|---|---|
| 결정 시점 (when) | | |
| 결정 위치 (where) | | |
| 변동 방식 (how varies) | | |
| Identity 위치 (types vs data) | | |
```

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
