# Episode Index — Passionate Programmer 시리즈 갱신 인덱스

> **이 문서가 references/의 "진입점".**
> 신규 에피소드가 올라오면 **먼저 여기에 추가**하고, 기존 실전 문서의 업데이트 여부를 판단합니다.

---

## 갱신 이력

| 날짜 | 반영 에피소드 | 업데이트된 문서 |
|------|-------------|---------------|
| 2026-04-19 | Ep.1 ~ Ep.14 (초기 구축) | 전체 — README, forces-catalog, pattern-decision-matrix, cva-toolkit, two-golden-rules, emergent-design-playbook, episode-index |

---

## 업데이트 체크리스트 (신규 에피소드 도착 시)

1. [ ] Obsidian에서 신규 에피소드 문서 읽기
2. [ ] 아래 표에 한 줄 추가
3. [ ] 해당 에피소드가 기존 문서의 업데이트를 요구하는지 판단 (아래 "영향 판단" 참조)
4. [ ] 필요하다면 해당 실전 문서의 `Last updated`와 내용 업데이트
5. [ ] 갱신 이력 테이블에 추가

### 영향 판단 기준

| 신규 에피소드의 내용 | 업데이트 대상 |
|-------------------|-------------|
| 새 Force 신호 소개 | [forces-catalog.md](forces-catalog.md) |
| 새 패턴 쌍 구분 기준 | [pattern-decision-matrix.md](pattern-decision-matrix.md) |
| CVA/3-Lens 확장 | [cva-toolkit.md](cva-toolkit.md) |
| Factory/결정-행위 분리 확장 | [two-golden-rules.md](two-golden-rules.md) |
| 창발 과정의 새 단계 | [emergent-design-playbook.md](emergent-design-playbook.md) |
| 위에 해당 없음 — 기존 개념 재확인 | 이 인덱스에만 추가 |

### 판단이 애매할 때

**사용자에게 직접 질문합니다.** 예:
> "Ep.15는 'Observer 패턴이 Mediator와 어떻게 다른가'를 다루는데, 이건 pattern-decision-matrix에 새 쌍으로 추가할까요, 아니면 observer-mediator 전용 세션 시 참조할 별도 문서로 뺄까요?"

---

## 시즌 1: Pattern-Oriented Design (Ep.1 ~ Ep.9)

