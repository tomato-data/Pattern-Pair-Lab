# pattern-pair-lab

> **"Force를 보는 눈을 의도적으로 기르는 훈련실."**

설계 패턴 사이의 관계를 직접 코드로 비교하고 진단하면서, "어떤 force가 어떤 패턴을 도착시키는가"의 직관을 누적합니다.

---

## 왜 이 레포가 존재하는가

`checkout-engine`(2026-03-28 ~ 04-12) 9 Phase를 마친 후, 한 가지가 분명해졌습니다:

> **Force 인지 능력은 평상시 워크플로우에 끼워 넣어서 자라는 것이 아니다.**

평상시 작업(`/tdd-plan` + `/go`)은 의도적으로 Claude에게 위임하는 구조이고, 그것이 워크플로우의 설계입니다. Force를 보는 눈은 **별도 시간 블록**, **의도적으로 force가 풍부한 환경**, **본인이 직접 코드를 쓰면서 비교**하는 방식으로 길러야 합니다.

이 레포는 그 훈련을 위한 환경입니다.

---

## 학습 가설 — checkout-engine에서 발견한 두 가지

| # | 발견 | 의미 |
|---|------|------|
| 1 | Q&A를 통한 체화가 가장 큰 학습 가치 | 손으로 짜되 **대화 형식**이 깊이를 만든다 |
| 2 | "Factory + Pipeline의 조화"가 가장 인상 깊었음 | **개별 패턴이 아니라 패턴 사이의 관계/조합**이 깊은 인상을 만든다 |

이 두 가지가 이 레포 모든 방법론의 설계 원칙입니다:
- **모든 세션은 Q&A 형식**이 흐른다 (혼자 풀지 않는다)
- **두 패턴의 비교/대비**가 핵심 단위다 (단일 패턴 카탈로그 X)
- **사용자가 직접 코드를 쓴다** (읽기만 하는 게 아니라 짜면서 체감)

---

## 세 가지 방법론

| # | 이름 | 핵심 활동 | 시간 | 빈도 |
|---|------|---------|------|------|
| **M1** | [Pattern Pair Diagnosis Session](methodology/01-pattern-pair-diagnosis.md) | 같은 task를 두 패턴으로 직접 작성 → Q&A로 비교 진단 | 3~5h | 격주~매주 |
| **M2** | [Refactoring Kata Q&A 동행](methodology/02-refactoring-kata-qa.md) | 검증된 카타를 Claude와 Q&A를 주고받으며 리팩토링 | 2~4h | 월 1회 |
| **M3** | [Anti-pattern Diff Diagnosis](methodology/03-antipattern-diff.md) | 짧은 Bad/Good 코드 쌍의 force 차이를 빠르게 진단 | 1~2h | 주말 자투리 |

**M1이 메인**이고, M2/M3은 보조입니다. 메인이 부담스러울 때 가벼운 형식으로 전환할 수 있는 옵션입니다.

---

## 디렉토리 구조

```
pattern-pair-lab/
├── README.md                              ← 이 파일
│
├── methodology/                           ← 방법론 정의 (불변)
│   ├── 01-pattern-pair-diagnosis.md
│   ├── 02-refactoring-kata-qa.md
│   └── 03-antipattern-diff.md
│
└── sessions/                              ← 세션 결과물 누적 (계속 추가)
    ├── README.md                           ← 세션 운영 방법
    └── {NN}-{topic}/                       ← 세션마다 한 폴더
        ├── task-spec.md                    ← (M1) 작성할 태스크 명세
        ├── version-a-{pattern}/            ← (M1) 첫 번째 패턴 구현
        ├── version-b-{pattern}/            ← (M1) 두 번째 패턴 구현
        ├── comparison.md                   ← 비교 진단 결과
        └── retrospective.md                ← 회고
```

---

## 운영 원칙

### 코드는 직접 쓴다

이 레포의 핵심입니다. Claude는 다음 역할만 합니다:

- **Task spec 제시** — 무엇을 만들지 (도메인, 입출력, 제약)
- **Q&A 동행** — "왜 여기서 이렇게?" "다른 접근은?" 같은 질문
- **사고 실험 유도** — "X 요구사항이 추가되면?" 같은 가설
- **비교 진단 facilitation** — 두 코드의 차이를 함께 발견
- **회고 정리** — 발견한 인사이트를 문서로 정착

Claude는 **사용자의 코드를 대신 쓰지 않습니다.** 코드 스니펫이 필요하면 보여주되, 사용자가 보고 직접 타이핑합니다. 이 원칙은 `~/.claude/skills/guided-learning/` 스킬과 일치합니다.

### 매 세션 비교 문서 작성

기조는 **A** (매 세션마다 비교 문서 작성). 누적성이 가장 중요합니다.

`sessions/{NN}-{topic}/comparison.md` 가 누적되면 **사용자만의 패턴 비교 카탈로그**가 형성됩니다. 일정 수 이상 쌓이면 Vault의 `200 Dev KB/206 Architecture/Code Architecture/Patterns/` 로 승격합니다.

이미 Vault에 있는 비교 문서들이 이 형식의 사례입니다:
- `[[Strategy vs Seam vs Null Object vs Fake — 같은 메커니즘, 다른 의도]]`
- `[[Pipeline vs Chain of Responsibility — 같은 구조, 다른 결정 소유권]]`
- `[[Variation as Data vs Decorator — 데이터 vs 구조]]`

이 레포의 세션이 같은 형식의 문서를 계속 만들어냅니다.

### 결과물의 승격 경로

```
sessions/{NN}-{topic}/comparison.md
              ↓ (5~10개 누적 후)
       Vault 승격 검토
              ↓
200 Dev KB/206 Architecture/Code Architecture/Patterns/
```

승격 기준은 [[Learnings 승격 가이드#단기 학습 프로젝트 처리]]를 따릅니다.

---

## Quick Start — 첫 세션

추천 첫 쌍: **Strategy vs Decorator**

1. `methodology/01-pattern-pair-diagnosis.md` 정독 (10분)
2. Claude 세션 시작 — "Pattern Pair Diagnosis 첫 세션, Strategy vs Decorator로 가겠습니다"
3. Claude가 task spec 제안 → 합의
4. `sessions/01-strategy-vs-decorator/` 생성하고 진행
5. 끝나면 `comparison.md`, `retrospective.md` 작성
6. 다음 쌍 약속

---

## 참조

- **상위 학습 시스템**: `[[Forces-Driven Pattern Emergence]]` (Obsidian Vault)
- **메타 프레임워크**: `[[Development Philosophy — Hive Mind]]`
- **기원 프로젝트**: [tomato-vault/checkout-engine](https://github.com/tomato-vault/checkout-engine)
- **TDD 워크플로우**: `~/.claude/skills/tdd/`
- **Guided Learning 스킬**: `~/.claude/skills/guided-learning/`
- **ODP 46규칙**: `~/.claude/skills/object-design-practices/`

---

**Created**: 2026-04-12
