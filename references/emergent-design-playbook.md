# Emergent Design Playbook — 패턴을 "도착시키는" 4단계

> **"We didn't start with Strategy. We arrived here."** (Ep.9)
> 이 문서는 M1 version-a/b 작성 중, M2 리팩토링 중에 "언제 패턴을 올릴지"의 실전 지침입니다.

---

## 핵심 원칙

```
패턴은 선택하는 것이 아니라 도착하게 하는 것이다.
  → 단순하게 시작
  → 고통(Force)이 실제로 발생할 때까지 견딘다
  → 30초짜리 핵심 동작 (Factory 추출)
  → Force가 선명해지면 패턴이 도착한다
```

이 철학의 반대: **선행 설계(upfront design)** — 미래를 예측해서 추상화 구축 → 엉뚱한 곳만 경직.

> "I don't predict change anymore. I design to **accommodate change when it actually appears**." (Ep.5)

---

## 전제 조건 — Emergent Design이 작동하기 위한 두 가지

> "Emergent design only works when you can refactor without fear — and that requires tests." (Ep.9)

### 1. 테스트 인프라

- Force가 발화됐을 때 리팩토링을 두려움 없이 할 수 있어야 함
- M1에서는 각 version-a/b가 **최소한 몇 개의 동작 테스트**를 가져야 Step 4(패턴 도착)가 가능
- M2는 카타가 테스트를 제공하거나, 없으면 단계 2에서 보강

### 2. 코드 가독성

- 코드는 작성보다 **10배 더 많이 읽힌다** (Ep.9)
- 리팩토링 대상이 읽히지 않으면 리팩토링이 불가능

이 두 가지가 없으면 Emergent Design은 **그냥 "설계 안 하기"**가 되어 레거시로 귀결.

---

## 4단계 실전 플레이북 (Ep.9 할인 규칙 예시 기반)

### Step 1 — 함수 하나, 규칙 하나

```python
def apply_discount(customer_type: str, amount: int) -> int:
    if customer_type == "VIP":
        return int(amount * 0.80)
    return amount
```

```python
def test_vip_gets_20_percent_off():
    assert apply_discount("VIP", 1000) == 800
```

**규율**:
- 패턴 없음. 인터페이스 없음. Factory 없음.
- "이게 나쁜 코드 아닌가?" → 아니다. **Force가 없다.**
- 하나의 함수, 하나의 규칙, 하나의 테스트로 충분.

**M1/M3 세션에서**: 사용자가 "Strategy를 써야 할 것 같은데..."라고 하면 Claude는 "Force를 먼저 봅시다"로 환원.

---

### Step 2 — 조건문 추가, 아직 패턴 아님

```python
def apply_discount(customer_type: str, amount: int) -> int:
    if customer_type == "VIP":
        return int(amount * 0.80)
    elif customer_type == "EMPLOYEE":
        return int(amount * 0.70)
    return amount
```

**규율**:
- 조건문 2-3개는 **괜찮다**. 아직 견딜 만함.
- 유혹: "Strategy로 가야 할 것 같은데?" → **참는다.**
- 지금 아직 Force가 약하다. `if/else`의 비용이 Strategy의 비용보다 낮음.

**판단 기준**:
- 분기가 독립적 주기로 변하는지 아직 모름
- 확장 요구가 구체적으로 오지 않았음

> "This is fine. But we suspect more discounts are coming." (Ep.9)

---

### Step 3 — 30초짜리 핵심 동작 ⭐

**이 단계가 모든 것을 가능하게 한다.** 30초 걸림.

```python
class DiscountRule:
    """아직 추상 클래스가 아님 — 구체 클래스 하나"""
    def process(self, customer_type: str, amount: int) -> int:
        if customer_type == "VIP":
            return int(amount * 0.80)
        elif customer_type == "EMPLOYEE":
            return int(amount * 0.70)
        return amount


class DiscountFactory:
    """생성을 한곳에 — 이것이 핵심 동작"""
    @staticmethod
    def create() -> DiscountRule:
        return DiscountRule()
```

**무엇을 얻었는가**:
- Identity coupling이 **Factory에 갇힘**
- 호출자는 `DiscountRule`이라는 추상화에만 의존
- **나중에 내부 구조가 바뀌어도 호출자 불변**

