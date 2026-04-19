# references/

> **pattern-pair-lab에서 체화하려는 "Force 인지 능력"의 원천 소스와, 세션에서 실제로 참조하는 실전 도구들.**

---

## 원천 소스

**David Scott Bernstein — *The Passionate Programmer* (YouTube 시리즈)**

- Obsidian 경로: `600 Content Observatory/604 YouTube/개발/The Passionate Programmer/`
- 현재 에피소드: 14편 (시즌 1: 9편 / 시즌 2: 5편, 2026-04-19 기준)
- **업로드가 계속 진행 중**이므로 이 폴더는 **지속 업데이트 대상**입니다

### 이 시리즈가 이 프로젝트의 원천인 이유

`checkout-engine` 9 Phase 체화 이후, Force 인지 능력을 별도 시간 블록에 훈련해야 한다는 결론이 나왔습니다. Bernstein의 시리즈가 그 훈련의 **이론적 뼈대**입니다:

- 시즌 1 (Ep.1-9): Pattern-Oriented Design — Forces → Seam → Factory → Decorator → CoR → OCP → Emergent Design
- 시즌 2 (Ep.10-…): Senior Software Design with AI — Factory as Belief Layer, Testability as Smell Detector, CVA, 구조 인식

이 레포의 방법론(M1/M2/M3)은 전부 이 시리즈의 개념을 **손으로 체감**하기 위한 장치입니다.

---

## 이 폴더의 구성

| 파일 | 목적 | 언제 읽는가 |
|------|------|-----------|
| [forces-catalog.md](forces-catalog.md) | Force 신호 카탈로그 + 각 Force가 요구하는 Attractor 패턴 | 매 세션 **단계 1 Forces 사전 진단** 직전 |
| [pattern-decision-matrix.md](pattern-decision-matrix.md) | 자주 혼동되는 패턴 쌍별 선택 기준 | M1 쌍 선정 시, M1 단계 4-2 Force 차이 진단 |
| [cva-toolkit.md](cva-toolkit.md) | CVA(Commonality Variability Analysis) 질문 세트 + 3-Lens | 매 세션 단계 1-2 (추상화 발견 단계) |
| [two-golden-rules.md](two-golden-rules.md) | Factory의 두 황금률 — "Qualify vs Act" 분리의 북극성 | 코드 작성 중 "어디에 이 결정을 둬야 하지?"라는 질문이 나올 때 |
| [emergent-design-playbook.md](emergent-design-playbook.md) | 패턴을 "도착시키는" 4단계 실전 플레이북 | M1 version-a/b 작성 시, M2 리팩토링 시 |
| [episode-index.md](episode-index.md) | 14개 에피소드 한 줄 요약 + Obsidian 경로 + 갱신 이력 | 새 에피소드가 올라왔을 때, 원본 재확인 필요 시 |

---

## 업데이트 절차 (신규 에피소드 대응)

Bernstein이 새 영상을 올리고 Obsidian에 정리가 끝났다면:

### 1. 인덱스 갱신 — 항상 먼저

`episode-index.md`에 신규 에피소드 한 줄 요약을 추가하고 "갱신 이력" 섹션에 날짜를 기록합니다.

### 2. 기존 실전 문서 영향 평가 — Claude가 사용자에게 질문

신규 에피소드가 아래 중 하나에 해당하는지 판단:

- **새 Force 신호를 소개** → `forces-catalog.md` 업데이트
- **새 패턴 쌍 구분 기준을 제공** → `pattern-decision-matrix.md` 업데이트
- **CVA/3-Lens를 확장** → `cva-toolkit.md` 업데이트
- **Factory/결정-행위 분리를 확장** → `two-golden-rules.md` 업데이트
- **창발 과정의 새 단계를 제시** → `emergent-design-playbook.md` 업데이트
- **위에 해당 없음** → 인덱스만 추가하고 종료

### 3. 세션 회고에 "신규 에피소드로 뒤바뀐 판단" 기록

신규 에피소드가 **과거 세션의 판단을 뒤집는** 경우 (예: Ep.15에서 CoR의 정의가 재정립되어 기존 03-pair-decorator-vs-cor의 comparison.md 결론이 달라짐), `sessions/{NN}/retrospective.md`에 각주로 남기고 `learnings/README.md`의 "승격 검토" 상태를 재평가합니다.

---

## 이 폴더의 비-목적

- **Obsidian 원본 대체가 아님** — 원본은 더 풍부하고 Q&A/상호 링크가 살아있습니다. 깊이 읽고 싶을 땐 Obsidian으로 가세요.
- **패턴 카탈로그가 아님** — GoF 책이 이미 있습니다. 여기는 **Force → Attractor** 매핑과 **패턴 쌍의 차이**에 초점.
- **코드 복붙용이 아님** — 에피소드의 코드 예시는 Obsidian에 있고, 여기는 **판단 기준**만 압축했습니다.

---

## Claude에게 — 세션 운영 시 이 폴더 사용법

- 매 세션 시작 직후(단계 0~1) **반드시 `forces-catalog.md`를 열어 현재 세션의 Force 가설을 수립**합니다
- M1 쌍을 선정할 때는 `pattern-decision-matrix.md`에서 혼동 축이 선명한 쌍을 우선 추천
- 사용자가 "패턴이 뭐로 가야 하죠?"라고 물으면 → 먼저 `forces-catalog.md`로 환원해 **Force를 먼저 식별**하게 유도
- 사용자가 구조 추출에 막히면 → `cva-toolkit.md`의 3-Lens 질문으로 환원
- 창발 단계에서 "언제 패턴을 올릴지" 막히면 → `emergent-design-playbook.md`의 Step 3 ("30초짜리 핵심 동작")을 상기

---

## 상호 참조

- [[CLAUDE.md]] — 이 레포의 협업 방식과 세션 시작 규칙
- [[../methodology/]] — M1/M2/M3 방법론 상세
- [[../sessions/]] — 실제 세션 기록
- [[../learnings/]] — 세션별 크로스커팅 학습 기록

---

**Last updated**: 2026-04-19 (Ep.14까지 반영)
