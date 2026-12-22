---
id: "book-rl-sutton-ch03"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 3"
title: "Ch. 3 유한 마르코프 결정 과정 (Finite MDPs: Return · Bellman Expectation & Optimality Equations)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl", "control-optimal"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["MDP", "Markov Property", "Return", "Discount Factor", "Value Function", "Bellman Equation", "Bellman Optimality Equation"]
summary: "강화학습의 표준 수학 모델인 유한 마르코프 결정 과정(Finite MDP)을 정의하고, 에피소딕/연속 태스크의 통합 반환값(Return), 마르코프 성질, 상태·행동 가치 함수(v_π, q_π), 그리고 벨만 기댓값 방정식과 벨만 최적 방정식을 단계별로 완전 유도한다."
relations:
  - target: "book-rl-sutton-ch02"
    type: "extends"
    label: "비연관 밴딧 → 상태 전이 MDP"
---

## 1. 챕터 핵심 요약
> 이 챕터는 현대 강화학습 이론의 90%를 지탱하는 수학적 틀인 **유한 마르코프 결정 과정(Finite Markov Decision Process, Finite MDP)**을 정식화한다. 에이전트-환경 인터페이스(상태 $S_t$, 행동 $A_t$, 보상 $R_{t+1}$)와 **보상 가설(Reward Hypothesis)**을 토대로, 에피소딕(Episodic) 및 연속(Continuing) 태스크를 아우르는 할인 반환값(Discounted Return) $G_t$를 정의한다. 이어서 환경의 1-스텝 동역학 $p(s', r \mid s, a)$로부터 가치 함수 $v_\pi, q_\pi$의 자기일관성 조건인 **벨만 기댓값 방정식(Bellman Expectation Equation)**과 최적 가치 함수 $v_*, q_*$의 **벨만 최적 방정식(Bellman Optimality Equation)**을 단계별로 유도하며, 이론적 최적성과 실용적 근사(Approximation)의 간극을 짚는다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="유한 MDP 상호작용 및 벨만 방정식 백업 구조">
    <defs>
      <marker id="arrow-ch03-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch03-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch03-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Left: MDP Interaction Loop -->
    <rect x="20" y="20" width="380" height="290" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="1.8"/>
    <text x="210" y="44" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Agent–Environment Interface (Finite MDP)</text>

    <rect x="115" y="64" width="190" height="58" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="210" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">Agent</text>
    <text x="210" y="108" text-anchor="middle" font-size="11.5" fill="#1e40af">Policy: π(a | s)</text>

    <rect x="115" y="198" width="190" height="68" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="210" y="224" text-anchor="middle" font-size="14" font-weight="700" fill="#9a3412">Environment</text>
    <text x="210" y="246" text-anchor="middle" font-size="11.5" fill="#c2410c">Dynamics: p(s', r | s, a)</text>

    <!-- Action arrow -->
    <path d="M 305 93 L 362 93 L 362 232 L 309 232" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch03-main)"/>
    <text x="348" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">A_t</text>

    <!-- State & Reward arrow -->
    <path d="M 115 232 L 56 232 L 56 93 L 111 93" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch03-main)"/>
    <line x1="42" y1="162" x2="70" y2="162" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,2"/>
    <text x="82" y="146" text-anchor="middle" font-size="11.5" font-weight="700" fill="#059669">S_t, R_t</text>
    <text x="85" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ea580c">S_{t+1}, R_{t+1}</text>

    <text x="210" y="294" text-anchor="middle" font-size="11" fill="#475569">Goal: Maximize E[G_t] = E[Σ γ^k R_{t+k+1}]</text>

    <!-- Right: Bellman Backup Diagrams -->
    <rect x="424" y="20" width="416" height="290" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="1.8"/>
    <text x="632" y="44" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Bellman Backup Structure (1-Step Lookahead)</text>

    <!-- v_pi Backup (Left half of right box) -->
    <text x="526" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Bellman Expectation (v_π)</text>
    <circle cx="526" cy="94" r="11" fill="#ffffff" stroke="#059669" stroke-width="2"/>
    <text x="546" y="98" font-size="12" font-weight="700" fill="#065f46">s</text>
    <!-- Actions -->
    <line x1="518" y1="102" x2="478" y2="144" stroke="#059669" stroke-width="1.8"/>
    <line x1="526" y1="105" x2="526" y2="144" stroke="#059669" stroke-width="1.8"/>
    <line x1="534" y1="102" x2="574" y2="144" stroke="#059669" stroke-width="1.8"/>
    <text x="486" y="122" font-size="10.5" fill="#047857">π(a|s)</text>
    <circle cx="478" cy="148" r="5" fill="#059669"/>
    <circle cx="526" cy="148" r="5" fill="#059669"/>
    <circle cx="574" cy="148" r="5" fill="#059669"/>
    <!-- Transitions from middle action -->
    <line x1="523" y1="152" x2="496" y2="198" stroke="#475569" stroke-width="1.5"/>
    <line x1="529" y1="152" x2="556" y2="198" stroke="#475569" stroke-width="1.5"/>
    <text x="564" y="176" font-size="10" fill="#475569">p(s',r|s,a)</text>
    <circle cx="496" cy="206" r="10" fill="#ffffff" stroke="#059669" stroke-width="1.8"/>
    <circle cx="556" cy="206" r="10" fill="#ffffff" stroke="#059669" stroke-width="1.8"/>
    <text x="496" y="230" text-anchor="middle" font-size="11" fill="#065f46">s'</text>
    <text x="556" y="230" text-anchor="middle" font-size="11" fill="#065f46">s''</text>
    <text x="526" y="264" text-anchor="middle" font-size="11" fill="#065f46">Linear System (|S| eqs)</text>
    <text x="526" y="282" text-anchor="middle" font-size="11" fill="#047857">Σ_a π(a|s) Σ p[r + γ v_π(s')]</text>

    <!-- Divider -->
    <line x1="632" y1="58" x2="632" y2="296" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,3"/>

    <!-- v_* Backup (Right half of right box) -->
    <text x="736" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8">Bellman Optimality (v_*)</text>
    <circle cx="736" cy="94" r="11" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <text x="756" y="98" font-size="12" font-weight="700" fill="#1d4ed8">s</text>
    <line x1="728" y1="102" x2="688" y2="144" stroke="#2563eb" stroke-width="1.8"/>
    <line x1="736" y1="105" x2="736" y2="144" stroke="#2563eb" stroke-width="1.8"/>
    <line x1="744" y1="102" x2="784" y2="144" stroke="#2563eb" stroke-width="1.8"/>
    <!-- Max arc -->
    <path d="M 708 124 Q 736 136 764 124" fill="none" stroke="#db2777" stroke-width="2.2"/>
    <text x="736" y="121" text-anchor="middle" font-size="10.5" font-weight="700" fill="#db2777">max_a</text>
    <circle cx="688" cy="148" r="5" fill="#2563eb"/>
    <circle cx="736" cy="148" r="5" fill="#2563eb"/>
    <circle cx="784" cy="148" r="5" fill="#2563eb"/>
    <line x1="733" y1="152" x2="706" y2="198" stroke="#475569" stroke-width="1.5"/>
    <line x1="739" y1="152" x2="766" y2="198" stroke="#475569" stroke-width="1.5"/>
    <circle cx="706" cy="206" r="10" fill="#ffffff" stroke="#2563eb" stroke-width="1.8"/>
    <circle cx="766" cy="206" r="10" fill="#ffffff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="706" y="230" text-anchor="middle" font-size="11" fill="#1d4ed8">s'</text>
    <text x="766" y="230" text-anchor="middle" font-size="11" fill="#1d4ed8">s''</text>
    <text x="736" y="264" text-anchor="middle" font-size="11" fill="#1d4ed8">Nonlinear System (max)</text>
    <text x="736" y="282" text-anchor="middle" font-size="11" fill="#1e40af">max_a Σ p[r + γ v_*(s')]</text>
  </svg>
  <p class="diagram-caption">그림 1. 유한 MDP의 에이전트-환경 폐루프 인터페이스와 벨만 기댓값/최적 방정식의 1-스텝 백업 다이어그램</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 보상 가설(Reward Hypothesis)과 보상 설계 원칙
> **"우리가 목표와 목적이라 부르는 모든 것은 수신하는 스칼라 신호(보상)의 누적 합 기댓값을 최대화하는 것으로 잘 정식화할 수 있다."**

- **핵심 설계 원칙 ("What, Not How")**: 보상 신호는 에이전트에게 **무엇을(What)** 달성하길 원하는지 전달하는 통로이지, **어떻게(How)** 달성하길 원하는지 사전 지식을 주입하는 곳이 아니다. 예를 들어 체스에서 상대 기물을 잡는 중간 목표(Subgoal)에 보상을 주면, 에이전트는 게임에서 지는 대가를 치르더라도 기물만 잡는 편법(Reward Hacking)을 학습할 수 있다.
- **에이전트-환경 경계**: 절대적 제어권의 한계(Limit of Absolute Control)가 곧 경계다. 로봇의 모터·센서·배터리뿐 아니라 **보상 계산 메커니즘 자체도 반드시 환경 쪽에 배치**해야 에이전트가 임의로 보상을 조작할 수 없다.

### 3.2 주요 기호 및 공간 정의 요약

| 기호 | 의미 | 정의 / 공간 |
| :--- | :--- | :--- |
| $\mathcal{S}, \mathcal{S}^+$ | 비종료 상태 집합 / 종료 상태 포함 집합 | 유한 집합 ($\lvert \mathcal{S} \rvert < \infty$) |
| $\mathcal{A}(s)$ | 상태 $s$에서 선택 가능한 행동 집합 | 유한 집합 |
| $\mathcal{R}$ | 가능한 스칼라 보상 집합 | $\mathcal{R} \subset \mathbb{R}$, 유한 집합 |
| $p(s', r \mid s, a)$ | 환경의 1-스텝 결합 동역학 | $\Pr\{S_{t+1}=s', R_{t+1}=r \mid S_t=s, A_t=a\}$ |
| $G_t$ | 시점 $t$ 이후의 반환값 (Return) | $\sum_{k=0}^{T-t-1} \gamma^k R_{t+k+1}$ |
| $\gamma$ | 할인율 (Discount Rate) | $0 \le \gamma \le 1$ (연속 태스크는 $\gamma < 1$) |
| $v_\pi(s), q_\pi(s, a)$ | 정책 $\pi$의 상태 가치 / 행동 가치 함수 | $\mathbb{E}_\pi[G_t \mid S_t=s]$, $\mathbb{E}_\pi[G_t \mid S_t=s, A_t=a]$ |
| $v_*(s), q_*(s, a)$ | 최적 상태 가치 / 최적 행동 가치 함수 | $\max_\pi v_\pi(s)$, $\max_\pi q_\pi(s, a)$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 반환값(Return)의 정의와 에피소딕/연속 태스크 통합
시점 $t$ 이후 받는 보상 수열 $R_{t+1}, R_{t+2}, \dots$에 대해 에이전트는 기대 반환값 $\mathbb{E}[G_t]$를 최대화한다.

**1. 에피소딕 태스크(Episodic Task, 종료 시점 $T < \infty$)**

$$G_t = R_{t+1} + R_{t+2} + \dots + R_T$$

**2. 연속 태스크(Continuing Task, $T = \infty$)** — 단순 합은 발산할 수 있으므로 할인율 $\gamma \in [0, 1)$을 도입한다.

$$G_t = R_{t+1} + \gamma R_{t+2} + \gamma^2 R_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}$$

- 보상이 유계($\lvert R_k \rvert \le R_{\max}$)이고 $\gamma < 1$이면 $\lvert G_t \rvert \le \frac{R_{\max}}{1-\gamma} < \infty$로 항상 수렴한다.
- **극한 검증**: $\gamma = 0$이면 에이전트는 즉각적 보상 $R_{t+1}$만 신경 쓰는 **근시안적(Myopic)** 존재가 되며, $\gamma \to 1$일수록 미래 보상을 중시하는 **원시안적(Farsighted)** 존재가 된다.

**3. 통합 표기법(Unified Notation)과 재귀 관계** — 에피소드 종료 상태를 자기 자신으로만 전이하며 보상 $0$을 생성하는 **흡수 상태(Absorbing State)**로 간주하면 두 경우를 하나로 통합할 수 있다($T=\infty$와 $\gamma=1$이 동시에 성립하는 경우만 제외).

$$G_t = \sum_{k=0}^{T-t-1} \gamma^k R_{t+k+1}$$

   이 정의로부터 모든 가치 방정식의 출발점이 되는 **반환값의 재귀 항등식**이 즉시 유도된다.

$$G_t = R_{t+1} + \gamma \left( R_{t+2} + \gamma R_{t+3} + \dots \right) = R_{t+1} + \gamma G_{t+1}$$

### 4.2 마르코프 성질(Markov Property)과 4-인자 동역학 $p(s', r \mid s, a)$
일반적인 인과 환경의 응답은 전체 과거 이력에 의존한다: $\Pr\{R_{t+1}=r, S_{t+1}=s' \mid S_0, A_0, R_1, \dots, S_t, A_t\}$. 상태 신호가 미래 예측에 필요한 모든 과거 정보를 압축해 담고 있어 경로 독립성(Independence of Path)을 만족할 때 이를 **마르코프 성질**이라 한다.

$$\Pr\{R_{t+1}=r, S_{t+1}=s' \mid S_0, A_0, \dots, S_t=s, A_t=a\} = p(s', r \mid s, a)$$

2판에서는 1판의 분리 표기($P_{ss'}^a, R_{ss'}^a$) 대신 결합 분포 $p(s', r \mid s, a)$를 기본으로 삼으며, 이로부터 나머지 모든 환경 통계량을 주변화(Marginalization)로 도출할 수 있다.

**1. 상태 전이 확률(State-Transition Probabilities)**

$$p(s' \mid s, a) = \Pr\{S_{t+1}=s' \mid S_t=s, A_t=a\} = \sum_{r \in \mathcal{R}} p(s', r \mid s, a)$$

**2. 상태-행동 기대 보상**

$$r(s, a) = \mathbb{E}[R_{t+1} \mid S_t=s, A_t=a] = \sum_{r \in \mathcal{R}} r \sum_{s' \in \mathcal{S}} p(s', r \mid s, a)$$

**3. 상태-행동-다음상태 기대 보상**

$$r(s, a, s') = \mathbb{E}[R_{t+1} \mid S_t=s, A_t=a, S_{t+1}=s'] = \frac{\sum_{r \in \mathcal{R}} r \, p(s', r \mid s, a)}{p(s' \mid s, a)}$$

### 4.3 벨만 기댓값 방정식(Bellman Expectation Equations) 단계별 유도
정책 $\pi$ 하에서의 상태 가치 함수와 행동 가치 함수는 다음과 같이 정의된다.

$$v_\pi(s) = \mathbb{E}_\pi \left[ G_t \mid S_t = s \right], \qquad q_\pi(s, a) = \mathbb{E}_\pi \left[ G_t \mid S_t = s, A_t = a \right]$$

#### $v_\pi(s)$의 벨만 방정식 유도 (Eq. 3.12)
**Step 1.** 반환값의 재귀 관계 $G_t = R_{t+1} + \gamma G_{t+1}$을 대입한다.

$$v_\pi(s) = \mathbb{E}_\pi \left[ R_{t+1} + \gamma G_{t+1} \mid S_t = s \right]$$

**Step 2.** 전체 기댓값의 법칙(Law of Total Expectation)을 적용해 행동 $A_t = a$, 다음 상태 $S_{t+1} = s'$, 보상 $R_{t+1} = r$에 대해 전개한다.

$$v_\pi(s) = \sum_{a \in \mathcal{A}(s)} \pi(a \mid s) \sum_{s' \in \mathcal{S}^+} \sum_{r \in \mathcal{R}} p(s', r \mid s, a) \left[ r + \gamma \, \mathbb{E}_\pi \left[ G_{t+1} \mid S_{t+1} = s' \right] \right]$$

**Step 3.** 마르코프 성질에 의해 $\mathbb{E}_\pi[G_{t+1} \mid S_{t+1}=s', S_t=s, A_t=a] = \mathbb{E}_\pi[G_{t+1} \mid S_{t+1}=s'] = v_\pi(s')$이므로 최종 식을 얻는다.

$$v_\pi(s) = \sum_{a} \pi(a \mid s) \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_\pi(s') \right], \quad \forall s \in \mathcal{S}$$

#### $v_\pi$와 $q_\pi$의 상호 관계 및 $q_\pi$의 벨만 방정식 (Exercises 3.8, 3.12, 3.13)
백업 다이어그램을 두 단계로 분해하면 $v_\pi$와 $q_\pi$ 사이의 대칭적 연결 고리가 명확해진다.

$$v_\pi(s) = \sum_{a} \pi(a \mid s) q_\pi(s, a)$$

$$q_\pi(s, a) = \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_\pi(s') \right]$$

첫째 식을 둘째 식의 $v_\pi(s')$에 대입하면 **$q_\pi$의 벨만 기댓값 방정식**이 완성된다.

$$q_\pi(s, a) = \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma \sum_{a'} \pi(a' \mid s') q_\pi(s', a') \right]$$

- **수학적 구조**: 고정된 정책 $\pi$에 대해 $v_\pi$의 벨만 방정식은 $\lvert \mathcal{S} \rvert$개의 미지수에 대한 **$\lvert \mathcal{S} \rvert$개의 선형 연립방정식**이며, $\gamma < 1$이거나 모든 상태에서 종료가 보장되면 **유일해(Unique Solution)**를 갖는다.

### 4.4 벨만 최적 방정식(Bellman Optimality Equations) 단계별 유도
정책 간의 부분 순서(Partial Ordering)를 $\pi \ge \pi' \iff \forall s \in \mathcal{S}, \; v_\pi(s) \ge v_{\pi'}(s)$로 정의할 때, 유한 MDP에는 모든 다른 정책보다 크거나 같은 **최적 정책 $\pi_*$**가 항상 하나 이상 존재한다. 여러 최적 정책이 존재하더라도 이들은 모두 **유일한 최적 가치 함수 $v_*, q_*$**를 공유한다.

$$v_*(s) = \max_{\pi} v_\pi(s), \qquad q_*(s, a) = \max_{\pi} q_\pi(s, a)$$

#### $v_*(s)$의 벨만 최적 방정식 유도 (Eq. 3.16–3.17)
최적 정책 하에서는 각 상태에서 최적 행동 가치를 달성하는 행동을 선택해야 하므로 $v_*(s) = \max_{a \in \mathcal{A}(s)} q_{\pi_*}(s, a)$가 성립한다.

$$v_*(s) = \max_{a \in \mathcal{A}(s)} \mathbb{E}_{\pi_*} \left[ R_{t+1} + \gamma G_{t+1} \mid S_t = s, A_t = a \right]$$

$$v_*(s) = \max_{a \in \mathcal{A}(s)} \mathbb{E} \left[ R_{t+1} + \gamma v_*(S_{t+1}) \mid S_t = s, A_t = a \right]$$

$$v_*(s) = \max_{a \in \mathcal{A}(s)} \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma v_*(s') \right]$$

마찬가지로 $q_*(s, a) = \mathbb{E}[R_{t+1} + \gamma v_*(S_{t+1}) \mid S_t=s, A_t=a]$에 $v_*(s') = \max_{a'} q_*(s', a')$를 대입하면 **$q_*$의 벨만 최적 방정식**을 얻는다.

$$q_*(s, a) = \sum_{s', r} p(s', r \mid s, a) \left[ r + \gamma \max_{a'} q_*(s', a') \right]$$

- **비선형성**: $\max_a$ 연산자 때문에 벨만 최적 방정식은 $\lvert \mathcal{S} \rvert$개의 **비선형(Nonlinear) 연립방정식**이며, 닫힌 형태(Closed-Form)의 선형 대수 해법이 아니라 Ch. 4의 반복적 동적 계획법(DP)이나 Ch. 5~6의 학습법으로 풀어야 한다.
- **$v_*$ vs $q_*$의 의사결정 비용 차이**:
  - $v_*$를 알면 **1-스텝 선행 탐색(One-Step Lookahead)** $\pi_*(s) = \arg\max_a \sum_{s', r} p(s', r \mid s, a)[r + \gamma v_*(s')]$만으로 장기 최적 행동을 찾을 수 있으나, 여전히 환경 모델 $p(s', r \mid s, a)$가 필요하다.
  - $q_*$를 알면 모든 1-스텝 탐색 결과가 캐싱되어 있으므로 **모델 없이도** $\pi_*(s) = \arg\max_a q_*(s, a)$로 즉시 최적 행동을 선택할 수 있다(Ch. 5~6 모델 프리 제어의 핵심 이유).

#### 구체적 적용 예시: 재활용 로봇(Recycling Robot)의 벨만 최적 방정식
상태 $\mathcal{S}=\{h, l\}$, 행동 $\mathcal{A}(h)=\{s, w\}$, $\mathcal{A}(l)=\{s, w, re\}$에 대해 Table 3.1의 전이 확률을 Eq. (3.17)에 대입하면 다음의 2원 비선형 연립방정식을 얻는다.

$$v_*(h) = \max \left\{ r_s + \gamma \left[ \alpha v_*(h) + (1-\alpha) v_*(l) \right], \; r_w + \gamma v_*(h) \right\}$$

$$v_*(l) = \max \left\{ \beta r_s - 3(1-\beta) + \gamma \left[ (1-\beta) v_*(h) + \beta v_*(l) \right], \; r_w + \gamma v_*(l), \; \gamma v_*(h) \right\}$$

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 연속 태스크와 에피소딕 태스크에서 모든 보상에 상수 $c$를 더하면($R_t' = R_t + c$) 최적 정책이 변하는가? (Exercises 3.10, 3.11)**
> - *생각해볼 점*: 할인된 연속 태스크($T=\infty, \gamma<1$)와 종료 시점 $T$가 정책에 따라 달라지는 에피소딕 태스크(예: 미로 탈출)에서 $G_t'$를 각각 전개해보라.
> - *핵심 힌트 및 해설*:
>   1. **연속 태스크**: $G_t' = \sum_{k=0}^\infty \gamma^k (R_{t+k+1} + c) = G_t + \frac{c}{1-\gamma}$. 모든 상태와 모든 정책의 가치에 동일한 상수 $v_c = \frac{c}{1-\gamma}$가 더해지므로 **최적 정책은 전혀 변하지 않는다**.
>   2. **에피소딕 태스크**: $G_t' = G_t + c \sum_{k=0}^{T-t-1} \gamma^k$. 에피소드 길이 $T$가 정책에 의존하므로, $c > 0$을 더하면 에이전트가 **종료하지 않고 미로 안에서 맴돌며 공짜 보상 $c$를 무한히 챙기려는 왜곡된 정책**을 학습한다! 따라서 에피소딕 태스크에서는 보상의 절대 부호(예: 매 스텝 $-1$ 페널티)가 결정적이다.

> **고민 2. 미로 탈출 에피소딕 태스크에서 탈출 시 $+1$, 나머지 스텝은 $0$으로 보상을 주고 할인 없이($\gamma=1$) 학습시키면 왜 에이전트가 빠르게 탈출하지 않는가? (Exercise 3.5)**
> - *생각해볼 점*: 10스텝 만에 탈출하는 정책과 10,000스텝 만에 탈출하는 정책의 반환값 $G_0$를 비교해보라.
> - *핵심 힌트 및 해설*: $\gamma=1$이면 언젠가 탈출하기만 하면 걸린 시간과 무관하게 반환값이 항상 $G_0 = +1$로 동일하다. 따라서 "최대한 빨리 탈출하라"는 의도가 보상 함수에 전혀 반영되지 않았다. 이를 해결하려면 매 스텝 $-1$ 페널티를 주거나 $\gamma < 1$을 도입해 탈출이 늦어질수록 반환값 $\gamma^{T-1}$이 줄어들도록 설계해야 한다.

> **고민 3. $5 \times 5$ Gridworld(Figure 3.8)에서 최적 정책 하의 최고 가치 상태 $A$의 값 $v_*(A) \approx 24.4$를 손으로 정확히 계산해보라. (Exercise 3.17)**
> - *생각해볼 점*: $A$에서 출발하면 보상 $+10$을 받고 $A'$로 이동한다. $A'$에서 $A$로 되돌아오는 최단 경로는 몇 스텝인가?
> - *핵심 힌트 및 해설*: $A$는 $(0,1)$, $A'$는 $(4,1)$에 위치하므로 $A' \to A$는 북쪽으로 정확히 $4$스텝(보상 $0$을 4번) 이동한 뒤 다시 $A$에서 $+10$을 받는 **주기 5 스텝의 루프**를 이룬다. 따라서 $\gamma = 0.9$일 때 $v_*(A) = 10 + \gamma^5 \cdot 10 + \gamma^{10} \cdot 10 + \dots = \frac{10}{1 - 0.9^5} = \frac{10}{1 - 0.59049} \approx 24.419$로 그림의 $24.4$와 정확히 일치한다.

> **고민 4. 카메라가 고장 나 아무 영상도 못 받는 시각 시스템은 마르코프 상태에 접근할 수 있는가? (Exercise 3.6)**
> - *생각해볼 점*: 마르코프 성질은 "세상의 모든 진실(Hidden State)을 다 아는 것"인가, 아니면 "과거 관측 이력을 모두 기억했을 때와 동일한 예측력을 갖는 것"인가?
> - *핵심 힌트 및 해설*: 드로우 포커(Example 3.6)에서 강조하듯, 마르코프 성질은 숨겨진 상태(상대 패)를 아는 것이 아니라 **관측 가능한 과거 이력($S_0, A_0, \dots, S_t$)을 잊지 않고 현재 상태에 요약했는지**의 성질이다. 카메라가 하루 종일 고장 나 아무 관측도 들어오지 않았다면 과거 이력 자체가 비어 있으므로, 사소하게(Trivially) 현재 빈 상태는 과거 이력과 동일한 예측력을 갖는다(단, 작업 수행에는 무용하다).

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 4 (Dynamic Programming)**: Ch. 3에서 유도한 벨만 기댓값/최적 방정식의 등호($=$)를 대입 연산자($\leftarrow$)로 바꾸어 정책 반복과 가치 반복 알고리즘을 구성한다.
- **Ch. 5 & Ch. 6 (MC / TD Learning)**: 환경 동역학 $p(s', r \mid s, a)$를 모르는 모델 프리 환경에서 표본 궤적으로 $q_\pi, q_*$를 직접 추정한다.
- **최적 제어 이론과의 연결**: 연속 시간·연속 상태 MDP에서의 벨만 최적 방정식은 고전 역학과 최적 제어의 **해밀턴-야코비-벨만(Hamilton–Jacobi–Bellman, HJB) 편미분방정식**에 정확히 대응한다.
- **POMDP 및 현대 Deep RL**: 마르코프 성질이 깨지는 부분 관측 환경(POMDP)에서는 관측 이력을 RNN/Transformer 또는 Belief State로 인코딩하여 근사 마르코프 상태를 구성한다.

## 7. 핵심 정리 체크리스트
- [ ] 에피소딕 태스크와 연속 태스크의 반환값 $G_t$를 흡수 상태 개념으로 통합 표기하고 재귀식 $G_t = R_{t+1} + \gamma G_{t+1}$을 유도할 수 있다.
- [ ] 4-인자 결합 동역학 $p(s', r \mid s, a)$로부터 $p(s' \mid s, a)$, $r(s, a)$, $r(s, a, s')$를 주변화로 도출할 수 있다.
- [ ] $v_\pi, q_\pi$의 벨만 기댓값 방정식과 $v_*, q_*$의 벨만 최적 방정식을 전체 기댓값의 법칙으로 단계별 유도하고 백업 다이어그램으로 그릴 수 있다.
- [ ] $v_*$ 대신 $q_*$를 알면 환경 모델 없이도 최적 행동을 선택할 수 있는 이유를 수식으로 설명할 수 있다.
