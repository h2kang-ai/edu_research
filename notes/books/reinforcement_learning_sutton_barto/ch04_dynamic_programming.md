---
id: "book-rl-sutton-ch04"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 4"
title: "Ch. 4 동적 계획법 (Dynamic Programming: Policy Iteration · Value Iteration · GPI)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl", "control-optimal"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Dynamic Programming", "Policy Evaluation", "Policy Improvement", "Policy Iteration", "Value Iteration", "GPI", "Bootstrapping"]
summary: "완벽한 MDP 모델 p(s', r | s, a)이 주어졌을 때 벨만 방정식을 반복 대입 규칙으로 전환하여 최적 정책을 계산하는 동적 계획법(DP)—반복적 정책 평가, 정책 개선 정리 증명, 정책 반복, 가치 반복, 비동기 DP, 그리고 강화학습 전체를 관통하는 일반화 정책 반복(GPI)을 정립한다."
relations:
  - target: "book-rl-sutton-ch03"
    type: "builds_on"
    label: "벨만 방정식 → 반복 해법"
---

## 1. 챕터 핵심 요약
> **동적 계획법(Dynamic Programming, DP)**은 환경의 완벽한 MDP 모델 $p(s', r \mid s, a)$가 주어졌을 때 최적 가치 함수와 최적 정책을 계산하는 알고리즘 집합이다. 핵심 원리는 Ch. 3의 **벨만 방정식을 등식에서 반복 갱신 규칙(Update Rule)으로 전환**하고, 후속 상태의 추정치로 현재 상태의 추정치를 갱신하는 **부트스트래핑(Bootstrapping)**과 모든 가능한 다음 상태를 평균내는 **전체 백업(Full Backup)**을 수행하는 것이다. 이 챕터는 **반복적 정책 평가(Iterative Policy Evaluation)**, **정책 개선 정리(Policy Improvement Theorem)**의 귀납적 증명, **정책 반복(Policy Iteration)**, **가치 반복(Value Iteration)**, 그리고 이후 모든 RL 알고리즘의 통합 원리인 **일반화 정책 반복(Generalized Policy Iteration, GPI)**을 완성한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="동적 계획법 및 일반화 정책 반복(GPI) 구조 다이어그램">
    <defs>
      <marker id="arrow-ch04-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch04-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-ch04-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
    </defs>

    <!-- Left: Perfect Model Input -->
    <rect x="20" y="96" width="176" height="120" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="108" y="126" text-anchor="middle" font-size="13.5" font-weight="700" fill="#9a3412">Perfect MDP Model</text>
    <text x="108" y="150" text-anchor="middle" font-size="12" fill="#c2410c">p(s', r | s, a)</text>
    <text x="108" y="174" text-anchor="middle" font-size="11" fill="#9a3412">Full Backup</text>
    <text x="108" y="192" text-anchor="middle" font-size="11" fill="#9a3412">+ Bootstrapping</text>

    <!-- Center: GPI Cycle -->
    <rect x="236" y="24" width="336" height="272" rx="14" fill="#f8fafc" stroke="#475569" stroke-width="2" stroke-dasharray="5,3"/>
    <text x="404" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="#1e293b">Generalized Policy Iteration (GPI)</text>

    <!-- Value Function V -->
    <rect x="308" y="68" width="192" height="60" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="404" y="94" text-anchor="middle" font-size="13.5" font-weight="700" fill="#065f46">Value Function (V)</text>
    <text x="404" y="114" text-anchor="middle" font-size="11.5" fill="#047857">v_{k+1} ← Bellman(v_k)</text>

    <!-- Policy pi -->
    <rect x="308" y="210" width="192" height="60" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="404" y="236" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1d4ed8">Policy (π)</text>
    <text x="404" y="256" text-anchor="middle" font-size="11.5" fill="#1e40af">π'(s) = argmax_a q_π(s, a)</text>

    <!-- Evaluation Arrow (bottom -> top on left) -->
    <path d="M 308 240 Q 254 169 304 98" fill="none" stroke="#059669" stroke-width="2.4" marker-end="url(#arrow-ch04-green)"/>
    <text x="276" y="160" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">Evaluation</text>
    <text x="276" y="176" text-anchor="middle" font-size="11" fill="#047857">V → v_π</text>

    <!-- Improvement Arrow (top -> bottom on right) -->
    <path d="M 500 98 Q 554 169 504 240" fill="none" stroke="#2563eb" stroke-width="2.4" marker-end="url(#arrow-ch04-blue)"/>
    <text x="530" y="160" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">Improvement</text>
    <text x="530" y="176" text-anchor="middle" font-size="11" fill="#1e40af">π → greedy(V)</text>

    <!-- Right: DP Algorithm Spectrum -->
    <rect x="614" y="24" width="226" height="80" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="727" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">Policy Iteration</text>
    <text x="727" y="68" text-anchor="middle" font-size="11" fill="#1e40af">Full Eval (Δ &lt; θ) → Improve</text>
    <text x="727" y="86" text-anchor="middle" font-size="11" fill="#1e40af">Finite exact convergence</text>

    <rect x="614" y="120" width="226" height="80" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="1.8"/>
    <text x="727" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#9d174d">Value Iteration</text>
    <text x="727" y="164" text-anchor="middle" font-size="11" fill="#be185d">1-Sweep Truncated Eval + max_a</text>
    <text x="727" y="182" text-anchor="middle" font-size="11" fill="#be185d">Direct Bellman Optimality Backup</text>

    <rect x="614" y="216" width="226" height="80" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="727" y="240" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">Asynchronous DP</text>
    <text x="727" y="260" text-anchor="middle" font-size="11" fill="#047857">In-place arbitrary state order</text>
    <text x="727" y="278" text-anchor="middle" font-size="11" fill="#047857">Sweepless / Real-time focus</text>

    <!-- Connecting Arrows -->
    <line x1="196" y1="156" x2="232" y2="156" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch04-main)"/>
    <line x1="572" y1="64" x2="610" y2="64" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch04-main)"/>
    <line x1="572" y1="160" x2="610" y2="160" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch04-main)"/>
    <line x1="572" y1="256" x2="610" y2="256" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch04-main)"/>
  </svg>
  <p class="diagram-caption">그림 1. 완벽한 MDP 모델 기반 동적 계획법(DP)의 일반화 정책 반복(GPI) 순환 및 핵심 알고리즘 스펙트럼</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 완벽한 모델이 필요한 DP를 RL 교재에서 깊이 다루는가?
