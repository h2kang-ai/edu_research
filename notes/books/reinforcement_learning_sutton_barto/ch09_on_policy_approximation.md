---
id: "book-rl-sutton-ch09"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 9"
title: "Ch. 9 온폴리시 함수 근사 (On-Policy Function Approximation: Gradient TD(λ) · Linear Features · Tile Coding · Control)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Function Approximation", "On-Policy Distribution", "Semi-Gradient TD(λ)", "Linear Function Approximation", "Coarse Coding", "Tile Coding", "RBF", "Kanerva Coding", "Mountain Car", "Bootstrapping"]
summary: "테이블 기반 한계를 넘어 연속·고차원 상태 공간으로 일반화하는 온폴리시 함수 근사 프레임워크, 경사 하강 TD(λ)와 선형 근사의 점근 오차 상한(Tsitsiklis & Van Roy), Coarse/Tile/RBF/Kanerva 특징 표현, 그리고 Mountain Car 제어와 부트스트래핑 실증 분석을 수식으로 전개한다."
relations:
  - target: "book-rl-sutton-ch07"
    type: "extends"
    label: "테이블 기반 → 연속 상태 함수 근사"
---

## 1. 챕터 핵심 요약

> 실제 로봇 제어·비전·게임 문제의 상태 공간은 연속적이거나 천문학적으로 커서 테이블로 가치 함수를 저장할 수 없으며, 경험하지 못한 상태로 **일반화(Generalization)**하는 **함수 근사(Function Approximation)**가 필수적이다. 이 챕터는 강화학습의 각 백업 $S_t \mapsto V_t$를 지도학습의 온라인 훈련 예제로 해석하여 파라미터 벡터 $\mathbf{w} \in \mathbb{R}^n$ ($n \ll |\mathcal{S}|$)로 가치 함수 $\hat{v}(s, \mathbf{w})$를 근사하는 프레임워크를 정립한다. 특히 온폴리시 분포 $d(s)$ 위에서 정의된 가중 RMSE 목적함수, 경사 하강 $\text{TD}(\lambda)$의 Forward/Backward 수식, 선형 함수 근사에서의 전역 수렴 및 오차 상한 $\text{RMSE}(\mathbf{w}_\infty) \le \frac{1-\gamma\lambda}{1-\gamma}\text{RMSE}(\mathbf{w}^*)$, **Coarse Coding · Tile Coding · RBF · Kanerva Coding**의 기하학적 일반화 특성, 그리고 **Mountain Car** 연속 제어 적용과 부트스트래핑($\lambda < 1$)의 실증적 우위를 체계적으로 분석한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 880 295" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 9 온폴리시 함수 근사 및 선형 특징 기반 경사 TD(λ) 다이어그램">
    <defs>
      <marker id="arrow-ch09" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch09-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Left: State & Feature Extraction -->
    <rect x="20" y="30" width="195" height="235" rx="12" fill="#f0fdf4" stroke="#10b981" stroke-width="1.6"/>
    <text x="117" y="55" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">연속/고차원 상태 입력</text>
    <rect x="38" y="72" width="160" height="44" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="118" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">S_t ~ d(s) (On-Policy)</text>

    <rect x="38" y="138" width="160" height="110" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.6"/>
    <text x="118" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">특징 인코더 x(S_t)</text>
    <text x="118" y="180" text-anchor="middle" font-size="10.5" fill="#064e3b">• Coarse Coding</text>
    <text x="118" y="197" text-anchor="middle" font-size="10.5" fill="#064e3b">• Tile Coding + Hashing</text>
    <text x="118" y="214" text-anchor="middle" font-size="10.5" fill="#064e3b">• Gaussian RBF</text>
    <text x="118" y="231" text-anchor="middle" font-size="10.5" fill="#064e3b">• Kanerva Coding / MLP</text>
    <line x1="118" y1="116" x2="118" y2="134" stroke="#059669" stroke-width="1.6" marker-end="url(#arrow-ch09-green)"/>

    <!-- Center: Parameterized Value Function -->
    <rect x="255" y="30" width="260" height="110" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="385" y="56" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e40af">파라미터화 가치 근사기</text>
    <text x="385" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">v̂(s, w) = wᵀ x(s)  (선형)</text>
    <text x="385" y="102" text-anchor="middle" font-size="11" fill="#334155">∇_w v̂(s, w) = x(s)  (전역 최적 유일)</text>
    <text x="385" y="122" text-anchor="middle" font-size="10.5" fill="#475569">비선형 시: MLP + Backpropagation</text>

    <!-- Center Bottom: Gradient TD(λ) Update -->
    <rect x="255" y="165" width="260" height="100" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="385" y="189" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400e">경사 하강 TD(λ) / SARSA(λ)</text>
    <text x="385" y="211" text-anchor="middle" font-size="11" fill="#78350f">e_t = γλ e_{t-1} + ∇v̂(S_t, w_t)</text>
    <text x="385" y="230" text-anchor="middle" font-size="11" fill="#78350f">w_{t+1} = w_t + α δ_t e_t</text>
    <text x="385" y="250" text-anchor="middle" font-size="10.5" fill="#92400e">δ_t = R_{t+1} + γv̂(S_{t+1},w_t) − v̂(S_t,w_t)</text>

    <!-- Right: Guarantees & Control -->
    <rect x="555" y="30" width="305" height="110" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.6"/>
    <text x="707" y="55" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">선형 온폴리시 수렴 보장 (Eq. 9.9)</text>
    <text x="707" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#4c1d95">RMSE(w_∞) ≤ [(1−γλ)/(1−γ)] RMSE(w*)</text>
    <text x="707" y="103" text-anchor="middle" font-size="10.5" fill="#334155">• λ → 1: 최소 오차 RMSE(w*)에 수렴</text>
    <text x="707" y="122" text-anchor="middle" font-size="10.5" fill="#b91c1c">• Off-policy 부트스트래핑은 발산 위험</text>

    <rect x="555" y="165" width="305" height="100" rx="12" fill="#f8fafc" stroke="#475569" stroke-width="1.6"/>
    <text x="707" y="189" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">GPI 제어 확장 &amp; 실증</text>
    <text x="707" y="211" text-anchor="middle" font-size="11" fill="#334155">• q̂(s, a, w) + ε-greedy / 낙관적 초기화</text>
    <text x="707" y="230" text-anchor="middle" font-size="11" fill="#334155">• Mountain Car (10×9×9 Tilings, SARSA(λ))</text>
    <text x="707" y="249" text-anchor="middle" font-size="11" fill="#059669">• 실전에서는 0 &lt; λ &lt; 1 부트스트래핑이 우월</text>

    <!-- Arrows -->
    <line x1="215" y1="193" x2="251" y2="95" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch09)"/>
    <line x1="385" y1="140" x2="385" y2="161" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch09)"/>
    <line x1="515" y1="85" x2="551" y2="85" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch09)"/>
    <line x1="515" y1="215" x2="551" y2="215" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch09)"/>
  </svg>
  <p class="diagram-caption">그림 1. 연속/고차원 상태에서 특징 표현 $\mathbf{x}(s)$, 파라미터화 가치 근사 $\hat{v}(s, \mathbf{w})$, 경사 $\text{TD}(\lambda)$ 갱신 및 수렴 보장의 연결 구조.</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 일반 지도학습이 아니라 RL 특화 함수 근사가 필요한가?
