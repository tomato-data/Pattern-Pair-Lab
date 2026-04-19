# M2: Refactoring Kata Q&A 동행

> **검증된 카타를 Claude와 Q&A를 주고받으며 직접 리팩토링한다.**

M1(Pattern Pair Diagnosis)의 보조 형식. M1이 부담스럽거나, **이미 force가 발화된 상태의 코드**를 직접 진단·수정하는 훈련이 필요할 때 사용합니다.

---

## 핵심 가설

> **카타는 의도적으로 force가 발화된 상태로 만들어진 코드다.**

e-project 같은 성숙한 코드는 force가 잘 안 발생합니다. 카타는 정반대 — 처음부터 **나쁘게 짜진** 상태로 제공되어 모든 force 신호가 발화되어 있습니다. 진단 + 수정 훈련에 가장 적합합니다.

게다가 카타는 **커뮤니티 솔루션**이 풍부합니다. 본인의 리팩토링과 다른 사람의 리팩토링을 비교할 수 있어, 같은 force에 대한 다양한 반응을 보게 됩니다.

---

## 한 세션의 형식 (2~4시간)

### 단계 0. 카타 선택 (10분)

대표 카타 후보 (각각 다른 force 가족):

| 카타 | 발화된 force | 도착할 패턴 |
|------|------------|------------|
| **Tennis Refactoring Kata** (Emily Bache) | identity coupling 성장 (점수 if/elif 폭발) | Strategy / Lookup table |
| **Gilded Rose Kata** | 2^n 변동 + identity coupling (아이템마다 다른 갱신 규칙) | 각 아이템 타입별 Strategy |
| **Trip Service Kata** | Seam 부재 (static method, 직접 호출, 테스트 불가) | DI / Seam 도입 |
| **Theatrical Players Refactoring Kata** (Fowler, Refactoring 2nd 1장) | 거대한 함수 + 책임 혼합 | Extract method, 데이터 분리, polymorphism |
| **Lift Kata** | 상태 머신 + 상태 전이 보호 부족 | State 패턴 |
| **Bowling Game Kata** (Bob Martin, 사실 TDD 카타지만 force 진단에도 좋음) | 명시적 force 없음 — 단순 도메인 모델링 | (의도적으로 패턴 안 씀) |
| **Game of Life Kata** | 셀 상태 + 이웃 계산의 분리 부족 | Functional core |
| **Mars Rover Kata** | Command 처리 + 방향 변환 분기 | Command + State |

이 중에서 한 개 선택. 매번 다른 카타를 도는 게 좋습니다.

### 단계 1. 원본 코드 정독 + Forces 사전 진단 (30분)

- 카타 GitHub 레포에서 코드 클론
- `sessions/{NN}-kata-{name}/` 폴더에 복사
- 코드를 천천히 정독

Claude와 Q&A:
- "이 코드의 첫 인상은 어떠세요?"
- "어디가 가장 거슬리세요?"
- "8개 force 신호 중 발화된 것은 무엇이라고 보세요?"
  - identity coupling 성장 / 조합 폭발 / 무효한 조합 / 거대한 테스트 / Factory 메서드 호출 / 클라이언트 직접 생성 / 단계가 함께 변함 / 런타임 결정 불안정
- "이 코드가 책임이 몇 개라고 보세요?"

`sessions/{NN}-kata-{name}/forces-analysis.md`에 기록.

### 단계 2. 테스트 점검 또는 작성 (30분)

리팩토링의 안전망. 카타가 테스트를 제공하면 그것을 정독하고, 부족하면 추가합니다.

- 테스트가 충분한가?
- 어떤 동작을 보호하고 있나?
- 리팩토링하면서 깰 수 있는 부분은 없나?

Claude Q&A:
- "이 테스트들이 어떤 행동을 보호하고 있나요?"
- "테스트가 없는 행동이 있나요?"
- "리팩토링 도중 가장 깨지기 쉬운 부분은요?"

### 단계 3. 리팩토링 (1~2시간) — Tidy First

**작은 단계로** 진행. 한 번에 큰 변경 금지.