| Ep | 제목 | 핵심 개념 | 주요 반영 문서 |
|----|------|---------|-------------|
| 1 | [The AI Refactoring Mistake That Makes Code Impossible to Test](#ep1) | Forces 분석 프롬프트 3단계, 서로 다른 시계(clock)로 변하는 것 = Force | forces-catalog |
| 2 | [Dependency Injection Isn't About Frameworks — It's About Seams](#ep2) | Seam, 4가지 결합(Identity/Interface/Abstract/Concrete), Fake > Mock | forces-catalog (#3 Seam Absence) |
| 3 | [Abstract Factory — Strategy에 일관성을 부여하는 패턴](#ep3) | Strategy는 "how", Abstract Factory는 "which". Family 단위 조합 | pattern-decision-matrix (#4) |
| 4 | [Decorator — 상속의 클래스 폭발을 구성으로 해결하는 패턴](#ep4) | Strategy 1차원 vs Decorator 다차원(순서+개수+포함), Context 객체 | pattern-decision-matrix (#2, 3) |
| 5 | [Open-Closed Principle — 설계가 준비되었는지 알려주는 진단 도구](#ep5) | OCP는 진단 질문, 최소 Seam 원칙, Force Detector로서의 AI | emergent-design-playbook (Step 2) |
| 6 | [Chain of Responsibility — Decorator와 결정적으로 다른 이유](#ep6) | UML이 같아도 의도가 다름. 결정권 위치 (Factory vs 각 노드) | pattern-decision-matrix (#3 ⭐) |
| 7 | [Procedural vs OO — AI 시대에 객체지향이 중요한 진짜 이유](#ep7) | class 감싸기 ≠ OO, 단계 vs 역할, 수정 비용 = 작성의 5배 | pattern-decision-matrix (#6) |
| 8 | [Class Explosion — Variation을 타입이 아니라 데이터로](#ep8) | 2^N 폭발의 원인, 분류 vs 행동 추상화, Pipeline + 얕은 Step | forces-catalog (#7), pattern-decision-matrix (#5) |
| 9 | [Emergent Design — 패턴은 도착하는 것이지 출발하는 것이 아니다](#ep9) | 지도 vs 나침반, 30초짜리 핵심 동작, Factory as Stability Seam | emergent-design-playbook (전체), two-golden-rules |

## 시즌 2: Senior Software Design with AI (Ep.10 ~ 진행 중)

| Ep | 제목 | 핵심 개념 | 주요 반영 문서 |
|----|------|---------|-------------|
| 10 | [Factory as Belief Layer — 결정과 행위를 분리하는 두 가지 황금률](#ep10) | 두 황금률, Qualify vs Act, Belief Layer, OO의 두 기둥 | two-golden-rules (전체) |
| 11 | [Testability as Smell Detector — 테스트가 어려우면 설계가 말하고 있다](#ep11) | Uber Metric, "unit of behavior", 2^n vs n 테스트 수학 | forces-catalog (#8 Giant Test) |
| 12 | [Patterns Are Not Solutions — They're Signals](#ep12) | Force Field의 Attractor, Strategy vs Template Method 구분 | forces-catalog (관점), pattern-decision-matrix (#1, 2) |
| 13 | [Seeing Structure — 절차가 아닌 구조를 보는 기술](#ep13) | Directions vs Map, 3-Lens (Similarity, Differences, Context) | cva-toolkit (3-Lens 섹션) |
| 14 | [CVA — 추상화는 암기가 아니라 인식이다](#ep14) | Commonality Variability Analysis, 추상화 = 압축, 지능 훈련 | cva-toolkit (전체) |

---

## 에피소드별 한 줄 요약 + Obsidian 경로

Obsidian Vault 기본 경로:
`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian Vault/600 Content Observatory/604 YouTube/개발/The Passionate Programmer/`

### <a name="ep1"></a>Ep.1 — The AI Refactoring Mistake
**한 줄**: AI에게 "깔끔하게 해달라"고 하지 말고 "무엇이 변하고 왜 변하는지" 물어라. 변경 이유(=Force)가 다른 것은 분리해야 한다.
**파일**: `1. The AI Refactoring Mistake That Makes Code Impossible to Test.md`
**핵심 인용**: "Refactoring without understanding forces is like rearranging the furniture to solve a cracked foundation."

### <a name="ep2"></a>Ep.2 — DI Is About Seams
**한 줄**: DI는 프레임워크가 아니라 설계 원칙. 생성자 파라미터 1개면 충분. Fake가 Mock보다 낫다.
**파일**: `2. Dependency Injection Isn't About Frameworks — It's About Seams.md`
**핵심 인용**: "A seam is a place where you can change behavior without editing the code you're trying to verify."

### <a name="ep3"></a>Ep.3 — Abstract Factory
**한 줄**: Strategy는 대체(substitution), Abstract Factory는 일관성(coherence). 무효한 조합을 구조적으로 불가능하게.
**파일**: `3. Abstract Factory — Strategy에 일관성을 부여하는 패턴.md`
**핵심 인용**: "Strategy optimizes for substitution, not for coherence. This is not a flaw — it's a boundary of responsibility."

### <a name="ep4"></a>Ep.4 — Decorator
**한 줄**: Strategy는 1차원 변동(교체), Decorator는 다차원 변동(순서 + 포함 + 개수). 조건문은 사라지는 게 아니라 Factory로 이동한다.
**파일**: `4. Decorator — 상속의 클래스 폭발을 구성으로 해결하는 패턴.md`
**핵심 인용**: "Factories encode policy. Pipelines execute policy."

### <a name="ep5"></a>Ep.5 — Open-Closed Principle
**한 줄**: OCP는 암기할 원칙이 아니라 진단 질문. "어디가 열리고 어디가 닫혀야 하는가?"에 답할 수 있으면 설계가 준비된 것.
**파일**: `5. Open-Closed Principle — 설계가 준비되었는지 알려주는 진단 도구.md`
**핵심 인용**: "We added the minimal structure required by the forces we can already see. That is Open-Closed in practice."

### <a name="ep6"></a>Ep.6 — Chain of Responsibility
**한 줄**: Decorator와 UML이 같아도 결정권의 위치가 다르다. Decorator는 Factory 집중 결정, CoR은 각 노드의 분산 결정.
**파일**: `6. Chain of Responsibility — Decorator와 결정적으로 다른 이유.md`
**핵심 인용**: "Decorator centralizes decision-making **before** runtime. Chain of Responsibility decentralizes decision-making **during** runtime."

### <a name="ep7"></a>Ep.7 — Procedural vs OO
**한 줄**: 절차적 코드를 class에 감싸는 것은 OO가 아니다. 변화가 문제의 핵심이면 역할을 모델링하라. 수정 비용은 작성의 5배.
**파일**: `7. Procedural vs OO — AI 시대에 객체지향이 중요한 진짜 이유.md`
**핵심 인용**: "AI will happily write procedural code forever — unless you give it a model."

### <a name="ep8"></a>Ep.8 — Class Explosion
**한 줄**: 옵션을 새 타입으로 만들면 2^N 폭발. Variation은 타입(identity)이 아니라 데이터(리스트)에 있어야 한다.
**파일**: `8. Class Explosion — Variation을 타입이 아니라 데이터로 만들어라.md`
**핵심 인용**: "Classes are about **who I am**. Methods are about **what I do**. Class explosion happens when we keep encoding 'what I do' into 'who I am.'"

### <a name="ep9"></a>Ep.9 — Emergent Design
**한 줄**: 선행 설계는 지도, 창발적 설계는 나침반. 30초짜리 핵심 동작 = 클래스 추출 + Factory. Factory가 Stability Seam이 되어 호출자를 안 깨트리고 패턴이 도착한다.
**파일**: `9. Emergent Design — 패턴은 도착하는 것이지 출발하는 것이 아니다.md`
**핵심 인용**: "We didn't start with Strategy. We **arrived** here."

### <a name="ep10"></a>Ep.10 — Factory as Belief Layer
**한 줄**: Factory는 시스템의 믿음 계층. 두 황금률: Factory는 생성만, 나머지 시스템은 사용만. 조건문은 Qualify(Factory)와 Act(객체)로 분리.
**파일**: `10. Factory as Belief Layer — 결정과 행위를 분리하는 두 가지 황금률.md`
**핵심 인용**: "Centralize decisions in factories, decentralize behavior in objects. That's the basic idea."

### <a name="ep11"></a>Ep.11 — Testability as Smell Detector
**한 줄**: 테스트 가능성은 Uber Metric. 거대한 테스트는 테스트가 아니라 코드의 문제 신호. Unit = 코드의 단위가 아니라 행위의 단위.
**파일**: `11. Testability as Smell Detector — 테스트가 어려우면 설계가 말하고 있는 것이다.md`
**핵심 인용**: "The test is not the problem. The test is the **symptom**. The problem is what you're trying to test."

### <a name="ep12"></a>Ep.12 — Patterns Are Signals
**한 줄**: 패턴은 솔루션이 아니라 신호. Force Field의 Attractor. 진정한 기술은 패턴을 적용하는 능력이 아니라 맞지 않는 패턴을 **버리는 능력**.
**파일**: `12. Patterns Are Not Solutions — They're Signals.md`
**핵심 인용**: "Patterns are **attractors in a force field**. They don't solve problems — they **stabilize** the problem."

### <a name="ep13"></a>Ep.13 — Seeing Structure
**한 줄**: 절차는 길 안내(Directions), 구조는 지도(Map). 추상화를 찾는 3-Lens: 유사성, 차이점, 맥락.
**파일**: `13. Seeing Structure — 절차가 아닌 구조를 보는 기술.md`
**핵심 인용**: "Patterns aren't something you learn — they're something you **see**."

### <a name="ep14"></a>Ep.14 — CVA
**한 줄**: 추상화는 암기가 아니라 인식. Coplien의 CVA — "What's the same? What's different?" 두 질문이 추상화의 근본 기술.
**파일**: `14. CVA — 추상화는 암기가 아니라 인식이다.md`
**핵심 인용**: "Patterns don't come from memorization. They come from seeing what's the same and what's different."

---

## 시리즈의 흐름 — 하나의 누적된 진단 질문

각 에피소드가 **하나의 질문**을 추가한다. 이 누적이 Force 인지 능력의 전체 지도:

```
Ep.1   "무엇이 변하고, 왜 변하는가?"              → Forces 식별
Ep.2   "외부 의존성 경계에 Seam이 있는가?"          → 테스트 가능성
Ep.3   "조합 중 무효한 것이 있는가?"                → Abstract Factory
Ep.4   "순서/개수가 가변인 단계가 있는가?"          → Decorator
Ep.5   "어디가 열리고 어디가 닫혀야 하는가?"         → OCP 진단
Ep.6   "런타임에 결정이 바뀌는가?"                  → CoR
Ep.7   "변화가 문제의 핵심인가?"                    → OO 선택
Ep.8   "Variation이 타입에 있는가, 데이터에 있는가?"  → Class Explosion 방지
Ep.9   "Factory에 identity를 가두고 패턴이 도착하게 하라" → Emergent
Ep.10  "결정과 행위가 분리되어 있는가?"              → 두 황금률
Ep.11  "테스트가 거대해지고 싶어하는가?"              → Uber Metric
Ep.12  "Forces를 볼 수 있는가?"                    → 패턴은 신호
Ep.13  "구조를 보는가, 단계를 보는가?"               → 3-Lens
Ep.14  "무엇이 같고 무엇이 다른가?"                  → CVA
```

이 질문들이 **매 세션의 진단 흐름**이 되어야 합니다.

---

## Hub 문서 참조

Obsidian 원본 Hub: `The Passionate Programmer — Hub.md` (같은 폴더)
- 시리즈 개념 맵 (결정/실행 분리 트리)
- 통찰 문서: `The Passionate Programmer Ep.1-4 통찰 — 패턴은 신호이고, Factory는 결정이다` (있다면)

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