고전 DP는 두 가지 치명적 한계—(1) 완벽한 환경 모델 $p(s', r \mid s, a)$ 가정, (2) 막대한 계산 비용(전체 상태 스위프)—때문에 대규모 실전 문제에 직접 적용하기 어렵다. 그럼에도 DP가 필수적인 이유는 **이후의 모든 RL 알고리즘(MC, TD, Q-Learning, Actor-Critic)이 "완벽한 모델 없이, 더 적은 계산으로 DP와 동일한 효과를 근사하려는 시도"**이기 때문이다.

### 3.2 주요 개념 및 구현 방식 비교

| 개념 / 알고리즘 | 사용하는 벨만 방정식 | 스텝당 백업 범위 | 주요 특성 |
| :--- | :--- | :--- | :--- |
| 반복적 정책 평가 (Iterative Policy Eval) | 벨만 기댓값 방정식 ($v_\pi$) | 전체 상태 스위프 (Full Backup) | $v_k \to v_\pi$ 선형 고정점 반복 |
| 정책 반복 (Policy Iteration) | 평가($v_\pi$) + 탐욕 개선($\arg\max$) | 완전 평가 후 정책 갱신 | 단조 개선, 유한 회수 내 $\pi_*$ 수렴 |
| 가치 반복 (Value Iteration) | 벨만 최적 방정식 ($v_*$) | 1-스위프 평가 + 즉시 $\max_a$ | 절단된 정책 반복의 특수 경우 |
| 비동기 DP (Asynchronous DP) | $v_\pi$ 또는 $v_*$ 혼합 가능 | 임의 순서의 개별 상태 (In-place) | 전체 스위프 불필요, 실시간 궤적 집중 가능 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 반복적 정책 평가 (Iterative Policy Evaluation: Prediction)
임의의 정책 $\pi$의 상태 가치 $v_\pi$를 구하는 문제를 **정책 평가(예측 문제)**라 한다. $v_\pi$의 벨만 기댓값 방정식은 $\lvert \mathcal{S} \rvert$원 선형 연립방정식이므로 직접 역행렬을 구할 수도 있으나, 상태가 많을 때는 초기 추정치 $v_0$에서 출발해 벨만 방정식을 대입 규칙으로 반복 적용하는 것이 훨씬 효율적이다.

$$v_{k+1}(s) = \mathbb{E}_\pi \left[ R_{t+1} + \gamma v_k(S_{t+1}) \mid S_t = s \right] = \sum_{a} \pi(a \mid s) \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_k(s') \right]$$

- **고정점(Fixed Point) 및 수렴성**: $v_k = v_\pi$이면 벨만 방정식에 의해 $v_{k+1} = v_\pi$가 되므로 $v_\pi$는 이 연산자의 고정점이다. $\gamma < 1$이거나 모든 상태에서 종료가 보장되면 $\lim_{k \to \infty} v_k = v_\pi$로 수렴한다(바나흐 축소 사상 정리, Banach Contraction Mapping: $\Vert \mathcal{T}_\pi u - \mathcal{T}_\pi w \Vert_\infty \le \gamma \Vert u - w \Vert_\infty$).
- **Jacobi (Two-Array) vs Gauss–Seidel (In-Place)**:
  - 두 배열을 쓰면 $v_k$만으로 $v_{k+1}$을 계산(동기식, Jacobi).
  - 단일 배열을 제자리(In-place)에서 덮어쓰면 이미 갱신된 최신 값을 즉시 활용하므로(Gauss–Seidel) 일반적으로 훨씬 빠르게 수렴한다.
- **종료 조건**: 한 스위프(Sweep)에서 최대 변화량 $\Delta = \max_{s \in \mathcal{S}} \lvert v_{k+1}(s) - v_k(s) \rvert < \theta$ (작은 양수)일 때 중단한다.

### 4.2 정책 개선 정리 (Policy Improvement Theorem)의 완전 증명
결정론적 정책 $\pi$와 그 가치 함수 $v_\pi$를 알고 있을 때, 상태 $s$에서 기존 행동 $\pi(s)$ 대신 다른 행동 $a$를 한 번 취하고 그 이후부터는 다시 $\pi$를 따랐을 때의 기대 반환값은 다음과 같다.

$$q_\pi(s, a) = \mathbb{E}_\pi \left[ R_{t+1} + \gamma v_\pi(S_{t+1}) \mid S_t = s, A_t = a \right] = \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_\pi(s') \right]$$

#### 정리 (Policy Improvement Theorem)
두 정책 $\pi, \pi'$가 모든 상태 $s \in \mathcal{S}$에 대해 다음 부등식을 만족한다고 하자.

$$q_\pi(s, \pi'(s)) \ge v_\pi(s), \quad \forall s \in \mathcal{S}$$

그러면 정책 $\pi'$는 모든 상태에서 $\pi$보다 같거나 더 좋다: $v_{\pi'}(s) \ge v_\pi(s), \; \forall s \in \mathcal{S}$. (단, 어느 한 상태에서라도 엄격한 부등호 $>$가 성립하면 적어도 한 상태에서 $v_{\pi'}(s) > v_\pi(s)$가 성립한다.)

#### 단계별 망원 전개(Telescopic Expansion) 증명
가정 $v_\pi(s) \le q_\pi(s, \pi'(s))$에서 출발하여, 우변의 $v_\pi(S_{t+k})$에 동일한 부등식을 반복 대입한다.

$$v_\pi(s) \le q_\pi(s, \pi'(s)) = \mathbb{E}_{\pi'} \left[ R_{t+1} + \gamma v_\pi(S_{t+1}) \mid S_t = s \right]$$

$$\le \mathbb{E}_{\pi'} \left[ R_{t+1} + \gamma q_\pi(S_{t+1}, \pi'(S_{t+1})) \mid S_t = s \right]$$

$$= \mathbb{E}_{\pi'} \left[ R_{t+1} + \gamma \mathbb{E}_{\pi'} \left[ R_{t+2} + \gamma v_\pi(S_{t+2}) \mid S_{t+1} \right] \mid S_t = s \right]$$

$$= \mathbb{E}_{\pi'} \left[ R_{t+1} + \gamma R_{t+2} + \gamma^2 v_\pi(S_{t+2}) \mid S_t = s \right]$$

$$\le \cdots \le \mathbb{E}_{\pi'} \left[ R_{t+1} + \gamma R_{t+2} + \gamma^2 R_{t+3} + \dots \mid S_t = s \right] = v_{\pi'}(s) \quad \blacksquare$$

#### 탐욕적 정책 개선(Greedy Policy Improvement)과 최적성 검증
모든 상태에서 $q_\pi(s, a)$를 최대화하는 새로운 탐욕 정책 $\pi'$를 정의한다.

$$\pi'(s) = \arg\max_{a \in \mathcal{A}(s)} q_\pi(s, a) = \arg\max_{a \in \mathcal{A}(s)} \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_\pi(s') \right]$$

정의상 $q_\pi(s, \pi'(s)) = \max_a q_\pi(s, a) \ge q_\pi(s, \pi(s)) = v_\pi(s)$이므로 정책 개선 정리의 조건이 자동 만족된다.
**만약 개선이 멈추어 $v_{\pi'} = v_\pi$가 되었다면?** 모든 $s \in \mathcal{S}$에 대해 다음이 성립한다.

$$v_{\pi'}(s) = \max_{a \in \mathcal{A}(s)} \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_{\pi'}(s') \right]$$

이는 정확히 **벨만 최적 방정식(Eq. 4.1)**이므로 $v_{\pi'} = v_*$이고 $\pi, \pi'$ 모두 **최적 정책**임이 증명된다. (확률적 정책의 경우에도 $q_\pi(s, \pi'(s)) = \sum_a \pi'(a \mid s) q_\pi(s, a)$로 동일하게 성립한다.)

### 4.3 정책 반복 (Policy Iteration)
정책 평가($\xrightarrow{E}$)와 정책 개선($\xrightarrow{I}$)을 교대로 반복한다.

$$\pi_0 \xrightarrow{E} v_{\pi_0} \xrightarrow{I} \pi_1 \xrightarrow{E} v_{\pi_1} \xrightarrow{I} \pi_2 \xrightarrow{E} \cdots \xrightarrow{I} \pi_* \xrightarrow{E} v_*$$

- **유한 회수 수렴 보장**: 각 단계마다 기존 정책이 최적이 아닌 한 엄격하게 개선($v_{\pi_{k+1}} > v_{\pi_k}$)되므로 이전에 방문한 정책으로 되돌아갈 수 없다. 유한 MDP에서 결정론적 정책의 총개수는 $\prod_{s} \lvert \mathcal{A}(s) \rvert < \infty$로 유한하므로, 반드시 **유한 번의 반복 만에 최적 정책 $\pi_*$에 도달**한다.
- 실전 팁: 새로운 정책 $\pi_{k+1}$의 평가 시 $V$를 $0$으로 초기화하지 않고 직전 정책의 가치 $v_{\pi_k}$에서 시작(Warm Start)하면 평가 수렴 속도가 극적으로 빨라진다.

### 4.4 가치 반복 (Value Iteration)
정책 반복의 단점은 매 반복마다 정책 평가가 수렴할 때까지 수많은 스위프를 수행해야 한다는 것이다. 그러나 그림 4.2의 $4 \times 4$ 그리드월드에서 보듯, 단 $k=3$번의 평가 스위프만으로도 탐욕 정책은 이미 최적 정책에 도달한다.
정책 평가를 **단 1회의 스위프만으로 절단(Truncate)**하고 즉시 정책 개선($\max_a$)을 결합한 알고리즘이 **가치 반복(Value Iteration)**이다.

$$v_{k+1}(s) = \max_{a \in \mathcal{A}(s)} \mathbb{E} \left[ R_{t+1} + \gamma v_k(S_{t+1}) \mid S_t = s, A_t = a \right] = \max_{a \in \mathcal{A}(s)} \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_k(s') \right]$$

- **해석**: 벨만 최적 방정식을 그대로 업데이트 규칙으로 바꾼 것과 완전히 동일하다.
- **절단된 정책 반복(Modified Policy Iteration, Puterman & Shin 1978)**: 매 개선 사이에 $m$번의 정책 평가 스위프를 넣으면 $m=1$은 가치 반복, $m=\infty$는 정책 반복이 되며, 모든 $m \ge 1$에서 최적해로 수렴한다.

### 4.5 비동기 DP(Asynchronous DP)와 일반화 정책 반복(GPI)
- **비동기 DP**: $10^{20}$개 상태(백개먼 등)에서는 1회 전체 스위프조차 불가능하다. 비동기 DP는 전체 스위프 없이 **임의의 순서로 개별 상태 $s_k$를 제자리(In-place) 백업**한다. 할인된 MDP($0 \le \gamma < 1$)에서 모든 상태가 무한 번 백업되기만 하면 $v_*$로 수렴이 보장된다. 특히 에이전트가 실제 상호작용 중 자주 방문하는 궤적 주변의 상태에 백업을 집중(Real-Time DP)할 수 있다.
- **일반화 정책 반복(GPI)**: 평가($V \to v_\pi$)와 개선($\pi \to \text{greedy}(V)$)의 두 과정이 어떤 입도(Granularity)로든 상호작용하는 보편적 원리다. 두 과정은 서로 다른 목표선($v=v_\pi$와 $\pi=\text{greedy}(v)$)을 향해 당기며 **경쟁(Competing)**하는 동시에, 두 직선의 유일한 교점인 최적해 $(v_*, \pi_*)$로 수렴하도록 **협력(Cooperating)**한다.
- **DP의 계산 효율성**: 결정론적 정책 공간의 크기는 $m^n$ ($n=\lvert \mathcal{S} \rvert, m=\lvert \mathcal{A} \rvert$)으로 지수적이지만, DP는 최악의 경우에도 $n, m$에 대한 **다항 시간(Polynomial Time)** 내에 최적 정책을 찾는다. 차원의 저주(Curse of Dimensionality)는 DP의 결함이 아니라 상태 변수 증가에 따른 문제 자체의 본질적 난이도이다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 도박사의 문제(Gambler's Problem, Example 4.3, $p_h=0.4$)에서 자본금이 $\$50$일 때는 전액 베팅($\$50$)하는데, 왜 $\$51$일 때는 전액이 아니라 $\$1$ 또는 $\$49$를 베팅하는 기이한 톱니 모양 정책이 최적인가? (Exercise 4.8)**
> - *생각해볼 점*: $p_h = 0.4 < 0.5$로 불리한 게임이다. 불리한 도박에서는 동전 던지기 횟수를 최소화해야 유리하다. 그렇다면 자본금 $\$51$에서 $\$49$를 걸면 이기면 $\$100$(목표 달성), 지면 $\$2$가 된다. 반대로 $\$1$을 걸면 이기면 $\$52$, 지면 $\$50$(다시 1번에 $\$100$ 가능)이 된다.
> - *핵심 힌트 및 해설*: $p_h < 0.5$이므로 기댓값이 음수인 게임을 **최소 횟수로 끝내는 과감한 베팅(Bold Play)**이 최적이다. 자본금 $\$50$에서는 $\$50$을 걸어 단판 승부($v_*(50)=0.4$)를 보는 것이 최선이다. 반면 자본금 $\$51$에서는 목표 $\$100$까지 $\$49$만 더 따면 되므로 $\$51$을 다 걸 필요가 없다! $\$49$를 걸어 이기면 바로 $\$100$ 승리, 져도 $\$2$가 남아 재기할 기회가 생긴다. 동시에 $\$1$을 걸어도 지면 $\$50$으로 떨어져 $0.4$의 승률이 보존되고, 이기면 $\$52$가 되어 $\$48$을 걸 수 있으므로 **동일한 최적 승률을 주는 다수의 동점(Tie) 최적 정책 가족(Family)**이 존재한다. 그림 4.6의 톱니 모양은 $\arg\max$ 동점 처리 방식 때문에 그중 하나가 선택된 결과다.

> **고민 2. 정책 반복 의사코드(Figure 4.3)에 숨어 있는 "무한 루프 버그"는 무엇이며 어떻게 고칠 수 있는가?**
> - *생각해볼 점*: 상태 $s$에서 두 행동 $a_1, a_2$가 정확히 동일한 최적 행동 가치 $q_*(s, a_1) = q_*(s, a_2)$를 가질 때, 3단계 `a ← π(s)`와 `π(s) ← argmax_a ...`가 어떻게 동작하는가?
> - *핵심 힌트 및 해설*: 동점(Tie)이 있을 때 $\arg\max$가 매 반복마다 $a_1$과 $a_2$를 번갈아 반환하면, 두 정책이 모두 이미 최적임에도 `a ≠ π(s)`가 참이 되어 `policy-stable ← false`로 설정되고 알고리즘이 영원히 종료하지 못한다. 이를 해결하려면 (1) 동점일 때 항상 일관된 순서(예: 최소 인덱스)를 선택하거나, (2) 현재 행동 $\pi(s)$가 최대값 집합에 포함되어 있으면 정책을 바꾸지 않거나, (3) `q_π(s, π_new(s)) > q_π(s, π_old(s)) + ε`일 때만 `policy-stable ← false`로 갱신하면 된다.

> **고민 3. 할인 없는 에피소딕 태스크($\gamma=1$)에서 종료 상태에 영원히 도달하지 못하는 초기 정책(예: 두 상태 사이를 왕복)을 주면 반복적 정책 평가는 어떻게 되는가? (Exercise 4.4)**
> - *생각해볼 점*: 매 스텝 보상이 $-1$일 때 무한 루프를 도는 정책의 참 가치 $v_\pi(s)$는 얼마이며, `Δ < θ` 조건이 만족되는가?
> - *핵심 힌트 및 해설*: 무한 루프 상태의 참 가치는 $v_\pi(s) = -\infty$이므로, 매 스위프마다 $V(s)$가 $-1$씩 끝없이 감소해 $\Delta = 1 \not< \theta$가 되어 정책 평가가 영원히 끝나지 않는다. 실용적 해결책은 **정책 평가의 최대 스위프 횟수를 제한(Truncated Policy Evaluation)**하거나 **가치 반복**을 사용하는 것이다. 단, 최적 정책 하에서 종료가 보장된다면 가치 반복이나 절단된 정책 반복은 유한 값으로 수렴한다.

> **고민 4. 행동 가치 함수 $q_*$에 대한 가치 반복 백업 식은 어떻게 쓰이는가? (Exercise 4.10)**
> - *생각해볼 점*: Eq. (4.10)의 $v_{k+1}(s)$를 Eq. (4.2)의 $q_*$ 벨만 최적 방정식에 대응시켜보라.
> - *핵심 힌트 및 해설*: $q_{k+1}(s, a) = \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma \max_{a' \in \mathcal{A}(s')} q_k(s', a') \right]$이다. 이 식에서 전체 기대값 $\sum_{s', r} p(s', r \mid s, a)[\cdot]$을 환경과의 실제 상호작용에서 얻은 **단일 샘플 $(S_t, A_t, R_{t+1}, S_{t+1})$**로 대체하고 점진적 스텝 크기 $\alpha$를 적용하면, 정확히 Ch. 6의 **Q-Learning**이 탄생한다!

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 5 (Monte Carlo Methods)**: DP의 두 가지 특성(모델 기반 전체 백업 + 부트스트래핑)을 모두 제거하여, 모델 없이 실제 에피소드 반환값으로 GPI를 수행한다.
- **Ch. 6 (Temporal-Difference Learning)**: DP의 **부트스트래핑**은 유지하되, 모델 기반 전체 백업 대신 **모델 프리 샘플 백업(Sample Backup)**으로 대체하여 $\text{TD}(0)$, SARSA, Q-Learning을 도출한다.
- **Ch. 8 (Planning and Learning)**: 비동기 DP의 실시간 궤적 집중 아이디어는 Dyna-Q, Prioritized Sweeping, Monte Carlo Tree Search(MCTS)로 발전한다.
- **제어공학 연결**: 선형 시스템과 이차 비용 함수에서의 연속 상태 가치 반복은 곧 **이산 시간 대수 리카티 방정식(DARE) / LQR**의 반복 해법과 수학적으로 동치이다.

## 7. 핵심 정리 체크리스트
- [ ] 반복적 정책 평가의 수식과 Jacobi(2-배열) vs Gauss–Seidel(In-place) 방식의 차이를 설명할 수 있다.
- [ ] 정책 개선 정리($q_\pi(s, \pi'(s)) \ge v_\pi(s) \implies v_{\pi'}(s) \ge v_\pi(s)$)를 망원 전개로 직접 증명할 수 있다.
- [ ] 정책 반복이 유한 회수 만에 최적 정책에 수렴하는 이유와, 가치 반복이 절단된 정책 반복(1-스위프)임을 설명할 수 있다.
- [ ] 일반화 정책 반복(GPI)의 경쟁·협력 구조와 DP의 두 핵심 특징(전체 백업, 부트스트래핑)을 명확히 정의할 수 있다.