각 백업 $S_t \mapsto V_t$를 지도학습 예제로 넘기면 어떤 회귀 모델이든 쓸 수 있는 것처럼 보이지만, 강화학습은 표준 지도학습과 다른 두 가지 까다로운 성질을 갖는다.
1. **온라인 점진적 학습(On-line Incremental Learning)**: 정적 데이터셋을 여러 번 반복(Epoch)하는 대신, 환경과 실시간 상호작용하며 들어오는 비독립(Correlated) 궤적 데이터로부터 매 스텝 즉시 학습해야 한다.
2. **비정상 목표 함수(Nonstationary Target)**: GPI 제어에서는 정책 $\pi$가 계속 바뀌어 참 가치 $q_\pi$가 변하고, 심지어 정책이 고정되어 있어도 TD·DP처럼 부트스트래핑을 쓰면 목표값 $R_{t+1} + \gamma \hat{v}(S_{t+1}, \mathbf{w}_t)$ 자체가 $\mathbf{w}_t$에 따라 움직인다.

### 주요 기호 및 공간 정의

| 기호 | 정의 및 의미 | 도메인 / 차원 |
| :--- | :--- | :--- |
| $\mathbf{w}, \mathbf{w}_t$ | 가치 함수 근사기의 파라미터(가중치) 열벡터 | $\mathbb{R}^n$ ($n \ll \lvert \mathcal{S} \rvert$) |
| $\hat{v}(s, \mathbf{w}), \hat{q}(s, a, \mathbf{w})$ | 파라미터 $\mathbf{w}$로 근사된 상태 가치 및 행동 가치 함수 | $\mathbb{R}$ |
| $d(s)$ | 상태 중요도 가중 분포(보통 온폴리시 정상 방문 분포) | $d: \mathcal{S} \to [0, 1], \sum_s d(s)=1$ |
| $\text{RMSE}(\mathbf{w})$ | 상태 분포 $d(s)$로 가중된 평균 제곱근 오차 | $\mathbb{R}_{\ge 0}$ |
| $\mathbf{x}(s)$ | 상태 $s$의 특징 벡터(Basis Functions) | $\mathbb{R}^n$ |
| $\mathbf{e}_t$ | 파라미터 차원과 동일한 자격 흔적 열벡터 | $\mathbb{R}^n$ |
| $m$ | Tile Coding에서 임의 상태에 동시에 활성화되는 타일(Tiling) 수 | $m \ll n$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 온폴리시 가중 RMSE 목적함수와 경사 하강 $\text{TD}(\lambda)$ (Sections 9.1–9.2)

