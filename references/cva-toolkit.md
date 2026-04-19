# CVA Toolkit — 추상화를 발견하는 질문 세트

> **"Patterns don't come from memorization. They come from seeing what's the same and what's different."** (Ep.14)
> 이 문서는 세션 단계 1~2에서 **추상화를 발견**할 때 사용하는 질문 도구입니다.

---

## CVA란 무엇인가

**CVA = Commonality Variability Analysis**
James Coplien의 박사 논문 *"Multi-Paradigm Design for C++"* (1998)에서 유래. Bernstein이 Ep.14에서 pattern-oriented design의 **근본 기술**로 재조명.

> "Patterns are not the skill. **Abstraction is the skill**." (Ep.14)

패턴을 암기하는 것이 아니라, **올바른 추상화를 찾는 기술**을 기르면 패턴이 자연스럽게 도착한다.

---

## 두 가지 근본 질문 (Coplien)

```
1. What's the same about these things?   (공통점은?)  → Commonality
2. What's different about them?            (차이점은?)  → Variability
```

이 두 질문을 기계적으로 반복하면 추상화가 드러난다.

### 왜 "두 가지"만인가

> "Your brain is so well trained, it'll immediately answer that." (Ep.14)

복잡한 방법론이 아니라 **훈련 가능한 근육**이다. 질문을 많이 할수록 근육이 커진다.

---

## 3-Lens — Seeing Structure (Ep.13)

Ep.13에서 Bernstein이 추상화 발견을 3개 렌즈로 확장:

| 렌즈 | CVA 대응 | 질문 |
|------|---------|------|
| **Similarity (유사성)** | Commonality | "서로 다른 것들의 공통점은 무엇인가?" |
| **Differences (차이점)** | Variability | "어디서, 어떻게 달라지는가?" |
| **Context (맥락)** | — | "이 추상화가 여기서 실제로 **가치가 있는가**?" |

**Context가 결정적**:
> "Abstraction is not just grouping things together. It's grouping things by **how they are used**. Context matters." (Ep.14)

연필과 펜은 "원통형 물체"로도 묶을 수 있고 "필기 도구"로도 묶을 수 있다. **어떤 추상화가 유용한가는 사용 맥락이 결정**한다.

---

## 세션에서 쓰는 CVA 질문 플레이북

### 단계 1-A — Task Spec에서 추상화 발견

Claude가 사용자에게 순서대로 묻습니다:

1. **"이 task에서 반복적으로 나타나는 구조가 있나요? (유사성)"**
   - 예: "미팅 스케줄링이 세 종류지만 모두 find → reserve → notify 순서"

2. **"각 종류가 어디서 다른가요? (차이점)"**
   - 예: "방 찾기 방식(size vs 2명 vs 강당), 알림 대상"

3. **"이 공통 구조를 추상화로 만들면 어떤 이득이 있을까요? (맥락)"**
   - 가치 있는가? 새로운 종류 추가 시 실제로 편해지는가?
   - 이득이 없으면 **추상화하지 마라** — 과잉 설계 신호

### 단계 1-B — Version A vs Version B 쌍에서 CVA

M1 두 패턴 선정 시:

1. **"두 패턴이 해결하려는 **공통 Force**가 있나요?"** (보통 "변동을 격리하는 것")
2. **"두 패턴이 그 Force에 어떻게 다르게 반응하나요?"** (이것이 Version의 핵심 차이)
3. **"지금 task의 맥락에서 어떤 반응이 더 가치 있나요?"** (이 질문이 사전 가설의 씨앗)

### 단계 2-A — 코드 작성 중 CVA

작성 중 중복이 느껴질 때:

- "지금 반복되는 건 **이름**인가, **구조**인가, **행동**인가?"
- "이름만 반복이면 네이밍 정리. 구조가 반복이면 추상화 후보."

### 단계 4 — 비교 진단 시 CVA

Version A와 B가 완성된 후:

1. **"두 코드의 **공통 추상화**는 무엇인가?"** (보통 인터페이스/Protocol)
2. **"그 추상화 아래의 변동이 어디에 있는가?"** (타입? 데이터? 메서드?)
3. **"추상화의 쓰임(context)이 두 버전에서 같은가?"** (다르면 그게 선택의 근거)

---

## 실전 예시 — MeetingCoordinator (Ep.14)

### Before — 병렬적 중복

```python
def schedule_team(...): room = find_room(size); reserve(room); notify_team(...)
def schedule_one_on_one(...): room = find_room(2); reserve(room); notify_individuals(...)
def schedule_all_hands(...): room = find_auditorium(); reserve(room); notify_everyone(...)
```

