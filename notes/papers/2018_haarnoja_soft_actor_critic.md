---
id: "paper-2018-haarnoja-sac"
type: "paper"
title: "Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor"
authors: ["Tuomas Haarnoja", "Aurick Zhou", "Pieter Abbeel", "Sergey Levine"]
year: 2018
venue: "ICML"
venue_tier: "Top-Conf"
doi: ""
url: "https://arxiv.org/abs/1801.01290"
pdf_path: "library/papers/2018_haarnoja_soft_actor_critic.pdf"
method: ["rl"]
platform: ["general", "manipulator", "quadruped"]
system_scale: ["single-agent"]
task: ["foundation", "locomotion", "manipulation"]
keywords: ["SAC", "Maximum Entropy RL", "Soft Policy Iteration", "Off-Policy", "Reparameterization Trick", "Clipped Double Q", "Continuous Control"]
summary: "보상과 정책 엔트로피를 동시 최대화하는 최대 엔트로피 RL 프레임워크에서 Soft Policy Iteration의 수렴성을 증명하고, 재매개변수화 트릭(Reparameterization Trick), Double Q-Network, 별도 Soft Value Network를 결합해 고차원 연속 제어에서 샘플 효율성과 학습 안정성을 동시에 달성한 대표 Off-Policy RL 논문."
relations:
  - target: "book-rl-sutton-ch04"
    type: "textbook_foundation"
    label: "동적 계획법 기반 정책 반복(Policy Iteration)의 최대 엔트로피 확장"
  - target: "book-rl-sutton-ch06"
    type: "textbook_foundation"
    label: "TD 학습 및 Off-Policy 부트스트래핑 기반 가치 함수 갱신"
  - target: "book-rl-sutton-ch11"
    type: "textbook_foundation"
    label: "Off-Policy + 함수 근사 + 부트스트래핑(Deadly Triad) 안정화 기법"
  - target: "paper-2019-hwangbo-legged-rl"
    type: "compares_with"
    label: "실제 로봇 제어에서의 Off-Policy SAC vs. On-Policy 시뮬레이션 보행 RL 비교"
---

## 1. 한 줄 핵심 요약
> **Soft Actor-Critic (SAC)**은 모델 프리 심층 강화학습(Model-Free Deep RL)의 두 가지 고질적 난제—On-Policy 기법(TRPO, PPO)의 **극심한 샘플 비효율성**과 기존 Off-Policy 기법(DDPG)의 **하이퍼파라미터 민감성 및 학습 불안정성**—을 동시에 해결하기 위해 제안된 Off-Policy **최대 엔트로피 액터-크리틱(Maximum Entropy Actor-Critic)** 알고리즘이다. 이론적으로는 엔트로피 항이 추가된 수정 벨만 백업(Soft Bellman Backup)과 볼츠만 분포로의 KL 투영을 교대하는 **Soft Policy Iteration**이 임의의 정책 클래스 $\Pi$ 내에서 최적 최대 엔트로피 정책으로 단조 수렴함을 증명한다(Lemma 1, 2 & Theorem 1). 실용적으로는 리플레이 버퍼(Replay Buffer), 두 개의 독립적 Q-네트워크 중 최솟값 선택(과대추정 편향 억제), 안정화를 위한 별도의 Soft Value 네트워크 $V_\psi$ 및 타깃 네트워크 $V_{\bar{\psi}}$, 그리고 **재매개변수화 트릭(Reparameterization Trick)**과 `tanh` 스쿼싱(Squashing)을 결합하여, 21자유도 Humanoid를 포함한 연속 제어 벤치마크 전반에서 DDPG·PPO·SQL·TD3 대비 우수한 샘플 효율과 시드 간 안정성을 입증했다.

---

