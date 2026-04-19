# Factory의 두 황금률 — 결정과 행위의 분리

> **"Most code isn't rigid because it's complex. It's rigid because decisions are scattered everywhere."** (Ep.10)
> Factory에 관한 Bernstein 시리즈의 **북극성**. 한 번 보면 영원히 보이는 패턴.

---

## 두 황금률 (Ep.10)

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  황금률 1: Factory는 객체를 생성하되, 메서드를 호출하지 않는다    │
│            Create → Connect → Return. 행위 호출 없음.            │
│                                                                 │
│  황금률 2: 나머지 시스템은 객체를 사용하되, 생성하지 않는다      │
│            메서드 호출만. new/instantiate 없음.                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

| | Factory | 나머지 시스템 (Client) |
|---|---|---|
| 객체 생성 (instantiate) | **O** | **X** |
| 메서드 호출 (use) | **X** | **O** |

이 하나의 분리가 시스템 전체를 바꾼다.

---

## 왜 이것이 "북극성"인가

### 1. 조건문의 해부 — Qualify vs Act

조건문은 실제로 **두 가지 일을 동시에** 한다:

```python
# 조건문 = Qualify(자격 판단) + Act(행위)
if customer.tier == "VIP":          # Qualify: 누구인가?
    discount = int(amount * 0.20)    # Act: 무엇을 하는가?
```

OO에서는 한 번에 **하나만** 하고 싶다. Factory가 이 분리를 해준다:

```
Factory  → Qualify (누구인가? → 올바른 객체 반환)
Objects  → Act     (무엇을 하는가? → 메서드 실행)
```

> "A conditional does two things: it qualifies, then it acts. Factories split that up." (Ep.10)

### 2. OO의 두 기둥 (Ep.10)

> "There are two central concepts in OO, and they go hand in hand: **Polymorphism** and **Factories**."

```
다형성 (Polymorphism)
  → 행위의 분산 (decentralize behavior)
  → 객체가 자신의 행위를 소유

Factory
  → 결정의 집중 (centralize decisions)
  → identity coupling을 한곳에 격리
```

**결정은 집중, 행위는 분산.** 이 둘의 균형이 OO의 본질.

### 3. Belief Layer — 시스템의 믿음 계층

> Claude가 Bernstein에게: "Factories are where systems **admit what they believe about identity**."

Factory에 있는 것들은 전부 **시스템의 비즈니스 믿음**:
- "VIP 고객에게는 이런 할인을 적용한다"
- "급행 주문은 이런 배송을 쓴다"
- "EU 지역에는 GDPR 검증 단계를 추가한다"

**믿음이 바뀌면 → Factory만 수정.** 클라이언트는 믿음을 모르고, 결과 객체만 사용.

---

## 전후 비교

### Before — 한 함수에 결정 4개 + 행위

```python
def checkout(order):
    # 결정 1: 어떤 할인?
    if order.customer.tier == "VIP":
        discount = VIPDiscount()
    else:
        discount = StandardDiscount()

    # 결정 2: 어떤 배송?
    if order.express:
        shipping = ExpressShipping()
    else:
        shipping = StandardShipping()

    # 행위 (위 결정들과 뒤섞여 있다)
    total = discount.apply(order.subtotal)
    cost = shipping.calculate(order.weight)
    return {"total": total + cost}
```

**문제**:
- 할인 규칙 추가 → 이 함수 수정
- 배송 정책 추가 → 이 함수 수정
- 테스트: 모든 경로가 실제 생성에 결합

### After — 결정이 Factory로 이주

```python
class CheckoutFactory:
    """황금률 1: 생성만. 메서드 호출 없음."""
    @staticmethod
    def create(order):
        if order.customer.tier == "VIP":
            discount = VIPDiscount()
        else:
            discount = StandardDiscount()

        if order.express:
            shipping = ExpressShipping()
        else:
            shipping = StandardShipping()

        return discount, shipping


def checkout(order):
    """황금률 2: 사용만. 생성 없음."""
    discount, shipping = CheckoutFactory.create(order)
    total = discount.apply(order.subtotal)
    cost = shipping.calculate(order.weight)
    return {"total": total + cost}
```

`checkout()`에서 `if`문이 사라졌다. 결정이 **이주**했다.

---

## Factory의 크기 — 얼마나 복잡해도 되는가

Factory가 **복잡한 것은 괜찮다** — 단, 그 복잡도가 **결정**에만 쓰인다면.

```python
class PipelineFactory:
    """Decorator용 Factory — 조건문이 여기에 응집"""

    @staticmethod
    def create(req: PaymentRequest) -> PaymentPipeline:
        client = PaymentClientFactory.create(req.processor)  # 중첩 Factory

        steps = [ValidateStep()]

        if req.mode == "secure":
            steps += [FraudCheckStep(), EncryptAuditStep()]
        elif req.mode == "observed":
            steps += [LogStep()]

        steps.append(ChargeStep(client))

        if req.mode in ("secure", "observed"):
            steps.append(LogStep())

        return PaymentPipeline(steps)
```