**무엇을 하지 않았는가**:
- 추상 클래스로 만들지 않음 (아직 Strategy 아님)
- 인터페이스 zoo 만들지 않음
- 서브클래스 없음

**30초 동작의 가치**:
> "Factory = stability seam. Patterns emerge **below** a stable seam without breaking callers." (Ep.9)

호출자 코드는 Step 3 이후 영원히 바뀌지 않는다:

```python
rule = DiscountFactory.create()
result = rule.process(customer_type, amount)
```

Step 4로 가도, Step 5로 가도 — **이 호출 코드는 안 변한다.**

---

### Step 4 — Force 발화 후 패턴 도착

세 번째 규칙이 들어오고, 각 규칙이 **독립적 주기**로 진화하기 시작한다:

- VIP: 분기별 변경 (고객 프로그램)
- Employee: 연간 변경 (HR 정책)
- Seasonal: 월별 변경 (마케팅)

> "When variation starts changing independently. That's when strategy emerges." (Ep.9)

```python
from abc import ABC, abstractmethod


class DiscountRule(ABC):  # 구체 → 추상으로 전환
    @abstractmethod
    def process(self, amount: int) -> int: ...


class VIPDiscount(DiscountRule):
    def process(self, amount: int) -> int:
        return int(amount * 0.80)

class EmployeeDiscount(DiscountRule):
    def process(self, amount: int) -> int:
        return int(amount * 0.70)

class SeasonalDiscount(DiscountRule):
    def process(self, amount: int) -> int:
        return int(amount * 0.85)


class DiscountFactory:
    @staticmethod
    def create(customer_type: str) -> DiscountRule:
        if customer_type == "VIP":
            return VIPDiscount()
        elif customer_type == "EMPLOYEE":
            return EmployeeDiscount()
        else:
            return SeasonalDiscount()
```

**호출자 코드는 변하지 않았다**:

```python
rule = DiscountFactory.create(customer_type)
result = rule.process(amount)
```

Strategy가 **도착**했다. **선택한 게 아니다.** Force가 선명해지고 Factory가 이미 있으니, 그 아래에서 패턴이 자연스럽게 드러났다.

---

## 나침반 — 방향이 맞는지 확인하는 미덕

Emergent Design은 지도(map)가 아니라 나침반(compass)이다. 나침반이 가리키는 방향:

| 미덕 | 질문 |
|------|------|
| **Simplicity** | 최소한의 코드로 구현되어 있는가? |
| **Extensibility** | 새 기능을 추가하기 용이한가? |
| **Testability** | 검증하기 쉬운 구조인가? |
| **Cohesion** | 관련 로직이 한곳에 모여 있는가? |
| **Encapsulation** | 내부 구현이 잘 숨겨져 있는가? |

**두 설계 중 어느 것이 나은가?** 이 질문들에 답하면 명확해진다:
- "어느 쪽이 더 응집적인가?"
- "어느 쪽이 더 캡슐화되어 있는가?"
- "어느 쪽이 더 확장 가능한가?"

출처: Ep.9

---

## 흔한 실패 패턴

### 함정 1 — Step 1에서 바로 Step 4로 점프

```python
# Step 1에서 바로 Strategy 적용
class DiscountPolicy(ABC):
    @abstractmethod
    def apply(self, amount): ...

class VIPDiscount(DiscountPolicy): ...
class EmployeeDiscount(DiscountPolicy): ...   # 아직 없는 것을 미리 만듦
class SeasonalDiscount(DiscountPolicy): ...   # 아직 없는 것을 미리 만듦
```

**증상**: Force가 아직 없는데 패턴이 먼저 옴. 인터페이스가 과도하게 넓음.
**Bernstein의 표현**: "Pattern as theater" (Ep.5, 12)

### 함정 2 — Step 3를 건너뛰기

```python
# if/else를 Strategy로 바로 전환 — Factory 없이
class VIPDiscount: ...
class EmployeeDiscount: ...

# 호출자:
if customer_type == "VIP":
    discount = VIPDiscount()   # ← identity coupling이 호출자에 누출
elif customer_type == "EMPLOYEE":
    discount = EmployeeDiscount()
result = discount.apply(amount)
```