## 2. 대표 블록다이어그램 (SAC Off-Policy Maximum Entropy Actor-Critic Loop)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Soft Actor-Critic (SAC) Off-Policy 최대 엔트로피 액터-크리틱 학습 루프">
    <defs>
      <marker id="arrow-sac-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-sac-emerald" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-sac-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
      <marker id="arrow-sac-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed"/>
      </marker>
      <marker id="arrow-sac-slate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
    </defs>

    <!-- Environment -->
    <rect x="16" y="34" width="144" height="84" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>
    <text x="88" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e293b">Environment</text>
    <text x="88" y="80" text-anchor="middle" font-size="10.5" fill="#475569">s_{t+1} ~ p(· | s_t, a_t)</text>
    <text x="88" y="98" text-anchor="middle" font-size="10.5" fill="#475569">r(s_t, a_t) × Reward Scale</text>

    <!-- Replay Buffer -->
    <rect x="16" y="168" width="144" height="108" rx="10" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-dasharray="5,3"/>
    <text x="88" y="194" text-anchor="middle" font-size="12.5" font-weight="700" fill="#334155">Replay Buffer D</text>
    <text x="88" y="214" text-anchor="middle" font-size="10.5" fill="#475569">용량 10⁶ (Off-Policy)</text>
    <text x="88" y="234" text-anchor="middle" font-size="10" fill="#475569">{(s_t, a_t, r_t, s_{t+1})}</text>
    <text x="88" y="256" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">미니배치 256 샘플링</text>

    <line x1="88" y1="118" x2="88" y2="164" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow-sac-slate)"/>

    <!-- Stochastic Actor -->
    <rect x="210" y="22" width="234" height="114" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="327" y="42" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Stochastic Actor π_φ(a_t | s_t)</text>
    <text x="327" y="62" text-anchor="middle" font-size="10.5" fill="#1e40af">Reparameterization: a_t = tanh(f_φ(ε_t; s_t))</text>
    <text x="327" y="80" text-anchor="middle" font-size="10.5" fill="#1e40af">ε_t ~ N(0, I) + Jacobian 로그 밀도 보정</text>
    <line x1="226" y1="92" x2="428" y2="92" stroke="#bfdbfe" stroke-width="1"/>
    <text x="327" y="110" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">Loss J_π(φ): E[ log π_φ(a|s) - min_i Q_{θ_i}(s, a) ]</text>
    <text x="327" y="126" text-anchor="middle" font-size="9.8" fill="#3b82f6">(KL 발산 최소화: 볼츠만 exp(Q)/Z 로 투영)</text>

    <!-- Action to Environment -->
    <path d="M 210 62 L 164 62" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-sac-blue)"/>
    <text x="187" y="54" text-anchor="middle" font-size="10" font-weight="600" fill="#1d4ed8">a_t</text>
    <path d="M 160 88 L 206 88" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow-sac-slate)"/>
    <text x="183" y="102" text-anchor="middle" font-size="10" fill="#475569">s_t</text>

    <!-- Twin Soft Q-Networks -->
    <rect x="210" y="182" width="234" height="128" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="327" y="203" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Twin Soft Q-Networks Q_{θ₁}, Q_{θ₂}</text>
    <text x="327" y="224" text-anchor="middle" font-size="10.5" fill="#047857">독립 학습 (과대추정 편향 억제)</text>
    <text x="327" y="244" text-anchor="middle" font-size="10.5" fill="#047857">Target: Q̂ = r(s_t, a_t) + γ V_{ψ̄}(s_{t+1})</text>
    <text x="327" y="264" text-anchor="middle" font-size="10.5" font-weight="600" fill="#065f46">Loss J_Q(θ_i) = ½ E[(Q_{θ_i} - Q̂)²]</text>
    <text x="327" y="286" text-anchor="middle" font-size="10" fill="#047857">min(Q_{θ₁}, Q_{θ₂}) → V_ψ 및 π_φ 업데이트 전달</text>

    <!-- Soft Value Network V_psi -->
    <rect x="498" y="34" width="174" height="118" rx="10" fill="#fff7ed" stroke="#d97706" stroke-width="2"/>
    <text x="585" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">Soft Value Net V_ψ(s_t)</text>
    <text x="585" y="76" text-anchor="middle" font-size="10.2" fill="#c2410c">현재 정책 a_t ~ π_φ 샘플 사용</text>
    <text x="585" y="96" text-anchor="middle" font-size="10.2" fill="#c2410c">Target: min_i Q_{θ_i}(s_t, a_t)</text>
    <text x="585" y="114" text-anchor="middle" font-size="10.2" fill="#c2410c">- log π_φ(a_t | s_t)</text>
    <text x="585" y="136" text-anchor="middle" font-size="10.2" font-weight="600" fill="#9a3412">Loss J_V(ψ): MSE 최소화</text>

    <!-- Target Value Network V_psi_bar -->
    <rect x="706" y="182" width="158" height="114" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="785" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">Target Net V_{ψ̄}</text>
    <text x="785" y="226" text-anchor="middle" font-size="10.5" fill="#6d28d9">EMA 소프트 업데이트</text>
    <text x="785" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#4c1d95">ψ̄ ← τψ + (1-τ)ψ̄</text>
    <text x="785" y="270" text-anchor="middle" font-size="10" fill="#6d28d9">(τ = 0.005, 매 스텝)</text>

    <!-- Connecting arrows -->
    <line x1="160" y1="234" x2="206" y2="234" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-sac-emerald)"/>
    <path d="M 327 182 L 327 140" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-sac-emerald)"/>
    <text x="366" y="164" text-anchor="middle" font-size="9.8" font-weight="600" fill="#047857">∇_a Q 경사 역전파</text>

    <line x1="444" y1="74" x2="494" y2="74" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-sac-blue)"/>
    <text x="469" y="65" text-anchor="middle" font-size="9.5" fill="#1d4ed8">a~π_φ</text>

    <path d="M 444 212 L 585 212 L 585 156" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-sac-emerald)"/>
    <text x="524" y="204" text-anchor="middle" font-size="9.8" fill="#047857">min Q_{θ_i}</text>

    <path d="M 672 94 L 785 94 L 785 178" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-sac-purple)"/>
    <text x="734" y="85" text-anchor="middle" font-size="9.8" font-weight="600" fill="#5b21b6">EMA (τ)</text>

    <path d="M 706 254 L 448 254" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-sac-purple)"/>
    <text x="580" y="246" text-anchor="middle" font-size="10" font-weight="600" fill="#5b21b6">부트스트랩 타깃 V_{ψ̄}(s_{t+1})</text>
  </svg>
  <p class="diagram-caption">그림 1. Soft Actor-Critic (Haarnoja et al., 2018)의 Off-Policy 리플레이 버퍼, Twin Q-Network, Soft Value + EMA 타깃, 그리고 재매개변수화 확률적 액터 업데이트 흐름</p>
