---
id: "book-rl-sutton-ch06"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 6"
title: "Ch. 6 시간차 학습 (Temporal-Difference Learning: TD(0) · SARSA · Q-Learning)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Temporal-Difference", "TD(0)", "SARSA", "Q-Learning", "Expected SARSA", "Bootstrapping", "Certainty-Equivalence", "Afterstates"]
summary: "강화학습의 가장 독창적 핵심 아이디어인 시간차 학습(TD)을 정립한다. 모델 프리 표본 백업(MC)과 부트스트래핑(DP)을 결합한 TD(0) 예측, 배치 학습에서의 확실성 등가(Certainty-Equivalence) 최적성, 온폴리시 SARSA와 오프폴리시 Q-Learning(및 Expected SARSA), 그리고 사후 상태(Afterstate) 가치 함수를 수식으로 완전 정리한다."
relations:
  - target: "book-rl-sutton-ch05"
    type: "extends"
    label: "MC + DP 부트스트래핑 → TD"
---

## 1. 챕터 핵심 요약
> **시간차 학습(Temporal-Difference Learning, TD)**은 강화학습 분야에서 가장 중심적이고 독창적인 아이디어로, **몬테카를로(MC)의 모델 프리 표본 학습**과 **동적 계획법(DP)의 부트스트래핑(Bootstrapping)**을 결합한다. 에피소드가 끝날 때까지 기다리지 않고 단 1스텝 뒤의 보상 $R_{t+1}$과 다음 상태 추정치 $V(S_{t+1})$만으로 온라인 갱신을 수행한다. 이 챕터는 $\text{TD}(0)$ 예측과 배치 학습 시 $\text{TD}(0)$가 **최대우도 MDP 모델의 확실성 등가(Certainty-Equivalence) 추정치**로 수렴하는 이유를 분석하고, GPI 틀 안에서 **온폴리시 SARSA**, **오프폴리시 Q-Learning**, **Expected SARSA**, 그리고 **사후 상태(Afterstate) 가치 함수**를 유도·비교한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 336" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="TD(0), SARSA, Q-Learning의 MC+DP 결합 및 백업 구조 비교">
    <defs>
      <marker id="arrow-ch06-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch06-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-ch06-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
    </defs>

    <!-- Top Synthesis: MC + DP -> TD -->
    <rect x="24" y="18" width="236" height="72" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="142" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#9a3412">Monte Carlo (Ch. 5)</text>
    <text x="142" y="66" text-anchor="middle" font-size="11.5" fill="#c2410c">Model-Free Sample Backup</text>

    <rect x="600" y="18" width="236" height="72" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="718" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">Dynamic Programming (Ch. 4)</text>
    <text x="718" y="66" text-anchor="middle" font-size="11.5" fill="#1e40af">1-Step Bootstrapping</text>

    <rect x="308" y="18" width="244" height="72" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="430" y="42" text-anchor="middle" font-size="14" font-weight="700" fill="#065f46">Temporal-Difference (TD)</text>
    <text x="430" y="62" text-anchor="middle" font-size="11.5" fill="#047857">Online · Model-Free · Bootstrap</text>
    <text x="430" y="79" text-anchor="middle" font-size="11" font-weight="600" fill="#065f46">δ_t = R_{t+1} + γV(S_{t+1}) - V(S_t)</text>

    <line x1="260" y1="54" x2="304" y2="54" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch06-main)"/>
    <line x1="600" y1="54" x2="556" y2="54" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch06-main)"/>

    <!-- Three Control/Prediction Cards Below -->
    <!-- Card 1: TD(0) Prediction -->
    <rect x="24" y="128" width="250" height="190" rx="12" fill="#f8fafc" stroke="#059669" stroke-width="2"/>
    <text x="149" y="152" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">1. TD(0) Prediction (v_π)</text>
    <circle cx="149" cy="180" r="9" fill="#ffffff" stroke="#059669" stroke-width="2"/>
    <text x="174" y="184" font-size="11" fill="#065f46">S_t</text>
    <line x1="149" y1="189" x2="149" y2="215" stroke="#059669" stroke-width="1.8"/>
    <circle cx="149" cy="218" r="4.5" fill="#059669"/>
    <line x1="149" y1="222" x2="149" y2="246" stroke="#059669" stroke-width="1.8"/>
    <text x="176" y="238" font-size="10.5" fill="#047857">R_{t+1}</text>
    <circle cx="149" cy="255" r="9" fill="#ffffff" stroke="#059669" stroke-width="2"/>
    <text x="178" y="259" font-size="11" fill="#065f46">S_{t+1}</text>
    <text x="149" y="286" text-anchor="middle" font-size="11" font-weight="600" fill="#065f46">Target: R_{t+1} + γV(S_{t+1})</text>
    <text x="149" y="304" text-anchor="middle" font-size="10.5" fill="#475569">Batch → Certainty Equivalence</text>

    <!-- Card 2: SARSA (On-Policy) -->
    <rect x="305" y="128" width="250" height="190" rx="12" fill="#f8fafc" stroke="#2563eb" stroke-width="2"/>
    <text x="430" y="152" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">2. SARSA (On-Policy Control)</text>
    <circle cx="430" cy="176" r="5" fill="#2563eb"/>
    <text x="466" y="180" font-size="11" fill="#1d4ed8">(S_t, A_t)</text>
    <line x1="430" y1="181" x2="430" y2="207" stroke="#2563eb" stroke-width="1.8"/>
    <text x="458" y="198" font-size="10.5" fill="#1e40af">R_{t+1}</text>
    <circle cx="430" cy="216" r="9" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <text x="458" y="220" font-size="11" fill="#1d4ed8">S_{t+1}</text>
    <line x1="430" y1="225" x2="430" y2="251" stroke="#2563eb" stroke-width="1.8"/>
    <circle cx="430" cy="255" r="5" fill="#2563eb"/>
    <text x="478" y="259" font-size="11" fill="#1d4ed8">(S_{t+1}, A_{t+1})</text>
    <text x="430" y="286" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">Target: R_{t+1} + γQ(S', A')</text>
    <text x="430" y="304" text-anchor="middle" font-size="10.5" fill="#475569">Safe path (accounts for ε-explore)</text>

    <!-- Card 3: Q-Learning (Off-Policy) -->
    <rect x="586" y="128" width="250" height="190" rx="12" fill="#f8fafc" stroke="#db2777" stroke-width="2"/>
    <text x="711" y="152" text-anchor="middle" font-size="13" font-weight="700" fill="#9d174d">3. Q-Learning (Off-Policy Control)</text>
    <circle cx="711" cy="176" r="5" fill="#db2777"/>
    <text x="747" y="180" font-size="11" fill="#9d174d">(S_t, A_t)</text>
    <line x1="711" y1="181" x2="711" y2="207" stroke="#db2777" stroke-width="1.8"/>
    <text x="739" y="198" font-size="10.5" fill="#be185d">R_{t+1}</text>
    <circle cx="711" cy="216" r="9" fill="#ffffff" stroke="#db2777" stroke-width="2"/>
    <text x="739" y="220" font-size="11" fill="#9d174d">S_{t+1}</text>
    <line x1="704" y1="223" x2="676" y2="251" stroke="#db2777" stroke-width="1.8"/>
    <line x1="711" y1="225" x2="711" y2="251" stroke="#db2777" stroke-width="1.8"/>
    <line x1="718" y1="223" x2="746" y2="251" stroke="#db2777" stroke-width="1.8"/>
    <path d="M 688 238 Q 711 248 734 238" fill="none" stroke="#1e293b" stroke-width="2"/>
    <text x="711" y="236" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e293b">max</text>
    <circle cx="676" cy="255" r="4.5" fill="#db2777"/>
    <circle cx="711" cy="255" r="4.5" fill="#db2777"/>
    <circle cx="746" cy="255" r="4.5" fill="#db2777"/>
    <text x="711" y="286" text-anchor="middle" font-size="11" font-weight="600" fill="#9d174d">Target: R_{t+1} + γ max_a Q(S', a)</text>
    <text x="711" y="304" text-anchor="middle" font-size="10.5" fill="#475569">Directly learns q_* (no IS needed)</text>

    <!-- Down arrows from TD -->
    <line x1="360" y1="90" x2="149" y2="124" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch06-green)"/>
    <line x1="430" y1="90" x2="430" y2="124" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch06-blue)"/>
    <line x1="500" y1="90" x2="711" y2="124" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch06-main)"/>
  </svg>
  <p class="diagram-caption">그림 1. MC(표본 백업)와 DP(부트스트래핑)의 결합으로서의 TD(0), 온폴리시 SARSA, 오프폴리시 Q-Learning 백업 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 "추측으로부터 추측을 배운다(Learning a Guess from a Guess)"
