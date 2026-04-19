# sessions/

> 실제 훈련 세션의 결과물이 누적되는 폴더.

각 세션은 자체 폴더를 가지며, 그 안에 코드, 비교 문서, 회고가 함께 담깁니다. 이 누적이 자라면 사용자만의 **패턴 비교 카탈로그**가 형성됩니다.

---

## 폴더 명명 규칙

```
{NN}-{methodology-tag}-{topic}/
```

| 부분 | 의미 | 예시 |
|------|------|------|
| `NN` | 두 자리 일련번호 (전체 세션 번호) | `01`, `02`, ..., `15` |
| `methodology-tag` | 어떤 방법론인지 | `pair`, `kata`, `diff` |
| `topic` | 세션 주제 | `strategy-vs-decorator`, `tennis`, `identity-coupling` |

### 예시

```
sessions/
├── 01-pair-strategy-vs-decorator/      ← M1
├── 02-pair-state-vs-strategy/          ← M1
├── 03-kata-tennis/                     ← M2
├── 04-diff-identity-coupling/          ← M3
├── 05-pair-builder-vs-factory/         ← M1
└── ...
```

---

## 세션 폴더 구조 — 방법론별

### M1: Pattern Pair Diagnosis (`pair`)

```
01-pair-strategy-vs-decorator/
├── task-spec.md                   # Claude가 제공한 task 명세
├── forces-analysis.md             # 단계 1: 사전 진단 가설
├── version-a-strategy/            # 사용자가 작성한 Strategy 버전
│   ├── src/
│   │   └── ...
│   ├── tests/
│   │   └── ...
│   └── notes.md                   # 작성 중 Q&A 흔적 (선택)
├── version-b-decorator/           # 사용자가 작성한 Decorator 버전
│   ├── src/
│   ├── tests/
│   └── notes.md
├── thought-experiments.md         # 단계 4-3: 사고 실험 결과
├── comparison.md                  # ⭐ 비교 진단 결과 (Vault 승격 후보)
└── retrospective.md               # 회고
```

### M2: Refactoring Kata Q&A (`kata`)

```
03-kata-tennis/
├── original/                      # 카타 원본 코드 (clone or copy)
│   ├── src/
│   └── tests/
├── forces-analysis.md             # 단계 1: 사전 진단
├── refactored/                    # 리팩토링한 결과
│   ├── src/
│   └── tests/
├── refactor-log.md                # 단계별 리팩토링 의도와 Q&A
├── community-comparison.md        # 단계 4: 커뮤니티 솔루션 비교
└── retrospective.md
```

### M3: Anti-pattern Diff (`diff`)

```
04-diff-identity-coupling/
├── bad/                           # Claude가 제공한 Bad 버전
│   └── src/
├── good/                          # 사용자가 작성한 Good 버전
│   ├── src/
│   └── tests/
├── diagnosis.md                   # 단계 1: Bad 진단
├── force-pattern-line.md          # 한 줄 정착
└── retrospective.md
```

---

## 세션 시작하기

### 1. Claude 세션 시작

새 Claude Code 세션을 열고, 방법론에 맞는 시작 메시지를 보냅니다.

#### M1 시작 메시지

```
M1 Pattern Pair Diagnosis Session — N회차

쌍: {Pattern A} vs {Pattern B}
참조 가능한 코드: {repo path or "없음"}
시간 가용: 약 N시간

세션 시작해주세요.
```

#### M2 시작 메시지

```
M2 Refactoring Kata Q&A 동행 — N회차

카타: {Kata 이름}
시간 가용: 약 N시간

세션 시작해주세요.
```

#### M3 시작 메시지

```
M3 Anti-pattern Diff Diagnosis — N회차

Force 신호: {신호 이름}
시간 가용: 약 N시간

Bad 버전 코드 준비해주세요.
```

### 2. 세션 폴더 생성

Claude가 task를 제시한 후, 사용자가 폴더를 만듭니다:

```bash
cd ~/Desktop/Code/pattern-pair-lab/sessions
mkdir -p NN-{tag}-{topic}/{필요한 하위}
```

### 3. 진행

각 방법론의 단계를 따라 진행. 결과물은 세션 폴더에 누적.

### 4. 마무리

세션 종료 후:
- comparison.md / refactored / good 등 메인 결과물 확인
- retrospective.md 작성
- 필요하면 git commit (이 레포 자체를 git으로 관리할 경우)

---

## 누적 + 승격 흐름

```
sessions/{NN}-pair-{topic}/comparison.md
              ↓ (같은 쌍 2~3회 누적)
       Vault 승격 검토
              ↓
200 Dev KB/206 Architecture/Code Architecture/Patterns/{Pattern A} vs {Pattern B}.md
```

### 승격 기준

- **같은 쌍 2~3개 세션 누적** — 한 도메인이 아니라 여러 도메인에서 같은 force 차이를 발견했을 때
- **사고 실험 결과가 일관성** — 가설이 여러 도메인에서 재확인됐을 때
- **Vault에 비슷한 비교 문서가 없을 때** — 중복 회피

승격 시 형식은 Vault의 기존 비교 문서들과 동일:
- `[[Strategy vs Seam vs Null Object vs Fake — 같은 메커니즘, 다른 의도]]`
- `[[Pipeline vs Chain of Responsibility — 같은 구조, 다른 결정 소유권]]`
- `[[Variation as Data vs Decorator — 데이터 vs 구조]]`

---

## sessions/ 폴더의 git 관리 (선택)

이 폴더 자체를 git으로 관리하면 학습 흐름을 시간순으로 추적할 수 있습니다.

```bash
cd ~/Desktop/Code/pattern-pair-lab
git init
echo "*.pyc\n__pycache__/\n.venv/\n.DS_Store" > .gitignore
git add README.md methodology/ sessions/README.md
git commit -m "init: pattern-pair-lab with 3 methodologies"
```

이후 매 세션 종료 시 commit:
```bash
git add sessions/01-pair-strategy-vs-decorator/
git commit -m "session 01: Strategy vs Decorator"
```

학습 흐름 자체가 git log로 남습니다.

---

## 누적 통계 (수동 업데이트)

이 섹션은 세션이 늘어날 때마다 수동으로 업데이트:

| 방법론 | 누적 | 마지막 세션 |
|--------|------|------------|
| M1 (pair) | 0 | — |
| M2 (kata) | 0 | — |
| M3 (diff) | 0 | — |
| **합계** | **0** | — |

### 다룬 패턴 쌍 (M1)

- (없음 — 첫 세션을 기다리는 중)

### 다룬 카타 (M2)

- (없음)

### 다룬 force 신호 (M3)

- (없음)