</div>

---

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 연구 동기 및 기존 심층 RL의 한계
연속 상태·행동 공간에서의 모델 프리 심층 강화학습은 크게 두 부류의 딜레마에 직면해 있었다.
1. **On-Policy 정책 경사 기법 (TRPO, PPO, A3C)**: 매 경사 업데이트마다 현재 정책으로 새 샘플을 수집해야 하므로 고차원 제어(예: 21-DoF Humanoid)에서 수백만~수천만 스텝의 막대한 샘플이 필요하다.
2. **기존 Off-Policy 기법 (DDPG, SQL)**:
   - **DDPG**는 결정론적 액터와 Q-네트워크를 결합해 샘플 효율은 높지만, 함수 근사 오차(Q 과대추정)와 결정론적 정책의 상호작용으로 인해 하이퍼파라미터와 랜덤 시드에 극도로 취약하며 고차원 Humanoid에서 사실상 학습이 실패한다.
   - **Soft Q-Learning (SQL)**은 최대 엔트로피 프레임워크를 Off-Policy로 구현했지만, 액터가 정책 반복의 개선 단계가 아니라 볼츠만 분포 $\exp(Q)$를 모사하는 **근사 샘플러(Stein Variational Gradient Descent 등)**로 작동해 수렴성이 샘플러 품질에 종속되며 성능이 SOTA에 미치지 못했다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 정의 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $(\mathcal{S}, \mathcal{A}, p, r)$ | 연속 MDP 튜플 | 연속 상태·행동 공간, 미지 전이 확률 밀도 $p(\mathbf{s}_{t+1} \mid \mathbf{s}_t, \mathbf{a}_t)$, 유계 보상 $r(\mathbf{s}_t, \mathbf{a}_t) \in [r_{\min}, r_{\max}]$ |
| $\rho_\pi(\mathbf{s}_t),\; \rho_\pi(\mathbf{s}_t, \mathbf{a}_t)$ | 주변 분포 | 정책 $\pi(\mathbf{a}_t \mid \mathbf{s}_t)$가 유도하는 상태 및 상태-행동 주변 분포 |
| $\mathcal{H}(\pi(\cdot \mid \mathbf{s}_t))$ | $\mathbb{E}_{\mathbf{a}_t \sim \pi}[-\log \pi(\mathbf{a}_t \mid \mathbf{s}_t)]$ | 상태 $\mathbf{s}_t$에서의 정책 샤논 엔트로피(Shannon Entropy) |
| $\alpha > 0$ | 온도 파라미터 (Temperature) | 보상 대비 엔트로피의 상대적 가중치 (실제 구현에서는 보상 스케일 $1/\alpha$로 흡수) |
| $\mathcal{T}^\pi$ | Soft Bellman Backup 연산자 | 엔트로피 항이 포함된 정책 평가 백업 연산자 |
| $Q_\theta(\mathbf{s}_t, \mathbf{a}_t),\; V_\psi(\mathbf{s}_t)$ | 신경망 파라미터 $\theta, \psi$ | Soft 행동가치 함수(Twin $Q_{\theta_1}, Q_{\theta_2}$) 및 Soft 상태가치 함수 |
| $V_{\bar{\psi}}(\mathbf{s}_t)$ | EMA 타깃 파라미터 $\bar{\psi}$ | 지수 이동 평균(EMA, $\tau = 0.005$)으로 갱신되는 타깃 상태가치 함수 |
| $\pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t),\; f_\phi(\epsilon_t; \mathbf{s}_t)$ | 액터 파라미터 $\phi$ | 가우시안 기반 확률적 정책 및 재매개변수화 변환 ($\epsilon_t \sim \mathcal{N}(0, I)$) |
| $\mathcal{D}$ | 리플레이 버퍼 | 과거 전이 튜플 $(\mathbf{s}_t, \mathbf{a}_t, r_t, \mathbf{s}_{t+1})$ 저장소 (크기 $10^6$) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 최대 엔트로피 목적함수와 Soft Policy Iteration
표준 RL이 기대 누적 보상 $\sum_t \mathbb{E}[r(\mathbf{s}_t, \mathbf{a}_t)]$만 최대화하는 것과 달리, 최대 엔트로피 RL은 각 상태에서의 정책 엔트로피를 함께 최대화한다.

$$
J(\pi) = \sum_{t=0}^{T} \mathbb{E}_{(\mathbf{s}_t, \mathbf{a}_t) \sim \rho_\pi} \bigl[ r(\mathbf{s}_t, \mathbf{a}_t) + \alpha \mathcal{H}\bigl(\pi(\cdot \mid \mathbf{s}_t)\bigr) \bigr]
$$

(무한 구간 할인 설정에서는 부록 A의 식 (14)처럼 할인율 $\gamma$를 미래 보상·엔트로피에 적용하며, $\alpha$는 보상에 $1/\alpha$를 곱해 흡수시킬 수 있으므로 이후 유도에서는 $\alpha = 1$로 표기한다.)

이 목적함수는 (1) 유망하지 않은 행동은 포기하되 **동등하게 좋은 다중 모드(Multi-Modal) 행동들에 균등 확률을 배분**하여 탐색과 강인성을 높이고, (2) $\alpha \to 0$ 극한에서 고전 RL 목적함수로 환원된다.