Example 6.1(퇴근 운전 시간 예측)에서 사무실을 나설 때 총 30분 걸릴 것이라 예측했는데, 주차장에 내려가 보니 비가 와서 앞으로 35분(총 40분) 걸릴 것 같다면, **집에 도착할 때까지 기다리지 않고도** 이미 사무실 출발 시점의 예측을 30분에서 40분 쪽으로 즉시 수정할 수 있다. 이것이 TD 학습의 본질이다.

| 방법론 | 타깃(Target) | 환경 모델 필요 | 부트스트래핑 | 온라인(스텝별) 갱신 | 연속 태스크 가능 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **DP** (Ch. 4) | $\mathbb{E}_\pi[R_{t+1} + \gamma V(S_{t+1})]$ | 필요 (Full Backup) | 예 | 가능 (비동기) | 예 |
| **MC** (Ch. 5) | $G_t = \sum_{k=0}^{T-t-1} \gamma^k R_{t+k+1}$ | 불필요 (Sample) | 아니오 | 불가 (에피소드 종료 후) | 불가 |
| **TD(0)** (Ch. 6) | $R_{t+1} + \gamma V(S_{t+1})$ | 불필요 (Sample) | 예 | **예 (매 스텝 즉시)** | **예** |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 $\text{TD}(0)$ 예측과 MC·DP 타깃의 통합적 이해
비정상 환경에 적합한 상수-$\alpha$ Every-Visit MC 갱신식은 다음과 같다(Eq. 6.1).

