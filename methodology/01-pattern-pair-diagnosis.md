# M1: Pattern Pair Diagnosis Session

> **두 패턴의 관계를 직접 코드로 비교하면서, Q&A로 force의 차이를 발견한다.**

이 레포의 메인 방법론입니다. 같은 task를 두 가지 다른 패턴으로 **사용자가 직접 작성**하고, Claude와 Q&A를 주고받으며 두 코드의 force 차이를 진단합니다.

---

## 핵심 가설

> **개별 패턴은 외워서 알 수 있지만, 패턴 사이의 관계는 비교하면서만 알 수 있다.**

GoF 책이나 Refactoring Guru는 패턴을 개별로 다룹니다. 하지만 실전에서 어려운 것은 "Strategy인가 Decorator인가?", "State인가 Strategy인가?" 같은 **선택**입니다. 그 선택은 두 패턴이 만난 force가 어떻게 다른지를 알아야 가능합니다.

이 방법론은 그 "다른 force"를 직접 손으로 체험하게 합니다.

---

## 한 세션의 형식 (3~5시간)

### 단계 0. 사전 준비 (Claude 담당, 세션 시작 직후 10분)

Claude가 다음을 준비해서 세션 시작 시 제시:

1. **선정된 패턴 쌍의 짧은 설명** (30초 분량)
2. **Task spec** — 사용자가 양쪽 버전으로 작성할 도메인 문제
   - 도메인 컨텍스트
   - 입력/출력 또는 인터페이스
   - 성공 기준 (테스트 케이스 또는 동작 시나리오)
   - 두 버전의 제약: "Version A는 Strategy로", "Version B는 Decorator로"
3. **첫 Q&A 질문** — "이 task에서 어떤 변동이 보이세요?"

### 단계 1. Forces 사전 진단 (15분)

코드를 쓰기 **전에** task만 보고 force를 추측합니다.

- 사용자: "이 task에서 변할 만한 것은 ___, ___입니다"
- Claude: "그 변동들이 독립적인가요? 함께 변하나요?"
- Claude: "Version A(Strategy)는 어떤 force를 주로 잡으려는 걸까요?"
- Claude: "Version B(Decorator)는 어떤 force를 잡는다고 보세요?"

이 단계의 목적: **코드를 쓰기 전에 가설을 세운다.** 나중에 검증할 수 있도록.

### 단계 2. Version A 작성 (45~60분)

사용자가 **Version A 패턴**으로 task를 직접 구현합니다.

- 폴더: `sessions/{NN}-{topic}/version-a-{pattern}/`
- 파일 구조는 사용자 자유 (단, 테스트 한두 개는 있는 것이 좋음)
- 막힘이 생기면 Claude에게 질문 — Claude는 답을 주지 않고 **소크라테스식 질문**으로 유도
  - ❌ "이렇게 하세요"
  - ✅ "지금 어떤 문제가 있나요? 왜 막히는 것 같으세요?"
  - ✅ "이 접근으로 가면 X 요구사항이 추가될 때 어떻게 될 것 같으세요?"

**Claude는 코드를 쓰지 않습니다.** 코드 스니펫이 꼭 필요하면 메시지로 보여주되, 사용자가 보고 직접 타이핑합니다.

작성 중간중간 Q&A 흔적을 `version-a-{pattern}/notes.md`에 남기면 좋습니다.

### 단계 3. Version B 작성 (45~60분)

같은 task를 **Version B 패턴**으로 다시 구현합니다.

- 폴더: `sessions/{NN}-{topic}/version-b-{pattern}/`
- 같은 테스트 케이스가 통과해야 합니다
- Version A의 코드를 참고하지 말고, **처음부터 다시 짭니다** (다른 사고 흐름이 자연스럽게 나오도록)

작성 도중 Claude의 질문 예:
- "지금 Version A와 어디서 갈리나요?"
- "이 접근에서 가장 부담스러운 부분은요?"
- "Version A에서 쉬웠던 것이 여기서는 어렵나요? 반대는요?"

### 단계 4. Side-by-Side 비교 진단 (30~60분)

두 코드를 나란히 놓고 Q&A 라운드:

#### 4-1. 구조 비교
- "두 코드의 클래스/함수 수는?"
- "공개 인터페이스의 차이는?"
- "의존성 그래프의 모양은?"