이제 테이블(유한 행동 $\lvert\mathcal{A}\rvert < \infty$) 설정에서 **Soft Policy Iteration**을 두 단계로 정의한다.

1. **Soft Policy Evaluation**: 고정된 정책 $\pi$의 Soft Q-가치를 구하기 위해 수정된 벨만 백업 연산자 $\mathcal{T}^\pi$를 반복 적용한다($Q^{k+1} = \mathcal{T}^\pi Q^k$).

$$
\mathcal{T}^\pi Q(\mathbf{s}_t, \mathbf{a}_t) \triangleq r(\mathbf{s}_t, \mathbf{a}_t) + \gamma \mathbb{E}_{\mathbf{s}_{t+1} \sim p}\bigl[ V(\mathbf{s}_{t+1}) \bigr]
$$

   여기서 **Soft State Value Function** $V(\mathbf{s}_t)$는 다음과 같이 정의된다.

$$
V(\mathbf{s}_t) = \mathbb{E}_{\mathbf{a}_t \sim \pi}\bigl[ Q(\mathbf{s}_t, \mathbf{a}_t) - \log \pi(\mathbf{a}_t \mid \mathbf{s}_t) \bigr]
$$

2. **Soft Policy Improvement**: 새 정책을 $Q^{\pi_{\text{old}}}$의 지수형 에너지 분포(볼츠만 분포)에 가까워지도록, 다루기 쉬운 정책 클래스 $\Pi$ (예: 가우시안 분포족) 위로 **KL 발산 정보 투영(Information Projection)**한다.

$$
\pi_{\text{new}} = \arg\min_{\pi' \in \Pi} D_{\mathrm{KL}}\!\left( \pi'(\cdot \mid \mathbf{s}_t) \;\middle\Vert\; \frac{\exp\bigl(Q^{\pi_{\text{old}}}(\mathbf{s}_t, \cdot)\bigr)}{Z^{\pi_{\text{old}}}(\mathbf{s}_t)} \right)
$$

   여기서 정규화 상수(Partition Function) $Z^{\pi_{\text{old}}}(\mathbf{s}_t)$는 연속 공간에서 계산 불가능(Intractable)하지만 **정책 $\pi'$에 무관하므로 최적화 시 상수로 소거**된다.

### 4.2 연속 공간 근사: Soft Actor-Critic 손실함수 및 경사 유도
대규모 연속 공간에서는 평가와 개선을 수렴까지 반복할 수 없으므로, 세 종류의 신경망($V_\psi, Q_\theta, \pi_\phi$)을 확률적 경사 하강법(SGD)으로 교대 갱신한다.

#### (1) Soft State Value Network $V_\psi$ 업데이트
이론적으로 $V$는 $Q$와 $\pi$의 관계식으로 직접 추정할 수 있지만, 별도의 근사기 $V_\psi$를 두면 학습이 크게 안정된다. $V_\psi$는 리플레이 버퍼 $\mathcal{D}$에서 뽑은 상태 $\mathbf{s}_t$에 대해 제곱 잔차 오차를 최소화한다.

$$
J_V(\psi) = \mathbb{E}_{\mathbf{s}_t \sim \mathcal{D}} \left[ \frac{1}{2} \left( V_\psi(\mathbf{s}_t) - \mathbb{E}_{\mathbf{a}_t \sim \pi_\phi} \bigl[ Q_\theta(\mathbf{s}_t, \mathbf{a}_t) - \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t) \bigr] \right)^2 \right]
$$

불편 경사 추정량은 다음과 같으며, 이때 행동 $\mathbf{a}_t$는 **리플레이 버퍼의 과거 행동이 아니라 현재 정책 $\pi_\phi$에서 새로 샘플링**한다는 점이 핵심이다.

$$
\hat{\nabla}_\psi J_V(\psi) = \nabla_\psi V_\psi(\mathbf{s}_t) \bigl( V_\psi(\mathbf{s}_t) - Q_\theta(\mathbf{s}_t, \mathbf{a}_t) + \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t) \bigr)
$$

#### (2) Twin Soft Q-Network $Q_{\theta_1}, Q_{\theta_2}$ 업데이트
과대추정 편향(Positive Bias)을 억제하기 위해 TD3(Fujimoto et al., 2018)와 마찬가지로 두 개의 독립적 Q-네트워크 $Q_{\theta_1}, Q_{\theta_2}$를 학습하고, $V_\psi$와 $\pi_\phi$ 갱신 시 $\min(Q_{\theta_1}, Q_{\theta_2})$를 사용한다. 각 $Q_{\theta_i}$는 Soft Bellman 잔차를 최소화한다.

$$
J_Q(\theta) = \mathbb{E}_{(\mathbf{s}_t, \mathbf{a}_t) \sim \mathcal{D}} \left[ \frac{1}{2} \bigl( Q_\theta(\mathbf{s}_t, \mathbf{a}_t) - \hat{Q}(\mathbf{s}_t, \mathbf{a}_t) \bigr)^2 \right], \qquad \hat{Q}(\mathbf{s}_t, \mathbf{a}_t) = r(\mathbf{s}_t, \mathbf{a}_t) + \gamma \mathbb{E}_{\mathbf{s}_{t+1} \sim p}\bigl[ V_{\bar{\psi}}(\mathbf{s}_{t+1}) \bigr]
$$