$$V(S_t) \leftarrow V(S_t) + \alpha \left[ G_t - V(S_t) \right]$$

반면 가장 단순한 1-스텝 시간차 방법인 **$\text{TD}(0)$**는 실제 반환값 $G_t$ 대신 1-스텝 부트스트래핑 타깃 $R_{t+1} + \gamma V(S_{t+1})$을 사용한다(Eq. 6.2).

$$V(S_t) \leftarrow V(S_t) + \alpha \left[ R_{t+1} + \gamma V(S_{t+1}) - V(S_t) \right]$$

여기서 괄호 안의 항을 **TD 오차(TD Error)**라 부른다.

$$\delta_t = R_{t+1} + \gamma V(S_{t+1}) - V(S_t)$$

#### 왜 MC, DP, TD는 동일한 방정식의 세 가지 근사인가? (Eq. 6.3–6.4)

$$v_\pi(s) = \mathbb{E}_\pi \left[ G_t \mid S_t = s \right] = \mathbb{E}_\pi \left[ R_{t+1} + \gamma v_\pi(S_{t+1}) \mid S_t = s \right]$$

- **MC 타깃 ($G_t$)**: 첫째 식의 기댓값을 **단일 표본 반환값**으로 근사(표본 추출 O, 부트스트래핑 X).
- **DP 타깃 ($\mathbb{E}_\pi[R_{t+1} + \gamma V(S_{t+1})]$)**: 둘째 식의 기댓값은 모델로 정확히 계산하되, 미지의 $v_\pi(S_{t+1})$을 **현재 추정치 $V(S_{t+1})$**로 근사(표본 추출 X, 부트스트래핑 O).
- **TD 타깃 ($R_{t+1} + \gamma V(S_{t+1})$)**: 둘째 식의 **기댓값을 표본으로, $v_\pi$를 $V$로 동시에 근사**(표본 추출 O, 부트스트래핑 O).