각 단계마다:
1. 의도 선언 (Claude에게): "지금 ___를 ___로 추출하겠습니다"
2. Claude의 질문: "왜 그 단계?" "다른 가능성은?"
3. 사용자 작성
4. 테스트 실행 → 통과 확인
5. 한 줄 커밋 (`refactor: extract X`)
6. 다음 단계로

**금지 사항**:
- 한 단계에 여러 변경 섞기 (구조 + 행동 X)
- 테스트를 안 돌리고 다음 단계로
- "이게 더 좋을 것 같아서" 같은 막연한 이유로 변경

각 단계의 Q&A 흐름:
- "이 추출의 동기는 무엇인가요?"
- "추출 후 어떤 force가 해소되나요?"
- "더 큰 변경으로 가지 않은 이유는요?"

### 단계 4. 커뮤니티 솔루션 비교 (30분)

리팩토링이 일단락되면, GitHub에서 같은 카타의 다른 솔루션 1~2개를 찾아 비교:

- 검색 키워드: `{kata-name} refactoring solution`
- Emily Bache의 카타들은 본인 GitHub에 다양한 언어/접근의 솔루션이 있음

Q&A:
- "내 솔루션과 어디서 갈리나요?"
- "다른 솔루션이 더 잘한 부분은요? 왜 그렇게 봤나요?"
- "내 솔루션의 강점은요?"
- "두 접근의 force 인식이 어떻게 달랐다고 보세요?"

### 단계 5. 회고 (15~30분)

`sessions/{NN}-kata-{name}/retrospective.md`:

- 이 카타에서 발견한 force는?
- 가장 어려웠던 리팩토링 단계는?
- 사전 진단 vs 실제 리팩토링 결과의 차이는?
- 다음에 다시 한다면 다르게 할 부분은?
- M1(Pattern Pair Diagnosis)에서 다뤘던 패턴과 연결되는 부분이 있었나?

---

## Claude의 역할

M1과 동일한 경계입니다. **Claude는 코드를 쓰지 않고 질문만 합니다.**

특별히 카타에서 중요한 점:

- ✅ 정답에 가까운 솔루션을 알고 있어도 **먼저 사용자가 시도하게** 합니다
- ✅ 사용자가 잘못된 방향으로 가면 **질문으로 다시 생각하게** 유도
- ✅ "왜 그 단계?" "다른 방법은?"으로 의식화
- ❌ 막혔을 때 정답을 제공하지 않음
- ❌ "이렇게 짜는 게 정답"이라고 단언하지 않음 (카타는 정답이 여러 개)

---

## M1과의 관계

| | M1: Pattern Pair Diagnosis | M2: Refactoring Kata Q&A |
|---|---|---|
| **시작 상태** | 빈 페이지 (task spec만) | 이미 짜진 나쁜 코드 |
| **활동** | 두 패턴으로 작성 → 비교 | 하나의 코드를 점진 리팩토링 |
| **포커스** | 패턴 사이의 관계 | force 발화 → 해소 과정 |
| **결과물** | comparison.md | refactor 커밋 히스토리 + 회고 |
| **시간** | 3~5시간 | 2~4시간 |
| **빈도 추천** | 격주~매주 | 월 1회 |

**둘은 서로 보완적**입니다. M1은 **개념 비교** 중심, M2는 **구체 코드 진단·수정** 중심.

격주 운영 예시:
- 1주: M1 Pattern Pair Diagnosis
- 2주: M1 다음 쌍
- 3주: M1 다음 쌍
- 4주: M2 Kata (M1 누적 후 환기)

---

## Quick Start — 첫 카타 추천

**Tennis Refactoring Kata** — 가장 작고 (1시간 내), force 발화가 명확합니다.

저장소: https://github.com/emilybache/Tennis-Refactoring-Kata

세션 시작 메시지:
```
M2 Refactoring Kata Q&A 동행 — N회차

카타: Tennis Refactoring Kata
시간 가용: 약 N시간

세션 시작해주세요.
```

---

## 핵심 원칙 요약

1. **카타는 force가 발화된 상태로 제공된다** — 진단·수정 훈련에 최적
2. **Tidy First** — 작은 단계, 매 단계 테스트
3. **커뮤니티 솔루션 비교** — 같은 force에 대한 다양한 반응 학습
4. **Claude는 질문만** — 정답을 알려주지 않음
5. **M1과 격주 또는 월 1회 교차**