$$
\hat{\nabla}_\theta J_Q(\theta) = \nabla_\theta Q_\theta(\mathbf{s}_t, \mathbf{a}_t) \bigl( Q_\theta(\mathbf{s}_t, \mathbf{a}_t) - r(\mathbf{s}_t, \mathbf{a}_t) - \gamma V_{\bar{\psi}}(\mathbf{s}_{t+1}) \bigr)
$$

여기서 타깃 네트워크 $\bar{\psi}$는 매 스텝 지수 이동 평균 $\bar{\psi} \leftarrow \tau \psi + (1 - \tau)\bar{\psi}$ ($\tau = 0.005$)로 천천히 추적한다.

#### (3) Stochastic Actor $\pi_\phi$ 업데이트 및 재매개변수화 트릭
정책 목적함수는 KL 발산의 기댓값에서 상수 $\log Z_\theta(\mathbf{s}_t)$를 제거한 형태이다.

$$
J_\pi(\phi) = \mathbb{E}_{\mathbf{s}_t \sim \mathcal{D}} \left[ D_{\mathrm{KL}}\!\left( \pi_\phi(\cdot \mid \mathbf{s}_t) \;\middle\Vert\; \frac{\exp(Q_\theta(\mathbf{s}_t, \cdot))}{Z_\theta(\mathbf{s}_t)} \right) \right] = \mathbb{E}_{\mathbf{s}_t \sim \mathcal{D}, \mathbf{a}_t \sim \pi_\phi} \bigl[ \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t) - Q_\theta(\mathbf{s}_t, \mathbf{a}_t) \bigr]
$$

고분산 우도비(REINFORCE) 추정기 대신, 신경망 $Q_\theta$가 행동 $\mathbf{a}_t$에 대해 미분 가능하다는 점을 이용해 **재매개변수화 트릭(Reparameterization Trick)** $\mathbf{a}_t = f_\phi(\epsilon_t; \mathbf{s}_t)$ ($\epsilon_t \sim \mathcal{N}(0, I)$)을 적용한다.

$$
J_\pi(\phi) = \mathbb{E}_{\mathbf{s}_t \sim \mathcal{D}, \epsilon_t \sim \mathcal{N}} \bigl[ \log \pi_\phi\bigl(f_\phi(\epsilon_t; \mathbf{s}_t) \mid \mathbf{s}_t\bigr) - Q_\theta\bigl(\mathbf{s}_t, f_\phi(\epsilon_t; \mathbf{s}_t)\bigr) \bigr]
$$

연쇄 법칙(Chain Rule)으로 $\phi$에 대해 미분하면 저분산 불편 경사 추정량을 얻는다.

$$
\hat{\nabla}_\phi J_\pi(\phi) = \nabla_\phi \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t) + \Bigl( \nabla_{\mathbf{a}_t} \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t) - \nabla_{\mathbf{a}_t} Q_\theta(\mathbf{s}_t, \mathbf{a}_t) \Bigr) \nabla_\phi f_\phi(\epsilon_t; \mathbf{s}_t)
$$

#### (4) 유계 행동 공간 강제: `tanh` 스쿼싱과 야코비안 밀도 보정 (Appendix C)
실제 로봇 제어의 행동은 유한 구간 $(-1, 1)^D$에 제한된다. 비유계 가우시안 샘플 $\mathbf{u} \sim \mu(\mathbf{u} \mid \mathbf{s})$에 원소별 가역 변환 $\mathbf{a} = \tanh(\mathbf{u})$를 적용하면, 변수 변환 공식(Change of Variables)과 대각 야코비안 $\frac{d\mathbf{a}}{d\mathbf{u}} = \mathrm{diag}(1 - \tanh^2(\mathbf{u}))$에 의해 정확한 로그 확률 밀도는 다음과 같이 폐형식으로 계산된다.

$$
\pi(\mathbf{a} \mid \mathbf{s}) = \mu(\mathbf{u} \mid \mathbf{s}) \left\lvert \det \frac{d\mathbf{a}}{d\mathbf{u}} \right\rvert^{-1} \implies \log \pi(\mathbf{a} \mid \mathbf{s}) = \log \mu(\mathbf{u} \mid \mathbf{s}) - \sum_{i=1}^{D} \log\bigl(1 - \tanh^2(u_i)\bigr)
$$

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

SAC의 이론적 토대는 부록 B에 수록된 세 가지 핵심 정리(유한 행동 공간 $\lvert\mathcal{A}\rvert < \infty$ 가정)로 완성된다.