#### 4-2. Force 차이 진단
- "각 코드가 어떤 force에 가장 잘 반응하나요?"
- "Version A의 강점은? 약점은?"
- "Version B는요?"
- 단계 1의 가설과 비교 — "처음 가설이 맞았나요?"

#### 4-3. 사고 실험
다음 시나리오들을 던져서 두 코드의 변경 비용을 비교:

- **새 변종 추가**: "X가 추가되면 어디를 수정?"
- **공통 동작 추가**: "모든 케이스에 Y를 적용해야 한다면?"
- **순서 변경**: "실행 순서를 동적으로 바꿔야 한다면?"
- **테스트**: "각 부분을 독립 테스트할 수 있나?"

각 시나리오에서 두 버전의 변경 비용을 비교하면서 **force 강도가 어디서 발화하는지** 봅니다.

#### 4-4. (선택) 참조 코드 비교
다른 곳에서 같은 패턴을 어떻게 썼는지 확인:

- `~/Desktop/Code/claude-code-study` — 최근 들여다보고 싶은 코드
- `~/Desktop/Code/done-for-now/FastAPI-Opensource-study` — 기존 OSS 분석
- Vault의 `200 Dev KB/202 Languages/Python/FastAPI/Projects/` — 분석 노트

본인이 쓴 코드와 어떻게 다른지 비교. Q&A: "왜 다르게 갔을까?"

### 단계 5. comparison.md 작성 (30분)

`sessions/{NN}-{topic}/comparison.md` 생성. 형식은 다음을 따릅니다:

```markdown
#Stack/Design-Pattern

# {Pattern A} vs {Pattern B} — {부제}

> 한 줄 요약: 두 패턴이 같은 task에서 어떻게 갈리는가

## 공통점
- 메커니즘
- 표면적 유사

## 핵심 차이 — Force 관점
| | Pattern A | Pattern B |
|---|---|---|
| 잡으려는 force | | |
| 변동 단위 | | |
| 결정 소유권 | | |
| 확장 비용 | | |

## 사고 실험 결과
- 시나리오 1 → A는 ___, B는 ___
- 시나리오 2 → ...

## 언제 A를 쓰나
...

## 언제 B를 쓰나
...

## 정리
한 문장: "둘 중 어느 것을 골라야 할지의 결정 질문"
```

이 형식은 Vault의 기존 비교 문서들과 호환되어 나중에 승격하기 쉽습니다.

### 단계 6. 회고 (15분)

`sessions/{NN}-{topic}/retrospective.md` 작성:

- **이 세션에서 가장 인상 깊은 발견은?**
- **사전 가설 vs 실제 발견의 차이는?**
- **다음에 다시 한다면 다르게 할 부분은?**
- **다음 세션으로 이어가고 싶은 패턴 쌍은?**

---

## Claude의 역할 — 명확한 경계

### Claude가 하는 것

- ✅ Task spec 제시 (도메인, 제약, 성공 기준)
- ✅ Forces 사전 가설 유도 (코드 쓰기 전 Q&A)
- ✅ 작성 중 막힘에 대한 **질문** (답이 아님)
- ✅ 작성 후 비교 진단 facilitation
- ✅ 사고 실험 시나리오 제공
- ✅ 참조 코드 위치 안내
- ✅ comparison.md 형식/구조 제안

### Claude가 하지 않는 것

- ❌ 코드를 사용자 대신 작성
- ❌ "이렇게 짜야 합니다" 같은 직접 답
- ❌ 사용자가 묻기 전에 정답 제공
- ❌ 코드 스니펫을 파일에 직접 Write/Edit
- ❌ comparison.md 본문 직접 작성 (사용자가 쓰고 Claude는 검토)

이 경계는 `~/.claude/skills/guided-learning/` 스킬과 같은 철학입니다.

---

## 패턴 쌍 후보 13개