- **수렴성**: 고정된 정책 $\pi$에 대해 표 형식(Tabular) $\text{TD}(0)$는 $\alpha$가 Robbins–Monro 조건(Eq. 2.7)을 만족하면 확률 $1$로 $v_\pi$에 수렴하며, 충분히 작은 상수 $\alpha$에서는 평균적으로 $v_\pi$에 수렴한다.
- **편향-분산 트레이드오프**: MC 타깃 $G_t$는 비편향(Unbiased)이지만 에피소드 끝까지의 모든 확률적 행동·전이 잡음이 누적되어 **분산이 크다**. 반면 TD 타깃은 현재 추정치 $V(S_{t+1})$에 의존하므로 초기에는 **편향(Bias)**이 있지만, 오직 1-스텝의 확률성만 포함하므로 **분산이 훨씬 작아** 실전(Random Walk, Example 6.2)에서 훨씬 빠르게 수렴한다.

### 4.2 배치 학습(Batch Updating)에서의 $\text{TD}(0)$ 최적성: 확실성 등가(Certainty Equivalence)
유한한 에피소드 배치(Batch)를 수렴할 때까지 반복 학습할 때, 배치 MC와 배치 $\text{TD}(0)$는 **서로 다른 결정론적 해**로 수렴한다.

#### Example 6.4 (You are the Predictor) 분석
8개의 에피소드: `(A, 0, B, 0)` 1회, `(B, 1)` 6회, `(B, 0)` 1회를 관측했다고 하자.
- 두 방법 모두 $V(B) = \frac{6}{8} = \frac{3}{4}$로 일치한다.
- **배치 MC의 해 ($V(A) = 0$)**: 상태 $A$는 한 번 방문되었고 그때의 실제 반환값이 $0$이었으므로, **훈련 데이터의 실제 반환값에 대한 평균제곱오차(MSE)를 최소화**하는 해 $V(A) = 0$을 준다.
- **배치 $\text{TD}(0)$의 해 ($V(A) = \frac{3}{4}$)**: 데이터로부터 마르코프 과정의 **최대우도 모델(Maximum-Likelihood Model)**—$A \to B$ 확률 $100\%$($r=0$), $B \to \text{종료}$ 확률 $75\%$($r=1$), $25\%$($r=0$)—을 구성했을 때 정확히 계산되는 가치인 **확실성 등가 추정치(Certainty-Equivalence Estimate)** $V(A) = 0 + V(B) = \frac{3}{4}$로 수렴한다.

- **계산 복잡도의 기적**: $N$개 상태에서 최대우도 모델을 명시적으로 구축하고 연립방정식을 풀려면 $O(N^2)$ 메모리와 $O(N^3)$ 연산이 필요하지만, 배치 $\text{TD}(0)$는 **오직 $O(N)$ 메모리**만으로 정확히 동일한 확실성 등가 해로 수렴한다!

### 4.3 SARSA: 온폴리시(On-Policy) TD 제어
모델 프리 제어를 위해 상태-행동 쌍 $(S_t, A_t)$의 전이 5-튜플 **$(S_t, A_t, R_{t+1}, S_{t+1}, A_{t+1})$**에 대해 $\text{TD}(0)$를 적용한다(Eq. 6.5).

$$Q(S_t, A_t) \leftarrow Q(S_t, A_t) + \alpha \left[ R_{t+1} + \gamma Q(S_{t+1}, A_{t+1}) - Q(S_t, A_t) \right]$$