### 5.1 Lemma 1 (Soft Policy Evaluation 수렴성)
- **진술**: $Q^{k+1} = \mathcal{T}^\pi Q^k$로 반복 갱신하면 $k \to \infty$일 때 $Q^k$는 정책 $\pi$의 참 Soft Q-가치 $Q^\pi$로 수렴한다.
- **증명 논리**: 엔트로피 보강 보상 $r_\pi(\mathbf{s}_t, \mathbf{a}_t) \triangleq r(\mathbf{s}_t, \mathbf{a}_t) + \gamma \mathbb{E}_{\mathbf{s}_{t+1} \sim p}[\mathcal{H}(\pi(\cdot \mid \mathbf{s}_{t+1}))]$을 정의하면(논문 식 (15)에서는 $\gamma$ 인자를 $V$ 정의와 결합해 표준 형태로 변환), 백업이 표준 정책 평가 $Q(\mathbf{s}_t, \mathbf{a}_t) \leftarrow r_\pi(\mathbf{s}_t, \mathbf{a}_t) + \gamma \mathbb{E}[Q(\mathbf{s}_{t+1}, \mathbf{a}_{t+1})]$와 완전히 동일한 형식이 된다. $\lvert\mathcal{A}\rvert < \infty$이므로 엔트로피가 유계이고, 따라서 표준 축소 사상(Contraction Mapping) 수렴 정리(Sutton & Barto)가 그대로 적용된다.

### 5.2 Lemma 2 (Soft Policy Improvement 단조 개선)
- **진술**: $\pi_{\text{new}} = \arg\min_{\pi' \in \Pi} J_{\pi_{\text{old}}}(\pi'(\cdot \mid \mathbf{s}_t))$이면 모든 $(\mathbf{s}_t, \mathbf{a}_t)$에서 $Q^{\pi_{\text{new}}}(\mathbf{s}_t, \mathbf{a}_t) \ge Q^{\pi_{\text{old}}}(\mathbf{s}_t, \mathbf{a}_t)$이다.
- **증명 논리**:
  1. $\pi_{\text{old}} \in \Pi$이므로 최솟값 정의상 $J_{\pi_{\text{old}}}(\pi_{\text{new}}) \le J_{\pi_{\text{old}}}(\pi_{\text{old}})$가 성립한다.
  2. 양변에서 상태에만 의존하는 $\log Z^{\pi_{\text{old}}}(\mathbf{s}_t)$를 소거하고 부호를 정리하면 다음 핵심 부등식을 얻는다.

$$
\mathbb{E}_{\mathbf{a}_t \sim \pi_{\text{new}}}\bigl[ Q^{\pi_{\text{old}}}(\mathbf{s}_t, \mathbf{a}_t) - \log \pi_{\text{new}}(\mathbf{a}_t \mid \mathbf{s}_t) \bigr] \ge V^{\pi_{\text{old}}}(\mathbf{s}_t)
$$

  3. 이제 Soft Bellman 방정식 $Q^{\pi_{\text{old}}}(\mathbf{s}_t, \mathbf{a}_t) = r(\mathbf{s}_t, \mathbf{a}_t) + \gamma \mathbb{E}[V^{\pi_{\text{old}}}(\mathbf{s}_{t+1})]$의 우변에 위 부등식을 무한히 반복 대입(Unrolling)하고 Lemma 1의 수렴성을 적용하면 $Q^{\pi_{\text{old}}}(\mathbf{s}_t, \mathbf{a}_t) \le Q^{\pi_{\text{new}}}(\mathbf{s}_t, \mathbf{a}_t)$가 증명된다.

### 5.3 Theorem 1 (Soft Policy Iteration 최적 수렴성)
- **진술**: 임의의 $\pi \in \Pi$에서 출발해 Soft Policy Evaluation과 Soft Policy Improvement를 반복하면, $\Pi$ 내의 모든 정책 $\pi$에 대해 $Q^{\pi^*}(\mathbf{s}_t, \mathbf{a}_t) \ge Q^\pi(\mathbf{s}_t, \mathbf{a}_t)$를 만족하는 최적 정책 $\pi^*$로 수렴한다.
- **증명 논리**: Lemma 2에 의해 수열 $\{Q^{\pi_i}\}$는 단조 증가하고, 보상과 엔트로피가 모두 유계이므로 어떤 극한 정책 $\pi^*$로 수렴한다. 수렴점에서는 임의의 $\pi \neq \pi^*$에 대해 $J_{\pi^*}(\pi^*) \le J_{\pi^*}(\pi)$가 성립하므로, Lemma 2와 동일한 반복 전개 논리를 적용하면 $Q^{\pi^*} \ge Q^\pi$가 얻어져 $\Pi$ 내 전역 최적성이 증명된다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
- **보상 스케일(온도 $\alpha$) 민감성 (본 2018 ICML 버전의 최대 한계)**: 논문 Section 5.2에서도 명시하듯, 고정 보상 스케일($1/\alpha$)은 환경마다 민감하게 튜닝해야 한다(Hopper/Walker/HalfCheetah/Ant: 5, Humanoid rllab: 10, Humanoid-v1: 20). 너무 작으면 정책이 균등 분포에 가까워 보상을 활용하지 못하고, 너무 크면 정책이 너무 빨리 결정론적으로 붕괴해 국소 최솟값에 빠진다. *(이 한계는 같은 저자들의 후속 논문 Haarnoja et al., 2018/2019 "SAC Algorithms and Applications"에서 라그랑주 쌍대성 기반 **자동 온도 $\alpha$ 튜닝**으로 해결되었다.)*
- **이론 증명과 실용 알고리즘 사이의 간극**: Theorem 1은 유한 행동 공간과 정확한 테이블 평가를 가정하지만, 실제 SAC는 연속 공간 신경망 함수 근사와 1-스텝 확률적 경사 하강을 수행하므로 이론적 단조 개선이 엄밀히 보장되지는 않는다.
- **할인된 최대 엔트로피 목적함수의 근사성**: Appendix A에서 지적하듯, 할인 정책 경사법은 상태 분포 $\rho_\pi$를 할인하지 않고 미래 보상·엔트로피만 할인하므로 엄밀한 의미의 할인 목적함수가 아닌 평균 보상 유사 목적함수를 최적화한다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 벤치마크 비교 및 환경별 핵심 하이퍼파라미터 (Table 1 & 2, Fig. 1)
MuJoCo OpenAI Gym 5종 + rllab Humanoid (21-DoF) 총 6개 연속 제어 태스크에서 **5개 랜덤 시드**로 DDPG, PPO, SQL, TD3(동시대 연구), Trust-PCL과 비교했다.

