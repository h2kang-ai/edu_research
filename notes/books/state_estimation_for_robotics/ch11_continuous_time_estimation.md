---
id: "book-state-estimation-ch11"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 11"
title: "Ch. 11 연속시간 상태추정 (Continuous-Time Estimation: SE(3) WNOA SDE 사전분포 · STEAM · 비동기 센서 보간)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Continuous-Time Estimation", "STEAM", "WNOA", "Gaussian Process", "Local SDE", "SE(3) Interpolation", "Asynchronous Sensors", "Rolling Shutter", "LiDAR Motion Distortion", "Block-Tridiagonal Sparsity"]
summary: "회전식 LiDAR·롤링 셔터 카메라 같은 비동기·고주파 센서를 이산 포즈 폭발 없이 다루기 위해, SE(3) 상의 가속도 백색잡음(WNOA) 비선형 SDE를 국소 리 대수 GP로 근사해 희소 모션 사전분포를 유도하고, STEAM 배치 MAP 최적화와 O(1) 연속시간 평균·공분산 보간/외삽을 완전 전개"
relations:
  - target: "book-state-estimation-ch03"
    type: "builds_on"
    label: "연속시간 GP 사전분포 확장"
  - target: "book-state-estimation-ch10"
    type: "extends"
    label: "이산 SLAM → 연속시간 STEAM"
---

## 1. 챕터 핵심 요약
> Ch. 9–10의 모든 상태추정은 이산 시각 $t_0, t_1, \dots, t_K$에만 로봇 포즈가 존재하는 이산시간(Discrete-Time) 틀에서 전개되었다. 그러나 현대 로보틱스의 핵심 센서인 회전식·고체형 LiDAR, 롤링 셔터(Rolling-Shutter) 카메라, 고주파 IMU, 멀티센서 융합 시스템은 **매 마이크로초마다 서로 다른 비동기 시각(Asynchronous Timestamps)**에 데이터를 쏟아낸다. 모든 레이저 반사점이나 스캔라인마다 독립된 6-DoF 포즈를 할당하면 상태 차원이 수십만 이상으로 폭발한다. **Ch. 11(2판 전면 개편)**은 Ch. 3의 연속시간 가우시안 프로세스(GP) 이론을 $SE(3) \times \mathbb{R}^6$ 매니폴드로 확장한다. $SE(3)$ 상의 **가속도 백색잡음(White-Noise-on-Acceleration, WNOA)** 비선형 확률미분방정식(SDE)을 인접 매듭(Knot) 구간 $[t_k, t_{k+1}]$마다 **국소 접공간 리 대수 선형 SDE**로 이어 붙여, 정확히 **블록 삼중대각 + 화살촉(Arrowhead) 희소성**을 유지하는 **STEAM(Simultaneous Trajectory Estimation and Mapping)**을 정식화하고, 임의의 질의 시각 $\tau \in [t_k, t_{k+1}]$에서 포즈·속도와 공분산까지 **$O(1)$ 시간**에 보간·외삽하는 체계를 완성한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 11 SE(3) 연속시간 추정 및 STEAM 아키텍처">
    <defs>
      <marker id="arr11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Title Banner -->
    <rect x="18" y="12" width="844" height="34" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">연속시간 궤적 추정 (STEAM): SE(3) 국소 GP 모션 사전분포 → 희소 배치 MAP → O(1) 보간/외삽</text>

    <!-- Stage 1: Nonlinear SDE to Local GP -->
    <rect x="18" y="60" width="265" height="162" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="150" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">1. SE(3) WNOA SDE → 국소 GP</text>
    <text x="150" y="104" text-anchor="middle" font-size="11" fill="#1e40af">전역 비선형 SDE: Ṫ = ϖ∧T,  ϖ̇ = w′(t)</text>
    <line x1="36" y1="114" x2="265" y2="114" stroke="#bfdbfe" stroke-width="1.2"/>
    <text x="150" y="132" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">국소 변수 정의 (구간 [t_k, t_{k+1}])</text>
    <text x="150" y="151" text-anchor="middle" font-size="11" fill="#1d4ed8">T(t) = exp(ξ_k(t)∧) T_k,  ξ̈_k(t) = w_k(t)</text>
    <text x="150" y="170" text-anchor="middle" font-size="10.5" fill="#334155">마르코프 상태 γ_k = [ξ_k ; ψ_k],  ψ_k = J(ξ_k)⁻¹ϖ</text>
    <text x="150" y="191" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1e3a8a">닫힌형 적분: Φ(Δt), Q(Δt) (LTI GP)</text>
    <text x="150" y="210" text-anchor="middle" font-size="10" fill="#475569">→ 인접 매듭 간 이항 팩터 e_v,k 생성</text>

    <!-- Arrow 1 -> 2 -->
    <line x1="283" y1="141" x2="311" y2="141" stroke="#334155" stroke-width="2" marker-end="url(#arr11)"/>

    <!-- Stage 2: STEAM Batch MAP -->
    <rect x="315" y="60" width="250" height="162" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="440" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">2. STEAM 배치 MAP 최적화</text>
    <text x="440" y="104" text-anchor="middle" font-size="11" fill="#047857">상태: x = {T_k, ϖ_k (12DoF), p_j (3DoF)}</text>
    <text x="440" y="124" text-anchor="middle" font-size="11" fill="#1e293b">min J(x) = Σ J_v,k + Σ J_y,jk</text>
    <rect x="333" y="136" width="214" height="44" rx="6" fill="#ffffff" stroke="#10b981" stroke-width="1.3"/>
    <text x="440" y="154" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">화살촉 + 블록 삼중대각 희소성 보존!</text>
    <text x="440" y="171" text-anchor="middle" font-size="10" fill="#334155">A₁₁(12×12 삼중대각), A₂₂(3×3 대각)</text>
    <text x="440" y="198" text-anchor="middle" font-size="10.5" fill="#047857">슈어 보완 / Cholesky로 매듭 해 계산</text>
    <text x="440" y="213" text-anchor="middle" font-size="10" fill="#475569">출력: {T̂_k, ϖ̂_k}, 주변 공분산 P̂(t_k, t_{k+1})</text>

    <!-- Arrow 2 -> 3 -->
    <line x1="565" y1="141" x2="593" y2="141" stroke="#334155" stroke-width="2" marker-end="url(#arr11)"/>

    <!-- Stage 3: O(1) GP Query -->
    <rect x="597" y="60" width="265" height="162" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="729" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">3. O(1) 연속시간 보간 · 외삽</text>
    <text x="729" y="104" text-anchor="middle" font-size="11" font-weight="600" fill="#c2410c">보간 (t_k ≤ τ &lt; t_{k+1}): 인접 2매듭만 사용</text>
    <text x="729" y="123" text-anchor="middle" font-size="11" fill="#1e293b">γ̂_k(τ) = Λ(τ) γ̂_k(t_k) + Ψ(τ) γ̂_k(t_{k+1})</text>
    <text x="729" y="141" text-anchor="middle" font-size="10.5" fill="#334155">공분산 P̂(τ,τ): 36×36 국소 인자 교체 + 소거</text>
    <line x1="615" y1="152" x2="844" y2="152" stroke="#fed7aa" stroke-width="1.2"/>
    <text x="729" y="170" text-anchor="middle" font-size="11" font-weight="600" fill="#9a3412">외삽 (τ &gt; t_K): 등속 캔틸레버 예측</text>
    <text x="729" y="189" text-anchor="middle" font-size="10.5" fill="#1e293b">T̂(τ) = exp((τ−t_K)ϖ̂_K∧) T̂_K,  ϖ̂(τ)=ϖ̂_K</text>
    <text x="729" y="208" text-anchor="middle" font-size="10" fill="#475569">공분산: E⁻¹(F P̂_K Fᵀ + Q)E⁻ᵀ (EKF형)</text>

    <!-- Bottom Timeline Visualization -->
    <rect x="18" y="238" width="844" height="104" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="440" y="259" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">연속시간 궤적 타임라인: 추정 매듭(t_k) · 비동기 보간 질의(τ) · 미래 외삽(τ &gt; t_K) 분리</text>

    <!-- Timeline line -->
    <line x1="60" y1="302" x2="820" y2="302" stroke="#6d28d9" stroke-width="2.5"/>
    <!-- Knot t0 -->
    <circle cx="100" cy="302" r="9" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>
    <text x="100" y="328" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">t₀</text>
    <!-- Knot tk -->
    <circle cx="290" cy="302" r="9" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>
    <text x="290" y="328" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">t_k (T̂_k, ϖ̂_k)</text>
    <!-- Query tau inside [tk, tk+1] -->
    <circle cx="385" cy="302" r="7" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>
    <text x="385" y="285" text-anchor="middle" font-size="10.5" font-weight="700" fill="#b45309">τ (LiDAR/스캔라인 질의)</text>
    <text x="385" y="328" text-anchor="middle" font-size="10" fill="#b45309">O(1) 보간</text>
    <!-- Knot tk+1 -->
    <circle cx="490" cy="302" r="9" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>
    <text x="490" y="328" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">t_{k+1}</text>
    <!-- Knot tK -->
    <circle cx="660" cy="302" r="9" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>
    <text x="660" y="328" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">t_K</text>
    <!-- Extrapolation tau > tK -->
    <line x1="669" y1="302" x2="775" y2="302" stroke="#ea580c" stroke-width="2.5" stroke-dasharray="5,3"/>
    <circle cx="775" cy="302" r="7" fill="#fb923c" stroke="#c2410c" stroke-width="2"/>
    <text x="775" y="285" text-anchor="middle" font-size="10.5" font-weight="700" fill="#c2410c">τ &gt; t_K</text>
    <text x="775" y="328" text-anchor="middle" font-size="10" fill="#c2410c">O(1) 외삽</text>
  </svg>
  <p class="diagram-caption">그림 1. SE(3) WNOA SDE의 국소 GP 변환, STEAM 배치 MAP 최적화의 희소성 보존, 그리고 인접 두 매듭만을 활용한 O(1) 평균·공분산 보간 및 외삽 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 현대 로보틱스에서 연속시간(Continuous-Time) 추정이 필수인가?
