---
id: "book-rl-sutton-ch11"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 11"
title: "Ch. 11 정책 근사와 액터-크리틱 (Policy Approximation: Actor-Critic · Eligibility Traces · R-Learning & Average Reward)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Policy Approximation", "Actor-Critic", "Gibbs Softmax", "Eligibility Traces", "Average Reward", "Differential Value", "R-Learning", "Ergodicity", "Access-Control Queuing"]
summary: "행동 가치 함수에서 벗어나 정책 자체를 독립 파라미터로 근사하는 액터-크리틱(Actor-Critic) 아키텍처, 액터·크리틱 이중 자격 흔적 확장, 그리고 정책 근사 및 연속 태스크에서 할인 보상을 대체하는 평균 보상(Average-Reward) 정식화와 R-Learning을 수식으로 전개한다."
relations:
  - target: "book-rl-sutton-ch09"
    type: "extends"
    label: "가치 근사 → 직접 정책 근사"
---

## 1. 챕터 핵심 요약

> 앞선 챕터의 행동 가치 기반 방법(SARSA, Q-learning)은 항상 행동 가치 $Q(s, a)$를 추정한 뒤 $\arg\max_a$나 $\varepsilon$-greedy로 정책을 간접 도출했으나, **연속 행동 공간**에서는 $\arg\max_a$ 탐색 자체가 계산적으로 불가능하고 **부분 관측·경쟁 환경**에서는 결정론적 최적 정책이 존재하지 않을 수 있다. 이 챕터는 가치 함수와 독립된 메모리 구조로 정책을 직접 표현하는 **액터-크리틱(Actor-Critic)** 방법을 도입한다. **크리틱(Critic)**은 상태 가치 $V_t(s)$로 현재 정책을 평가해 단일 스칼라 **TD 오차 $\delta_t$**를 산출하고, **액터(Actor)**는 이 신호로 Gibbs Softmax 선호도 $H_t(s, a)$를 직접 갱신한다. 나아가 액터와 크리틱에 **이중 자격 흔적(Dual Eligibility Traces)**을 결합하는 방법과, 정책 근사 및 무한 연속 태스크에서 할인율 $\gamma$를 제거하고 스텝당 기대 보상 $\bar{r}(\pi)$와 상대 가치(Relative Value)를 최적화하는 **평균 보상(Average-Reward) 정식화 및 R-Learning**을 전개한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 880 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 11 액터-크리틱 및 평균 보상 R-Learning 구조 다이어그램">
    <defs>
      <marker id="arrow-ch11" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch11-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
      <marker id="arrow-ch11-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
    </defs>

    <!-- Left Box: Actor-Critic Architecture -->
    <rect x="20" y="18" width="510" height="264" rx="12" fill="#f8fafc" stroke="#475569" stroke-width="1.6"/>
    <text x="275" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Actor–Critic 아키텍처 (On-Policy · 이중 자격 흔적)</text>

    <!-- Actor -->
    <rect x="42" y="60" width="200" height="84" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="142" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Actor (정책 π_t)</text>
    <text x="142" y="101" text-anchor="middle" font-size="10.5" fill="#064e3b">Gibbs Softmax H_t(s, a)</text>
    <text x="142" y="118" text-anchor="middle" font-size="10.5" fill="#064e3b">E_t(s,a) += 1 − π_t(A_t|S_t)</text>
    <text x="142" y="134" text-anchor="middle" font-size="10.5" fill="#064e3b">H ← H + α δ_t E_t(s,a)</text>

    <!-- Critic -->
    <rect x="305" y="60" width="205" height="84" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="407" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e40af">Critic (상태 가치 V_t)</text>
    <text x="407" y="101" text-anchor="middle" font-size="10.5" fill="#1e3a8a">TD(λ) 상태 흔적 E_t(s)</text>
    <text x="407" y="118" text-anchor="middle" font-size="10.5" fill="#1e3a8a">δ_t = R_{t+1} + γV(S') − V(S)</text>
    <text x="407" y="134" text-anchor="middle" font-size="10.5" fill="#1e3a8a">V ← V + α_v δ_t E_t(s)</text>

    <!-- Environment -->
    <rect x="175" y="196" width="200" height="68" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="275" y="222" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400e">Environment</text>
    <text x="275" y="242" text-anchor="middle" font-size="11" fill="#78350f">상태 S_t, 보상 R_{t+1} 출력</text>

    <!-- Arrows in AC -->
    <line x1="305" y1="102" x2="246" y2="102" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-ch11-red)"/>
    <text x="275" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#dc2626">TD Error δ_t</text>

    <line x1="142" y1="144" x2="210" y2="193" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch11)"/>
    <text x="148" y="176" font-size="10.5" font-weight="600" fill="#065f46">행동 A_t</text>

    <line x1="340" y1="196" x2="407" y2="148" stroke="#2563eb" stroke-width="1.6" marker-end="url(#arrow-ch11-blue)"/>
    <text x="404" y="178" font-size="10.5" font-weight="600" fill="#1e40af">S_{t+1}, R_{t+1}</text>

    <!-- Right Box: Average Reward & R-Learning -->
    <rect x="555" y="18" width="305" height="264" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.6"/>
    <text x="707" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#5b21b6">평균 보상(Average-Reward) &amp; R-Learning</text>

    <rect x="577" y="60" width="260" height="62" rx="8" fill="#ffffff" stroke="#7c3aed" stroke-width="1.5"/>
    <text x="707" y="81" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4c1d95">할인율 γ 제거 · 에르고딕 연속 태스크</text>
    <text x="707" y="100" text-anchor="middle" font-size="11" fill="#334155">r̄(π) = lim (1/n) Σ E_π[R_t]</text>
    <text x="707" y="115" text-anchor="middle" font-size="10" fill="#64748b">상대 가치: v_π(s) = Σ E_π[R_{t+k} − r̄(π)]</text>

    <rect x="577" y="138" width="260" height="72" rx="8" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.6"/>
    <text x="707" y="159" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4c1d95">R-Learning (Off-Policy TD 제어)</text>
    <text x="707" y="177" text-anchor="middle" font-size="10.5" fill="#334155">δ = R − R̄ + max_a Q(S',a) − Q(S,A)</text>
    <text x="707" y="194" text-anchor="middle" font-size="10.5" fill="#334155">Q ← Q + αδ ; 탐욕 시 R̄ ← R̄ + βδ</text>

    <rect x="577" y="224" width="260" height="42" rx="8" fill="#ffffff" stroke="#7c3aed" stroke-width="1.4"/>
    <text x="707" y="242" text-anchor="middle" font-size="11" font-weight="700" fill="#4c1d95">응용: Access-Control Queuing</text>
    <text x="707" y="258" text-anchor="middle" font-size="10" fill="#334155">10개 서버 · 우선순위 1,2,4,8 (R̄ ≈ 2.73)</text>
  </svg>
  <p class="diagram-caption">그림 1. 정책을 직접 표현하는 Actor-Critic 구조(좌)와 할인 없는 연속 태스크의 평균 보상·R-Learning 프레임워크(우).</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 행동 가치 기반(Action-Value)만으로 부족한가?
1. **연속·고차원 행동 공간에서의 추론 병목**: $Q(s, a)$만 학습하면 매 제어 스텝마다 $\arg\max_{a \in \mathcal{A}} Q(s, a)$ 최적화 문제를 풀어야 한다. 로봇 관절 토크처럼 행동이 연속 벡터($\mathcal{A} \subseteq \mathbb{R}^m$)이면 매 1ms마다 전역 최대화를 푸는 것은 비현실적이다. 반면 정책 $\pi(a \mid s)$를 명시적으로 저장(Actor)하면 순전파 1회만으로 행동을 즉시 출력한다.
2. **명시적 확률적 최적 정책(Explicitly Stochastic Policy)**: 가위바위보 같은 경쟁 게임이나 상태 별칭(Perceptual Aliasing)이 있는 부분 관측(Non-Markov) 환경에서는 어떤 결정론적 정책보다 확률적 정책이 엄밀히 더 높은 보상을 얻는다(Singh, Jaakkola, & Jordan, 1994). 행동 가치의 $\arg\max$는 본질적으로 결정론적 정책으로 수렴하려는 성향이 강하지만, 직접 정책 근사는 최적 행동 확률 자체를 매끄럽게 학습한다.
3. **할인율 $\gamma$의 한계와 평균 보상(Average Reward)**: 연속 태스크(Continuing Task)에서 정책 근사를 수행할 때, 시작 상태 분포가 없는 무한 구간에서는 할인된 가치 함수로 정책 간 순서를 일관되게 매기기 어렵다. 대신 단위 시간당 평균 보상 $\bar{r}(\pi)$을 최대화하는 정식화가 훨씬 자연스럽다.

### 주요 기호 및 공간 정의

| 기호 | 정의 및 의미 | 도메인 / 비고 |
| :--- | :--- | :--- |
| $H_t(s, a)$ | 시점 $t$에서 상태 $s$의 행동 $a$에 대한 액터의 수치 선호도(Preference) | $\mathbb{R}$ |
| $\pi_t(a \mid s)$ | Gibbs Softmax로 정의된 액터의 확률적 정책 | $[0, 1], \sum_a \pi_t(a \mid s) = 1$ |
| $\delta_t$ | 크리틱이 산출하는 스칼라 TD 오차(액터·크리틱 공통 학습 신호) | $\mathbb{R}$ |
| $E_t(s), E_t(s, a)$ | 크리틱용 상태 자격 흔적 및 액터용 상태-행동 자격 흔적 | $\mathbb{R}$ |
| $\bar{r}(\pi), \bar{R}$ | 정책 $\pi$의 참 평균 보상 및 R-Learning의 평균 보상 추정치 | $\mathbb{R}$ |
| $v_\pi(s), q_\pi(s, a)$ | 평균 보상 $\bar{r}(\pi)$ 대비 과도기적 초과 누적 보상(Relative / Differential Value) | $\mathbb{R}$ |
| $\alpha, \beta$ | 가치(또는 선호도) 학습률 및 평균 보상/액터 학습률 | $(0, 1]$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 액터-크리틱(Actor-Critic) 아키텍처와 갱신 법칙 (Section 11.1)

액터-크리틱은 2장의 경사 밴딧(Gradient Bandit) 아이디어를 상태 전이가 있는 완전한 RL과 TD 학습으로 확장한 온폴리시(On-Policy) 구조다.

1. **정책 표현 (Gibbs Softmax)**: 액터는 상태-행동 선호도 $H_t(s, a)$를 유지하며 확률적으로 행동을 선택한다.

$$\pi_t(a \mid s) = \Pr\{A_t = a \mid S_t = s\} = \frac{e^{H_t(s, a)}}{\sum_{b \in \mathcal{A}(s)} e^{H_t(s, b)}}$$

2. **크리틱 평가 (TD Error)**: 행동 $A_t$ 실행 후 보상 $R_{t+1}$과 다음 상태 $S_{t+1}$을 관측하면, 크리틱은 기대 대비 실제 결과가 얼마나 좋았는지(Advantage의 1-스텝 불편 추정치)를 단일 스칼라 TD 오차로 계산한다.

$$\delta_t = R_{t+1} + \gamma V_t(S_{t+1}) - V_t(S_t)$$

3. **액터 선호도 갱신**: $\delta_t > 0$이면 방금 취한 행동 $A_t$가 현재 정책 평균보다 나았으므로 선호도를 높이고, $\delta_t < 0$이면 낮춘다. 가장 단순한 형태는 다음과 같다.

$$H_{t+1}(S_t, A_t) = H_t(S_t, A_t) + \beta \delta_t$$

#### 확률 가중 보정항 $[1 - \pi_t(A_t \mid S_t)]$의 미분적 근거
단순 갱신은 이미 선택 확률이 1에 가까운 행동에도 똑같은 크기 $\beta\delta_t$를 더해 선호도가 불필요하게 폭주할 수 있다. 로그 정책 $\ln \pi_t(A_t \mid S_t)$을 선호도 $H_t(S_t, A_t)$에 대해 직접 편미분해보자.

$$\frac{\partial \ln \pi_t(A_t \mid S_t)}{\partial H_t(S_t, A_t)} = \frac{\partial}{\partial H_t(S_t, A_t)} \left[ H_t(S_t, A_t) - \ln \sum_b e^{H_t(S_t, b)} \right] = 1 - \frac{e^{H_t(S_t, A_t)}}{\sum_b e^{H_t(S_t, b)}} = 1 - \pi_t(A_t \mid S_t)$$

즉, 교재가 제시하는 개선된 액터 갱신식은 정확히 **정책 경사(Policy Gradient / REINFORCE with Baseline)**의 Softmax 미분 구조와 일치한다!

$$H_{t+1}(S_t, A_t) = H_t(S_t, A_t) + \beta \delta_t \big[ 1 - \pi_t(A_t \mid S_t) \big]$$

- **물리적 해석**: 선택 확률 $\pi_t(A_t \mid S_t)$가 작았던 드문 행동이 좋은 결과($\delta_t > 0$)를 내면 $1 - \pi_t \approx 1$로 강하게 강화되고, 이미 확실히 선택하던 행동($\pi_t \approx 1$)은 $1 - \pi_t \approx 0$으로 포화(Saturation)되어 과도한 파라미터 발산을 자연스럽게 방지한다.

### 4.2 액터-크리틱의 이중 자격 흔적(Dual Eligibility Traces) 확장 (Section 11.2)

액터-크리틱에 자격 흔적을 결합하려면 **서로 다른 두 세트의 흔적**이 필요하다.
- **크리틱(Critic)**: 온폴리시 상태 가치 예측 $\text{TD}(\lambda)$이므로 **상태별 흔적** $E_t^v(s)$를 유지한다.
- **액터(Actor)**: 과거에 선택한 행동들에 현재 TD 오차 $\delta_t$의 신용을 역전파해야 하므로 **상태-행동별 흔적** $E_t(s, a)$를 유지한다(Eqs. 11.1–11.2).

$$E_t(s, a) = \begin{cases} \gamma\lambda E_{t-1}(s, a) + 1 - \pi_t(A_t \mid S_t) & \text{if } s = S_t \text{ and } a = A_t \\ \gamma\lambda E_{t-1}(s, a) & \text{otherwise} \end{cases}$$

$$H_{t+1}(s, a) = H_t(s, a) + \alpha \delta_t E_t(s, a), \qquad \forall s \in \mathcal{S}, \; a \in \mathcal{A}(s)$$

- **주의점**: 크리틱의 $\lambda_v$와 액터의 $\lambda_\theta$는 서로 다르게 설정할 수도 있으며, 현대 일반화 형태에서는 액터 흔적의 증분 항 $1 - \pi_t(A_t \mid S_t)$가 일반 파라미터화 정책 $\pi(a \mid s, \boldsymbol{\theta})$의 스코어 함수 $\nabla_{\boldsymbol{\theta}} \ln \pi(A_t \mid S_t, \boldsymbol{\theta}_t)$로 일반화된다.

### 4.3 평균 보상(Average-Reward) 정식화와 R-Learning (Section 11.3)

할인($\gamma < 1$)도 없고 에피소드 종료도 없는 무한 연속 태스크(Undiscounted Continuing Task)에서는 총합 $\sum_{k=1}^\infty R_{t+k}$가 발산한다. 대신 **스텝당 장기 평균 보상 $\bar{r}(\pi)$**을 최적화 목표로 삼는다.

$$\bar{r}(\pi) = \lim_{n \to \infty} \frac{1}{n} \sum_{t=1}^{n} \mathbb{E}_\pi [R_t]$$

#### 에르고딕성(Ergodicity)과 상대 가치(Relative / Differential Value)
임의의 정책 하에서 어떤 상태에서도 다른 모든 상태로 도달할 확률이 0보다 크다(**에르고딕성 가정**)면, 장기 정상 상태 분포가 초기 상태 $S_0$에 무관하게 유일하므로 $\bar{r}(\pi)$ 역시 초기 상태에 무관한 상수이다. 그러면 상태 간 차이는 장기 평균 $\bar{r}(\pi)$에 도달하기까지의 **과도기적 초과 누적 보상(Transient Difference)**으로 정의된다.

$$v_\pi(s) = \sum_{k=1}^{\infty} \mathbb{E}_\pi \big[ R_{t+k} - \bar{r}(\pi) \;\big|\; S_t = s \big]$$

$$q_\pi(s, a) = \sum_{k=1}^{\infty} \mathbb{E}_\pi \big[ R_{t+k} - \bar{r}(\pi) \;\big|\; S_t = s, A_t = a \big]$$

#### 차분 벨만 방정식 및 R-Learning 유도 (Figure 11.2)
위 상대 가치 정의에서 첫 항 $k=1$을 분리하면 할인율 $\gamma$가 사라진 **평균 보상 벨만 방정식**을 얻는다.

$$q_\pi(s, a) = \mathbb{E}_\pi \big[ R_{t+1} - \bar{r}(\pi) + q_\pi(S_{t+1}, A_{t+1}) \;\big|\; S_t = s, A_t = a \big]$$

이를 Off-Policy 최적 제어(Q-learning의 평균 보상 대응물)로 옮긴 것이 Schwartz(1993)의 **R-Learning**이다.
1. 행동 정책(예: $\varepsilon$-greedy)으로 $A$를 선택하고 $(R, S')$를 관측한다.
2. **차분 TD 오차(Differential TD Error)** 계산 및 상대 행동 가치 갱신:

$$\delta = R - \bar{R} + \max_{a} Q(S', a) - Q(S, A)$$

$$Q(S, A) \leftarrow Q(S, A) + \alpha \delta$$

3. **평균 보상 추정치 $\bar{R}$ 갱신 (탐욕 행동일 때만 수행)**:

$$\text{If } Q(S, A) = \max_{a} Q(S, a), \quad \text{then } \bar{R} \leftarrow \bar{R} + \beta \delta$$

- **왜 탐욕 행동일 때만 $\bar{R}$을 갱신하는가?** $\bar{R}$은 행동 정책(탐험 포함)의 평균 보상이 아니라 **최적(탐욕) 추정 정책 $\pi$의 평균 보상 $\bar{r}(\pi)$**을 추정해야 하기 때문이다. 탐험 행동으로 얻은 낮은 보상까지 $\bar{R}$에 반영하면 $\bar{R}$이 하향 편향된다.
- **Example 11.1 (Access-Control Queuing Task)**: $n=10$개 서버, 고객 우선순위 보상 $\{1, 2, 4, 8\}$, 유휴 전환 확률 $p=0.06$인 연속 대기열 제어 문제에서 R-Learning($\alpha=\beta=0.01, \varepsilon=0.1$)은 200만 스텝 후 $\bar{R} \approx 2.73$에 수렴하며, "남은 서버가 적을수록 저우선순위 고객(1, 2)을 거절하고 고우선순위 고객(4, 8)을 위해 서버를 비워두는" 최적 문턱(Threshold) 정책을 스스로 발견한다(Figure 11.3).

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 평균 보상 정식화의 상대 가치 $v_\pi(s)$는 왜 유일하지 않고 상수 이동(Constant Shift) $v_\pi(s) + c$에 대해 불변인가?**
> - *생각해볼 점*: 차분 벨만 방정식 $v_\pi(s) = \mathbb{E}_\pi[R_{t+1} - \bar{r}(\pi) + v_\pi(S_{t+1}) \mid S_t = s]$의 양변에 임의의 상수 $c$를 더해 $v'_\pi(s) = v_\pi(s) + c$를 대입해보자.
> - *핵심 힌트 및 해설*: 할인율 $\gamma = 1$이므로 좌변의 $+c$와 우변의 $+c$가 정확히 상쇄된다! 즉 상대 가치는 절대 크기가 아니라 **두 상태 간 가치 차이 $v_\pi(s_1) - v_\pi(s_2)$만 물리적 의미**를 갖는다. 다행히 제어 정책 $\arg\max_a q_\pi(s, a)$과 TD 오차 $\delta_t$ 모두 차이값만 사용하므로 상수 오프셋 $c$는 최적 정책에 영향을 주지 않는다.

> **고민 2. R-Learning에서 탐욕 행동일 때 $\bar{R} \leftarrow \bar{R} + \beta \delta$로 갱신할 때, $\delta$ 대신 단순히 $\bar{R} \leftarrow \bar{R} + \beta(R - \bar{R})$로 표본 평균을 내면 왜 안 되는가?**
> - *생각해볼 점*: 행동 정책이 $\varepsilon$-greedy로 탐험을 섞어 상태 분포가 최적 정책의 정상 분포와 다를 때, 단순 보상 평균 $R - \bar{R}$과 TD 오차 $\delta = R - \bar{R} + \max_a Q(S',a) - Q(S,A)$의 차이는 무엇인가?
> - *핵심 힌트 및 해설*: 단순 보상 $R$의 평균은 현재 방문하는 상태(탐험으로 인해 치우친 비최적 상태 포함)의 즉각 보상만 반영하므로 **상태 분포 편향**이 크다. 반면 $\delta$에는 $\max_a Q(S', a) - Q(S, A)$가 포함되어 있어, 어떤 상태에서 탐욕 행동을 취하든 그 상태의 과도기적 가치 차이를 보정해 주므로 어느 상태에서나 기대값 $\mathbb{E}[\delta] = \bar{r}(\pi^*) - \bar{R}$이 성립한다.

> **고민 3. 온폴리시 평균 보상 제어 알고리즘(Differential SARSA, Exercise 11.1)을 직접 설계한다면 R-Learning과 무엇이 달라지는가?**
> - *생각해볼 점*: Off-policy $\max_a Q(S', a)$와 탐욕 조건 분기를 온폴리시로 바꾸면 수식이 어떻게 단순화되는가?
> - *핵심 힌트 및 해설*: 다음 실제 행동 $A'$를 사용해 $\delta = R - \bar{R} + Q(S', A') - Q(S, A)$로 정의하고, $Q(S, A) \leftarrow Q(S, A) + \alpha\delta$와 함께 **매 스텝 조건 분기 없이** $\bar{R} \leftarrow \bar{R} + \beta\delta$로 갱신한다(Differential SARSA). 이는 온폴리시이므로 행동 정책의 평균 보상 $\bar{r}(\pi)$을 추적하며, 탐욕 분기에 따른 분산과 불안정성이 사라진다.

> **고민 4. 액터-크리틱에서 크리틱의 학습률($\alpha_v$)과 액터의 학습률($\alpha_\theta$) 중 보통 어느 쪽이 더 커야(더 빨라야) 안정적으로 수렴하는가?**
> - *생각해볼 점*: 액터가 크리틱의 비평($\delta_t$)을 신뢰하고 정책을 바꾸려면 크리틱의 가치 추정치가 현재 정책을 얼마나 정확히 반영해야 하는가?
> - *핵심 힌트 및 해설*: **크리틱이 액터보다 더 빠르게 수렴해야 한다**($\alpha_v \gg \alpha_\theta$, Two-Timescale Stochastic Approximation, Konda & Tsitsiklis, 2000). 만약 액터가 너무 빨리 변하면 크리틱이 현재 정책의 가치를 미처 추정하기도 전에 정책이 바뀌어 잘못된 TD 오차로 액터를 엉뚱한 방향으로 밀게 된다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Policy Gradient Theorem & Modern Deep RL (TRPO / PPO / SAC / A3C)**: 이 챕터의 Gibbs Softmax 액터-크리틱과 $[1-\pi_t(A_t \mid S_t)]$ 업데이트는 **정책 경사 정리(Sutton et al., 2000)** $\nabla J(\boldsymbol{\theta}) = \mathbb{E}[\nabla_{\boldsymbol{\theta}} \ln \pi_{\boldsymbol{\theta}}(a \mid s) A^\pi(s, a)]$의 테이블 원형이며, 현대 연속 로봇 제어의 표준인 **PPO**(On-policy Actor-Critic + GAE)와 **SAC**(Off-policy Maximum Entropy Actor-Critic)로 발전했다.
- **신경과학 연결 (Dopamine Reward Prediction Error)**: 본 챕터의 단일 스칼라 TD 오차 $\delta_t$가 크리틱과 액터 양쪽의 가소성을 동시에 조절하는 구조는 포유류 기저핵(Basal Ganglia)에서 중뇌 도파민 뉴런의 발화 신호가 선조체(Striatum)의 가치(Critic)와 행동 선택(Actor) 시냅스를 동시에 강화하는 생물학적 모델(Schultz, Dayan, & Montague, 1997)과 놀랍도록 일치한다.

## 7. 핵심 정리 체크리스트
- [ ] 행동 가치 기반 방법(SARSA/Q-learning) 대비 액터-크리틱(정책 직접 근사)의 두 가지 핵심 장점(연속 행동 추론 비용, 확률적 최적 정책)을 설명할 수 있다.
- [ ] Gibbs Softmax 정책에서 로그 확률 미분을 통해 액터 갱신식의 $[1 - \pi_t(A_t \mid S_t)]$ 인자를 직접 유도할 수 있다.
- [ ] 액터-크리틱에서 크리틱용 상태 흔적 $E_t(s)$와 액터용 상태-행동 흔적 $E_t(s, a)$가 왜 별도로 필요한지 설명할 수 있다.
- [ ] 에르고딕 조건 하에서 평균 보상 $\bar{r}(\pi)$과 상대 가치 $v_\pi(s), q_\pi(s, a)$를 정의하고, 차분 벨만 방정식을 유도할 수 있다.
- [ ] R-Learning 알고리즘에서 $\bar{R}$ 갱신에 왜 탐욕 조건($Q(S, A) = \max_a Q(S, a)$)이 붙는지, 그리고 온폴리시 버전(Differential SARSA)과의 차이를 설명할 수 있다.