**증상**: Strategy는 있지만 identity coupling이 호출자에 흩어짐. 새 타입 추가 시 호출자 모두 수정.
**수정**: Factory를 추가해서 identity를 흡수 (두 황금률 적용).

### 함정 3 — Force가 사라진 후에도 패턴 유지

> "When requirements shift, developers don't replace patterns — they **stack** them. They extend them. They cling." (Ep.12)

- VIP만 남고 나머지 규칙이 제거됐는데 Strategy 계층을 유지
- 증상: 1개 구현체만 있는 추상 클래스 ("single-implementation abstraction")
- 수정: 삭제하고 `if/else`로 복귀. **패턴을 버리는 기술**이 진짜 기술.

---

## M1에서 이 플레이북 사용법

M1 세션에서는 두 Version을 **동시에** Step 1→4로 진행하는 게 아니라, **각 Version이 자신의 Force 가정 하에 Step 1-4를 거친다**.

### 예시: Strategy vs Decorator

- **Version A (Strategy)**: Step 1~4를 Strategy Force로 진행
  - Step 3: Factory에 identity 흡수
  - Step 4: 세 가지 할인 전략이 독립적으로 변동할 때 Strategy 도착
- **Version B (Decorator)**: Step 1~4를 Decorator Force로 진행
  - Step 3: Pipeline 구조로 Factory 추출
  - Step 4: 로깅/사기검사/암호화가 순서 있게 누적될 때 Decorator 도착

**단계 4-3 사고 실험**에서 두 Version의 Step 4 이후를 비교:
- "재시도 로직이 추가되면 어느 Step 4가 먼저 깨지는가?"
- "응답 캐싱은 어느 Version에서 어디에 얹히는가?"

---

## M2에서 이 플레이북 사용법

M2는 **이미 Step 4-이후 상태의 나쁜 코드**에서 시작. 거꾸로 Step 0(단순함)으로 환원 후 Step 3→4로 재진화.

### 예시: Tennis Kata

- **단계 1-2**: 현재 코드의 Force 발화 상태 진단 (identity coupling 폭발)
- **Step 0으로 환원**: 의도적으로 if/elif를 유지하면서 **응집도만** 분리
- **Step 3**: Factory 추출 (Score 객체 + ScoreFactory)
- **Step 4**: Force가 여전히 강하면 Strategy/Lookup Table 도착

---

## M3에서 이 플레이북 사용법

M3는 "Step 4-이후로 성급하게 간 코드"의 Bad 버전 vs "Step 1-3 지점에 머무른" Good 버전 비교.

**도발 질문**:
- "이 Good 버전은 Step 4까지 왔는가? 아니면 Step 3에 머무는 게 정답인가?"
- "Force 강도가 Step 4를 정당화하는가?"

---

## 요약 — 한 페이지 치트시트

```
┌──────────────────────────────────────────────────────────────┐
│ Step 1  함수 하나, 규칙 하나 (단순하게 시작)                │
│         → 패턴 없음, if/else 가능                           │
│                                                              │
│ Step 2  조건문 추가, 아직 패턴 아님                          │
│         → 분기 2-3개는 견뎌라                               │
│                                                              │
│ Step 3  ⭐ 30초짜리 핵심 동작                                │
│         → 클래스 추출 + Factory (identity 흡수)             │
│         → 호출자 코드가 이 시점 이후 영원히 변하지 않음      │
│                                                              │
│ Step 4  Force 발화 → 패턴 도착                              │
│         → Factory만 수정, 호출자 불변                       │
│         → Strategy, Template Method, Decorator 등           │
│                                                              │
│ [경고] Step 4 이후 Force가 사라지면 → 패턴을 삭제하고 단순화 │
└──────────────────────────────────────────────────────────────┘
```

---

## 원본 소스

- **Ep.9** (시즌 1 최종화): `Emergent Design — 패턴은 도착하는 것이지 출발하는 것이 아니다`
- **Ep.5**: `Open-Closed Principle — 설계가 준비되었는지 알려주는 진단 도구` (최소 Seam 원칙)
- **Ep.12**: `Patterns Are Not Solutions — They're Signals` (패턴 버리기)

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