고전적인 이산시간 SLAM(Ch. 10)은 모든 센서가 동기화된 단일 셔터 시각 $t_k$에 환경 전체를 순간적으로 스냅샷(Snapshot)처럼 찍는다고 가정한다. 하지만 실제 현대 로봇 플랫폼에서는 이 가정이 근본적으로 깨진다.
1. **스캐닝 센서와 모션 왜곡(Motion Distortion)**: 회전식·고체형 LiDAR(예: [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/paper_2022_xu_fast_lio2.md)에서 다루는 Livox/Velodyne)는 초당 수십만 개의 점을 서로 다른 시각에 순차적으로 발사한다. 로봇이 고속 기동 중이면 한 스캔 프레임(예: $100\,\mathrm{ms}$) 안에서도 시작점과 끝점의 로봇 포즈가 크게 달라진다. 롤링 셔터 카메라 역시 이미지의 각 행(Scanline)이 서로 다른 시각에 노출된다.
2. **비동기 멀티센서 융합**: 카메라($30\,\mathrm{Hz}$), LiDAR($10\,\mathrm{Hz}$), 레이더($20\,\mathrm{Hz}$), IMU($200\text{--}1000\,\mathrm{Hz}$), 바퀴 오도메트리($50\,\mathrm{Hz}$)는 타임스탬프가 일치하지 않는다.
3. **상태 차원 폭발 회피**: 매 센서 측정 시각마다 6-DoF 포즈 변수를 추가하면 상태 크기가 감당할 수 없이 커지고, 단일 스캔라인·단일 레이저 점만으로는 포즈를 결정할 수 없어 시스템이 미결정(Underdetermined) 상태가 된다.

연속시간 추정은 로봇 궤적을 시간의 연속 함수 $T(t)$로 모델링하여 **추정 매듭 시각(Estimation Times $t_k$)**, **측정 시각(Measurement Times)**, **질의 시각(Query Times $\tau$)**의 역할을 깔끔하게 분리한다. 특히 Ch. 10.1.5의 등속 하드 구속 보간(Constraint-based)과 달리, 본 챕터는 **물리적 확률미분방정식(SDE)이 유도하는 가우시안 프로세스(GP) 사전분포(Penalty-based)**를 도입해 궤적의 매끄러움과 센서 측정치 사이의 확률적 균형(MAP)을 유지한다.

### 주요 기호 및 공간 정의 요약
| 기호 | 차원 / 공간 | 물리적 의미 |
|---|---|---|
| $T(t) \in SE(3), \; \varpi(t) \in \mathbb{R}^6$ | $SE(3) \times \mathbb{R}^6$ | 시각 $t$에서의 전역 포즈와 체간 일반화 속도(Body-Centric Generalized Velocity, 트위스트) |
| $\xi_k(t) = \ln(T(t) T(t_k)^{-1})^\vee$ | $\mathbb{R}^6$ ($\mathfrak{se}(3)$) | 구간 $[t_k, t_{k+1}]$에서 매듭 $T_k$ 기준으로 정의된 국소 포즈 리 대수 변수 |
| $\psi_k(t) = \dot{\xi}_k(t)$ | $\mathbb{R}^6$ | 국소 포즈의 시간 미분 ($\psi_k(t) = \mathcal{J}(\xi_k(t))^{-1} \varpi(t) \neq \varpi(t)$임에 유의!) |
| $\gamma_k(t) = [\xi_k(t)^\top, \; \psi_k(t)^\top]^\top$ | $\mathbb{R}^{12}$ | 국소 선형 SDE의 12차원 마르코프 상태 벡터 |
| $Q_c \in \mathbb{R}^{6\times 6}$ | 대칭 양정치 | 가속도 백색잡음 $w_k(t)$의 전력 스펙트럼 밀도(PSD, 6축 매끄러움 조절 하이퍼파라미터) |
| $\Phi(t, t'), \; Q(t - t')$ | $\mathbb{R}^{12\times 12}$ | 국소 LTI GP의 상태 천이 행렬 및 구간 누적 프로세스 노이즈 공분산 |
| $e_{v,k} \in \mathbb{R}^{12}$ | $\mathbb{R}^{12}$ | 인접 매듭 $(t_{k-1}, t_k)$ 사이의 WNOA 모션 사전분포 잔차 벡터 |
| $\varepsilon_k = [\epsilon_k^\top, \; \eta_k^\top]^\top$ | $\mathbb{R}^{12}$ | 매듭 $k$에서의 포즈 섭동($\epsilon_k \in \mathbb{R}^6$)과 속도 섭동($\eta_k \in \mathbb{R}^6$) |
| $F_{k-1}, \; E_k$ | $\mathbb{R}^{12\times 12}$ | 선형화된 모션 오차 $e_{v,k}(x) \approx e_{v,k}(x_{\mathrm{op}}) + F_{k-1}\varepsilon_{k-1} - E_k \varepsilon_k$의 자코비안 |
| $\Lambda(\tau), \; \Psi(\tau)$ | $\mathbb{R}^{12\times 12}$ | 질의 시각 $\tau \in [t_k, t_{k+1}]$에서의 GP 보간 가중치 행렬 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 $SE(3)$ 상의 가속도 백색잡음(WNOA) 모션 사전분포