### CVA 적용

| 단계 | team | 1:1 | all-hands |
|------|------|-----|-----------|
| 방 찾기 | `find_room(size)` | `find_room(2)` | `find_auditorium()` |
| 예약 | `reserve()` | `reserve()` | `reserve()` |
| 알림 | `notify_team()` | `notify_individuals()` | `notify_everyone()` |

**Commonality**: 3단계 구조 (find → reserve → notify) 동일
**Variability**: 방 찾기 방식, 알림 대상
**Context**: 새 미팅 타입 추가 시 "어느 부분만 다르게 쓰면 되지?"가 선명해짐 → 가치 있음

### After — Template Method로 자연스럽게 도착

```python
class SchedulingProcess(ABC):
    def schedule(self, meeting):
        room = self.find_room(meeting)
        reservation = self.reserve(room, meeting)
        return self.notify(meeting)

    @abstractmethod
    def find_room(self, meeting): ...
    @abstractmethod
    def notify(self, meeting): ...
    # reserve는 모두에게 공통이므로 기본 구현
```

**주목할 점**: 패턴을 **선택해서 적용한 게 아니다**. CVA로 공통 구조(single backbone)를 발견했더니 Template Method가 **도착했다**.

---

## CVA와 Force Catalog의 관계

CVA는 Force를 찾는 **기법**이고, [forces-catalog.md](forces-catalog.md)는 Force가 식별된 후 **어떤 패턴이 도착하는지**의 매핑.

```
CVA (Ep.13, 14)          →  Forces 식별           →  Attractor 패턴 도착
  "무엇이 같고 다른가?"        "어떤 Force가 발화됐나?"      "어떤 패턴이 맞나?"
  ↑ 기법                     ↑ forces-catalog.md           ↑ pattern-decision-matrix.md
```

---

## 추상화 = 압축 (Ep.14 통찰)

> "Abstraction is a form of compression. The human brain can only hold 7±2 things. Abstraction allows us to chunk similar things together."

**AI 시대의 함의**:
> "AI도 context window가 유한하다. 코드를 추상화하면 인간과 AI 모두 더 잘 읽고 이해할 수 있다."

이것이 왜 CVA가 AI 시대에 **더** 중요한지 — Claude가 코드를 잘 다루려면 구조가 압축되어 있어야 한다.

---

## 피해야 할 함정

### 1. 성급한 추상화

- 공통점 2개 발견했다고 바로 추상화하면 → 실제 Force가 없으면 과잉
- 규칙: **3개 이상 확실한 공통점 + 사용 맥락 이득이 보일 때**만

### 2. Commonality만 보고 Context를 무시

- "원통형 물체"로 묶을 수 있다고 묶는 건 가치 없음
- 항상 **"어떻게 쓰이는가?"**를 마지막 질문으로

### 3. Variability를 타입에 인코딩

- "VIP discount"를 `VIPDiscountPolicy` 서브클래스로 만드는 건 Identity에 넣는 것
- Ep.8: "Variation wants to be data, not types" — 2^N 폭발 신호
- [forces-catalog.md #7](forces-catalog.md) 참조

---

## 체크리스트 — 이 추상화를 만들어도 되는가

새 인터페이스/추상 클래스를 뽑기 직전에 이 5개를 자문:

- [ ] **Commonality**: 3개 이상의 구체 케이스가 실제로 같은 구조를 공유하는가?
- [ ] **Variability**: 다른 부분이 **독립적으로** 변하는가? (함께 변하면 Template Method, 독립이면 Strategy)
- [ ] **Context**: 이 추상화가 사용되는 맥락에서 가치가 있는가?
- [ ] **Stability**: 추상화의 인터페이스가 가까운 미래에 안정적으로 유지될 것인가?
- [ ] **Force 강도**: 지금 Force가 확실히 발화됐는가? 아직 약하면 `if/else` 유지

5개 중 **모두 Yes**가 아니면 한 세션 더 기다려라.

---

## 지능은 고정되지 않았다 (Ep.14)

> "I think it is an absolute myth that intelligence is fixed. You can increase your intelligence by simply immersing yourself in knowledge, thinking deeper, using CVA."

이 레포의 존재 이유와 직결: **Force 인지 능력은 기를 수 있다.** CVA는 그 근육 훈련의 핵심 도구.

---

## 원본 소스

- Ep.13: `Seeing Structure — 절차가 아닌 구조를 보는 기술` (3-Lens 도입)
- Ep.14: `CVA — 추상화는 암기가 아니라 인식이다` (CVA 공식 명명)
- James Coplien, *Multi-Paradigm Design for C++* (1998, 박사 논문)

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