파라미터 수 $n$이 상태 수 $|\mathcal{S}|$보다 훨씬 작으므로 모든 상태의 오차를 0으로 만들 수는 없다. 따라서 어느 상태의 오차를 더 중요하게 줄일지 결정하는 상태 분포 $d(s)$로 가중된 **평균 제곱근 오차(RMSE, Eq. 9.1)**를 목적함수로 정의한다.

$$\text{RMSE}(\mathbf{w}) = \sqrt{\sum_{s \in \mathcal{S}} d(s) \big[ v_\pi(s) - \hat{v}(s, \mathbf{w}) \big]^2}$$

온폴리시(On-Policy) 학습에서는 정책 $\pi$를 따라 환경과 상호작용할 때 상태가 자연스럽게 방문 빈도 분포 $d(s)$로 추출되므로, 개별 관측 예제 $S_t \mapsto v_\pi(S_t)$의 제곱 오차 $\frac{1}{2}[v_\pi(S_t) - \hat{v}(S_t, \mathbf{w}_t)]^2$에 대해 확률적 경사 하강법(SGD)을 적용하면 기대 경사가 $\text{RMSE}(\mathbf{w})^2$의 음의 경사와 일치한다(Eq. 9.2).

$$\mathbf{w}_{t+1} = \mathbf{w}_t - \frac{1}{2}\alpha \nabla_{\mathbf{w}} \big[ v_\pi(S_t) - \hat{v}(S_t, \mathbf{w}_t) \big]^2 = \mathbf{w}_t + \alpha \big[ v_\pi(S_t) - \hat{v}(S_t, \mathbf{w}_t) \big] \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t)$$

실제로는 참 가치 $v_\pi(S_t)$를 모르므로 추정 목표값 $V_t$로 치환한다(Eq. 9.3).

$$\mathbf{w}_{t+1} = \mathbf{w}_t + \alpha \big[ V_t - \hat{v}(S_t, \mathbf{w}_t) \big] \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t)$$

- **불편 목표(MC, $V_t = G_t$)**: $\mathbb{E}[G_t \mid S_t] = v_\pi(S_t)$이므로 표준 확률적 근사 조건($\sum \alpha_t = \infty, \sum \alpha_t^2 < \infty$) 하에서 국소 최적해(Local Optimum)로 수렴이 보장된다.
- **부트스트래핑 목표 ($\text{TD}(\lambda)$ Forward & Backward View, Eqs. 9.4–9.7)**: $V_t = G_t^\lambda$를 대입하면 목표 자체가 $\mathbf{w}_t$에 의존하지만 목표에 대한 미분 $\nabla_{\mathbf{w}} G_t^\lambda$를 무시하므로 엄밀히는 **준경사(Semi-Gradient)** 방법이다.