#### 1) 이상적인 전역 비선형 SDE와 그 난점
연속시간 로봇 운동에 대해 가장 자연스러운 물리적 사전분포는 **가속도에 백색잡음이 인가되는 모델(White-Noise-on-Acceleration, WNOA)**, 즉 잡음이 없을 때 체간 일반화 속도 $\varpi(t)$가 일정한 **등속(Constant-Velocity) 사전분포**다.

$$\dot{T}(t) = \varpi(t)^\wedge T(t)$$

$$\dot{\varpi}(t) = w'(t), \qquad w'(t) \sim \mathcal{GP}\!\left(0, \; Q'_c \, \delta(t - t')\right)$$

여기서 $\{T(t), \varpi(t)\} \in SE(3) \times \mathbb{R}^6$이다. 이 모델의 문제점은 기구학 방정식 $\dot{T} = \varpi^\wedge T$가 매니폴드 $SE(3)$ 위의 **비선형 방정식**이어서, Ch. 3.4에서 유도한 선형 가우시안 프로세스(GP)의 닫힌형 확률적분 공식을 직접 적용할 수 없다는 점이다.

#### 2) 국소 접공간 리 대수 SDE 근사 (Local GP Stitching)
Anderson & Barfoot (2015)의 돌파구는 궤적을 매듭 시각 $t_0, t_1, \dots, t_K$로 분할한 뒤, 각 구간 $t \in [t_k, t_{k+1}]$마다 시작 매듭 $T(t_k)$의 접공간 $\mathfrak{se}(3)$에 **국소 포즈 변수(Local Pose Variable)** $\xi_k(t) \in \mathbb{R}^6$를 도입해 국소 GP들을 이어 붙이는(Stitching) 것이다.

$$T(t) = \exp\!\left(\xi_k(t)^\wedge\right) T(t_k) \iff \xi_k(t) = \ln\!\left(T(t) T(t_k)^{-1}\right)^\vee$$

구간 내 회전량이 과도하게 크지 않은 한 $\xi_k(t)$는 $SE(3)$ 제약 없는 벡터공간 $\mathbb{R}^6$의 원소이므로, 전역 SDE 대신 **국소 변수에 대해 선형 시불변(LTI) WNOA SDE**를 직접 정의한다!