- **동작 원리**: 현재 정책(예: $\varepsilon$-greedy)으로 $A_t$를 선택해 $R_{t+1}, S_{t+1}$을 관측하고, **다시 같은 정책으로 다음 행동 $A_{t+1}$을 실제로 선택한 뒤** $Q(S_{t+1}, A_{t+1})$을 부트스트래핑 타깃으로 사용한다.
- **MC 대비 결정적 강점 (Windy Gridworld, Example 6.5)**: 모든 정책에서 에피소드가 종료된다는 보장이 없는 환경에서 MC는 무한 루프 정책에 갇히면 영원히 학습하지 못하지만, SARSA는 에피소드 도중 매 스텝마다 나쁜 행동의 가치를 즉시 깎아 스스로 탈출한다.
- **수렴 조건 (GLIE)**: 모든 $(s, a)$ 쌍이 무한 번 방문되고 정책이 극한에서 탐욕 정책으로 수렴하면(예: $\varepsilon_t = 1/t$), 확률 $1$로 $q_*$와 $\pi_*$에 수렴한다.

### 4.4 Q-Learning: 오프폴리시(Off-Policy) TD 제어 (Watkins, 1989)
강화학습 역사의 최대 돌파구 중 하나인 **1-스텝 Q-Learning**은 다음 행동 $A_{t+1}$의 가치 대신 **다음 상태에서 가능한 모든 행동 중 최대 가치 $\max_a Q(S_{t+1}, a)$**를 타깃으로 사용한다(Eq. 6.6).

$$Q(S_t, A_t) \leftarrow Q(S_t, A_t) + \alpha \left[ R_{t+1} + \gamma \max_{a \in \mathcal{A}(S_{t+1})} Q(S_{t+1}, a) - Q(S_t, A_t) \right]$$

- **왜 오프폴리시인가?**: 행동 선택은 탐험적 행동 정책 $\mu$($\varepsilon$-greedy 등)를 따르지만, 가치 갱신 타깃은 행동 정책과 무관하게 **탐욕적 목표 정책 $\pi(s') = \arg\max_a Q(s', a)$**를 가정하므로, 학습된 $Q$가 행동 정책에 독립적으로 **최적 행동 가치 $q_*$를 직접 근사**한다.
- **중요도 샘플링이 불필요한 이유**: MC와 달리 1-스텝 부트스트래핑을 쓰며, 이미 $(S_t, A_t)$ 조건부에서 $R_{t+1}, S_{t+1}$은 환경 동역학 $p(s', r \mid S_t, A_t)$에만 의존하고 $S_{t+1}$ 이후의 행동은 $\max_a$로 해석적으로 취하므로 **행동 정책 $\mu$와 목표 정책 $\pi$의 비율 보정($\rho$)이 전혀 필요 없다**!
- **수렴성**: 모든 $(s, a)$ 쌍이 무한 번 갱신되고 스텝 크기가 Robbins–Monro 조건을 만족하면, 행동 정책과 무관하게 확률 $1$로 $Q \to q_*$로 수렴한다(Watkins & Dayan, 1992).

#### SARSA vs Q-Learning 실전 비교: 절벽 걷기(Cliff Walking, Example 6.6)
- $\varepsilon=0.1$ 고정 $\varepsilon$-greedy 탐험 시:
  - **Q-Learning (Off-Policy)**: 절벽 바로 옆을 스치는 **이론적 최단 경로(Optimal Path)**의 가치를 학습하지만, 실제 행동 시 $\varepsilon$ 확률로 무작위 탐험을 하다가 절벽으로 떨어져 $-100$ 페널티를 자주 받으므로 **온라인 성능(Episode Reward)은 SARSA보다 낮다**.
  - **SARSA (On-Policy)**: 자신이 $\varepsilon$ 확률로 실수(탐험)할 것임을 타깃 $Q(S_{t+1}, A_{t+1})$에 직접 반영하므로, 절벽에서 멀리 떨어진 **안전한 우회 경로(Safe Path)**를 학습하여 더 높은 온라인 보상을 얻는다. ($\varepsilon \to 0$으로 감쇠시키면 둘 다 최적 경로로 수렴한다.)

### 4.5 Expected SARSA (Exercise 6.10)와 사후 상태(Afterstate) 가치 함수
1. **Expected SARSA**: SARSA의 $Q(S_{t+1}, A_{t+1})$ 대신 다음 상태 $S_{t+1}$에서의 현재 정책 $\pi$에 대한 **기댓값**을 사용한다.

$$Q(S_t, A_t) \leftarrow Q(S_t, A_t) + \alpha \left[ R_{t+1} + \gamma \sum_{a \in \mathcal{A}(S_{t+1})} \pi(a \mid S_{t+1}) Q(S_{t+1}, a) - Q(S_t, A_t) \right]$$

   - **해석**: $\pi$를 행동 정책과 같게 두면 On-Policy(SARSA의 행동 선택 분산을 완전히 제거해 더 큰 $\alpha$와 빠른 수렴 가능), $\pi$를 탐욕 정책으로 두면 정확히 **Q-Learning으로 환원**되는 통합 알고리즘이다!

2. **사후 상태 가치 함수 (Afterstate Value Functions, Section 6.6)**:
   틱택토나 Jack's Car Rental(Example 4.2)처럼 **내 행동의 즉각적·결정론적 효과는 알지만 그 뒤의 환경/상대 반응은 모르는 경우**, 행동 직후의 중간 상태인 **사후 상태(Afterstate)**에 대해 가치 함수를 정의하면 서로 다른 여러 $(s, a)$ 쌍이 동일한 사후 상태로 합쳐져 경험 공유와 학습 속도가 획기적으로 향상된다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. Random Walk(Figure 6.6)에서 첫 번째 에피소드 종료 직후 오직 $V(A)$만 변하고 $V(B), V(C), V(D), V(E)$는 모두 초기값 $0.5$ 그대로였다. 첫 에피소드에서 정확히 무슨 일이 일어났으며 $V(A)$는 얼마로 변했는가? (Exercise 6.2)**
> - *생각해볼 점*: 모든 비종료 상태가 $V(s)=0.5$로 초기화되어 있고, 내부 전이 보상은 모두 $0$ ($\gamma=1$)이다.
> - *핵심 힌트 및 해설*: 비종료 상태 $s \to s'$ 전이에서는 $R=0$, $V(s)=V(s')=0.5$이므로 TD 오차 $\delta = 0 + 0.5 - 0.5 = 0$이 되어 아무 값도 변하지 않는다! 오직 **종료 상태($V(\text{terminal})=0$)로 빠져나가는 마지막 스텝**에서만 오차가 $0$이 아니게 된다. $V(A)$만 변했으므로 첫 에피소드는 **왼쪽 종료 상태로 끝났음**($A \to \text{Left}, R=0$)을 알 수 있으며, $\alpha=0.1$일 때 $V(A) \leftarrow 0.5 + 0.1(0 + 0 - 0.5) = 0.45$로 변했다.