$$\mathbf{w}_{t+1} = \mathbf{w}_t + \alpha \big[ G_t^\lambda - \hat{v}(S_t, \mathbf{w}_t) \big] \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t) \quad \text{(Forward View)}$$

$$\delta_t = R_{t+1} + \gamma \hat{v}(S_{t+1}, \mathbf{w}_t) - \hat{v}(S_t, \mathbf{w}_t), \qquad \mathbf{e}_t = \gamma\lambda \mathbf{e}_{t-1} + \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t), \qquad \mathbf{w}_{t+1} = \mathbf{w}_t + \alpha \delta_t \mathbf{e}_t \quad \text{(Backward View)}$$

- **특수 경우 검증 (Exercise 9.1)**: 각 상태 $s$마다 원-핫(One-Hot) 특징 벡터 $\mathbf{x}(s) \in \{0, 1\}^{|\mathcal{S}|}$를 부여하고 $\hat{v}(s, \mathbf{w}) = \mathbf{w}^\top \mathbf{x}(s) = w_s$로 두면 $\nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t) = \mathbf{x}(S_t)$가 되어 정확히 Ch. 7의 테이블 기반 Accumulating Trace $\text{TD}(\lambda)$로 환원된다.

### 4.2 선형 함수 근사와 Tsitsiklis–Van Roy 수렴 오차 상한 (Section 9.3)

근사 함수가 파라미터 $\mathbf{w}$에 대해 선형인 경우(특징 $\mathbf{x}(s)$ 자체는 상태 $s$의 임의 비선형 함수 가능):

$$\hat{v}(s, \mathbf{w}) = \mathbf{w}^\top \mathbf{x}(s) = \sum_{i=1}^n w_i x_i(s), \qquad \nabla_{\mathbf{w}} \hat{v}(s, \mathbf{w}) = \mathbf{x}(s)$$

선형 모델의 제곱 오차 $\text{RMSE}(\mathbf{w})^2$는 $\mathbf{w}$에 대한 볼록 이차 함수(Convex Quadratic)이므로 국소 최적해가 곧 **전역 최적해 $\mathbf{w}^*$**이다.

#### 선형 온폴리시 $\text{TD}(\lambda)$의 점근 오차 상한 (Tsitsiklis & Van Roy, 1997, Eq. 9.9)
할인된 연속 태스크에서 상태가 온폴리시 정상 분포 $d(s)$로 방문되고 학습률이 확률적 근사 조건을 만족하면, 선형 $\text{TD}(\lambda)$는 유일한 고정점 $\mathbf{w}_\infty$로 확률 1 수렴하며 그 오차는 다음과 같이 상한이 보장된다.

$$\text{RMSE}(\mathbf{w}_\infty) \le \frac{1 - \gamma\lambda}{1 - \gamma} \, \text{RMSE}(\mathbf{w}^*)$$