$$\ddot{\xi}_k(t) = w_k(t), \qquad w_k(t) \sim \mathcal{GP}\!\left(0, \; Q_c \, \delta(t - t')\right)$$

국소 속도 $\psi_k(t) \triangleq \dot{\xi}_k(t)$를 도입해 12차원 마르코프 상태 $\gamma_k(t) = \begin{bmatrix} \xi_k(t) \\ \psi_k(t) \end{bmatrix}$의 1차 선형 SDE로 쓰면 다음과 같다.

$$\frac{d}{dt} \begin{bmatrix} \xi_k(t) \\ \psi_k(t) \end{bmatrix} = \begin{bmatrix} 0 & I \\ 0 & 0 \end{bmatrix} \begin{bmatrix} \xi_k(t) \\ \psi_k(t) \end{bmatrix} + \begin{bmatrix} 0 \\ I \end{bmatrix} w_k(t)$$

이제 완전히 선형이므로 Ch. 3.4의 정확한 닫힌형 확률적분 결과를 그대로 얻는다!

$$\gamma_k(t) \sim \mathcal{GP}\!\left( \Phi(t, t_k) \check{\gamma}_k(t_k), \; \Phi(t, t_k) \check{P}(t_k) \Phi(t, t_k)^\top + Q(t - t_k) \right)$$

여기서 상태 천이 행렬 $\Phi(t, t')$와 구간 누적 공분산 $Q(t - t')$ ($t \ge t'$, $\Delta t = t - t'$)는 정확히 다음과 같다.

$$\Phi(t, t') = \exp\!\left( \begin{bmatrix} 0 & I \\ 0 & 0 \end{bmatrix} \Delta t \right) = \begin{bmatrix} I & \Delta t \, I \\ 0 & I \end{bmatrix}$$

$$Q(\Delta t) = \int_{t'}^{t} \Phi(t, s) \begin{bmatrix} 0 \\ I \end{bmatrix} Q_c \begin{bmatrix} 0 & I \end{bmatrix} \Phi(t, s)^\top ds = \begin{bmatrix} \frac{1}{3}\Delta t^3 Q_c & \frac{1}{2}\Delta t^2 Q_c \\ \frac{1}{2}\Delta t^2 Q_c & \Delta t \, Q_c \end{bmatrix}$$

- **중요한 검증**: 역행렬 $Q(\Delta t)^{-1}$ 역시 해석적 닫힌형으로 존재한다!
  $$Q(\Delta t)^{-1} = \begin{bmatrix} 12 \Delta t^{-3} Q_c^{-1} & -6 \Delta t^{-2} Q_c^{-1} \\ -6 \Delta t^{-2} Q_c^{-1} & 4 \Delta t^{-1} Q_c^{-1} \end{bmatrix}$$
  (직접 $Q(\Delta t) Q(\Delta t)^{-1} = I_{12}$를 곱해 보면 $\frac{1}{3}(12) + \frac{1}{2}(-6) = 4 - 3 = 1$, $\frac{1}{3}(-6) + \frac{1}{2}(4) = 0$으로 정확히 항등행렬이 나온다!)

#### 3) 국소 변수를 전역 변수 $\{T_k, \varpi_k\}$로 환원: 정확한 모션 사전분포 오차 $e_{v,k}$
일반적인 GP 회귀는 모든 시각 쌍 사이의 밀집(Dense) 커널 행렬을 만들어 $O(K^3)$이 들지만, **LTI SDE로 생성한 GP는 마르코프 성질 때문에 역커널(정밀도 행렬)이 정확히 블록 삼중대각**이 되어 인접한 두 매듭 $(t_{k-1}, t_k)$ 사이의 이항 팩터(Binary Factor) 합만으로 음의 로그 사전확률을 쓸 수 있다 (Barfoot et al., 2014).

$$J_v = \sum_{k=0}^{K} J_{v,k}, \qquad J_{v,k} = \frac{1}{2} e_{v,k}^\top Q_k^{-1} e_{v,k}$$

여기서 $k=0$일 때는 $Q_0 = \check{P}_0$, $k > 0$일 때는 $Q_k = Q(\Delta t_k)$ ($\Delta t_k = t_k - t_{k-1}$)이다. 국소 변수 기준의 마르코프 오차는 다음과 같다.

$$e_{v,k} = \Phi(t_k, t_{k-1})\left( \gamma_{k-1}(t_{k-1}) - \check{\gamma}_{k-1}(t_{k-1}) \right) - \left( \gamma_{k-1}(t_k) - \check{\gamma}_{k-1}(t_k) \right) = \Phi(t_k, t_{k-1})\gamma_{k-1}(t_{k-1}) - \gamma_{k-1}(t_k)$$

(사전 평균 $\check{\gamma}_{k-1}(t_k) = \Phi(t_k, t_{k-1})\check{\gamma}_{k-1}(t_{k-1})$이므로 사전 평균 항은 완벽히 상쇄된다!)

이제 국소 상태 $\gamma_{k-1}(t)$를 우리가 실제로 추정하려는 전역 변수 $\{T(t), \varpi(t)\}$로 치환한다. $T(t) = \exp(\xi_{k-1}(t)^\wedge) T_{k-1}$의 양변을 시간에 대해 미분하고 Ch. 8의 $SE(3)$ 좌측 자코비안 기구학 항등식 $\dot{T} T^{-1} = (\mathcal{J}(\xi)\dot{\xi})^\wedge = \varpi^\wedge$를 적용하면 다음의 **정확한 국소-전역 속도 변환식**을 얻는다.

$$\psi_{k-1}(t) = \dot{\xi}_{k-1}(t) = \mathcal{J}\!\left(\xi_{k-1}(t)\right)^{-1} \varpi(t)$$

구간의 양 끝점 $t = t_{k-1}$과 $t = t_k$에서 각각 값을 평가하면:
- 시작점 $t = t_{k-1}$: $\xi_{k-1}(t_{k-1}) = \ln(T_{k-1} T_{k-1}^{-1})^\vee = 0$, $\mathcal{J}(0)^{-1} = I \implies \gamma_{k-1}(t_{k-1}) = \begin{bmatrix} 0 \\ \varpi_{k-1} \end{bmatrix}$
- 끝점 $t = t_k$: $\xi_{k,k-1} \triangleq \ln(T_k T_{k-1}^{-1})^\vee \implies \gamma_{k-1}(t_k) = \begin{bmatrix} \xi_{k,k-1} \\ \mathcal{J}(\xi_{k,k-1})^{-1} \varpi_k \end{bmatrix}$

이를 $\Phi(t_k, t_{k-1})\gamma_{k-1}(t_{k-1}) - \gamma_{k-1}(t_k)$에 대입하면 **전역 변수만으로 표현된 정확한 WNOA 모션 사전분포 오차**(Barfoot Eq. 11.13)가 도출된다!

$$e_{v,k} = \begin{cases} \begin{bmatrix} -\ln\!\left(T_0 \check{T}_0^{-1}\right)^\vee \\[4pt] \check{\varpi}_0 - \varpi_0 \end{bmatrix} & k = 0 \\[16pt] \begin{bmatrix} \Delta t_k \, \varpi_{k-1} - \ln\!\left(T_k T_{k-1}^{-1}\right)^\vee \\[4pt] \varpi_{k-1} - \mathcal{J}\!\left(\ln\!\left(T_k T_{k-1}^{-1}\right)^\vee\right)^{-1} \varpi_k \end{bmatrix} & k = 1, \dots, K \end{cases}$$

*(참고: $e_{v,k}$의 전체 부호를 뒤집어 $\begin{bmatrix} \ln(T_k T_{k-1}^{-1})^\vee - \Delta t_k \varpi_{k-1} \\ \mathcal{J}(\ln(T_k T_{k-1}^{-1})^\vee)^{-1}\varpi_k - \varpi_{k-1} \end{bmatrix}$로 써도 이차 비용 $J_{v,k} = \frac{1}{2} e_{v,k}^\top Q_k^{-1} e_{v,k}$는 완전히 동일하다. Barfoot은 후속 선형화에서 $e_{v,k}(x) \approx e_{v,k}(x_{\mathrm{op}}) + F_{k-1}\varepsilon_{k-1} - E_k \varepsilon_k$ 부호 규약을 맞추기 위해 위 부호를 택했다.)*

- **물리적 직관**: 위쪽 6차원 블록은 "시작 속도 $\varpi_{k-1}$로 $\Delta t_k$ 동안 등속 이동했을 때 예상되는 상대 변위 $\Delta t_k \varpi_{k-1}$과 실제 포즈 변화 $\ln(T_k T_{k-1}^{-1})^\vee$의 차이"를 벌점화하고, 아래쪽 6차원 블록은 "끝점 속도 $\varpi_k$를 시작점 접공간으로 변환한 $\mathcal{J}^{-1}\varpi_k$가 시작 속도 $\varpi_{k-1}$에서 얼마나 변했는지(즉 가속도 크기)"를 벌점화한다.

---

### 4.2 모션 오차의 리 대수 선형화 ($12\times 12$ 자코비안 $F_{k-1}, E_k$ 유도)

가우스-뉴턴 최적화를 위해 포즈에는 좌측 리 군 섭동을, 속도에는 표준 덧셈 섭동을 적용한다.

$$T_k = \exp(\epsilon_k^\wedge) T_{\mathrm{op},k}, \qquad \varpi_k = \varpi_{\mathrm{op},k} + \eta_k, \qquad \varepsilon_k = \begin{bmatrix} \epsilon_k \\ \eta_k \end{bmatrix} \in \mathbb{R}^{12}$$

#### Step 1: 상대 포즈 로그항 $\ln(T_k T_{k-1}^{-1})^\vee$ 선형화
약어 $T_{\mathrm{op},k,k-1} \triangleq T_{\mathrm{op},k} T_{\mathrm{op},k-1}^{-1}$, $\mathcal{T}_{\mathrm{op},k,k-1} \triangleq \mathrm{Ad}(T_{\mathrm{op},k,k-1})$, $\xi_{\mathrm{op},k,k-1} \triangleq \ln(T_{\mathrm{op},k,k-1})^\vee$, $\mathcal{J}_{\mathrm{op},k,k-1} \triangleq \mathcal{J}(\xi_{\mathrm{op},k,k-1})$를 정의한다. 수반 행렬의 교환 성질 $T \exp(a^\wedge) T^{-1} = \exp((\mathrm{Ad}(T)a)^\wedge)$와 BCH 1차 근사를 순차 적용하면:

$$\ln\!\left(T_k T_{k-1}^{-1}\right)^\vee = \ln\!\left(\exp(\epsilon_k^\wedge) T_{\mathrm{op},k,k-1} \exp(-\epsilon_{k-1}^\wedge)\right)^\vee$$

$$= \ln\!\left(\exp(\epsilon_k^\wedge) \exp\!\left(-(\mathcal{T}_{\mathrm{op},k,k-1} \epsilon_{k-1})^\wedge\right) T_{\mathrm{op},k,k-1}\right)^\vee$$

$$\approx \ln\!\left(\exp\!\left((\epsilon_k - \mathcal{T}_{\mathrm{op},k,k-1}\epsilon_{k-1})^\wedge\right) T_{\mathrm{op},k,k-1}\right)^\vee \approx \xi_{\mathrm{op},k,k-1} + \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \left(\epsilon_k - \mathcal{T}_{\mathrm{op},k,k-1} \epsilon_{k-1}\right)$$

#### Step 2: 역 좌측 자코비안 $\mathcal{J}(\ln(T_k T_{k-1}^{-1})^\vee)^{-1}$ 선형화
역 좌측 자코비안의 1차 테일러 전개 $\mathcal{J}(x + \delta x)^{-1} \approx \mathcal{J}(x)^{-1} - \frac{1}{2} \delta x^\curlywedge$ (여기서 $SE(3)$의 adjoint 리 괄호 연산자 $a^\curlywedge \in \mathbb{R}^{6\times 6}$은 $a^\curlywedge b = -b^\curlywedge a$의 반대칭 성질을 가진다)에 Step 1의 $\delta \xi = \mathcal{J}_{\mathrm{op},k,k-1}^{-1}(\epsilon_k - \mathcal{T}_{\mathrm{op},k,k-1}\epsilon_{k-1})$를 대입한다!

$$\mathcal{J}\!\left(\ln(T_k T_{k-1}^{-1})^\vee\right)^{-1} \approx \mathcal{J}_{\mathrm{op},k,k-1}^{-1} - \frac{1}{2} \left( \mathcal{J}_{\mathrm{op},k,k-1}^{-1} (\epsilon_k - \mathcal{T}_{\mathrm{op},k,k-1}\epsilon_{k-1}) \right)^\curlywedge$$

여기에 $\varpi_k = \varpi_{\mathrm{op},k} + \eta_k$를 곱하고 2차 미소항을 버린 뒤, **$a^\curlywedge \varpi_{\mathrm{op},k} = -\varpi_{\mathrm{op},k}^\curlywedge a$**를 써서 섭동 벡터를 오른쪽으로 빼내면:

$$\mathcal{J}\!\left(\ln(T_k T_{k-1}^{-1})^\vee\right)^{-1} \varpi_k \approx \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \varpi_{\mathrm{op},k} + \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \eta_k + \frac{1}{2} \varpi_{\mathrm{op},k}^\curlywedge \mathcal{J}_{\mathrm{op},k,k-1}^{-1} (\epsilon_k - \mathcal{T}_{\mathrm{op},k,k-1}\epsilon_{k-1})$$

#### Step 3: 최종 선형화 모션 오차와 $12\times 12$ 블록 자코비안
Step 1, 2를 $e_{v,k}$에 대입하면 완벽한 선형화 모델 $e_{v,k}(x) \approx e_{v,k}(x_{\mathrm{op}}) + F_{k-1} \varepsilon_{k-1} - E_k \varepsilon_k$를 얻는다 (Barfoot Eqs. 11.19–11.21).

$$F_{k-1} = \begin{bmatrix} \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \mathcal{T}_{\mathrm{op},k,k-1} & \Delta t_k \, I \\[4pt] \frac{1}{2} \varpi_{\mathrm{op},k}^\curlywedge \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \mathcal{T}_{\mathrm{op},k,k-1} & I \end{bmatrix} \in \mathbb{R}^{12\times 12} \qquad (k > 0)$$

$$E_k = \begin{bmatrix} \mathcal{J}_{\mathrm{op},k,k-1}^{-1} & 0 \\[4pt] \frac{1}{2} \varpi_{\mathrm{op},k}^\curlywedge \mathcal{J}_{\mathrm{op},k,k-1}^{-1} & \mathcal{J}_{\mathrm{op},k,k-1}^{-1} \end{bmatrix} \in \mathbb{R}^{12\times 12} \qquad (k > 0)$$

(초기 매듭 $k=0$에서는 $E_0 = \mathrm{diag}(\mathcal{J}(\ln(T_{\mathrm{op},0}\check{T}_0^{-1})^\vee)^{-1}, \; I)$.) 전체 궤적 섭동 $\delta x_1 = [\varepsilon_0^\top, \dots, \varepsilon_K^\top]^\top \in \mathbb{R}^{12(K+1)}$에 대해 리프티드 행렬 $F^{-1}$은 블록 이중대각 행렬이 되어, 이차 모션 사전 비용은 다음과 같이 간결히 쓰인다.

$$J_v \approx \frac{1}{2} \left( e_v(x_{\mathrm{op}}) - F^{-1} \delta x_1 \right)^\top Q^{-1} \left( e_v(x_{\mathrm{op}}) - F^{-1} \delta x_1 \right)$$

---

### 4.3 STEAM (Simultaneous Trajectory Estimation and Mapping)

#### 1) 배치 MAP 정식화와 화살촉 + 블록 삼중대각 희소성 보존
STEAM은 Ch. 10.2의 배치 SLAM 상태를 포즈뿐 아니라 속도까지 포함하는 마르코프 매듭 상태로 확장한다.

$$x = \{ T_0, \varpi_0, \dots, T_K, \varpi_K, \; p_1, \dots, p_M \}$$

랜드마크 관측 모델 $y_{jk} = s(T_k p_j) + n_{jk}$는 속도 $\varpi_k$에 직접 의존하지 않으므로, 관측 자코비안 $G_{1,jk}$는 Ch. 10의 포즈 자코비안 오른쪽에 6열의 영행렬을 덧붙인 형태가 된다.

$$G_{1,jk} = \begin{bmatrix} S_{jk} (T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot & 0_{n_y \times 6} \end{bmatrix} \in \mathbb{R}^{n_y \times 12}, \qquad G_{2,jk} = S_{jk} T_{\mathrm{op},k} D \in \mathbb{R}^{n_y \times 3}$$

전체 배치 MAP 목적함수 $J(x) = J_v(x) + J_y(x)$의 가우스-뉴턴 정규방정식 $A \delta x^* = b$에서 헤시안 $A = H^\top W^{-1} H$를 전개하면 놀랍게도 Ch. 10의 희소 구조가 **단 하나도 손상되지 않고 그대로 유지**된다!

$$A = \begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} = \begin{bmatrix} F^{-\top} Q^{-1} F^{-1} + G_1^\top R^{-1} G_1 & G_1^\top R^{-1} G_2 \\ G_2^\top R^{-1} G_1 & G_2^\top R^{-1} G_2 \end{bmatrix}$$

- **$A_{11}$**: $12\times 12$ 크기의 블록들로 이루어진 **정확한 블록 삼중대각 행렬** (인접 매듭 간 모션 팩터만 결합)
- **$A_{22}$**: $3\times 3$ 크기의 블록들로 이루어진 **정확한 블록 대각 행렬** (랜드마크 간 직접 결합 없음)
- 따라서 Ch. 10의 **슈어 보완(Schur Complement)**과 **블록 촐레스키 분해**가 토씨 하나 바뀌지 않고 그대로 적용된다! 매 반복 후 업데이트는 다음과 같다.

$$T_{\mathrm{op},k} \leftarrow \exp(\epsilon_k^{*\wedge}) T_{\mathrm{op},k}, \qquad \varpi_{\mathrm{op},k} \leftarrow \varpi_{\mathrm{op},k} + \eta_k^*, \qquad p_{\mathrm{op},j} \leftarrow p_{\mathrm{op},j} + D \zeta_j^*$$

#### 2) 비동기 측정치의 직접 통합 (3종 타임스탬프 분리)
Barfoot 11.4절에서 강조하듯, STEAM의 진정한 실용적 위력은 **추정 매듭 시각($t_k$)**보다 **측정 시각($\tau_m$)**이 훨씬 조밀한 회전식 LiDAR나 롤링 셔터 카메라에서 발휘된다. 임의의 측정 시각 $\tau \in [t_k, t_{k+1}]$에 들어온 센서 관측 $y(\tau) = s(T(\tau) p_j) + n$에 아래 4.4절의 $O(1)$ 보간 공식 $T(\tau) = T(\tau; T_k, \varpi_k, T_{k+1}, \varpi_{k+1})$을 대입하면, 새로운 포즈 변수를 추가하지 않고도 **오직 인접 두 매듭 $(t_k, t_{k+1})$에만 연결되는 희소 팩터**로 비동기 측정을 직접 최적화에 반영할 수 있다!

---

### 4.4 $SE(3)$ 상의 $O(1)$ 연속시간 GP 보간 및 외삽

배치 MAP 최적화가 수렴해 매듭 사후 추정치 $\{\hat{T}_k, \hat{\varpi}_k\}$를 얻고 나면, 이제 궤적 위의 **임의의 질의 시각 $\tau$**에서 포즈, 속도, 그리고 공분산까지 정확히 계산할 수 있다.

#### 1) 평균 보간 (Interpolating the Mean, $t_k \le \tau < t_{k+1}$)
상태 $\{T_k, \varpi_k\}$가 마르코프 성질을 만족하도록 설계했으므로, 시각 $\tau$의 사후 추정치는 오직 양쪽을 감싸는 **두 매듭 $t_k$와 $t_{k+1}$에만 의존**한다! Ch. 3의 선형 GP 보간 공식(Eq. 3.209a)을 국소 변수 $\gamma_k(\tau)$에 적용하면 다음과 같다.

$$\hat{\gamma}_k(\tau) = \check{\gamma}_k(\tau) + \begin{bmatrix} \Lambda(\tau) & \Psi(\tau) \end{bmatrix} \left( \begin{bmatrix} \hat{\gamma}_k(t_k) \\ \hat{\gamma}_k(t_{k+1}) \end{bmatrix} - \begin{bmatrix} \check{\gamma}_k(t_k) \\ \check{\gamma}_k(t_{k+1}) \end{bmatrix} \right)$$

여기서 $12\times 12$ GP 보간 가중치 행렬 $\Lambda(\tau), \Psi(\tau)$는 다음과 같이 정의된다 ($Q_\tau \triangleq Q(\tau - t_k)$, $Q_{k+1} \triangleq Q(t_{k+1} - t_k)$).

$$\Lambda(\tau) = \Phi(\tau, t_k) - Q_\tau \Phi(t_{k+1}, \tau)^\top Q_{k+1}^{-1} \Phi(t_{k+1}, t_k)$$

$$\Psi(\tau) = Q_\tau \Phi(t_{k+1}, \tau)^\top Q_{k+1}^{-1}$$

이제 사전 평균의 천이 관계 $\check{\gamma}_k(t) = \Phi(t, t_k) \check{\gamma}_k(t_k)$를 대입해 보자.

$$\Lambda(\tau)\check{\gamma}_k(t_k) + \Psi(\tau)\check{\gamma}_k(t_{k+1}) = \left( \Phi(\tau, t_k) - \Psi(\tau)\Phi(t_{k+1}, t_k) \right)\check{\gamma}_k(t_k) + \Psi(\tau)\Phi(t_{k+1}, t_k)\check{\gamma}_k(t_k) = \Phi(\tau, t_k)\check{\gamma}_k(t_k) = \check{\gamma}_k(\tau)$$

**사전 평균 항이 완벽하게 소거**되어 극도로 간결한 보간 공식이 탄생한다!

$$\hat{\gamma}_k(\tau) = \Lambda(\tau) \hat{\gamma}_k(t_k) + \Psi(\tau) \hat{\gamma}_k(t_{k+1})$$

여기서 양 끝 매듭의 국소 상태는 다음과 같다.

$$\hat{\gamma}_k(t_k) = \begin{bmatrix} 0 \\ \hat{\varpi}_k \end{bmatrix}, \qquad \hat{\gamma}_k(t_{k+1}) = \begin{bmatrix} \ln(\hat{T}_{k+1} \hat{T}_k^{-1})^\vee \\[4pt] \mathcal{J}\!\left(\ln(\hat{T}_{k+1} \hat{T}_k^{-1})^\vee\right)^{-1} \hat{\varpi}_{k+1} \end{bmatrix}$$

$\Lambda(\tau) = \begin{bmatrix} \Lambda_1(\tau) \\ \Lambda_2(\tau) \end{bmatrix}$, $\Psi(\tau) = \begin{bmatrix} \Psi_1(\tau) \\ \Psi_2(\tau) \end{bmatrix}$ (각각 $6\times 12$ 상·하 블록)로 분할해 전역 포즈와 속도로 되돌리면 최종 **$O(1)$ 보간 공식**(Barfoot Eq. 11.45)을 얻는다!

$$\hat{T}(\tau) = \exp\!\left( \left(\Lambda_1(\tau)\hat{\gamma}_k(t_k) + \Psi_1(\tau)\hat{\gamma}_k(t_{k+1})\right)^\wedge \right) \hat{T}_k$$

$$\hat{\varpi}(\tau) = \mathcal{J}\!\left(\ln\!\left(\hat{T}(\tau)\hat{T}_k^{-1}\right)^\vee\right) \left(\Lambda_2(\tau)\hat{\gamma}_k(t_k) + \Psi_2(\tau)\hat{\gamma}_k(t_{k+1})\right)$$

- **극한 검증**:
  - $\tau \to t_k^+$: $Q_\tau \to 0 \implies \Psi(\tau) \to 0$, $\Lambda(\tau) \to \Phi(t_k, t_k) = I \implies \hat{\gamma}_k(t_k^+) = \hat{\gamma}_k(t_k) \implies \hat{T}(t_k^+) = \hat{T}_k$, $\hat{\varpi}(t_k^+) = \hat{\varpi}_k$.
  - $\tau \to t_{k+1}^-$: $Q_\tau \to Q_{k+1}, \Phi(t_{k+1}, t_{k+1}) = I \implies \Psi \to I$, $\Lambda \to 0 \implies \hat{\gamma}_k(t_{k+1}^-) = \hat{\gamma}_k(t_{k+1}) \implies \hat{T}(t_{k+1}^-) = \hat{T}_{k+1}$, $\hat{\varpi}(t_{k+1}^-) = \hat{\varpi}_{k+1}$.
  - 놀랍게도 $\Lambda(\tau)$와 $\Psi(\tau)$의 계수를 $Q_c$가 소거되도록 전개하면(등방성/공통 $Q_c$에서 $Q_c$가 약분됨!), WNOA GP 평균 보간은 **국소 접공간 상의 3차 에르미트 스플라인(Cubic Hermite Spline)**과 정확히 일치한다!

#### 2) 공분산 보간 (Interpolating the Covariance, $t_k < \tau < t_{k+1}$)
라플라스 근사(Laplace Approximation)에 의해 메인 MAP 최적화의 수렴 헤시안 $A = H^\top W^{-1} H = \hat{P}^{-1}$은 전체 궤적의 역공분산이다. 화살촉 희소성으로 인접 두 매듭의 $24\times 24$ 주변 공분산

$$\hat{P}_{k:k+1} = \begin{bmatrix} \hat{P}(t_k, t_k) & \hat{P}(t_k, t_{k+1}) \\ \hat{P}(t_{k+1}, t_k) & \hat{P}(t_{k+1}, t_{k+1}) \end{bmatrix}$$

을 추출한 뒤, Barfoot(2판 신규 유도)은 **팩터 교체(Factor Replacement)**라는 우아한 기법을 사용한다. 세 시각 $(t_k, \tau, t_{k+1})$에 대한 $36\times 36$ 국소 역공분산 행렬을 만들되, 원래 $(t_k, t_{k+1})$을 직접 잇던 단일 모션 팩터를 **빼고**, $(t_k, \tau)$와 $(\tau, t_{k+1})$을 잇는 두 개의 분할 모션 팩터를 **더한다**!

$$\hat{P}_{\mathrm{interp}}^{-1} = \begin{bmatrix} I & 0 \\ 0 & 0 \\ 0 & I \end{bmatrix} \hat{P}_{k:k+1}^{-1} \begin{bmatrix} I & 0 & 0 \\ 0 & 0 & I \end{bmatrix} + \begin{bmatrix} -F_{\tau,k}^\top & 0 \\ E_{\tau,k}^\top & -F_{k+1,\tau}^\top \\ 0 & E_{k+1,\tau}^\top \end{bmatrix} \begin{bmatrix} Q_{\tau,k}^{-1} & 0 \\ 0 & Q_{k+1,\tau}^{-1} \end{bmatrix} \begin{bmatrix} -F_{\tau,k} & E_{\tau,k} & 0 \\ 0 & -F_{k+1,\tau} & E_{k+1,\tau} \end{bmatrix} - \begin{bmatrix} -F_k^\top \\ 0 \\ E_{k+1}^\top \end{bmatrix} Q_{k+1}^{-1} \begin{bmatrix} -F_k & 0 & E_{k+1} \end{bmatrix}$$

여기서 상태 $(t_k, t_{k+1})$을 슈어 보완으로 주변화(소거)하면 질의 시각 $\tau$의 $12\times 12$ 사후 역공분산 $\hat{P}(\tau, \tau)^{-1}$을 **$O(1)$ 시간**에 얻는다(Barfoot Eq. 11.50).

#### 3) 미래 시각 외삽 (Extrapolating Mean & Covariance, $\tau > t_K$)
마지막 관측 시각 $t_K$ 이후의 미래 시각 $\tau > t_K$를 예측할 때는, 마지막 매듭에서 등속으로 뻗어 나가는(Cantilevering) 형태가 된다.

- **평균 외삽**:
  $$\hat{T}(\tau) = \exp\!\left( (\tau - t_K) \hat{\varpi}(t_K)^\wedge \right) \hat{T}(t_K), \qquad \hat{\varpi}(\tau) = \hat{\varpi}(t_K)$$
- **공분산 외삽**: 두 시각 $(t_K, \tau)$의 $24\times 24$ 결합 역공분산 $\hat{P}_{\mathrm{extrap}}^{-1}$에서 $t_K$를 슈어 보완으로 소거하고 셔먼-모리슨-우드버리(SMW) 항등식을 적용하면 다음과 같이 **EKF 공분산 예측 공식의 $SE(3)\times \mathbb{R}^6$ 버전**으로 깔끔하게 정리된다!

$$\hat{P}(\tau, \tau)^{-1} = E_{\tau,K}^\top \left( F_{\tau,K} \hat{P}(t_K, t_K) F_{\tau,K}^\top + Q_{\tau,K} \right)^{-1} E_{\tau,K}$$

$$\iff \hat{P}(\tau, \tau) = E_{\tau,K}^{-1} \left( F_{\tau,K} \hat{P}(t_K, t_K) F_{\tau,K}^\top + Q_{\tau,K} \right) E_{\tau,K}^{-\top}$$

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 $\psi_k(t) = \dot{\xi}_k(t)$와 체간 일반화 속도 $\varpi(t)$는 같지 않으며, 언제 둘이 가까워지는가?**
> - *생각해볼 점*: 4.1절에서 $\psi_k(t) = \mathcal{J}(\xi_k(t))^{-1} \varpi(t)$라는 변환을 반드시 거쳐야 했다. 만약 누군가 실수로 $\mathcal{J}(\xi_k)^{-1}$를 생략하고 $\psi_k(t) \approx \varpi(t)$로 근사하면 어떤 오차가 생기며, 어떤 조건에서 이 근사가 성립하는가?
> - *핵심 힌트 및 해설*: $\xi_k(t)$는 매듭 $t_k$ 기준 접공간 $\mathfrak{se}(3)$의 좌표이고, $\varpi(t)$는 현재 시각 $t$의 로봇 몸체 좌표계 $\mathcal{F}_{v(t)}$ 기준 속도다. 회전이 발생하면($\phi_k(t) \neq 0$) 매듭 $t_k$의 축과 현재 시각 $t$의 축이 어긋나며, 리 군의 비가환성 때문에 $\mathcal{J}(\xi_k)^{-1} \approx I - \frac{1}{2}\xi_k^\curlywedge + \frac{1}{12}(\xi_k^\curlywedge)^2 \neq I$가 된다. 순수 병진 운동이거나 매듭 간격 $\Delta t_k$가 아주 짧아 회전변위 $\Vert \phi_k \Vert \ll 1$일 때만 $\mathcal{J}^{-1} \approx I$가 성립한다. 고속 회전하는 드론·로봇에서 $\mathcal{J}^{-1}$를 빠뜨리면 WNOA 모션 사전분포가 물리적 등속 운동을 왜곡해 궤적 추정 오차를 유발한다.

> **고민 2. 국소 GP 근사 $\ddot{\xi}_k(t) = w_k(t)$가 전역 비선형 SDE $\dot{\varpi}(t) = w'(t)$와 정확히 일치하는 조건과 달라지는 조건은?**
> - *생각해볼 점*: 전역 모델에서는 $\dot{\varpi} = 0$일 때 정확히 등속 운동 $T(t) = \exp((t-t_k)\varpi_k^\wedge)T_k$을 한다. 이 노이즈 없는(Noise-Free) 극한에서 $\xi_k(t) = (t-t_k)\varpi_k$이므로 $\dot{\xi}_k = \varpi_k$이고 $\ddot{\xi}_k = 0$이다! 그렇다면 노이즈가 들어올 때 국소 SDE와 전역 SDE는 어디서 차이가 나는가?
> - *핵심 힌트 및 해설*: 노이즈가 없을 때는 놀랍게도 $\mathcal{J}((t-t_k)\varpi_k)^{-1}\varpi_k = \varpi_k$ (왜냐하면 $\varpi_k^\curlywedge \varpi_k = 0$이므로 $\mathcal{J}(s\varpi_k)^{-1}$의 모든 고차 급수항이 $\varpi_k$에 작용할 때 0이 된다!)가 성립해 **평균 궤적은 전역 SDE와 100% 정확히 일치**한다! 차이는 오직 노이즈가 인가되어 $\varpi(t)$의 방향이 바뀔 때, 즉 $\ddot{\xi}_k = \frac{d}{dt}(\mathcal{J}(\xi_k)^{-1}\varpi) = \mathcal{J}^{-1}\dot{\varpi} + \dot{(\mathcal{J}^{-1})}\varpi$에서 회전과 가속도가 결합되는 2차 비선형 항($\dot{(\mathcal{J}^{-1})}\varpi$)을 국소 SDE가 무시하는 지점에서만 발생한다. 매듭 간 회전량이 크지 않으면 이 차이는 극히 미미하면서도 선형 GP의 닫힌형 적분이라는 엄청난 이점을 얻는다.

> **고민 3. WNOA GP 평균 보간에서 전력 스펙트럼 밀도 $Q_c = \sigma^2 I_6$의 크기 $\sigma^2$는 보간된 평균 포즈 $\hat{T}(\tau)$에 영향을 미칠까?**
> - *생각해볼 점*: 4.4절의 $\Lambda(\tau)$와 $\Psi(\tau)$ 수식에는 $Q_\tau Q_{k+1}^{-1}$ 형태로 $Q_c$가 들어간다. 만약 6개 축 모두 동일한 스칼라 PSD $Q_c = \sigma^2 I_6$를 쓴다면, $\sigma^2$를 10배 키웠을 때 (이미 구해진 매듭 해 $\hat{T}_k, \hat{\varpi}_k$로부터의) 보간 평균 $\hat{T}(\tau)$와 보간 공분산 $\hat{P}(\tau, \tau)$는 각각 어떻게 변하는가?
> - *핵심 힌트 및 해설*: $Q_\tau \propto \sigma^2$이고 $Q_{k+1}^{-1} \propto \sigma^{-2}$이므로, 곱 $Q_\tau \Phi^\top Q_{k+1}^{-1}$에서 **$\sigma^2$가 정확히 약분되어 사라진다!** 따라서 $Q_c = \sigma^2 I_6$일 때 보간 평균 $\hat{T}(\tau)$는 $\sigma^2$ 값에 완전히 무관한 순수 3차 에르미트 보간 곡선이 된다(단, 메인 MAP 최적화에서 사전분포 vs 측정치의 가중치 비율에는 당연히 영향을 미친다). 반면 **보간 공분산 $\hat{P}(\tau, \tau)$**에서는 $Q_{\tau,k}^{-1}$와 $Q_{k+1,\tau}^{-1}$가 매듭 공분산 $\hat{P}_{k:k+1}^{-1}$과 더해지므로, $\sigma^2$가 커질수록 구간 중간($\tau \approx \frac{t_k+t_{k+1}}{2}$)에서 불확실성 타원체가 크게 부풀어 오른다!

> **고민 4. 공분산 보간(Eq. 11.49)에서 왜 원래 $(t_k, t_{k+1})$ 사이의 모션 팩터를 반드시 빼주어야(Subtract) 하는가?**
> - *생각해볼 점*: 4.4절 2)의 $\hat{P}_{\mathrm{interp}}^{-1}$ 식 마지막 항을 보면 $- \begin{bmatrix} -F_k^\top \\ 0 \\ E_{k+1}^\top \end{bmatrix} Q_{k+1}^{-1} \begin{bmatrix} -F_k & 0 & E_{k+1} \end{bmatrix}$를 명시적으로 빼고 있다. 이 항을 빼지 않으면 어떤 통계적 오류가 발생하는가?
> - *핵심 힌트 및 해설*: 메인 MAP 해에서 추출한 주변 역공분산 $\hat{P}_{k:k+1}^{-1}$ 내부에는 이미 구간 $[t_k, t_{k+1}]$을 잇는 원래 모션 사전분포 팩터 $J_{v,k+1}$의 정보가 녹아 들어가 있다. 여기에 $(t_k, \tau)$와 $(\tau, t_{k+1})$ 두 팩터를 그냥 더하기만 하면 **동일한 구간 $[t_k, t_{k+1}]$에 대한 모션 사전분포를 이중 계산(Double Counting)**하게 되어, 추정 공분산이 실제보다 인위적으로 작아지는 **과신(Overconfidence / Inconsistency)** 오류가 발생한다! 원래 팩터를 정확히 빼고 두 분할 팩터로 교체함으로써 확률 그래프의 전체 결합 분포가 일관되게 보존된다.

> **고민 5. B-Spline 기반 연속시간 궤적 표현과 STEAM(GP 기반) 접근법의 구조적 차이는 무엇인가?**
> - *생각해볼 점*: 연속시간 SLAM에서는 누적 B-스플라인(Cumulative B-Splines on $SE(3)$, 예: Furgale et al., 2012)도 널리 쓰인다. B-스플라인 방식과 본 챕터의 SDE/GP 기반 STEAM은 매듭 간 결합 범위, 물리적 의미, 외삽 능력 면에서 어떻게 다른가?
> - *핵심 힌트 및 해설*: (1) **물리적 해석**: B-스플라인은 기하학적 기저함수로 궤적을 매개변수화하므로 제어점(Control Points) 자체가 물리적 포즈나 속도가 아니며, 가속도 잡음 공분산 같은 확률적 사전분포가 자동으로 나오지 않는다. 반면 STEAM은 WNOA/WNOJ/Singer 같은 물리적 SDE에서 직접 유도되므로 매듭 상태가 곧 실제 포즈와 속도이며 공분산 보간·외삽이 일관되게 정의된다. (2) **희소성**: 3차(Cubic) B-스플라인은 한 시점의 포즈가 4개의 인접 제어점에 의존하지만, 마르코프 STEAM은 오직 **2개의 인접 매듭**에만 의존해 블록 삼중대각 구조를 유지한다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **선행 챕터 통합**: Ch. 3.4(선형 연속시간 GP 사전분포), Ch. 8($SE(3)$ 리 군·리 대수·좌측 자코비안), Ch. 10(화살촉 희소성과 슈어 보완)의 모든 수학적 도구가 이 챕터에서 **STEAM**이라는 단일 아키텍처로 완결된다.
- **최신 연속시간 LiDAR-Inertial / Radar-Inertial SLAM**: 회전식 LiDAR의 모션 왜곡 보정(Deskewing)과 다중 비동기 센서 융합에서 STEAM은 사실상 표준 프레임워크 중 하나이며, [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/paper_2022_xu_fast_lio2.md)의 IMU 역전파(Backward Propagation) 기반 모션 보정 기법과 비교하면 "필터+IMU 기반 국소 왜곡 보정" vs "GP 모션 사전분포 기반 연속시간 배치 최적화"의 패러다임 차이를 깊이 이해할 수 있다.
- **고차 SDE 및 연속체 로봇(Continuum Robot) 확장**: Barfoot 11.4절이 지적하듯, WNOA를 가속도 변화율 잡음 모델(**WNOJ**, White-Noise-on-Jerk, Tang et al., 2019)이나 지수 감쇠 가속도 모델(**Singer Prior**, Wong et al., 2020)로 확장할 수 있으며, 시간 변수 $t$를 호의 길이(Arclength) $s$로 치환하면 유연한 연속체 로봇의 형상 추정(Cosserat Rod Prior, Lilge et al., 2022)에도 완전히 동일한 수학이 적용된다!

## 7. 핵심 정리 체크리스트
- [ ] $SE(3) \times \mathbb{R}^6$의 전역 비선형 WNOA SDE를 국소 리 대수 변수 $\xi_k(t) = \ln(T(t) T_k^{-1})^\vee$의 선형 SDE $\ddot{\xi}_k = w_k$로 변환하고, $\Phi(\Delta t)$와 $Q(\Delta t)$를 적분해 유도할 수 있다.
- [ ] 국소 속도 $\psi_k(t) = \mathcal{J}(\xi_k(t))^{-1} \varpi(t)$ 관계를 대입해 전역 변수만의 모션 오차 $e_{v,k}$ (Eq. 11.13)를 유도할 수 있다.
- [ ] $\mathcal{J}(x + \delta x)^{-1} \approx \mathcal{J}(x)^{-1} - \frac{1}{2}\delta x^\curlywedge$와 반대칭성 $a^\curlywedge b = -b^\curlywedge a$를 이용해 $12\times 12$ 자코비안 $F_{k-1}, E_k$를 전개할 수 있다.
- [ ] STEAM의 헤시안 $A$가 $12\times 12$ 블록 삼중대각 $A_{11}$과 $3\times 3$ 블록 대각 $A_{22}$로 화살촉 희소성을 그대로 보존함을 보일 수 있다.
- [ ] 임의의 시각 $\tau \in [t_k, t_{k+1}]$에서 인접 두 매듭만 사용하는 $O(1)$ 평균 보간($\Lambda(\tau), \Psi(\tau)$), 팩터 교체 기반 공분산 보간, 그리고 미래 시각 $\tau > t_K$의 캔틸레버 외삽 수식을 설명할 수 있다.