> **고민 2. Random Walk 학습 곡선(Figure 6.7)에서 큰 $\alpha$($\alpha=0.15$)를 쓴 $\text{TD}(0)$의 RMS 오차가 처음엔 내려가다가 다시 올라가는 이유는 무엇인가? (Exercise 6.4)**
> - *생각해볼 점*: 초기값 $V(s)=0.5$는 5개 상태의 참값 $(\frac{1}{6}, \frac{2}{6}, \frac{3}{6}, \frac{4}{6}, \frac{5}{6})$의 정중앙에 놓여 있다!
> - *핵심 힌트 및 해설*: 초기값 $0.5$가 우연히 매우 좋은(낮은 RMS 오차의) 출발점이었기 때문에, 초반 몇 에피소드 만에 추정치가 빠르게 참값 근처로 접근해 오차가 급감한다. 하지만 상수 $\alpha=0.15$가 너무 크면 참값 주변에서 **정상 상태 분산(Steady-State Variance)에 의해 크게 진동**하게 되어, 초기의 깔끔한 편향 감소 효과가 사라진 뒤 오히려 평균 RMS 오차가 반등한다.

> **고민 3. Expected SARSA는 SARSA보다 항상 계산량이 조금 더 들지만(합 $\sum_a$), 왜 실전에서 훨씬 유리한 경우가 많은가? (Exercise 6.10)**
> - *생각해볼 점*: SARSA 타깃 $Q(S_{t+1}, A_{t+1})$와 Expected SARSA 타깃 $\sum_a \pi(a \mid S_{t+1}) Q(S_{t+1}, a)$의 분산을 비교해보라.
> - *핵심 힌트 및 해설*: SARSA는 $S_{t+1}$에서 $\varepsilon$-greedy로 무작위 탐험 행동을 뽑을 때 발생하는 **행동 선택 분산(Action Selection Variance)**이 타깃에 그대로 유입된다. Expected SARSA는 이 기댓값을 해석적으로 계산해 해당 분산을 **완전히 제거**하므로, 심지어 $\alpha = 1$처럼 매우 큰 학습률을 써도 안정적으로 훨씬 빠르게 수렴한다.

