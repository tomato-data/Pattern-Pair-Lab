# Pattern Arrival Log — 패턴별 도착 사례 누적

> **세션이 쌓일수록 같은 패턴이 여러 도메인에서 같은 결의 force에 의해 도착한다는 것을 직관으로 확인하는 자산.**
> checkout-engine의 phase 회고들이 단일 프로젝트 안에서 했던 역할을, **여러 세션을 가로질러** 통합한 버전.

---

## 사용 규칙

- **갱신 시점**: 매 M1 세션 단계 5에서 Claude가 자동 추가
- **comparison.md와의 차이**:
  - `comparison.md` = 두 패턴 간의 비교 (한 세션의 산출물)
  - 이 파일 = 한 패턴이 여러 도메인에서 어떻게 반복적으로 도착하는가 (여러 세션 가로지름)
- **Vault 승격 자료**: 한 패턴이 3+ 도메인에서 같은 force에 의해 도착했음이 누적되면 승격 후보

---

## 작성 형식

```markdown
## {Pattern Name}

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| {NN} | {domain} | {force 신호} | {anti→pattern 전환점 한 줄} | [link](../sessions/{...}) |

**이 패턴이 부르는 신호의 결**:
- (3+ 사례 누적 후 채움)

**참고**: checkout-engine `phase{NN}-{topic}.md` (있으면)
```

---

## 패턴별 누적

### Strategy

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**이 패턴이 부르는 신호의 결**: (3+ 사례 후 채움)

**참고 (checkout-engine 원본)**: [phase02-strategy-arrival.md](../../done-for-now/checkout-engine/learnings/phase02-strategy-arrival.md)

---

### Decorator

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**참고 (checkout-engine 원본)**: [phase04-pipeline.md](../../done-for-now/checkout-engine/learnings/phase04-pipeline.md)

---

### Template Method

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### State

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### Command

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### Memento

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### Chain of Responsibility

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**참고 (checkout-engine 원본)**: [phase06-cor.md](../../done-for-now/checkout-engine/learnings/phase06-cor.md)

---

### Interceptor

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### Proxy

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

---

### Abstract Factory

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**참고 (checkout-engine 원본)**: [phase05-abstract-factory.md](../../done-for-now/checkout-engine/learnings/phase05-abstract-factory.md)

---

### Variation as Data

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**참고 (checkout-engine 원본)**: [phase08-variation-as-data.md](../../done-for-now/checkout-engine/learnings/phase08-variation-as-data.md)

---

### Seam (Constructor DI + Protocol)

> 패턴이라기보다 설계 원칙이지만 도착 사례가 누적되면 가치 큼.

| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| (대기) | | | | |

**참고 (checkout-engine 원본)**: [phase03-seams.md](../../done-for-now/checkout-engine/learnings/phase03-seams.md)

---

## 일반화 패턴 메타로그

3+ 도메인에서 같은 결로 도착한 패턴들을 여기에 한 줄씩 기록 (Vault 승격 후보):

| 패턴 | 누적 도메인 수 | 공통 force 신호 | Vault 승격 상태 |
|------|------------|--------------|-------------|
| (대기) | | | |

---

**Last updated**: 2026-04-19 (초기 생성, v3 워크플로우 도입과 함께)
