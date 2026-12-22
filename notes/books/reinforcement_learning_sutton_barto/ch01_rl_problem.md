---
id: "book-rl-sutton-ch01"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 1"
title: "Ch. 1 강화학습 문제 정의 (The Reinforcement Learning Problem: Policy · Reward · Value · Model)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["RL", "Policy", "Reward", "Value Function", "Model", "Exploration-Exploitation", "TD", "Credit Assignment"]
summary: "환경과의 폐루프(Closed-Loop) 상호작용을 통해 누적 보상을 최대화하는 강화학습(RL)의 문제 구조, 4대 구성요소(Policy, Reward, Value Function, Model), 틱택토(Tic-Tac-Toe) TD 백업 예제, 그리고 3대 역사적 계보를 정립한다."
relations: []
---

## 1. 챕터 핵심 요약
> 강화학습(Reinforcement Learning, RL)은 외부 교사의 정답 레이블 없이 **환경(Environment)과의 직접적 상호작용**을 통해 장기 누적 보상(Reward)을 최대화하는 의사결정 문제이자 해법 체계이다. 이 챕터는 RL을 지도학습(Supervised Learning)·비지도학습(Unsupervised Learning)·진화적 방법(Evolutionary Methods)과 명확히 구분하고, 에이전트의 4대 핵심 구성요소인 **정책(Policy), 보상 신호(Reward Signal), 가치 함수(Value Function), 환경 모델(Model)**을 정의한다. 나아가 틱택토(Tic-Tac-Toe) 예제를 통해 **시간차(Temporal-Difference, TD) 가치 백업(Backup)**의 직관적 수식을 최초 도입하며, 이후 Ch. 2~6의 밴딧·MDP·DP·MC·TD 이론으로 확장되는 수학적 토대를 놓는다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="강화학습 문제 정의 및 4대 구성요소 폐루프 블록다이어그램">
    <defs>
      <marker id="arrow-ch01-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch01-val" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-ch01-mod" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
    </defs>

    <!-- Agent container -->
    <rect x="28" y="24" width="520" height="272" rx="14" fill="#f8fafc" stroke="#475569" stroke-width="2" stroke-dasharray="6,4"/>
    <text x="48" y="48" font-size="14" font-weight="700" fill="#1e293b">Agent (Goal-Directed Learner)</text>

    <!-- Policy Box -->
    <rect x="330" y="72" width="190" height="72" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="425" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">1. Policy (π)</text>
    <text x="425" y="122" text-anchor="middle" font-size="12" fill="#1e40af">State → Action Mapping</text>

    <!-- Value Function Box -->
    <rect x="54" y="72" width="210" height="72" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="159" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="#065f46">3. Value Function (V / Q)</text>
    <text x="159" y="122" text-anchor="middle" font-size="12" fill="#047857">Long-Term Expected Return</text>

    <!-- Model Box (Optional) -->
    <rect x="54" y="196" width="210" height="76" rx="10" fill="#fefce8" stroke="#ca8a04" stroke-width="2" stroke-dasharray="5,3"/>
    <text x="159" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#854d0e">4. Model (Optional)</text>
    <text x="159" y="242" text-anchor="middle" font-size="11.5" fill="#a16207">Predicts (s', r) | (s, a)</text>
    <text x="159" y="259" text-anchor="middle" font-size="11" fill="#a16207">Model-Based Planning</text>

    <!-- Exploration-Exploitation Trade-off Badge -->
    <rect x="330" y="196" width="190" height="76" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="1.8"/>
    <text x="425" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#9d174d">Exploration vs Exploitation</text>
    <text x="425" y="242" text-anchor="middle" font-size="11.5" fill="#be185d">Greedy (Exploit) vs</text>
    <text x="425" y="259" text-anchor="middle" font-size="11.5" fill="#be185d">Random / Trial (Explore)</text>

    <!-- Environment Box -->
    <rect x="630" y="102" width="202" height="116" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2.2"/>
    <text x="731" y="138" text-anchor="middle" font-size="15" font-weight="700" fill="#9a3412">Environment</text>
    <text x="731" y="162" text-anchor="middle" font-size="12" fill="#c2410c">Dynamics &amp; Uncertainty</text>
    <text x="731" y="182" text-anchor="middle" font-size="11.5" fill="#c2410c">2. Reward Signal R_t (Goal)</text>
    <text x="731" y="200" text-anchor="middle" font-size="11.5" fill="#c2410c">Next State S_{t+1}</text>

    <!-- Action arrow: Policy -> Environment -->
    <path d="M 520 108 L 626 108 L 626 128 L 630 128" fill="none" stroke="#1e293b" stroke-width="2.2" marker-end="url(#arrow-ch01-main)"/>
    <text x="586" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e293b">Action A_t</text>

    <!-- State & Reward feedback arrow: Environment -> Agent (Value + Policy) -->
    <path d="M 731 218 L 731 304 L 159 304 L 159 275" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch01-main)"/>
    <path d="M 731 218 L 731 304 L 16 304 L 16 108 L 50 108" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch01-main)"/>
    <text x="585" y="296" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">Next State S_{t+1}, Immediate Reward R_{t+1}</text>

    <!-- Value -> Policy arrow -->
    <line x1="264" y1="108" x2="326" y2="108" stroke="#059669" stroke-width="2" marker-end="url(#arrow-ch01-val)"/>
    <text x="295" y="98" text-anchor="middle" font-size="11" font-weight="600" fill="#065f46">Backup</text>

    <!-- Model -> Value arrow (Planning) -->
    <line x1="159" y1="196" x2="159" y2="148" stroke="#2563eb" stroke-width="1.8" stroke-dasharray="4,2" marker-end="url(#arrow-ch01-mod)"/>
    <text x="200" y="176" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">Planning</text>

    <!-- Exploration <-> Policy -->
    <line x1="425" y1="196" x2="425" y2="148" stroke="#db2777" stroke-width="1.8" marker-end="url(#arrow-ch01-main)"/>
    <text x="467" y="176" text-anchor="middle" font-size="11" font-weight="600" fill="#9d174d">Action Rule</text>
  </svg>
  <p class="diagram-caption">그림 1. 강화학습의 폐루프 상호작용 구조와 4대 핵심 구성요소(Policy, Reward, Value Function, Model)</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 강화학습은 제3의 머신러닝 패러다임인가?