| 환경 (Benchmark) | 행동 차원 $D$ | SAC 보상 스케일 | 평가 스텝 수 | 주요 비교 결과 (Fig. 1 & Fig. 4) |
| :--- | :---: | :---: | :---: | :--- |
| `Hopper-v1` | 3 | 5 | 1M | SAC·TD3·DDPG 모두 ~3,000+ 도달; SAC 가장 안정적 |
| `Walker2d-v1` | 6 | 5 | 1M | SAC ~4,000+ 도달하며 PPO·SQL·DDPG 대폭 상회 |
| `HalfCheetah-v1` | 6 | 5 | 3M | SAC ~14,000+ 달성 (TD3 ~9,500, DDPG ~8,500, PPO ~3,500) |
| `Ant-v1` | 8 | 5 | 3M | SAC ~6,000 도달; **DDPG 학습 실패**, PPO 저조 |
| `Humanoid-v1` | 17 | 20 | 10M | SAC ~7,000+ 가장 빠른 초기 수렴; **DDPG 완전 실패** |
| `Humanoid (rllab)` | 21 | 10 | 10M | SAC ~6,000 달성으로 **타 알고리즘 압도** (DDPG·PPO·TD3 < 2,000) |

- **공통 하이퍼파라미터 (Table 1)**: Adam 옵티마이저, 학습률 $3\times 10^{-4}$, 할인율 $\gamma = 0.99$, 리플레이 버퍼 $10^6$, 모든 네트워크 2-층 MLP (256 units, ReLU), 미니배치 256, 타깃 평활 계수 $\tau = 0.005$, 환경 1스텝당 경사 업데이트 1회.

### 7.2 핵심 Ablation 분석 (Section 5.2, Fig. 2 & Fig. 3)
1. **확률적 정책 vs. 결정론적 변형 (Fig. 2, Humanoid rllab)**: 엔트로피 항을 제거하고 고정 가우시안 탐색 잡음을 쓴 결정론적 SAC 변형(Twin-Q DDPG 유사)은 시드별 분산이 극심하게 흔들린 반면, 확률적 최대 엔트로피 SAC는 5개 시드 모두 거의 동일한 궤적으로 안정 수렴했다.
2. **평가 시 결정론적 평균 행동 사용 (Fig. 3a)**: 학습은 확률적 정책으로 하되, 테스트 평가 시 분포의 평균(MAP 근사)을 선택하면 확률적 평가보다 일관되게 더 높은 수익을 얻는다.
3. **보상 스케일 민감도 (Fig. 3b, Ant-v1)**: 스케일 1(엔트로피 과다)이나 100(엔트로피 과소)에서는 성능이 크게 하락하며, 적절한 중간 스케일(3~10)에서 탐색-활용 균형이 최적화된다.
4. **타깃 평활 계수 $\tau$ (Fig. 3c, Ant-v1)**: $\tau = 0.1$처럼 타깃이 너무 빠르면 발산(수익 $-2000$ 이하)하고, $\tau = 0.0001$이면 학습이 느려지나, $\tau \in [0.001, 0.01]$ 구간에서는 매우 강인하다($\tau = 0.005$ 고정 사용). 또한 매 1,000스텝 하드 복사(Hard Target Update)도 유효하다(Fig. 4).

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** Soft Value Network $V_\psi$ 업데이트 식 (6)에서 $\mathbf{a}_t$를 왜 리플레이 버퍼 $\mathcal{D}$에 저장된 과거 행동이 아니라 **현재 정책 $\pi_\phi$에서 새로 샘플링**해야 하는가?
> - *해설*: $V_\psi(\mathbf{s}_t)$의 정의는 $V^\pi(\mathbf{s}_t) = \mathbb{E}_{\mathbf{a}_t \sim \pi_\phi}[Q(\mathbf{s}_t, \mathbf{a}_t) - \log \pi_\phi(\mathbf{a}_t \mid \mathbf{s}_t)]$로, **현재 정책 $\pi_\phi$ 하에서의 기대값**이다. 만약 버퍼의 과거 행동 $\mathbf{a}_t^{\text{old}} \sim \pi_{\text{old}}$를 쓰면 중요도 샘플링(Importance Sampling) 가중치 없이는 분포 불일치(Off-Policy Bias)가 발생한다. 반면 $Q_\theta$는 $(\mathbf{s}_t, \mathbf{a}_t)$ 쌍의 가치이므로 버퍼의 과거 행동을 그대로 써도 Off-Policy로 불편 학습이 가능하다.