- **극한 검증**:
  - $\lambda \to 1$ (Monte Carlo): 계수 $\frac{1 - \gamma}{1 - \gamma} = 1$이 되어 최소 가능 오차 $\text{RMSE}(\mathbf{w}^*)$에 정확히 도달한다.
  - $\lambda = 0$ ($\text{TD}(0)$): 최악의 경우 오차가 $\frac{1}{1-\gamma}$배까지 커질 수 있다(예: $\gamma=0.99$이면 최대 100배). 하지만 실전에서는 대부분 이 최악 상한보다 훨씬 작다.
  - **핵심 조건**: 이 수렴 보장은 **반드시 온폴리시 분포 $d(s)$**를 가정한다. Off-policy 분포에서 선형 부트스트래핑을 쓰면 투영된 벨만 연산자가 수축 사상이 깨져 $\Vert \mathbf{w}_t \Vert \to \infty$로 발산할 수 있다(Ch. 10 / Baird's Counterexample).

### 4.3 선형 특징 표현 4대 기법: 일반화와 해상도의 분리

선형 모델 $\mathbf{w}^\top \mathbf{x}(s)$는 특징 간 상호작용(예: 도립진자에서 "각도가 클 때 높은 각속도"는 위험하지만 "각도가 작을 때 높은 각속도"는 복원)을 표현하지 못하므로, **특징 결합(Conjunctions)**을 설계해야 한다.

| 특징 표현 기법 | 수식 / 구조 | 핵심 성질 및 트레이드오프 |
| :--- | :--- | :--- |
| **Coarse Coding** | 겹치는 수용장(원·구간) 기반 이진 특징 $x_i(s) \in \{0, 1\}$ | 수용장 크기·모양 = **초기 일반화 폭**, 특징 총개수 = **점근 해상도(Acuity)** (Fig. 9.4) |
| **Tile Coding (CMAC)** | 공간을 완전 분할하는 $m$개의 오프셋 격자(Tiling) | 항상 정확히 $m$개 특징만 활성 $\implies$ 계산 $O(m)$, $\alpha = \frac{1}{m}$이면 정확 1회 학습. **Hashing**으로 메모리 절감 |
| **Gaussian RBF** | $x_i(s) = \exp\!\left(-\frac{\Vert s - c_i \Vert^2}{2\sigma_i^2}\right) \in [0, 1]$ | 연속·매끄럽고 미분 가능한 근사; 단 계산 비용과 중심/폭 튜닝 부담이 큼 |
| **Kanerva Coding** | 고차원 공간의 무작위 프로토타입 중심 + 해밍 거리 기반 이진 특징 | 복잡도가 상태 차원 $D$가 아니라 **목표 함수의 복잡도(특징 수)**에만 비례 (차원의 저주 회피 시도) |

- **Coarse Coding의 핵심 통찰 (Example 9.1, Fig. 9.4)**: 넓은 수용장을 쓰면 초반에는 매끄럽게 넓게 일반화되지만, 최종 점근 정확도(Acuity)는 수용장 폭이 아니라 **특징의 밀도(총개수)**에 의해 결정된다. 즉, 넓은 특징 여러 개를 겹쳐 놓아도 좁은 경계(Square Wave)를 정밀하게 표현할 수 있다.
- **Tile Coding의 실전 설계**: $\alpha = \frac{1}{10m}$처럼 활성 타일 수 $m$으로 나누어 학습률을 직관적으로 설정하며, 비대칭 일반화가 필요하면 수직/수평/대각선 **Stripe Tiling**(Fig. 9.6)을 사용한다.

### 4.4 함수 근사 기반 제어: 경사 $\text{SARSA}(\lambda)$와 Mountain Car (Section 9.4)

행동 가치 근사기 $\hat{q}(s, a, \mathbf{w})$에 대해 선형 이진 특징(활성 인덱스 집합 $\mathcal{F}_a$)을 사용하면 $\hat{q}(s, a, \mathbf{w}) = \sum_{i \in \mathcal{F}_a} w_i$가 되어 곱셈 없이 덧셈만으로 초고속 평가가 가능하다.

$$\delta_t = R_{t+1} + \gamma \hat{q}(S_{t+1}, A_{t+1}, \mathbf{w}_t) - \hat{q}(S_t, A_t, \mathbf{w}_t), \qquad \mathbf{w}_{t+1} = \mathbf{w}_t + \alpha \delta_t \mathbf{e}_t$$

- **이진 특징에서의 Replacing Trace**: 상태별 흔적이 없으므로 활성 특징 $i \in \mathcal{F}_A$의 흔적을 $e_i \leftarrow 1$로 치환하며, 선택되지 않은 행동의 특징 흔적은 0으로 초기화(Optional Clearing)할 수 있다.
- **Mountain Car 벤치마크 (Example 9.2)**: 엔진 힘이 중력보다 약해 뒤로 물러났다가 관성을 실어 언덕을 올라야 하는 2D 연속 제어 문제.

$$p_{t+1} = \text{bound}\big(p_t + \dot{p}_{t+1}\big), \qquad \dot{p}_{t+1} = \text{bound}\big(\dot{p}_t + 0.001 A_t - 0.0025\cos(3p_t)\big)$$

여기서 $p \in [-1.2, 0.5]$, $\dot{p} \in [-0.07, 0.07]$, $A_t \in \{-1, 0, +1\}$, 매 스텝 $R = -1$. 10개의 $9\times 9$ 오프셋 Tiling + Replacing Trace $\text{SARSA}(\lambda=0.9)$ + $\varepsilon=0$ 낙관적 초기화($\mathbf{w}_0=\mathbf{0}$)로 100에피소드 내에 준최적 궤적을 학습한다.

### 4.5 부트스트래핑을 써야 하는가? (Should We Bootstrap?, Section 9.5)

이론적으로 비부트스트래핑($\lambda = 1$, MC)은 선형·비선형 모두에서 수렴 보장이 강하고 점근 RMSE가 최소이다. 그러나 Figure 9.12의 4개 대표 벤치마크(Mountain Car, Puddle World, Random Walk, Cart-Pole) 모두에서 **중간 $\lambda$($\lambda \approx 0.4 \sim 0.9$, 부트스트래핑 포함)가 $\lambda=1$(비부트스트래핑)보다 압도적으로 빠른 학습과 낮은 오차**를 기록한다. 특히 Random Walk의 초기 20에피소드 RMSE조차 $\lambda=1$이 가장 나쁘며, 제어에서는 절대 RMSE보다 행동 간 상대 순위(Advantage)의 빠른 전파가 더 중요하기 때문이다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 $\text{TD}(\lambda)$의 업데이트 $\mathbf{w}_{t+1} = \mathbf{w}_t + \alpha [R_{t+1} + \gamma \hat{v}(S_{t+1}, \mathbf{w}_t) - \hat{v}(S_t, \mathbf{w}_t)]\nabla\hat{v}(S_t, \mathbf{w}_t)$는 진정한 경사 하강(True Gradient Descent)이 아닌가?**
> - *생각해볼 점*: 제곱 TD 오차 $\frac{1}{2}[R_{t+1} + \gamma\hat{v}(S_{t+1}, \mathbf{w}) - \hat{v}(S_t, \mathbf{w})]^2$를 $\mathbf{w}$로 실제로 미분하면 어떤 항이 추가로 나오는가?
> - *핵심 힌트 및 해설*: 목표값 $V_t = R_{t+1} + \gamma\hat{v}(S_{t+1}, \mathbf{w})$도 $\mathbf{w}$의 함수이므로 진짜 경사는 $\delta_t [\nabla\hat{v}(S_t, \mathbf{w}) - \gamma\nabla\hat{v}(S_{t+1}, \mathbf{w})]$가 된다. Semi-gradient TD는 목표를 상수로 취급해 $-\gamma\nabla\hat{v}(S_{t+1}, \mathbf{w})$ 항을 생략한다. 역설적으로 이 준경사가 온폴리시 선형 환경에서는 훨씬 빠르게 고정점으로 수렴하지만, Off-policy에서는 진짜 경사가 아니기 때문에 발산할 수 있다.

> **고민 2. Tile Coding에서 $m$개 Tiling을 사용할 때 왜 학습률을 $\alpha = \frac{\alpha_0}{m}$ 형태로 $m$으로 나누어야 하는가?**
> - *생각해볼 점*: 단일 예제 $S_t \mapsto v$에 대해 선형 갱신 $\mathbf{w} \leftarrow \mathbf{w} + \alpha (v - \hat{v}(S_t, \mathbf{w})) \mathbf{x}(S_t)$를 1회 수행한 직후 새로운 예측값 $\hat{v}_{\text{new}}(S_t, \mathbf{w}_{\text{new}})$를 직접 계산해보자.
> - *핵심 힌트 및 해설*: $\hat{v}_{\text{new}} = \mathbf{w}_{\text{new}}^\top \mathbf{x}(S_t) = \hat{v}_{\text{old}} + \alpha (v - \hat{v}_{\text{old}}) \Vert \mathbf{x}(S_t) \Vert_2^2$이다. Tile Coding에서는 정확히 $m$개 원소가 1이고 나머지는 0이므로 $\Vert \mathbf{x}(S_t) \Vert_2^2 = m$이 된다. 따라서 $\alpha = \frac{1}{m}$이면 $\hat{v}_{\text{new}} = v$(정확 1회 학습)가 되고, $\alpha > \frac{2}{m}$이면 목표를 지나쳐 진동·발산한다. 즉 $\alpha$의 자연 스케일이 $1/m$이다.

> **고민 3. 두 개의 상태 변수 $(x_1, x_2)$ 중 $x_1$이 가치 함수에 훨씬 민감하고 $x_2$는 거의 영향이 없다면, 어떤 Tiling을 설계해야 하는가? (Exercise 9.7)**
> - *생각해볼 점*: $x_2$ 방향으로는 넓게 일반화하고 $x_1$ 방향으로는 정밀하게 구분(Discrimination)하려면 타일의 종횡비는 어때야 하는가?
> - *핵심 힌트 및 해설*: $x_1$ 축으로는 타일 폭을 좁게(고해상도), $x_2$ 축으로는 타일 폭을 넓게(또는 $x_2$ 전체를 가로지르는 **수직 Stripe Tiling**, Fig. 9.6b) 설계한다. 이렇게 하면 $x_2$가 달라도 같은 $x_1$을 가진 상태들이 동일한 가중치를 공유하므로 $x_2$에 대한 불필요한 샘플 낭비 없이 $x_1$의 변화에 빠르게 수렴한다.

> **고민 4. Mountain Car에서 상태 공간은 2D이지만, 왜 단순 선형 특징 $\mathbf{x}(s) = [1, p, \dot{p}]^\top$로는 절대 최적 정책을 학습할 수 없는가?**
> - *생각해볼 점*: Fig. 9.10의 학습된 Cost-to-Go 곡면($-\max_a \hat{q}(s, a, \mathbf{w})$)의 위상적 형태를 떠올려보자.
> - *핵심 힌트 및 해설*: 최적 Cost-to-Go 함수는 골짜기 바닥 $(p \approx -0.5, \dot{p} = 0)$을 중심으로 나선형(Spiral) 골짜기와 급격한 불연속 경계(우측 언덕을 단번에 넘을 수 있는 에너지 문턱값)를 갖는다. 1차 선형 평면 $w_0 + w_1 p + w_2 \dot{p}$는 이런 비선형 결합($p$와 $\dot{p}$의 부호 조합)과 비단조 나선 구조를 전혀 표현할 수 없다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 11 (Policy Approximation)**: 여기서는 행동 가치 $\hat{q}(s, a, \mathbf{w})$를 근사한 뒤 $\arg\max_a$로 행동을 뽑았으나, 연속 행동 공간에서는 $\arg\max_a$ 자체가 불가능하므로 Ch. 11에서 정책 $\pi(a \mid s, \boldsymbol{\theta})$를 직접 파라미터화하는 액터-크리틱으로 넘어간다.
- **Deadly Triad & DQN / TD3 / SAC**: 본 챕터에서 경고한 "함수 근사 + 부트스트래핑 + Off-policy"의 발산 위험(Deadly Triad)은 이후 **DQN**(Target Network + Experience Replay), **Gradient TD (GTD / TDC)**, **SAC / TD3**(Clipped Double Q-Learning) 같은 현대 심층 RL 안정화 기법 탄생의 직접적 배경이 되었다.
- **Ch. 14 (Acrobot / TD-Gammon)**: 이 챕터의 선형 Tile Coding $\text{SARSA}(\lambda)$는 Acrobot(4D)으로, 비선형 신경망 경사 $\text{TD}(\lambda)$는 TD-Gammon(198D)으로 그대로 실전 적용된다.

## 7. 핵심 정리 체크리스트
- [ ] 가중 RMSE 목적함수에서 확률적 경사 하강법으로 $\mathbf{w}_{t+1} = \mathbf{w}_t + \alpha [V_t - \hat{v}(S_t, \mathbf{w}_t)]\nabla\hat{v}(S_t, \mathbf{w}_t)$를 유도하고, 부트스트래핑 시 왜 Semi-gradient인지 설명할 수 있다.
- [ ] 선형 온폴리시 $\text{TD}(\lambda)$의 Tsitsiklis–Van Roy 점근 오차 상한 $\text{RMSE}(\mathbf{w}_\infty) \le \frac{1-\gamma\lambda}{1-\gamma}\text{RMSE}(\mathbf{w}^*)$의 의미와 $\lambda \to 1$ 극한을 해석할 수 있다.
- [ ] Coarse Coding, Tile Coding(+Hashing), Gaussian RBF, Kanerva Coding의 특징과 수용장 폭 vs 특징 밀도의 차이를 구분할 수 있다.
- [ ] Tile Coding에서 활성 타일 수 $m$과 학습률 $\alpha$의 관계($\alpha = 1/m$의 의미)를 수식으로 증명할 수 있다.
- [ ] 이론적 점근 오차가 최소인 $\lambda=1$(MC)보다 실전에서 $0 < \lambda < 1$ 부트스트래핑이 선호되는 이유를 설명할 수 있다.