고전적 머신러닝은 흔히 지도학습(Supervised Learning)과 비지도학습(Unsupervised Learning)으로 양분되지만, Sutton & Barto는 **강화학습(RL)**이 두 패러다임으로 환원될 수 없는 고유한 세 가지 특징을 갖는다고 정의한다.

1. **본질적 폐루프(Closed-Loop) 상호작용**: 에이전트가 선택한 행동 $A_t$가 환경의 다음 상태 $S_{t+1}$에 직접 영향을 미치므로, 학습 데이터의 분포가 고정(i.i.d.)되어 있지 않고 에이전트 자신의 정책에 종속된다.
2. **지시적(Instructive) 피드백이 아닌 평가적(Evaluative) 피드백**: 지도학습처럼 "이 상태에서 정답 행동은 $a^*$이다"라고 알려주는 외부 교사가 없으며, 직접 시도(Trial-and-Error)한 행동이 얼마나 좋았는지를 나타내는 스칼라 보상 $R_t$만 주어진다.
3. **지연된 결과(Delayed Consequences)와 신용 할당 문제(Credit Assignment Problem)**: 현재의 행동이 즉각적 보상뿐 아니라 이후의 상태 전이와 미래의 모든 누적 보상에 연쇄적으로 영향을 미친다. 수십 스텝 뒤의 승패에 대해 어떤 과거 행동이 기여했는지 분배하는 문제가 Minsky(1961)가 지적한 **신용 할당 문제**이다.

| 학습 패러다임 | 피드백 형태 | 데이터 분포 | 핵심 목표 | 탐험-활용 딜레마 |
| :--- | :--- | :--- | :--- | :--- |
| 지도학습 (Supervised Learning) | 정답 레이블 (Instructive) | 고정된 훈련 데이터셋 (i.i.d.) | 미지 입력에 대한 일반화(Generalization) | 없음 |
| 비지도학습 (Unsupervised Learning) | 레이블 없음 | 고정된 비레이블 데이터셋 | 숨겨진 구조·잠재 표현 발견 | 없음 |
| 진화적 방법 (Evolutionary Methods) | 정책 전체의 생애 총보상 | 정책 공간(Policy Space) 직접 탐색 | 정책 파라미터의 전역 탐색 | 개체군 변이로 간접 처리 |
| **강화학습 (Reinforcement Learning)** | **스칼라 보상 신호 (Evaluative)** | **정책에 의해 생성되는 폐루프 궤적** | **장기 누적 보상 최대화** | **핵심 과제 (필수)** |