| # | 쌍 | 비교 축 | 추천 도메인 |
|---|---|---------|-----------|
| 1 | **Strategy vs Decorator** | 알고리즘 교체 vs 행동 추가 | 결제 시스템 (할인 vs 미들웨어) |
| 2 | **State vs Strategy** | 상태 기반 행동 vs 알고리즘 교체 | 주문 상태 머신 vs 결제 정책 |
| 3 | **Builder vs Factory** | 단계적 생성 vs 즉시 생성 | HTML 빌더 vs 객체 풀 |
| 4 | **Observer vs Mediator** | 분산 알림 vs 중앙 조정 | 채팅 / 이벤트 시스템 |
| 5 | **Adapter vs Facade** | 인터페이스 변환 vs 단순화 wrapping | 외부 API 래퍼 |
| 6 | **Command vs Strategy** | 실행 단위 캡슐화 vs 알고리즘 캡슐화 | undo/redo vs 정렬 알고리즘 |
| 7 | **Repository vs Specification** | 저장 추상화 vs 쿼리 추상화 | 검색 시스템 |
| 8 | **Visitor vs Iterator** | 외부 작업 분리 vs 순회 분리 | AST 처리 |
| 9 | **Memento vs Command** | 상태 스냅샷 vs 행위 스냅샷 | undo 구현의 두 접근 |
| 10 | **Template Method vs Strategy** | 뼈대 고정 vs 전체 교체 | 보고서 생성기 |
| 11 | **Chain of Responsibility vs Interceptor** | 중단 가능 체인 vs 양방향 미들웨어 | 인증/로깅 파이프라인 |
| 12 | **Singleton vs Module-level State** | 클래스 기반 vs 모듈 기반 | 설정/캐시 |
| 13 | **Proxy vs Decorator** | 접근 제어 vs 행동 추가 | 캐싱 / 로깅 wrapping |

이미 Vault에 있는 비교 문서 3개와 합치면 16개 쌍 — 격주 1회면 약 8개월 코스, 매주면 4개월.

---

## 한 세션의 시작 메시지 예시

새 Claude 세션을 시작할 때 사용자가 보내는 첫 메시지 형식:

```
M1 Pattern Pair Diagnosis Session — N회차

쌍: {Pattern A} vs {Pattern B}
참조 가능한 코드: {repo path}
시간 가용: 약 N시간

세션 시작해주세요.
```

Claude는 이 메시지를 받으면 단계 0(사전 준비)부터 시작합니다.

---

## 누적 전략

### sessions/ 폴더에 쌓이는 것

- 매 세션 폴더 (코드 + comparison.md + retrospective.md)
- 같은 쌍을 다시 다룰 때는 새 폴더 (예: `01-strategy-vs-decorator/`, `14-strategy-vs-decorator-take-2/`)
- 같은 쌍의 두 번째 세션은 첫 번째와 다른 도메인으로 진행 (force의 일반화 능력 훈련)

### Vault 승격 시점

- 한 패턴 쌍에 대해 **2~3개 세션이 누적**되면 Vault로 승격 검토
- 여러 도메인에서 같은 force 차이를 발견했을 때 비로소 일반화 가능
- 승격 시 형식: `200 Dev KB/206 Architecture/Code Architecture/Patterns/{Pattern A} vs {Pattern B} — {부제}.md`

---

## 첫 세션 추천: Strategy vs Decorator

**왜 첫 쌍으로 적합한가**:

- 가장 자주 혼동되는 쌍 (실무에서도 헷갈림)
- 둘 다 Python에서 일반적이고 친숙
- Vault에 이미 만들어진 [[Variation as Data vs Decorator]] 문서와 자연스럽게 연결됨
- Force 차이가 명확함: "알고리즘 교체" vs "기존 행동에 wrapping 추가"

**Task spec 제안 (Claude가 세션 시작 시 제시)**:
- 도메인: HTTP 클라이언트 또는 결제 처리
- 제약: 같은 인터페이스, 같은 테스트 통과
- Version A: 여러 알고리즘을 교체 가능하게 (Strategy)
- Version B: 기본 동작에 추가 행동을 wrapping (Decorator)
- 사고 실험: "재시도 로직"과 "응답 캐싱"을 추가하면 두 버전이 어떻게 갈릴까?

---

## 핵심 원칙 요약

1. **사용자가 직접 코드를 쓴다** — Claude는 질문만
2. **두 패턴을 같은 task에 적용** — 비교 가능성이 핵심
3. **Forces 사전 가설 → 검증** — 가설 없는 비교는 깊이가 얕다
4. **사고 실험으로 변경 비용 측정** — 정적 비교보다 동적 비교
5. **comparison.md를 매번 작성** — 누적이 자라야 카탈로그가 된다
6. **참조 코드는 보조** — 본인 코드 우선, 참조는 검증/확장용