> **고민 4. Jack's Car Rental(Example 4.2)을 사후 상태(Afterstate)로 재정식화하면 왜 학습이 빨라지는가? (Exercise 6.11)**
> - *생각해볼 점*: (1번 지점 10대, 2번 지점 5대)에서 2대를 옮긴 결과와 (1번 지점 12대, 2번 지점 3대)에서 4대를 옮긴 결과는 밤사이 차량 이동 직후 어떤 상태가 되는가?
> - *핵심 힌트 및 해설*: 두 경우 모두 아침이 시작되기 직전의 사후 상태는 **(8대, 7대)**로 완전히 동일하다! 그 이후 낮 동안 발생하는 고객의 대여·반납(포아송 확률 과정)은 오직 이 아침 차량 수(사후 상태)에만 의존한다. 따라서 기존 $(s, a)$ 테이블 크기 $21^2 \times 11 = 4,851$개 대신 사후 상태 테이블 $21^2 = 441$개만 학습하면 되므로 데이터 효율이 약 11배 향상된다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 7 ($n$-step Bootstrapping & Eligibility Traces)**: 1-스텝 $\text{TD}(0)$와 전체 에피소드 MC를 매끄럽게 잇는 $n$-step TD와 $\text{TD}(\lambda)$로 확장된다.
- **Ch. 8 (Planning and Learning)**: 모델 프리 Q-Learning에 학습된 환경 모델을 결합하여 실제 경험과 시뮬레이션 계획을 통합하는 **Dyna-Q**로 발전한다.
- **Ch. 9–11 (Function Approximation & Deadly Triad)**: 테이블 $Q(s, a)$를 신경망 $Q(s, a; \theta)$로 대체하면 **DQN (Mnih et al., 2015)**이 되며, 이때 **오프폴리시(Q-Learning) + 부트스트래핑(TD) + 함수 근사(신경망)**의 세 요소가 결합할 때 발생하는 발산 위험(**Deadly Triad**)과 이를 억제하기 위한 Target Network·Experience Replay 기법으로 직결된다.
- **최신 로보틱스 RL**: 연속 행동 공간에서 Q-Learning의 $\max_a Q(s', a)$를 Actor 신경망으로 근사한 알고리즘이 **DDPG, TD3, SAC**이며, 모두 Ch. 6의 TD 오차 $\delta_t$ 최소화 원리에 뿌리를 두고 있다.

## 7. 핵심 정리 체크리스트
- [ ] $\text{TD}(0)$ 갱신식 $V(S_t) \leftarrow V(S_t) + \alpha[R_{t+1} + \gamma V(S_{t+1}) - V(S_t)]$가 MC의 표본 백업과 DP의 부트스트래핑을 어떻게 결합하는지 수식으로 설명할 수 있다.
- [ ] 배치 학습 시 배치 MC(훈련 MSE 최소화)와 배치 $\text{TD}(0)$(최대우도 모델의 확실성 등가 추정)의 차이를 Example 6.4로 설명할 수 있다.
- [ ] 온폴리시 SARSA와 오프폴리시 Q-Learning의 타깃 수식 차이를 쓰고, Cliff Walking에서 두 알고리즘이 서로 다른 경로를 학습하는 이유를 설명할 수 있다.
- [ ] Expected SARSA가 어떻게 SARSA의 분산을 제거하고 Q-Learning을 특수 경우로 포함하는지, 그리고 사후 상태(Afterstate) 가치 함수가 언제 효율적인지 설명할 수 있다.