### 3.2 에이전트와 환경의 추상적 경계
로보틱스·제어 관점에서 중요한 점은 **에이전트(Agent)**와 **환경(Environment)**의 경계가 반드시 물리적 로봇의 외피(Skin)와 일치하지 않는다는 것이다.
- 예: 이동 로봇의 **배터리 잔량**, Phil의 **배고픔 정도와 기억**은 물리적으로는 로봇/인간 내부에 있지만, 의사결정 에이전트가 임의로 조작할 수 없고 행동을 통해서만 간접적으로 변화시킬 수 있으므로 모두 **환경의 상태**에 포함된다.
- 즉, 에이전트가 직접 제어할 수 없는 모든 동역학(센서, 액추에이터 물리 특성, 보상 생성 메커니즘 포함)은 환경에 속한다.

### 3.3 주요 기호 및 구성요소 요약

| 구성요소 / 기호 | 영문 명칭 | 수학적 형태 (Ch. 1~3 연계) | 물리적·직관적 역할 |
| :--- | :--- | :--- | :--- |
| $\pi$ | Policy (정책) | $s \mapsto a$ 또는 $\pi(a \mid s)$ | 상태에 따른 행동 결정 규칙 (에이전트 행동의 핵심) |
| $R_t$ | Reward Signal (보상) | $R_t \in \mathbb{R}$ | 매 시점의 즉각적 선악·목표 정의 (1차적 신호) |
| $V(s)$ | Value Function (가치 함수) | $s \mapsto \mathbb{E}[\text{장기 누적 보상} \mid s]$ | 미래 상태까지 고려한 장기적 바람직함 (2차적 예측량) |
| $\text{Model}$ | Environment Model (모델) | $(s, a) \mapsto (s', r)$ 예측 | 환경의 거동을 모사하여 실제 경험 전 계획(Planning) 수행 |
| $\alpha$ | Step-size Parameter (스텝 크기) | $\alpha \in (0, 1]$ | 새 추정치와 기존 추정치 간의 학습률 조절 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 4대 핵심 구성요소 간의 인과 및 계층 구조
Ch. 1에서 가장 강조하는 통찰은 **보상(Reward)과 가치(Value)의 비대칭적 역할**이다.
- **보상은 1차적(Primary)**이다: 보상이 없다면 가치도 정의될 수 없으며, 가치를 추정하는 유일한 목적은 더 많은 장기 보상을 얻는 것이다.
- **가치는 2차적(Secondary)이지만 의사결정의 중심**이다: 즉각적 보상이 낮은 상태라도 높은 보상을 주는 후속 상태로 이어진다면 가치가 높다. 따라서 에이전트는 즉각적 보상이 아니라 **가치가 가장 높은 상태**를 유도하는 행동을 선택한다.
- **추정 난이도의 차이**: 보상은 환경이 매 스텝 직접 제공하지만, 가치는 에이전트가 평생에 걸친 상호작용 궤적으로부터 끊임없이 **추정하고 재추정(Estimate and Re-estimate)**해야 한다.

또한 **모델(Model)**의 유무에 따라 해법은 두 축으로 나뉜다.
- **모델 기반(Model-Based) 방법**: 환경 모델을 이용해 실제 행동을 수행하기 전에 미래를 시뮬레이션하는 **계획(Planning)**을 수행한다(예: Ch. 4 동적 계획법).
- **모델 프리(Model-Free) 방법**: 환경 모델 없이 시행착오(Trial-and-Error) 경험만으로 가치나 정책을 직접 학습한다(예: Ch. 5 MC, Ch. 6 TD).

### 4.2 틱택토(Tic-Tac-Toe) 예제를 통한 시간차(TD) 가치 백업 유도
Sutton & Barto는 Ch. 1.5에서 완벽한 상대가 아닌 **불완전한 상대(Imperfect Opponent)**를 상대로 승리 확률을 최대화하는 틱택토 에이전트를 통해 RL의 핵심 메커니즘을 수식으로 처음 제시한다.

#### Step 1. 상태 가치의 정의와 경계 조건(Boundary Conditions)
우리(X)가 마주할 수 있는 모든 $3 \times 3$ 보드 배치 $s \in \mathcal{S}$에 대해 테이블 $V(s)$를 만들고, 이를 **"현재 상태 $s$에서 시작하여 우리가 승리할 추정 확률"**로 정의한다.

$$V(s) = \begin{cases} 1, & s \in \mathcal{S}_{\text{win}} \text{ (X가 3목 완성)} \\ 0, & s \in \mathcal{S}_{\text{loss}} \cup \mathcal{S}_{\text{draw}} \text{ (O가 3목 또는 무승부)} \\ 0.5, & \text{그 외 모든 비종료 상태의 초기값} \end{cases}$$

여기서 고전 게임이론의 미니맥스(Minimax)는 상대가 항상 최선으로 둔다고 가정하므로, 상대의 실수를 이용해 승률을 높일 수 있는 상태를 회피해 버린다. 반면 RL 에이전트는 상대의 정책 모델을 사전에 알지 못한 채(Model-Free with respect to opponent) 상호작용을 통해 실제 승률 $V(s)$를 추정한다.

#### Step 2. 행동 선택 규칙 (탐험-활용 트레이드오프)
현재 보드 상태 $s$에서 빈 칸에 X를 두어 도달 가능한 다음 상태 집합을 $\mathcal{N}(s)$라 하자. 에이전트는 대부분의 경우 **탐욕적 행동(Greedy Move)**을 선택하고, 가끔 확률적으로 **탐험적 행동(Exploratory Move)**을 선택한다.

$$s_{\text{greedy}}' = \arg\max_{s' \in \mathcal{N}(s)} V(s')$$

- **활용(Exploitation)**: 현재 가치 추정치가 가장 높은 $s_{\text{greedy}}'$를 선택하여 즉각적 승률을 높인다.
- **탐험(Exploration)**: 현재 최선으로 보이지 않는 다른 수를 무작위로 시도하여, 아직 제대로 평가되지 않은 상태들을 경험한다.

#### Step 3. 시간차(Temporal-Difference) 가치 백업(Backup) 유도
에이전트가 탐욕적 행동(Greedy Move)을 수행하여 직전 상태 $s$에서 다음 상태 $s'$로 전이했다고 하자(상대의 응수까지 포함한 다음 우리 차례의 상태 또는 행동 직후의 상태).
- $s'$는 시간적으로 $s$보다 **더 미래의 상태**이므로 게임 종료(참값 $1$ 또는 $0$)에 한 걸음 더 가깝다. 따라서 $V(s')$는 $V(s)$보다 더 정확한 승률 추정치로 간주할 수 있다.
- 이에 따라 기존 추정치 $V(s)$를 새로운 목표치 $V(s')$ 방향으로 스텝 크기 $\alpha \in (0, 1]$만큼 이동시킨다.

$$V(s) \leftarrow V(s) + \alpha \left[ V(s') - V(s) \right]$$

#### Step 4. 대수적 변형 및 물리적 해석
위 식을 $V(s)$와 $V(s')$에 대해 정리하면 볼록 결합(Convex Combination) 형태가 드러난다.

$$V(s) \leftarrow (1 - \alpha) V(s) + \alpha V(s')$$

- **기호 및 차원**: $V(s), V(s') \in [0, 1]$은 무차원 확률 추정치이며, $\delta = V(s') - V(s)$는 서로 다른 두 시점의 추정치 차이인 **시간차 오차(Temporal-Difference Error)**이다. $\alpha \in (0, 1]$은 학습률(Step-Size Parameter)이다.
- **특수 경우 / 극한 검증**:
  1. $\alpha \to 0$: $V(s)$가 전혀 갱신되지 않는다(학습 정지).
  2. $\alpha = 1$: $V(s) \leftarrow V(s')$가 되어 직전 추정치를 완전히 버리고 단일 샘플 $V(s')$로 덮어쓴다(상대가 확률적이면 진동 발생).
  3. $\alpha$를 시간에 따라 적절히 감소시킬 때(Ch. 2의 Robbins–Monro 조건): 고정된 상대에 대해 $V(s)$는 최적 플레이 하의 참 승리 확률로 수렴한다.
  4. $\alpha$를 상수(작은 양수)로 유지할 때: 상대의 전략이 서서히 변하는 **비정상(Nonstationary) 환경**에도 지속적으로 적응한다.
- **핵심 규칙 (탐험적 이동에서의 업데이트 배제)**: 그림 1.1에서 탐험적 수(Exploratory Move)를 두어 도달한 상태의 가치는 직전 상태 $s$로 백업하지 않는다. 이는 우리가 배우고자 하는 대상이 "탐험을 포함한 정책의 가치"가 아니라 **"최적(탐욕) 정책의 가치"**이기 때문이다(Ch. 6 Q-Learning의 Off-Policy 원리의 맹아).

### 4.3 가치 함수 기반 RL vs 진화적 방법(Evolutionary Methods) vs 정책 경사(Policy Gradient)
- **진화적 방법(GA, Simulated Annealing 등)**: 정책 $\pi$를 고정하고 수십 판을 둔 뒤 최종 승률이라는 스칼라 점수 하나만으로 정책을 평가한다. 게임 도중 어떤 상태 $s$를 거쳤고 어떤 결정적 수가 승패를 갈랐는지(세부 궤적 정보)를 완전히 무시하므로 샘플 효율이 급격히 떨어진다.
- **가치 함수 기반 RL**: 매 스텝의 상태 전이마다 개별 상태의 가치 $V(s)$를 갱신하여 궤적 내부의 구조를 활용한다.
- **정책 경사(Policy Gradient) 방법**: 가치 함수를 명시적으로 쓰지 않더라도, 상호작용 중 얻은 궤적 정보로 정책 파라미터 $\theta$의 성능 기울기를 추정해 온라인으로 갱신하므로 RL 범주에 포함된다.

### 4.4 강화학습의 3대 역사적 계보
1. **최적 제어와 동적 계획법(Optimal Control & DP)**: Richard Bellman(1957)의 벨만 방정식(Bellman Equation)과 MDP, Ronald Howard(1960)의 정책 반복(Policy Iteration). 완벽한 환경 모델을 전제로 하는 오프라인 계산이었으며 차원의 저주(Curse of Dimensionality)를 겪었다.
2. **시행착오 학습(Trial-and-Error Learning)**: Edward Thorndike(1911)의 효과의 법칙(Law of Effect), Marvin Minsky(1961)의 신용 할당 문제, Donald Michie의 MENACE(1961)·BOXES(1968), Harry Klopf(1972)의 쾌락주의적(Hedonic) 적응 이론.
3. **시간차 학습(Temporal-Difference Learning)**: 동물 심리학의 2차 강화물(Secondary Reinforcer)에서 출발하여 Arthur Samuel(1959)의 체커 프로그램, Ian Witten(1977)의 최초 TD(0), Barto-Sutton-Anderson(1983)의 Actor-Critic, Sutton(1988)의 $\text{TD}(\lambda)$, 그리고 **Chris Watkins(1989)의 Q-Learning**에서 세 계보가 완전 통합되었다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 틱택토에서 탐험적 수(Exploratory Move)에 대해서도 가치 백업 $V(s) \leftarrow V(s) + \alpha[V(s') - V(s)]$를 수행하면 어떻게 되는가? (Exercise 1.4)**
> - *생각해볼 점*: 탐험적 수를 둔 직후에도 $V(s)$를 갱신할 때와 갱신하지 않을 때, $V(s)$가 수렴하는 두 확률 집합은 수학적으로 무엇을 의미하는가? 만약 실제 대전 중에도 탐험을 계속 수행한다면 어느 쪽이 더 유리할 수 있는가?
> - *핵심 힌트 및 해설*: 탐험적 이동을 백업에서 제외하면 $V(s)$는 **탐욕적(최적) 정책을 따랐을 때의 승률**(Off-Policy, 최적 가치 $v_*$에 대응)로 수렴한다. 반면 탐험적 이동까지 모두 백업하면 $V(s)$는 **현재의 탐험적 정책($\varepsilon$-greedy)을 따랐을 때의 승률**(On-Policy, $v_\pi$에 대응)로 수렴한다. 만약 에이전트가 실전에서도 계속 탐험을 한다면, 탐험 중 실수할 위험이 큰 "낭떠러지 상태"를 피하는 On-Policy 가치가 실제 승률을 더 높일 수 있다(Ch. 6 Cliff Walking 예제의 SARSA vs Q-Learning으로 직결된다).

> **고민 2. 틱택토 에이전트가 무작위 상대 대신 자기 자신과 대국(Self-Play)하면 어떤 정책을 학습하는가? (Exercise 1.1)**
> - *생각해볼 점*: 상대가 고정되어 있지 않고 나 자신과 함께 실시간으로 개선된다면, 환경의 정상성(Stationarity) 가정은 어떻게 변하는가?
> - *핵심 힌트 및 해설*: 자기 대국(Self-Play)에서는 상대의 정책이 계속 강해지므로 환경이 **비정상(Nonstationary)**이 된다. 초기에는 약한 상대(초기 자신)를 이기는 수를 배우다가, 점차 서로의 허점을 공략하며 틱택토의 게임이론적 균형(무승부로 귀결되는 방어적 최적 전략)에 근접한다. 다만 무승부를 패배와 동일하게 $0$으로 취급하면 양측 모두 가치가 $0$으로 붕괴할 수 있으므로, 무승부와 패배의 보상 구분이나 적절한 탐색이 중요하다.

> **고민 3. 보드의 회전·대칭성(Symmetry)을 이용해 상태를 묶으면 항상 유리한가? (Exercise 1.2)**
> - *생각해볼 점*: 상태 공간 크기를 줄여 학습 속도를 높이는 대칭성 축약이 **상대가 대칭적이지 않을 때** 어떤 문제를 일으키는가?
> - *핵심 힌트 및 해설*: 게임 규칙 자체는 8배 대칭(회전 4종 × 반사 2종)을 갖지만, **불완전한 상대가 특정 방향(예: 왼쪽 위 모서리)에 편향된 실수를 한다면**, 기하학적으로 대칭인 두 상태의 실제 승리 확률 $V(s_1)$과 $V(s_2)$는 서로 다르다. 이 경우 대칭 상태를 강제로 병합하면 상대의 비대칭적 약점을 공략할 수 없게 된다(상태 표현의 Markov 성질 파괴).

> **고민 4. "최적화(Optimization)는 최적성(Optimality)과 같지 않다"는 저자의 경고는 무엇을 의미하는가?**
> - *생각해볼 점*: RL 에이전트의 목표가 누적 보상 최대화라면, 반드시 전역 최적해(Global Optimum)에 도달해야만 RL인가?
> - *핵심 힌트 및 해설*: Ch. 1.4에서 Sutton & Barto는 실제 복잡한 환경(예: $10^{20}$ 상태의 백개먼, 연속 제어 로보틱스)에서는 전역 최적 정책에 도달하는 것이 불가능하거나 비효율적임을 강조한다. RL의 본질은 최적해의 정적 도달이 아니라, **제한된 계산 자원과 불확실성 하에서 상호작용을 통해 보상을 지속적으로 증가시키는 과정(Online Improvement)** 그 자체에 있다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 2 (Multi-arm Bandits)**: Ch. 1에서 제기한 **탐험-활용 딜레마**를 상태 전이가 없는 비연관(Nonassociative) 설정으로 격리하여 수학적으로 분석한다.
- **Ch. 3 (Finite MDPs)**: 정책 $\pi$, 보상 $R_t$, 가치 함수 $v_\pi(s)$, 환경 모델 $p(s', r \mid s, a)$를 엄밀한 확률 과정과 벨만 방정식으로 정식화한다.
- **Ch. 6 (TD Learning)**: 틱택토의 직관적 갱신식 $V(s) \leftarrow V(s) + \alpha[V(s') - V(s)]$가 보상이 매 스텝 주어지고 할인율 $\gamma$가 도입된 일반적 $\text{TD}(0)$ 및 Q-Learning으로 일반화된다.
- **현대 심층 RL 및 로보틱스**: Tesauro의 TD-Gammon($10^{20}$ 상태 + 신경망 일반화)은 현대 Deep RL(DQN, PPO, SAC, AlphaGo/MuZero의 Self-Play + Planning)의 직접적 원형이며, 모델 기반(Model-Based) vs 모델 프리(Model-Free) 스펙트럼은 현대 로보틱스의 MPC+RL 결합(TD-MPC, Dreamer)으로 이어진다.

## 7. 핵심 정리 체크리스트
- [ ] 강화학습을 지도학습·비지도학습·진화적 방법과 구분 짓는 3가지 핵심 특성(폐루프, 평가적 피드백, 지연된 보상)을 설명할 수 있다.
- [ ] 에이전트의 4대 구성요소(Policy, Reward, Value Function, Model) 각각의 역할과 보상(1차) vs 가치(2차)의 차이를 구분할 수 있다.
- [ ] 틱택토 TD 업데이트 식 $V(s) \leftarrow V(s) + \alpha[V(s') - V(s)]$의 볼록 결합 해석과, 탐험적 이동을 백업에서 제외하는 이유를 설명할 수 있다.
- [ ] 최적 제어(DP), 시행착오 학습(Law of Effect), 시간차 학습(TD)의 세 역사적 계보가 현대 RL로 통합된 맥락을 이해했다.
