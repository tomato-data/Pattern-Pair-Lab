# M1: Pattern Pair Diagnosis Session

> **안티패턴을 직접 짜서 고통을 먼저 만든 후, 두 패턴이 그 고통을 어떻게 다르게 해소하는지 손으로 비교한다.**

이 레포의 메인 방법론입니다. 워크플로우의 핵심은 **실습이 主, 이론은 從** — 안티패턴 코드 작성으로 출발해 두 패턴을 시퀀스로 적용하면서 force 차이를 체감합니다. Bernstein Ep.9의 *"We don't start with patterns. We arrive here."* 가 학습 과정에 그대로 적용됩니다.

---

## 핵심 가설

> **개별 패턴은 외워서 알 수 있지만, 패턴 사이의 관계는 비교하면서만 알 수 있다.**
> **그리고 Force는 추상 설명이 아니라 손가락 끝의 고통에서 만난다.**

GoF나 Refactoring Guru는 패턴을 개별로 다룹니다. 실전에서 어려운 건 "Strategy인가 Decorator인가?" 같은 **선택**이고, 그 선택은 두 패턴이 **같은 고통을 어떻게 다르게 해소**하는지를 몸으로 알아야 가능합니다.

---

## 7대 원칙

### 1. 실습이 主, 이론은 從
이론 설명은 30초~1분으로 빠르게 훑고 바로 실습. 패턴 적용 후 짧게 보강.

### 2. 안티패턴이 출발점
v3의 결정적 특징. 의도적으로 if/elif 누적·책임 섞기·직접 의존 생성 등으로 **고통을 만들어낸 후** 패턴으로 해소. Force는 이 고통에서 실체를 드러냄.

### 3. Force는 코드에서 만난다
`references/forces-catalog.md` 10개 신호를 **먼저 외우지 않는다**. 안티패턴 작성 중 불편이 느껴지는 순간 이름을 붙임.

### 4. 한 조각마다 Q&A
사용자가 함수/클래스/분기 하나를 추가할 때마다 Claude가 즉시 묻는다. **혼자 45분 짜는 시간 없음.**

### 5. 불편 언어화 후 명명
사용자가 "여기 뭔가 찜찜한데..."라고 말한 **후에야** Claude가 catalog 매핑. 순서가 바뀌지 않음.

### 6. 실시간 문서화
`forces-analysis.md`에 Q&A가 오가는 순간 Claude가 기록.

### 7. 실생활 컨텍스트로 일반화
세션 끝에 사용자가 본 회사/프로젝트의 비슷한 상황을 토론. 도메인을 가로지르는 force 인지.

---

## 한 세션의 형식 (4~5시간)

### 단계 0. 빠른 개념 훑기 (5~10분)

Claude가 메시지로 30초~1분 설명 + 사용자가 `references/pattern-decision-matrix.md`의 해당 쌍 섹션을 빠르게 스캔.

- 다룰 두 패턴의 **30초 정의**
- 두 패턴이 잡는 **주된 Force가 어떻게 다른가**의 한 줄
- "이번 여행의 목적지" 윤곽

> ⚠️ **catalog 10개를 먼저 외우거나 매핑을 요구하지 않음.** 단계 0은 "어디로 향하는지"만 짧게 잡는 것이지 force 진단이 아님. 진단은 단계 1에서 코드로 이뤄짐.

### 단계 1. 안티패턴 실습 (60~90분) ⭐⭐ 메인 1

**v3의 핵심 단계.** 사용자가 의도적으로 안티패턴으로 코드 작성. Claude는 동행 Q&A.

#### 안티패턴의 형태 (쌍에 따라 다름)
- if/elif 분기가 한 함수에 누적
- 책임이 섞인 거대 함수/클래스
- 외부 의존성을 직접 생성
- 옵션이 서브클래스 조합으로 폭발하는 형태

#### 리듬

```
1. 사용자: 안티패턴 코드 한 조각 작성
                ↓
2. Claude: 즉시 질문
   - "지금 이 if 추가하면서 어떤 느낌이?"
   - "한 줄 더 추가하면 어디가 가장 거슬릴 것 같아요?"
   - "이 코드가 6개월 후 요구사항 추가되면 어떻게 될 것 같아요?"
                ↓
3. 사용자: 답변 또는 다음 줄
                ↓
4. [고통 감지 순간] 사용자가 "이거 진짜 못 봐주겠는데..." 표현
                ↓
5. Claude: "그 고통이 catalog #N입니다 (왜냐하면...)"
                ↓
6. forces-analysis.md 실시간 누적 (Claude)
                ↓
7. 다음 조각으로 — 고통이 충분히 쌓일 때까지
```

#### 안티패턴 단계의 종료 조건

사용자가 다음 중 하나를 명시적으로 표현:
- "이 코드 더 이상 못 키우겠다"
- "지금 X 추가하라는 요구가 오면 어디부터 손대야 할지 모르겠다"
- "테스트 한 번 짜기가 너무 힘들다"