**조건문이 사라지는 게 아니다.** 프로덕션 코드에서 Factory **내부로 이동**하는 것. (Ep.4)

**Decorator Factory는 복잡하다** (사전 결정 많음). 반대로 **CoR Factory는 단순하다** (결정을 각 노드로 지연). Ep.6 참조.

---

## 테스트 — 놀랍도록 단순해진다

### Factory 테스트 (Ep.10)

```python
def test_factory_returns_vip_discount():
    order = Order(customer=Customer(tier="VIP"), express=False)
    discount, shipping = CheckoutFactory.create(order)
    assert isinstance(discount, VIPDiscount)
    assert isinstance(shipping, StandardShipping)
```

> "Give it business rules in, verify you got the right objects back. That's it." (Ep.10)

### Client 테스트

Factory가 반환하는 객체가 올바르다는 가정 하에, Client는 **조합만 검증**.

```python
def test_checkout_composes_correctly():
    service = CheckoutService(
        discount=VIPDiscount(),
        shipping=ExpressShipping(),
    )
    result = service.process(order)
    assert result["total"] > 0
```

각 Strategy의 로직은 **각자의 테스트**에서 검증. Client 테스트는 Strategy 내부를 다시 검증하지 않는다 (Ep.11).

---

## 황금률 위반 패턴 — 흔한 실수

### 위반 1: Factory가 메서드를 호출한다

```python
class BadFactory:
    @staticmethod
    def create_and_run(order):  # ❌ 생성 + 실행을 한 번에
        discount = VIPDiscount() if order.customer.tier == "VIP" else StandardDiscount()
        return discount.apply(order.subtotal)  # ← 메서드 호출
```

**문제**: Factory가 "결정"을 넘어 "행위"까지 함. 테스트 시 행위를 분리할 수 없음.

**수정**: `create()`만 반환. 호출은 Client에서.

### 위반 2: Client가 구체 타입을 생성한다

```python
def checkout(order):
    if order.customer.tier == "VIP":
        discount = VIPDiscount()  # ❌ Client가 생성
    ...
```

**문제**: identity coupling이 Client에 새어나옴. 새 타입 추가 시 Client 수정 필요.

**수정**: Factory에 위임.

### 위반 3: Factory를 너무 영리하게 만든다

Ep.10 끝에서 경고된 주제:
> "Now that decisions are centralized, a new risk appears: we can get **too clever with factories**."

Factory에 사이드 이펙트, 캐싱, 싱글톤 관리, 로깅을 쌓기 시작하면 — **다른 종류의 Gods Object**가 된다.

**판단 기준**: Factory가 하는 일이 "결정 + 생성 + 연결" 범위를 넘으면 분리.

---

## 세션에서 황금률을 쓰는 법

### 단계 2 (코드 작성 중)

사용자가 어떤 `if` 문을 쓰려 할 때, Claude가 묻습니다:

- "이 `if`가 **Qualify**인가요, **Act**인가요?"
- "Qualify면 → Factory에 둡니다. Act면 → 구체 객체에 둡니다."

### 단계 4 (비교 진단)

Version A와 B를 비교할 때:

- "두 버전에서 **결정이 어디에 있는가?**"
- "결정이 클라이언트에 흩어져 있으면 → 황금률 2 위반 → 수정 비용 높음"
- "결정이 Factory에 모여 있으면 → 새 변동 추가 시 Factory만 수정"

### Ep.6의 확장 — Decorator vs CoR의 Factory 차이

- Decorator Factory: 복잡 (사전 결정)
- CoR Factory: 단순 (결정을 각 노드에)

이 차이를 M1 단계 4-2에서 체크: "두 버전의 Factory가 얼마나 복잡한가?"

---

## 한 장 요약

```
황금률 1: Factory는 생성만. 메서드 호출 금지.
황금률 2: 클라이언트는 사용만. 생성 금지.

조건문 = Qualify + Act
  → Qualify는 Factory로 (결정 집중)
  → Act는 구체 객체로 (행위 분산)

Factory = Belief Layer
  → 시스템이 identity에 대해 믿는 것을 명시하는 곳
  → 믿음이 바뀌면 Factory만 수정

OO의 두 기둥:
  Polymorphism (행위 분산) + Factory (결정 집중)
```

---

## 원본 소스

- **Ep.10** (시즌 2 Ep.1): `Factory as Belief Layer — 결정과 행위를 분리하는 두 가지 황금률`
- 보조: Ep.2 (Seam/DI), Ep.3 (Abstract Factory), Ep.4 (Decorator Factory), Ep.6 (CoR Factory), Ep.9 (Stability Seam)

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