> **고민 2.** `tanh` 스쿼싱 적용 시 야코비안 보정항 $-\sum_{i=1}^D \log(1 - \tanh^2(u_i))$를 생략하고 가우시안 밀도 $\log \mu(\mathbf{u} \mid \mathbf{s})$를 그대로 쓰면 어떤 문제가 발생하는가?
> - *해설*: $\lvert u_i \rvert$가 커져 $\tanh(u_i) \to \pm 1$ 경계에 포화될 때 실제 행동 공간에서의 확률 밀도는 경계에 집중(엔트로피 급감)되지만, 보정항을 빼면 엔트로피가 여전히 크다고 착각하게 된다. 그 결과 정책이 구동기 한계치($\pm 1$)에 붙어버리는 뱅뱅(Bang-Bang) 제어로 퇴화하거나, 반대로 경계 부근에서 경사가 왜곡된다. 실무 구현에서는 `1 - tanh^2(u)`가 0이 되어 `log(0)` NaN이 나는 것을 막기 위해 작은 $\epsilon \approx 10^{-6}$을 더하거나 수치적으로 안정한 공식 $\log(1 - \tanh^2(u)) = 2(\log 2 - u - \mathrm{softplus}(-2u))$을 사용한다.

> **고민 3.** SAC의 정책 경사 식 (13)은 DDPG의 결정론적 정책 경사 $\nabla_\phi \mu_\phi(\mathbf{s}) \nabla_{\mathbf{a}} Q(\mathbf{s}, \mathbf{a})$와 어떤 수학적 관계에 있는가?
> - *해설*: 재매개변수화 변환 $f_\phi(\epsilon_t; \mathbf{s}_t) = \mu_\phi(\mathbf{s}_t) + \sigma_\phi(\mathbf{s}_t) \odot \epsilon_t$에서 온도 $\alpha \to 0$ (엔트로피 항 소거) 및 분산 $\sigma_\phi \to 0$ 극한을 취하면 $\nabla_\phi \log \pi_\phi$와 $\nabla_{\mathbf{a}} \log \pi_\phi$ 항이 사라지고 정확히 $-\nabla_\phi \mu_\phi(\mathbf{s}_t) \nabla_{\mathbf{a}} Q_\theta(\mathbf{s}_t, \mathbf{a}_t)$ (손실 최소화 부호)가 되어 DDPG 정책 경사로 환원된다. 즉 SAC는 DDPG의 경로 미분(Pathwise Derivative) 효율성을 임의의 확률적 정책으로 일반화한 것이다.

> **고민 4.** 후속 SAC v2 (Haarnoja et al., 2019)에서는 왜 별도의 $V_\psi$ 네트워크를 제거하고 $Q_{\bar{\theta}_1}, Q_{\bar{\theta}_2}$ 타깃 네트워크를 직접 쓰는 구조로 단순화되었는가?
> - *해설*: 2018 원논문에서는 $V_\psi$ 분리가 학습을 안정화한다고 보고했으나, 후속 연구에서 $Q_{\bar{\theta}}$ 타깃을 직접 사용해 $\hat{Q} = r + \gamma (\min_i Q_{\bar{\theta}_i}(\mathbf{s}', \mathbf{a}') - \alpha \log \pi_\phi(\mathbf{a}' \mid \mathbf{s}'))$로 계산해도 자동 온도 튜닝과 결합하면 동등 이상의 성능과 더 적은 파라미터·하이퍼파라미터로 동작함이 확인되었기 때문이다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **교재 및 이론적 기반**: 동적 계획법의 정책 반복([Sutton & Barto Ch. 4](file:///home/robot/projects/edu_ws/notes/books/rl_sutton_ch04.md)), TD 부트스트래핑([Sutton & Barto Ch. 6](file:///home/robot/projects/edu_ws/notes/books/rl_sutton_ch06.md)), Off-Policy 함수 근사의 불안정성(Deadly Triad, [Sutton & Barto Ch. 11](file:///home/robot/projects/edu_ws/notes/books/rl_sutton_ch11.md)), 최대 엔트로피 역강화학습(Ziebart 2010), 확률 제어-추론 이중성(Levine 2018).
- **동시대 및 직계 후속 흐름**:
  - **TD3 (Fujimoto et al., 2018)**: Clipped Double Q-Learning 아이디어를 SAC와 동시기에 도입해 결정론적 Off-Policy의 한계를 개선했다.
  - **SAC v2 (Haarnoja et al., 2018/2019)**: $V_\psi$ 제거 및 목표 엔트로피 $\bar{\mathcal{H}} = -\dim(\mathcal{A})$ 기반 **자동 온도 $\alpha$ 튜닝**을 도입해 현대 로보틱스 표준 SAC로 자리 잡았다.
  - **실물 로봇 학습 적용**: 높은 샘플 효율 덕분에 시뮬레이터 대규모 병렬화에 의존하는 On-Policy 보행 학습([Hwangbo et al., 2019](file:///home/robot/projects/edu_ws/notes/papers/2019_hwangbo_legged_rl.md))과 대비되어, 실제 4족 로봇(Minitaur) 및 매니퓰레이터 위에서 **직접(Real-World) 수 시간 만에 보행·조작을 학습**하는 데 널리 활용되었으며, 이후 DroQ, REDQ, CrossQ 등 고효율 Off-Policy RL 및 오프라인 RL(CQL, IQL)의 핵심 기반이 되었다.