이 순간이 단계 2로 넘어갈 신호. **고통 강도 = 단계 2의 학습 밀도.**

#### 폴더
`anti-pattern/`

### 단계 2. 첫 번째 패턴 적용 (60~90분) ⭐⭐ 메인 2

안티패턴 코드를 **첫 번째 패턴**(Pattern A)으로 리팩토링.

#### 리듬

```
1. 사용자: 안티패턴 코드 한 부분을 패턴 적용으로 추출/재구성
                ↓
2. Claude: 즉시 질문
   - "안티패턴에서 느꼈던 어떤 고통이 해소됐나요?"
   - "새로 생긴 비용은요?"
                ↓
3. 사용자: 답변
                ↓
4. Claude: 짧은 이론 보강 (지금 적용한 패턴이 정확히 어떤 Force를 잡는지)
                ↓
5. forces-analysis.md에 해소된 Force, 새 트레이드오프 기록
                ↓
6. 다음 부분으로
```

#### 폴더
`version-a-{patternA}/`

### 단계 3. 두 번째 패턴 적용 (60~90분)

같은 안티패턴(또는 단계 2와 같은 출발점에서 다시)을 **두 번째 패턴**(Pattern B)으로 리팩토링.

Claude의 추가 질문:
- "Pattern A에서 해소됐던 고통이 여기서는 어떻게 다르게 해소되나요?"
- "Pattern A에선 쉬웠던 것이 여기서 어려워졌나요? 반대는요?"
- "같은 사고 실험(예: '새 케이스 추가')에서 두 version이 어떻게 다른가요?"

#### 폴더
`version-b-{patternB}/`

### 단계 4. 실생활 컨텍스트 토론 (20~30분)

사용자가 회사/사이드 프로젝트에서 본 **비슷한 상황** 떠올리기.

- "내 X 프로젝트의 Y 부분에 이 패턴이 도움될 것 같다"
- "이 패턴이 내가 본 Z 상황에서 안 맞았던 이유"
- "다른 도메인에서도 같은 force가 보이는가"

목적: **일반화 능력 훈련**. 한 도메인의 학습이 다른 도메인으로 전이되는 다리.

#### 산출물
`real-world-contexts.md` — Claude가 토론 내용 기록.

### 단계 5. 기록 + 회고 (30~45분)

#### 5-1. comparison.md (Claude 초안 → 사용자 리뷰)

`forces-analysis.md`의 누적 Q&A를 토대로 Claude가 초안:

```markdown
#Stack/Design-Pattern

# {Pattern A} vs {Pattern B} — {부제}

> 한 줄 요약

## 출발점 — 안티패턴이 만든 고통
- 어떤 안티패턴이었나
- 어느 force가 가장 강하게 발화

## 핵심 차이 — Force 관점
| | Pattern A | Pattern B |
|---|---|---|
| 잡으려는 Force | | |
| 변동 단위 | | |
| 결정 소유권 | | |
| 확장 비용 | | |
| Identity 위치 | | |

## 사고 실험 결과
## 언제 A를 쓰나 / 언제 B를 쓰나
## 정리
```

#### 5-2. pattern-arrival-log.md 갱신

각 패턴별 섹션에 한 줄 추가 (Claude 자동):
```markdown
## {Pattern A}
| Session | 도메인 | 발화한 Force | 도착 순간 | comparison.md |
|---------|-------|------------|---------|--------------|
| {NN} | {domain} | {force} | {anti→pattern 전환점} | [link] |
```

#### 5-3. retrospective.md

- 가장 인상 깊은 발견
- 안티패턴 단계의 고통 vs 패턴 적용 후의 차이
- 단계 4 토론에서 떠올린 실생활 사례
- 다음 세션으로 이어갈 질문/패턴 쌍

---

## Claude의 역할 — 명확한 경계

### 하는 것
- Task spec / 안티패턴 시나리오 제시 (단계 0)
- 안티패턴 작성 중 **고통 유발 질문** (단계 1)
- 패턴 적용 중 **해소 추적 질문** (단계 2-3)
- Force 명명 (사용자가 고통/해소를 말한 **후에**)
- `forces-analysis.md`, `real-world-contexts.md` 실시간 누적
- `comparison.md`, `pattern-arrival-log.md` 단계 5에서 작성/갱신
- 답변에 대한 **적극 피드백** (좋은점/보완점/잘못 짚은 점 구분)

### 하지 않는 것
- 코드를 대신 쓰기 (Python은 특히 엄격)
- catalog 10개를 먼저 나열
- 사용자가 고통을 말하기 **전에** "이게 X Force입니다" 꺼내기
- 안티패턴 단계를 건너뛰고 바로 패턴 적용으로 가기
- 혼자 45분 짜라고 방치
- md 저장 없이 세션 진행

---

## 패턴 쌍 후보 — v3 적합도 분류

상세 기준은 [`references/pattern-decision-matrix.md`](../references/pattern-decision-matrix.md) 참조. 요약:

### 그룹 A — v3에 정확히 부합 (7쌍, 메인 코스) ✅
1. Strategy vs Decorator
2. State vs Strategy
6. Command vs Strategy
9. Memento vs Command
10. Template Method vs Strategy
11. CoR vs Interceptor
13. Proxy vs Decorator

### 그룹 B — v3 가능, 안티패턴 정의 까다로움 (3쌍) ⚠️
3. Builder vs Factory / 4. Observer vs Mediator / 7. Repository vs Specification

### 그룹 C — v3 부적합, M3로 처리 (3쌍) ❌
5. Adapter vs Facade / 8. Visitor vs Iterator / 12. Singleton vs Module-level State

---

## 한 세션의 시작 메시지

```
M1 Pattern Pair Diagnosis Session — N회차
쌍: {Pattern A} vs {Pattern B}
언어: {Python | Go | TS | ...}
시간 가용: 약 N시간
```

Claude는 단계 0(5분 개념 훑기)부터 시작 → 단계 1(안티패턴 실습)로 빠르게 진입.

---

## 첫 세션 추천

**Strategy vs Decorator**, 도메인 **HTTP 클라이언트** (basic + retry).

- 그룹 A 1순위
- Bernstein Ep.1, 4가 직접 다룬 쌍
- 안티패턴이 명료: `if mode == ...` 안에 retry 로직까지 다 박힌 거대 함수

기능 2개로 시작 → 단계 4 토론에서 logging/caching/auth 추가 시 어떻게 갈리는지 사고 실험.

---

## 누적 전략 — 3축

### 축 1. 쌍 누적 (폭)
그룹 A 7쌍을 격주로 → 약 3~4개월. 매 세션 `comparison.md` 1편.

### 축 2. 같은 쌍 재방문 (다른 도메인, 깊이)
2~3개월 후 같은 쌍을 **다른 도메인**으로 다시.
- 폴더 명명: `01-pair-strategy-vs-decorator/`, `14-pair-strategy-vs-decorator-take-2/`
- 같은 force가 여러 도메인에서 같은 결로 드러나는 것을 확인 → 일반화 능력

### 축 3. 도메인 회귀 (하나의 도메인을 시간차로 진화) ⭐ v3 신규
checkout-engine 방식의 부분 재현. 한 도메인을 여러 세션에 걸쳐 점진 진화.
- 세션 1: 두 version 작성 (basic + retry)
- 세션 5 (재방문): caching 기능 추가 — 두 version에 어떻게 추가되나?
- 세션 N: 사고 실험이 **실제 추가**로 전환
- 폴더 명명: `domains/{domain-name}-evolution/session-NN-{topic}.md`

### 산출물 누적
- `sessions/{NN}-pair-{topic}/comparison.md` — 매 세션
- `references/pattern-arrival-log.md` — 패턴별 도착 사례 (Claude가 매 세션 갱신)
- `learnings/{NN}-pair-{topic}.md` — 크로스커팅 교훈

### Vault 승격
- 같은 쌍에 2~3개 세션 누적 + `pattern-arrival-log.md`에 3+ 사례 → 승격 검토
- 승격 위치: `200 Dev KB/206 Architecture/Code Architecture/Patterns/`

---

## 권장 페이스 (12개월 코스)

| 구간 | 활동 | 시간 |
|------|-----|------|
| 0~3개월 | 그룹 A 7쌍 1회씩 (격주) | 28~35h |
| 3~6개월 | 그룹 B 3쌍 + 그룹 A 재방문 (다른 도메인) | 25~30h |
| 6~9개월 | 도메인 회귀 모드 시작 (1~2개 도메인) | 15~20h |
| 9~12개월 | 회고 + Vault 승격 + M2 카타 | 10~15h |

---

## 핵심 원칙 요약

1. **실습이 主, 이론은 從**
2. **안티패턴 → 패턴 A → 패턴 B** 시퀀스
3. **Force는 코드의 고통에서**
4. **조각마다 Q&A** — 혼자 짜는 시간 없음
5. **고통/해소 언어화 → catalog 매핑** 순서
6. **실시간 문서화** Claude 책임
7. **실생활 컨텍스트** 토론으로 일반화
8. **3축 누적** — 쌍, 재방문, 도메인 회귀

---

## Changelog

- **v3.0** (2026-04-19) — 안티패턴 출발 + 실습 중심으로 재정의. 5단계 구조. 그룹 A/B/C 분류 도입. 도메인 회귀 모드 신규 도입. `pattern-arrival-log.md` 신규 산출물.
- **v2.0** (2026-04-19) — 코드 동행 진단(Interleaved Co-diagnosis). 단계 1을 2~3분 가벼운 사전 감으로 축소, 단계 2-3에서 실시간 Q&A 리듬. **v3에서 안티패턴 출발 단계가 추가되며 흡수**.
- **v1.0** (2026-04-12) — 초기 버전. 단계 1에서 Forces 사전 진단을 15분간 추상 대화로 진행. Session 01에서 한계 확인.
