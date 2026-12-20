---
id: "book-state-estimation-ch03"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 3"
title: "Ch. 3 선형-가우시안 상태추정 (Linear-Gaussian Estimation: 배치 MAP · RTS 스무더 · 칼만 필터 · 연속시간 GP)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Linear-Gaussian", "Batch MAP", "Observability", "Cholesky Smoother", "RTS Smoother", "Kalman Filter", "Joseph Form", "DARE", "Gaussian Process", "Kalman-Bucy Filter"]
summary: "이산시간 선형-가우시안 배치 MAP와 완전 베이즈 추론의 동치성 및 가관측성 증명, 블록 삼중대각 희소성을 이용한 O(K) 촐레스키/RTS 스무더, 칼만 필터 5대 방정식(MAP·베이즈·Joseph 형식 3중 유도 및 오차 동역학), 그리고 LTV SDE 기반 정확히 희소한 연속시간 GP 추정 및 칼만-부시 필터를 하나로 통합 유도합니다."
relations:
  - target: "book-state-estimation-ch02"
    type: "builds_on"
    label: "가우시안 추론 적용"
---

## 1. 챕터 핵심 요약
> 운동 모델과 관측 모델이 **선형(Linear)**이고 잡음이 **가우시안(Gaussian)**일 때, 상태추정은 어떠한 근사도 없이 완벽한 닫힌해(Closed-Form Exact Solution)를 가집니다. Barfoot는 고전 교재처럼 칼만 필터(KF) 공식부터 툭 던지지 않고, **전체 궤적의 배치 MAP 최적화(Batch MAP)**에서 출발하여 정규방정식의 좌변 정보행렬 $H^\top W^{-1}H$가 마르코프 성질 때문에 **블록 삼중대각(Block-Tridiagonal)**임을 보입니다. 이 단일 희소 구조를 분해하면 **$O(K)$ 촐레스키·RTS 스무더**와 **칼만 필터 5대 방정식**이 자연스럽게 도출되며, 더 나아가 **연속시간 확률미분방정식(LTV SDE) 기반 가우시안 프로세스(GP)**와 **칼만-부시 필터(2ed 신규)**까지 완전히 하나의 수학적 대통합 체계로 연결됩니다.

## 2. 대표 블록다이어그램 (선형-가우시안 상태추정 대통합 패러다임)
<div class="diagram-card">
  <svg viewBox="0 0 860 335" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="선형-가우시안 배치·재귀·이산·연속시간 상태추정 통합 관계도">
    <defs>
      <marker id="arr-se3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
      </marker>
    </defs>

    <!-- Top-Left: Batch Continuous-Time GP -->
    <rect x="20" y="18" width="350" height="106" rx="11" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="195" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">연속시간 배치 GP 추정 (Sec. 3.4)</text>
    <text x="195" y="63" text-anchor="middle" font-size="11.2" fill="#1d4ed8">LTV SDE: ẋ(t) = A(t)x(t) + v(t) + L(t)w(t)</text>
    <text x="195" y="83" text-anchor="middle" font-size="11" fill="#1e40af">역커널 행렬 P̌⁻¹ = A⁻ᵀQ⁻¹A⁻¹ → 정확히 블록 삼중대각!</text>
    <text x="195" y="103" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2563eb">해결 O(K) + 임의 시각 τ 보간 O(1) (WNOA → Hermite)</text>

    <!-- Top-Right: Batch Discrete-Time LG -->
    <rect x="470" y="18" width="370" height="106" rx="11" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="655" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">이산시간 배치 LG 추정 (Sec. 3.1)</text>
    <text x="655" y="63" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">(Hᵀ W⁻¹ H) x̂ = Hᵀ W⁻¹ z  (MAP ≡ Full Bayes)</text>
    <text x="655" y="83" text-anchor="middle" font-size="11" fill="#065f46">P̂⁻¹ = A⁻ᵀQ⁻¹A⁻¹ + CᵀR⁻¹C (블록 삼중대각 · 용수철 모델)</text>
    <text x="655" y="103" text-anchor="middle" font-size="10.5" fill="#047857">유일해 조건 ↔ 칼만 가관측성 랭크 rank(O) = N</text>

    <!-- Bottom-Left: Continuous-Time Filter -->
    <rect x="20" y="198" width="350" height="118" rx="11" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="195" y="222" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">연속시간 재귀 필터: Kalman–Bucy (Sec. 3.5, 2ed)</text>
    <text x="195" y="244" text-anchor="middle" font-size="11.2" fill="#5b21b6">ẋ̂(t) = A x̂ + B u + K(y − C x̂)</text>
    <text x="195" y="265" text-anchor="middle" font-size="11.2" fill="#5b21b6">Ṗ̂(t) = A P̂ + P̂ Aᵀ + L Q Lᵀ − K R Kᵀ</text>
    <text x="195" y="286" text-anchor="middle" font-size="11" font-weight="700" fill="#6d28d9">K(t) = P̂(t) C(t)ᵀ R(t)⁻¹  (연속시간 리카티 ODE)</text>
    <text x="195" y="305" text-anchor="middle" font-size="10.2" fill="#7c3aed">연속 관측 y(t) = C(t)x(t) + n(t) 가정</text>

    <!-- Bottom-Right: Recursive Discrete-Time Smoother & KF -->
    <rect x="470" y="198" width="370" height="118" rx="11" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
    <text x="655" y="222" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e">이산시간 재귀 스무더 &amp; 칼만 필터 (Sec. 3.2–3.3)</text>
    <text x="655" y="243" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b45309">• Cholesky / RTS 스무더: L Lᵀ 분해 (전방 KF + 후방 보정)</text>
    <text x="655" y="264" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b45309">• Kalman Filter (전방 실시간): 예측(x̌ₖ,P̌ₖ) → 게인 Kₖ → 갱신</text>
    <text x="655" y="285" text-anchor="middle" font-size="10.8" fill="#92400e">• Joseph 형식(PSD 보장) · Gauss–Markov BLUE · DARE 수렴</text>
    <text x="655" y="305" text-anchor="middle" font-size="10.5" fill="#d97706">복잡도 O(K³) → O(K) 선형 가속</text>

    <!-- Connecting Arrows -->
    <line x1="370" y1="71" x2="470" y2="71" stroke="#334155" stroke-width="2.2" marker-end="url(#arr-se3)"/>
    <text x="420" y="61" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">측정 시각 제한</text>
    <text x="420" y="88" text-anchor="middle" font-size="10" fill="#475569">(정확히 동치)</text>

    <line x1="655" y1="124" x2="655" y2="198" stroke="#334155" stroke-width="2.2" marker-end="url(#arr-se3)"/>
    <text x="728" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">희소성 분해 (L Lᵀ / SMW)</text>
    <text x="728" y="175" text-anchor="middle" font-size="10" fill="#475569">전방/후방 정보 인수분해</text>

    <line x1="195" y1="124" x2="195" y2="198" stroke="#334155" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#arr-se3)"/>
    <text x="112" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">Δt → 0 극한</text>

    <line x1="470" y1="257" x2="370" y2="257" stroke="#334155" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#arr-se3)"/>
    <text x="420" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">Δt → 0 극한</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 3의 4대 선형-가우시안 추정 패러다임(이산/연속 × 배치/재귀) 간 정확한 대수적 연결 구조 (Barfoot Fig. 3.7 확장)</p>
</div>

## 3. 이산시간 배치 선형-가우시안 추정: MAP ≡ 완전 베이즈 · 가관측성 (Sec. 3.1)

### 3.1 이산시간 선형 시변(LTV) 문제 정식화 (Sec. 3.1.1)
시점 $k = 0, 1, \dots, K$에 대해 다음의 운동 모델(Motion Model)과 관측 모델(Observation Model)을 정의합니다.

$$x_k = A_{k-1} x_{k-1} + v_k + w_k, \qquad k = 1, \dots, K$$

$$y_k = C_k x_k + n_k, \qquad k = 0, \dots, K$$

- $x_k \in \mathbb{R}^N$: 시점 $k$의 시스템 상태, 초기 사전 지식 $x_0 \sim \mathcal{N}(\check{x}_0, \check{P}_0)$
- $v_k \in \mathbb{R}^N$: 알려진 결정론적 제어 입력 (종종 $v_k = B_k u_k$ 형태)
- $w_k \in \mathbb{R}^N \sim \mathcal{N}(\mathbf{0}, Q_k)$: 공정 잡음 (Process Noise, 양정치 $Q_k > 0$)
- $y_k \in \mathbb{R}^M$: 센서 측정치, $n_k \in \mathbb{R}^M \sim \mathcal{N}(\mathbf{0}, R_k)$: 측정 잡음 (양정치 $R_k > 0$)
- $A_k \in \mathbb{R}^{N\times N}$: 상태 전이 행렬(Transition Matrix), $C_k \in \mathbb{R}^{M\times N}$: 관측 행렬(Observation Matrix)
- **핵심 가정**: 모든 잡음 $\{w_k\}, \{n_k\}$와 초기 상태 오차는 서로 및 다른 시점과 비상관(독립)입니다.

> **로보틱스 실무 주의 (Barfoot 각주 3)**: 실전에서 제어 입력 $v_k$ 자리에 내수용 센서(휠 오도메트리·IMU) 측정치를 넣는 경우가 많습니다. 이때는 공정 잡음과 센서 측정 잡음이 뒤섞이므로 $Q_k$를 두 불확실성을 모두 반영하도록 적절히 키워야(Inflate) 합니다.

### 3.2 배치 MAP 유도 및 블록 삼중대각 정규방정식 (Sec. 3.1.2)
전체 궤적을 하나의 열벡터로 쌓은 **리프티드(Lifted) 표기**를 도입합니다: $x = x_{0:K}$, $v = (\check{x}_0, v_{1:K})$, $y = y_{0:K}$. 배치 MAP 추정 문제는 다음과 같습니다.

$$\hat{x} = \arg\max_x\, p(x \mid v, y) = \arg\max_x\, \frac{p(y \mid x)\,p(x \mid v)}{p(y \mid v)} = \arg\max_x\, p(y \mid x)\,p(x \mid v)$$

- **Step 1 — 마르코프·독립성 인수분해 (eq. 3.4–3.5)**:
  잡음이 시점 간 독립이므로 관측 우도와 사전 운동 밀도가 각각 곱으로 분해됩니다.

$$p(y \mid x) = \prod_{k=0}^K p(y_k \mid x_k), \qquad p(x \mid v) = p(x_0 \mid \check{x}_0)\prod_{k=1}^K p(x_k \mid x_{k-1}, v_k)$$

- **Step 2 — 음의 로그-사후확률 목적함수 $J(x)$ 구성 (eq. 3.7–3.10)**:
  단조 증가 함수 $\ln(\cdot)$을 취하고 $x$와 무관한 정규화 상수를 제거하면, 모든 항이 **제곱 마할라노비스 거리**의 합인 순수 이차 목적함수가 됩니다.

$$J(x) = \sum_{k=0}^K \big(J_{v,k}(x) + J_{y,k}(x)\big)$$

$$J_{v,0}(x) = \frac{1}{2}(x_0 - \check{x}_0)^\top \check{P}_0^{-1}(x_0 - \check{x}_0), \quad J_{v,k}(x) = \frac{1}{2}(x_k - A_{k-1}x_{k-1} - v_k)^\top Q_k^{-1}(x_k - A_{k-1}x_{k-1} - v_k)$$

$$J_{y,k}(x) = \frac{1}{2}(y_k - C_k x_k)^\top R_k^{-1}(y_k - C_k x_k)$$

- **Step 3 — 리프티드 행렬 표현과 정규방정식(Normal Equations, eq. 3.12–3.16)**:
  전체 데이터 $z$, 블록 행렬 $H$, 블록 대각 가중 공분산 $W$를 다음과 같이 정의합니다.

$$z = \begin{bmatrix}v \\ y\end{bmatrix}, \qquad H = \begin{bmatrix}A^{-1} \\ C\end{bmatrix}, \qquad W = \begin{bmatrix}Q & \mathbf{0} \\ \mathbf{0} & R\end{bmatrix}$$

여기서 $Q = \text{diag}(\check{P}_0, Q_1, \dots, Q_K)$, $R = \text{diag}(R_0, \dots, R_K)$, $C = \text{diag}(C_0, \dots, C_K)$이며, 핵심 행렬 $A^{-1}$는 주대각선과 바로 아래 부대각선만 0이 아닌 **희소 하부 이중대각(Lower-Bidiagonal) 행렬**입니다.

$$A^{-1} = \begin{bmatrix}\mathbf{1} & & & \\ -A_0 & \mathbf{1} & & \\ & \ddots & \ddots & \\ & & -A_{K-1} & \mathbf{1}\end{bmatrix}$$

그러면 목적함수는 완벽한 포물면 $J(x) = \frac{1}{2}(z - Hx)^\top W^{-1}(z - Hx) = \frac{1}{2}(v - A^{-1}x)^\top Q^{-1}(v - A^{-1}x) + \frac{1}{2}(y - Cx)^\top R^{-1}(y - Cx)$로 쓰이며, $\left.\frac{\partial J}{\partial x^\top}\right|_{\hat{x}} = -H^\top W^{-1}(z - H\hat{x}) = \mathbf{0}$에서 **정규방정식(Normal Equations)**이 도출됩니다.

$$\big(H^\top W^{-1} H\big)\hat{x} = H^\top W^{-1} z \iff \underbrace{\big(A^{-\top}Q^{-1}A^{-1} + C^\top R^{-1}C\big)}_{\hat{P}^{-1}\;:\;\textbf{블록 삼중대각!}}\hat{x} = A^{-\top}Q^{-1}v + C^\top R^{-1}y$$

- **왜 $\hat{P}^{-1} = H^\top W^{-1}H$가 블록 삼중대각(Block-Tridiagonal)인가?**:
  $A^{-1}$는 1차 마르코프 성질($x_k$가 오직 $x_{k-1}$에만 의존) 때문에 하부 이중대각입니다. 따라서 $A^{-\top}Q^{-1}A^{-1}$을 곱하면 주대각선과 바로 위/아래 1개 부대각선에만 비영(Non-zero) 블록이 생깁니다. 여기에 블록 대각 행렬 $C^\top R^{-1}C$를 더해도 **블록 삼중대각 희소성**이 완벽히 유지됩니다!
- **물리적 직관 — 질량-용수철(Mass-Spring) 비유 (Barfoot Fig. 3.1)**:
  각 시점 상태 $x_k$를 레일 위 카트(질량)로 생각하면, 운동 항 $J_{v,k}$는 이웃 카트 $x_{k-1}$과 $x_k$ 사이를 강성 $Q_k^{-1}$로 연결하는 용수철, 관측 항 $J_{y,k}$는 카트 $x_k$를 측정 위치 $y_k$에 강성 $R_k^{-1}$로 고정하는 용수철입니다. 배치 MAP 해 $\hat{x}$는 모든 용수철의 총 탄성 위치에너지 $J(x)$가 최소가 되는 **기계적 평형 상태**입니다.

### 3.3 완전 베이즈 추론(Full Bayesian Inference)과의 정확한 동치성 (Sec. 3.1.3 & 3.1.5)
최적화(MAP)가 아닌 순수 확률 추론으로 전체 사후 분포 $p(x \mid v, y)$를 구해 봅시다.
1. **리프티드 사전 분포 구축**: 운동 모델을 재귀 전개하면 $x = A(v + w)$가 됩니다. 여기서 $A$는 $(i, j)$ 블록($i \ge j$)이 $A_{i-1}\cdots A_j$인 하삼각 행렬이며, 정확히 앞선 이중대각 행렬 $A^{-1}$의 역행렬입니다! 따라서 사전 평균과 공분산은 $\check{x} = Av$, $\check{P} = A Q A^\top$이므로 $p(x \mid v) = \mathcal{N}(Av, AQA^\top)$.
2. **결합 가우시안과 조건부 추론**: $y = Cx + n$과 결합하면

$$p(x, y \mid v) = \mathcal{N}\!\left(\begin{bmatrix}\check{x} \\ C\check{x}\end{bmatrix},\; \begin{bmatrix}\check{P} & \check{P}C^\top \\ C\check{P} & C\check{P}C^\top + R\end{bmatrix}\right)$$

Ch. 2의 슈어 보완 조건부 공식(Sec. 2.2.2)을 적용한 뒤 **SMW 항등식**을 적용하면:

$$p(x \mid v, y) = \mathcal{N}\!\Big(\underbrace{(\check{P}^{-1} + C^\top R^{-1}C)^{-1}(\check{P}^{-1}\check{x} + C^\top R^{-1}y)}_{\hat{x}},\; \underbrace{(\check{P}^{-1} + C^\top R^{-1}C)^{-1}}_{\hat{P}}\Big)$$

3. **동치성 확인**: $\check{P}^{-1} = (AQA^\top)^{-1} = A^{-\top}Q^{-1}A^{-1}$과 $\check{P}^{-1}\check{x} = A^{-\top}Q^{-1}v$를 대입하면 MAP 정규방정식 $(H^\top W^{-1}H)\hat{x} = H^\top W^{-1}z$와 **완벽히 일치**하며, 사후 공분산은 정확히 $\hat{P} = (H^\top W^{-1}H)^{-1}$임을 알 수 있습니다! 이는 **선형-가우시안 사후 밀도가 정확한 단일 가우시안이라 최빈값(Mode = MAP)과 평균(Mean = Full Bayes)이 같기 때문**입니다.

### 3.4 존재성, 유일성, 그리고 칼만 가관측성(Observability) 증명 (Sec. 3.1.4)
정규방정식 $(H^\top W^{-1}H)\hat{x} = H^\top W^{-1}z$가 유일한 해를 가질 필요충분조건은 $H^\top W^{-1}H$가 가역, 즉 $\text{rank}(H^\top W^{-1}H) = N(K+1)$입니다. $W^{-1} > 0$이므로 이는 $\text{rank}(H^\top) = N(K+1)$과 동치입니다.

- **Case (i) 초기 상태 사전 지식 $\check{x}_0$가 있는 경우 ($\check{P}_0 > 0, Q_k > 0$)**:
  $H^\top = \begin{bmatrix}A^{-\top} & C^\top\end{bmatrix}$의 왼쪽 블록 $A^{-\top}$ 자체가 대각선에 $\mathbf{1}$이 놓인 상삼각 행 사다리꼴(Row-Echelon Form)이므로 측정을 하나도 받지 않아도 이미 완전 계수 $N(K+1)$입니다.
- **Case (ii) 초기 상태 사전 지식이 없는 경우 ($\check{P}_0^{-1} = \mathbf{0}$, $H^\top$의 첫 블록 열 제거)**:
  1. 첫 번째 블록 행(대각선 $\mathbf{1}$이 사라져 $[-A_0^\top,\; \mathbf{0},\; \dots,\; C_0^\top,\; \mathbf{0},\; \dots]$만 남은 행)을 맨 아래로 이동합니다.
  2. 나머지 위쪽 $K$개 블록 행은 이미 계수 $NK$의 행 사다리꼴입니다. 이제 맨 아래 행에 $A_0^\top \times (\text{1행}) + A_0^\top A_1^\top \times (\text{2행}) + \dots + A_0^\top\cdots A_{K-1}^\top \times (K\text{행})$을 차례로 더해 왼쪽 블록을 모두 $\mathbf{0}$으로 소거합니다(행 기본연산은 랭크 불변).
  3. 그 결과 전체 랭크 조건은 맨 아래 오른쪽 블록이 랭크 $N$을 가질 조건으로 정확히 축약됩니다(eq. 3.43):

$$\text{rank}\!\begin{bmatrix}C_0^\top & A_0^\top C_1^\top & A_0^\top A_1^\top C_2^\top & \cdots & A_0^\top\cdots A_{K-1}^\top C_K^\top\end{bmatrix} = N$$

  4. **시불변(LTI) 시스템 ($A_k = A, C_k = C, K \ge N$)**: **케일리-해밀턴 정리(Cayley–Hamilton Theorem)**에 의해 $A^k$ ($k \ge N$)은 항상 $\mathbf{1}, A, \dots, A^{N-1}$의 선형 결합이므로, $N$번째 이후의 열은 랭크에 기여하지 못합니다. 따라서 정확히 **칼만 가관측성 행렬(Observability Matrix)** $\mathcal{O}$의 랭크 조건이 유도됩니다!

$$\mathcal{O} = \begin{bmatrix}C \\ CA \\ \vdots \\ CA^{N-1}\end{bmatrix}, \qquad \text{rank}(\mathcal{O}) = N$$

  - **질량-용수철 직관**: 초기 고정 용수철($J_{v,0}$)도 없고 외부 앵커 용수철($J_{y,k}$)도 없으면 전체 카트 사슬을 좌우로 통째로 밀어도 탄성 에너지가 변하지 않아 해가 유일하지 않습니다(비가관측).

## 4. 희소성 활용: $O(K)$ 촐레스키 스무더 & RTS 스무더 (Sec. 3.2)

$N(K+1)\times N(K+1)$ 밀집 선형 시스템을 그대로 풀면 $O(K^3)$이 들지만, 대칭 양정치 블록 삼중대각 행렬 $H^\top W^{-1}H$에 **블록 촐레스키 분해(Block Cholesky Decomposition)** $H^\top W^{-1}H = L L^\top$를 적용하면 $L$은 오직 주대각선($L_k$)과 바로 아래 부대각선($L_{k,k-1}$)만 살아남는 **블록 하부 이중대각 행렬**이 되어 전체 풀이가 **$O(N^3(K+1))$ (시간 길이 $K$에 선형!)**로 극적으로 가속됩니다.

### 4.1 촐레스키 스무더(Cholesky Smoother) 및 2ed 신규 $O(K)$ 공분산 복원 (Sec. 3.2.2–3.2.3)
정보 행렬 $I_k$와 정보 벡터 $q_k$를 추적하며 $L d = H^\top W^{-1} z$ (전방)와 $L^\top \hat{x} = d$ (후방)를 풀면 됩니다.

- **초기화 ($k=0$)**: $I_0 = \check{P}_0^{-1} + C_0^\top R_0^{-1} C_0$, $q_0 = \check{P}_0^{-1}\check{x}_0 + C_0^\top R_0^{-1} y_0$.
- **전방 패스 ($k = 1, \dots, K$)**:
  1. $L_{k-1} L_{k-1}^\top = I_{k-1} + A_{k-1}^\top Q_k^{-1} A_{k-1}$ (작은 $N\times N$ 촐레스키 분해)
  2. $L_{k-1} d_{k-1} = q_{k-1} - A_{k-1}^\top Q_k^{-1} v_k$, $\quad L_{k,k-1} L_{k-1}^\top = -Q_k^{-1} A_{k-1}$
  3. $I_k = -L_{k,k-1} L_{k,k-1}^\top + Q_k^{-1} + C_k^\top R_k^{-1} C_k$, $\quad q_k = -L_{k,k-1} d_{k-1} + Q_k^{-1} v_k + C_k^\top R_k^{-1} y_k$
- **종단 ($k=K$)**: $L_K L_K^\top = I_K$, $L_K d_K = q_K$, $L_K^\top \hat{x}_K = d_K$ ($\implies \hat{x}_K = I_K^{-1}q_K$).
- **후방 대입 ($k = K, \dots, 1$)**:

$$L_{k-1}^\top \hat{x}_{k-1} = -L_{k,k-1}^\top \hat{x}_k + d_{k-1}$$

- **2판 신규 — $O(K)$ 사후 공분산 복원 (Sec. 3.2.3, eq. 3.74–3.79)**:
  전체 공분산 $\hat{P} = L^{-\top} L^{-1}$은 조밀(Dense)하므로 전부 구하면 $O(K^2)$이지만, 실전에서 필요한 각 시점의 주변 공분산 $\hat{P}_k$와 연속 시점 간 상호공분산 $\hat{P}_{k,k-1}$만 구하는 것은 $L^\top \hat{P} = L^{-1}$의 블록 구조(Takahashi 재귀의 블록 버전)를 이용해 **$O(K)$ 후방 재귀**로 정확히 계산됩니다!

$$\hat{P}_K = L_K^{-\top} L_K^{-1}, \qquad \hat{P}_{k-1} = L_{k-1}^{-\top}\big(\mathbf{1} + L_{k,k-1}^\top \hat{P}_k L_{k,k-1}\big)L_{k-1}^{-1}, \qquad \hat{P}_{k,k-1} = -\hat{P}_k L_{k,k-1} L_{k-1}^{-1}$$

### 4.2 라욱-퉁-스트리벨(RTS) 스무더 (Rauch–Tung–Striebel Smoother, Sec. 3.2.4)
위 촐레스키 스무더의 $I_k = \hat{P}_{k,f}^{-1}$, $q_k = \hat{P}_{k,f}^{-1}\hat{x}_{k,f}$에 **SMW 항등식**을 적용해 공분산 형식으로 완전히 대수 변환하면, 1965년 발표된 고전 **RTS 고정구간 스무더**가 정확히 일치하게 도출됩니다!

- **전방 패스 ($k = 1, \dots, K$, 표준 칼만 필터와 동일)**:

$$\check{P}_{k,f} = A_{k-1}\hat{P}_{k-1,f}A_{k-1}^\top + Q_k, \qquad \check{x}_{k,f} = A_{k-1}\hat{x}_{k-1,f} + v_k$$

$$K_k = \check{P}_{k,f} C_k^\top (C_k \check{P}_{k,f} C_k^\top + R_k)^{-1}$$

$$\hat{P}_{k,f} = (\mathbf{1} - K_k C_k)\check{P}_{k,f}, \qquad \hat{x}_{k,f} = \check{x}_{k,f} + K_k (y_k - C_k \check{x}_{k,f})$$

- **후방 스무딩 패스 ($k = K, \dots, 1$, 종단 $\hat{x}_K = \hat{x}_{K,f},\; \hat{P}_K = \hat{P}_{K,f}$)**:
  스무더 게인 $G_{k-1} = \hat{P}_{k-1,f} A_{k-1}^\top \check{P}_{k,f}^{-1}$을 정의하면(미래 측정으로 개선된 $\hat{x}_k$와 전방 예측 $\check{x}_{k,f}$의 차이를 과거로 역전파):

$$\hat{x}_{k-1} = \hat{x}_{k-1,f} + G_{k-1}(\hat{x}_k - \check{x}_{k,f})$$

$$\hat{P}_{k-1} = \hat{P}_{k-1,f} + G_{k-1}(\hat{P}_k - \check{P}_{k,f})G_{k-1}^\top, \qquad \hat{P}_{k,k-1} = \hat{P}_k G_{k-1}^\top$$

전방 추정 $\hat{x}_{k,f}$는 과거와 현재 측정 $y_{0:k}$만 쓰지만, 후방 보정을 거친 $\hat{x}_k$는 미래 측정 $y_{k+1:K}$까지 모두 반영하므로 항상 $\hat{P}_k \preceq \hat{P}_{k,f}$가 성립하며 배치 MAP 해와 비트 단위(수치 오차 제외)로 정확히 같습니다.

## 5. 배치를 재귀 필터로: 칼만 필터(KF) 5대 방정식 · Joseph 형식 · 오차 동역학 (Sec. 3.3)

### 5.1 배치 해의 전방·후방 인수분해 (Sec. 3.3.1)
실시간 로봇 제어에서는 미래 측정 $y_{k+1:K}$를 기다릴 수 없으므로 현재 시점 $k$까지의 정보로 $p(x_k \mid \check{x}_0, v_{1:k}, y_{0:k})$를 계산하는 **필터링(Filtering)**이 필요합니다. 배치 정규방정식에서 $x_{0:k-1}$과 $x_{k+1:K}$를 양쪽에서 블록 소거하면, 시점 $k$의 전체 스무딩 사후 분포가 정확히 **전방 필터와 후방 필터의 정규화 곱(정보 합산)**으로 분해됩니다.

$$\hat{P}_k^{-1} = \hat{P}_{k,f}^{-1} + \hat{P}_{k,b}^{-1}, \qquad \hat{P}_k^{-1}\hat{x}_k = \hat{P}_{k,f}^{-1}\hat{x}_{k,f} + \hat{P}_{k,b}^{-1}\hat{x}_{k,b}$$

즉, **칼만 필터는 전체 배치 스무더에서 미래 정보($\hat{P}_{k,b}^{-1} = \mathbf{0}$)를 떼어낸 순수 전방 패스**입니다.

### 5.2 칼만 필터 5대 방정식의 3중 유도 (Sec. 3.3.2–3.3.4)
Barfoot는 칼만 필터의 본질을 입체적으로 이해하기 위해 세 가지 독립적인 유도 경로를 제시합니다.

#### 경로 A — MAP + 슈어 보완 + SMW 유도 (Sec. 3.3.2)
직전 사후 추정 $(\hat{x}_{k-1}, \hat{P}_{k-1})$과 새 입력 $v_k$, 새 측정 $y_k$만으로 두 시점 상태 $(x_{k-1}, x_k)$에 대한 미니 배치 MAP 정규방정식을 세웁니다.

$$\begin{bmatrix}\hat{P}_{k-1}^{-1} + A_{k-1}^\top Q_k^{-1} A_{k-1} & -A_{k-1}^\top Q_k^{-1} \\ -Q_k^{-1} A_{k-1} & Q_k^{-1} + C_k^\top R_k^{-1} C_k\end{bmatrix}\begin{bmatrix}\hat{x}_{k-1}' \\ \hat{x}_k\end{bmatrix} = \begin{bmatrix}\hat{P}_{k-1}^{-1}\hat{x}_{k-1} - A_{k-1}^\top Q_k^{-1} v_k \\ Q_k^{-1} v_k + C_k^\top R_k^{-1} y_k\end{bmatrix}$$

1. **과거 상태 $\hat{x}_{k-1}'$ 주변화 (슈어 보완)**: 좌측 상단 블록을 소거하고 SMW 항등식 (2.124b)을 적용하면 $Q_k^{-1} - Q_k^{-1}A_{k-1}(\hat{P}_{k-1}^{-1} + A_{k-1}^\top Q_k^{-1}A_{k-1})^{-1}A_{k-1}^\top Q_k^{-1} = (A_{k-1}\hat{P}_{k-1}A_{k-1}^\top + Q_k)^{-1} = \check{P}_k^{-1}$가 튀어나옵니다!
2. **정보 형식 칼만 필터 (Information Filter)**:

$$\hat{P}_k^{-1} = \check{P}_k^{-1} + C_k^\top R_k^{-1} C_k, \qquad \hat{P}_k^{-1}\hat{x}_k = \check{P}_k^{-1}\check{x}_k + C_k^\top R_k^{-1} y_k$$

3. **SMW 적용 → 표준 공분산 형식(5대 방정식)**:
   Ch. 2의 SMW (2.124a, c)에 $A=\check{P}_k, B=C_k^\top, C=C_k, D=R_k$를 대입하면 칼만 게인 $K_k = \hat{P}_k C_k^\top R_k^{-1} = \check{P}_k C_k^\top(C_k\check{P}_k C_k^\top + R_k)^{-1}$과 공분산 갱신 $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k$이 한 번에 유도됩니다!

#### 경로 B — 베이즈 추론 직접 유도 (Sec. 3.3.3)
사전 분포 $p(x_k \mid \dots) = \mathcal{N}(\check{x}_k, \check{P}_k)$와 측정 $y_k = C_k x_k + n_k$의 결합 가우시안 $p(x_k, y_k \mid \dots) = \mathcal{N}\!\left(\begin{bmatrix}\check{x}_k \\ C_k\check{x}_k\end{bmatrix}, \begin{bmatrix}\check{P}_k & \check{P}_k C_k^\top \\ C_k\check{P}_k & C_k\check{P}_k C_k^\top + R_k\end{bmatrix}\right)$에 Ch. 2 조건부 공식(Sec. 2.2.2)을 바로 적용하면 SMW조차 거치지 않고 즉시 5대 방정식이 나옵니다.

#### 경로 C — 최소평균제곱오차(MMSE) 게인 최적화와 Joseph 형식 (Sec. 3.3.4)
가우시안 가정을 쓰지 않고 선형 갱신 $\hat{x}_k = \check{x}_k + K_k(y_k - C_k\check{x}_k)$에서 추정 오차 $\hat{e}_k = \hat{x}_k - x_k$를 전개하면 $\hat{e}_k = (\mathbf{1} - K_k C_k)\check{e}_k + K_k n_k$입니다. $\check{e}_k$와 $n_k$는 비상관이므로 **임의의 게인 $K_k$에 대해 성립하는 정확한 사후 공분산(Joseph Form)**을 얻습니다.

$$\hat{P}_k = \mathbb{E}[\hat{e}_k \hat{e}_k^\top] = (\mathbf{1} - K_k C_k)\check{P}_k(\mathbf{1} - K_k C_k)^\top + K_k R_k K_k^\top$$

총 오차 분산 $J(K_k) = \frac{1}{2}\text{tr}(\hat{P}_k)$을 $K_k$로 미분해 $0$으로 놓으면:

$$\frac{\partial J}{\partial K_k} = -(\mathbf{1} - K_k C_k)\check{P}_k C_k^\top + K_k R_k = \mathbf{0} \implies K_k = \check{P}_k C_k^\top(C_k\check{P}_k C_k^\top + R_k)^{-1}$$

- **Joseph 형식의 실전 중요성**: 표준 공식 $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k$은 두 행렬의 뺄셈이라 부동소수점 반올림 오차로 대칭성·양정치성(PSD)이 깨져 필터가 발산할 수 있습니다. 반면 **Joseph 형식**은 두 양정치 대칭행렬의 합($A P A^\top + B R B^\top$)이므로 **수치적 대칭성과 양정치성을 구조적으로 보장**합니다! 또한 이 유도는 1·2차 모멘트만 쓰므로 **비가우시안 잡음에서도 KF가 최선 선형 불편 추정량(BLUE, Gauss–Markov 정리)**임을 증명합니다.

### 5.3 표준 칼만 필터 5대 방정식 요약
| 단계 | 수식 | 차원 및 물리적 의미 |
| :--- | :--- | :--- |
| **1. 공분산 예측** | $\check{P}_k = A_{k-1}\hat{P}_{k-1}A_{k-1}^\top + Q_k$ | $N\times N$, 운동 전파로 불확실성 증가(정보 소멸) |
| **2. 상태 예측** | $\check{x}_k = A_{k-1}\hat{x}_{k-1} + v_k$ | $N\times 1$, 제어 입력·동역학 기반 사전 예측 |
| **3. 칼만 게인** | $K_k = \check{P}_k C_k^\top(C_k\check{P}_k C_k^\top + R_k)^{-1}$ | $N\times M$, 예측 공분산 vs 혁신(Innovation) 공분산 비율 |
| **4. 공분산 갱신** | $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k$ *(실무: Joseph 형식 권장)* | $N\times N$, 관측 반영으로 불확실성 축소(정보 창조) |
| **5. 상태 갱신** | $\hat{x}_k = \check{x}_k + K_k(y_k - C_k\check{x}_k)$ | $N\times 1$, 혁신 $y_k - C_k\check{x}_k$으로 예측 상태 보정 |

### 5.4 오차 동역학, 일관성(Consistency), 정상상태 DARE (Sec. 3.3.6–3.3.7)
예측 오차 $\check{e}_k = \check{x}_k - x_k$와 사후 오차 $\hat{e}_k = \hat{x}_k - x_k$의 진화 방정식은 다음과 같습니다.

$$\check{e}_k = A_{k-1}\hat{e}_{k-1} - w_k, \qquad \hat{e}_k = (\mathbf{1} - K_k C_k)\check{e}_k + K_k n_k$$

수학적 귀납법으로 초기 추정이 불편($\mathbb{E}[\hat{e}_0] = \mathbf{0}$)이고 일관($\mathbb{E}[\hat{e}_0\hat{e}_0^\top] = \hat{P}_0$)이면, 모든 시점 $k$에서 $\mathbb{E}[\hat{e}_k] = \mathbf{0}$ (불편성)과 $\mathbb{E}[\hat{e}_k\hat{e}_k^\top] = \hat{P}_k$ (**통계적 일관성 및 CRLB 달성**)가 정확히 보존됩니다.

LTI 시스템에서 $k \to \infty$일 때 예측 공분산 $P_\infty$는 **이산 대수 리카티 방정식(DARE)**을 만족합니다.

$$P = A(\mathbf{1} - KC)P(\mathbf{1} - KC)^\top A^\top + AKRK^\top A^\top + Q$$

$R > 0,\; Q = V^\top V \ge 0$이고 $(A, V)$가 **안정화 가능(Stabilizable)**, $(A, C)$가 **검출 가능(Detectable)**이면 유일한 양반정치 정상상태 해 $P$가 존재하며, 폐루프 오차 동역학 행렬 $A(\mathbf{1} - KC)$의 모든 고유값이 단위원 내부($|\lambda| < 1$)에 놓여 추정 오차가 점근 안정하게 수렴합니다.

## 6. 연속시간 배치 추정(희소 GP) 및 칼만-부시 필터 (Sec. 3.4–3.5)

카메라(30 Hz), 롤링 셔터, 비동기 스캔 LiDAR, IMU(500 Hz)처럼 **측정 시각이 불규칙하고 비동기적인 로봇 센서**를 다루려면 연속시간 궤적 $x(t)$를 직접 추정하는 것이 자연스럽습니다.

### 6.1 일반 GP 회귀 및 보간 공식 (Sec. 3.4.1)
연속시간 사전 분포 $x(t) \sim \mathcal{GP}(\check{x}(t), \check{P}(t, t'))$와 이산 시점 $t_0 < \dots < t_K$에서의 측정 $y_k = C_k x(t_k) + n_k$가 주어졌을 때, 측정 시각의 사후 추정 $(\hat{x}, \hat{P})$는 이산시간과 완전히 같은 정규방정식 $(\check{P}^{-1} + C^\top R^{-1}C)\hat{x} = \check{P}^{-1}\check{x} + C^\top R^{-1}y$으로 풀립니다. 이후 임의의 질의 시각 $\tau$에서의 사후 상태와 공분산은 **GP 보간 방정식(eq. 3.166)**으로 얻습니다.

$$\hat{x}(\tau) = \check{x}(\tau) + \big(\check{P}(\tau)\check{P}^{-1}\big)(\hat{x} - \check{x})$$

$$\hat{P}(\tau, \tau) = \check{P}(\tau, \tau) + \big(\check{P}(\tau)\check{P}^{-1}\big)(\hat{P} - \check{P})\big(\check{P}(\tau)\check{P}^{-1}\big)^\top$$

일반 커널(예: Squared Exponential)에서는 $\check{P}$와 $\check{P}^{-1}$가 모두 조밀하므로 $K$개 측정과 $J$개 질의에 $O(K^3 + K^2 J)$의 막대한 비용이 듭니다.

### 6.2 LTV SDE로부터 유도되는 정확히 희소한 GP 사전분포 (Sec. 3.4.2–3.4.4)
Barfoot와 동료들(Barfoot et al., 2014)의 핵심 기여는 **물리적 선형 확률미분방정식(LTV SDE)으로 GP 사전분포를 정의하면 역커널 행렬 $\check{P}^{-1}$가 정확히 블록 삼중대각이 된다**는 증명입니다!

$$\dot{x}(t) = A(t)x(t) + v(t) + L(t)w(t), \qquad w(t) \sim \mathcal{GP}\big(\mathbf{0},\; Q\,\delta(t - t')\big)$$

- **Step 1 — 상태 천이 함수 $\Phi(t,s)$로 해 전개 (eq. 3.171–3.194)**:
  $\Phi(t,t)=\mathbf{1},\; \dot{\Phi}(t,s) = A(t)\Phi(t,s),\; \Phi(t,s)=\Phi(t,r)\Phi(r,s)$를 만족하는 천이 함수로 적분하면:

$$x(t) = \Phi(t, t_0)x(t_0) + \int_{t_0}^t \Phi(t, s)\big(v(s) + L(s)w(s)\big)\,ds$$

  디랙 델타 $\delta(s-s')$를 적분해 공분산 커널을 구하면 정확히 $t_0 < t_1 < \dots < t_K$에서 **블록 LDU 분해**가 성립합니다:

$$\check{x} = A v, \qquad \check{P} = A Q A^\top, \qquad Q_k = \int_{t_{k-1}}^{t_k} \Phi(t_k, s)L(s) Q L(s)^\top \Phi(t_k, s)^\top\,ds$$

  여기서 $Q = \text{diag}(\check{P}_0, Q_1, \dots, Q_K)$이고 $A$의 $(i,j)$ 블록($i \ge j$)은 $\Phi(t_i, t_j)$입니다.
- **Step 2 — $\check{P}^{-1}$의 정확한 블록 삼중대각성 (eq. 3.195–3.196)**:
  $A^{-1}$는 주대각선 $\mathbf{1}$, 부대각선 $-\Phi(t_k, t_{k-1})$만 있는 **하부 이중대각 행렬**이므로, 역커널 행렬 $\check{P}^{-1} = A^{-\top}Q^{-1}A^{-1}$은 **근사 없이 정확히 블록 삼중대각**입니다! 따라서 측정 시각에서의 연속시간 배치 GP 최적화는 이산시간 배치 MAP와 **100% 동일한 방정식**이 되어 $O(K)$로 풀립니다.
- **Step 3 — $O(1)$ 상수 시간 연속 보간 (eq. 3.205–3.209)**:
  $t_k \le \tau < t_{k+1}$인 질의 시각 $\tau$에 대해 $\check{P}(\tau) = V(\tau)A^\top$로 쓰면 $\check{P}(\tau)\check{P}^{-1} = V(\tau)A^\top A^{-\top}Q^{-1}A^{-1} = V(\tau)Q^{-1}A^{-1}$에서 대량 소거가 일어나 **오직 인접 두 시점 $k$와 $k+1$에 해당하는 2개 블록 열($\Lambda(\tau), \Psi(\tau)$)만 살아남습니다!**

$$\hat{x}(\tau) = \check{x}(\tau) + \Lambda(\tau)(\hat{x}_k - \check{x}_k) + \Psi(\tau)(\hat{x}_{k+1} - \check{x}_{k+1})$$

$$\Psi(\tau) = Q_\tau \Phi(t_{k+1}, \tau)^\top Q_{k+1}^{-1}, \qquad \Lambda(\tau) = \Phi(\tau, t_k) - \Psi(\tau)\Phi(t_{k+1}, t_k)$$

  단, $Q_\tau = \int_{t_k}^\tau \Phi(\tau,s)L(s)QL(s)^\top\Phi(\tau,s)^\top\,ds$. 이로써 전체 복잡도가 $O(K^3 + K^2 J)$에서 **$O(K + J)$**로 혁명적으로 줄어듭니다!

- **대표 예시 — WNOA (등속도 모델, White-Noise-on-Acceleration, Example 3.2)**:
  $\ddot{p}(t) = w(t)$를 상태 $x(t) = [p(t)^\top, \dot{p}(t)^\top]^\top$로 쓰면 $A = \begin{bmatrix}\mathbf{0} & \mathbf{1} \\ \mathbf{0} & \mathbf{0}\end{bmatrix}$(멱영행렬, $A^2=\mathbf{0}$), $L = [\mathbf{0}, \mathbf{1}]^\top$이므로 $\Phi(\Delta t) = \begin{bmatrix}\mathbf{1} & \Delta t\,\mathbf{1} \\ \mathbf{0} & \mathbf{1}\end{bmatrix}$이고,

$$Q_k = \begin{bmatrix}\frac{1}{3}\Delta t^3 Q & \frac{1}{2}\Delta t^2 Q \\ \frac{1}{2}\Delta t^2 Q & \Delta t\, Q\end{bmatrix}, \qquad Q_k^{-1} = \begin{bmatrix}12\Delta t^{-3} Q^{-1} & -6\Delta t^{-2} Q^{-1} \\ -6\Delta t^{-2} Q^{-1} & 4\Delta t^{-1} Q^{-1}\end{bmatrix}$$

  이를 $\Lambda(\tau), \Psi(\tau)$에 대입하면 놀랍게도 위치 보간식이 정확히 **3차 에르미트 스플라인(Cubic Hermite Polynomial)** $h_{00}(\alpha)=1-3\alpha^2+2\alpha^3,\; h_{10}(\alpha)=\alpha-2\alpha^2+\alpha^3,\; h_{01}(\alpha)=3\alpha^2-2\alpha^3,\; h_{11}(\alpha)=-\alpha^2+\alpha^3$ ($\alpha = (\tau-t_k)/\Delta t$)으로 자동 유도됩니다!

### 6.3 칼만-부시 필터 (Kalman–Bucy Filter, Sec. 3.5.2, 2ed 신규)
운동 모델뿐 아니라 관측 모델 $y(t) = C(t)x(t) + n(t)$ ($n(t) \sim \mathcal{GP}(0, R(t)\delta(t-t'))$)까지 연속시간으로 주어지는 극한($\Delta t \to 0$)에서는 이산 칼만 필터가 두 개의 상미분방정식(연속시간 리카티 방정식)으로 수렴합니다.

$$\dot{\hat{x}}(t) = A(t)\hat{x}(t) + B(t)u(t) + K(t)\big(y(t) - C(t)\hat{x}(t)\big)$$

$$\dot{\hat{P}}(t) = A(t)\hat{P}(t) + \hat{P}(t)A(t)^\top + L(t)Q(t)L(t)^\top - K(t)R(t)K(t)^\top$$

$$K(t) = \hat{P}(t)C(t)^\top R(t)^{-1}$$

> **교재 오탈자 검증 메모**: Barfoot 2판 p. 98 eq. (3.254) 인쇄본에는 $A(t)x(t)$ (hat 누락)와 $K(t) = \hat{P}(t)C(t)^\top R(t)$ (역행렬 누락)의 사소한 오탈자가 있습니다. 차원 검증을 해보면 $[\dot{\hat{P}}] = [\hat{P}]/\text{s}$, $[KRK^\top] = ([\hat{P}][C][R]^{-1})[R]([R]^{-1}[C]^\top[\hat{P}]) = [\hat{P}]^2[C]^2[R]^{-1}$이 되어야 측정 잡음 PSD $R$이 커질수록 게인 $K \propto R^{-1}$이 작아지는 물리 법칙과 일치합니다!

## 7. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 배치 정보행렬 $\hat{P}^{-1} = H^\top W^{-1}H$는 블록 삼중대각(희소)인데, 그 역행렬인 배치 사후 공분산 $\hat{P}$는 완전히 조밀(Dense)한가?**
> - *생각해볼 점*: 물리적 직관(조건부 독립 vs 주변 상관관계)과 대수적 관점($A^{-1}$ vs $A$) 양쪽에서 설명해 보라.
> - *핵심 힌트 및 해설*: 정보행렬 $\hat{P}^{-1}$의 $(i, j)$ 블록이 $0$이라는 뜻은 "나머지 상태들이 주어졌을 때 $x_i$와 $x_j$가 **조건부 독립**"임을 의미합니다(1차 마르코프 성질 때문에 $|i-j| > 1$인 블록은 모두 $0$). 반면 공분산 행렬 $\hat{P}$의 $(i, j)$ 블록은 다른 상태를 모두 주변화한 **총 상관관계(Marginal Covariance)**이므로, 시점 $0$의 작은 오차가 사슬을 타고 시점 $K$까지 전파되어 모든 비대각 블록이 $0$이 아닌 조밀 행렬이 됩니다. 이것이 SLAM과 배치 최적화에서 공분산이 아니라 **정보 행렬(Factor Graph / Normal Equations)**을 직접 다루는 근본 이유입니다.

> **고민 2. 칼만 필터의 두 극한 경우($R_k \to \mathbf{0}$ vs $R_k \to \infty$)에서 칼만 게인 $K_k$, 사후 평균 $\hat{x}_k$, 사후 공분산 $\hat{P}_k$가 어떻게 변하는지 1차원 스칼라($C_k = 1$)로 검증하라.**
> - *생각해볼 점*: $K_k = \frac{\check{p}_k}{\check{p}_k + r_k}$에 두 극한을 대입해 보고, 공정 잡음 $Q_k = 0$일 때 필터가 시간이 지남에 따라 새 측정을 무시하게 되는 '필터 포화(Filter Smugness)' 현상과 연결해 보라.
> - *핵심 힌트 및 해설*: (1) 센서가 완벽할 때($r_k \to 0$): $K_k \to 1$, $\hat{x}_k \to y_k$, $\hat{p}_k \to 0$ (예측을 버리고 측정을 100% 신뢰). (2) 센서가 무용지물일 때($r_k \to \infty$): $K_k \to 0$, $\hat{x}_k \to \check{x}_k$, $\hat{p}_k \to \check{p}_k$ (측정을 무시하고 예측만 유지). 만약 실제 모델 오차가 있는데 $Q_k = 0$으로 설정하면 반복 갱신 끝에 $\hat{p}_k \to 0 \implies K_k \to 0$이 되어 필터가 새 측정치를 완전히 무시하며 발산합니다.

> **고민 3. 표준 공분산 갱신 $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k$이 최적이 아닌 임의의 게인 $K_k$에 대해서는 왜 틀린 식이 되는가? (Joseph 형식과 비교)**
> - *생각해볼 점*: Joseph 형식 $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k(\mathbf{1} - K_k C_k)^\top + K_k R_k K_k^\top$을 전개하고, 어떤 항이 정확히 상쇄될 때만 $(\mathbf{1} - K_k C_k)\check{P}_k$로 축약되는지 직접 대수 검증하라.
> - *핵심 힌트 및 해설*: Joseph 형식을 전개하면 $\hat{P}_k = (\mathbf{1} - K_k C_k)\check{P}_k - (\mathbf{1} - K_k C_k)\check{P}_k C_k^\top K_k^\top + K_k R_k K_k^\top = (\mathbf{1} - K_k C_k)\check{P}_k + \big(K_k(C_k\check{P}_k C_k^\top + R_k) - \check{P}_k C_k^\top\big)K_k^\top$입니다. 괄호 안의 항이 정확히 $0$이 되는 조건이 바로 **최적 칼만 게인** $K_k = \check{P}_k C_k^\top(C_k\check{P}_k C_k^\top + R_k)^{-1}$입니다! 따라서 근사 게인(예: EKF 선형화 오차, 수치 오차, 서브옵티멀 고정 게인)을 쓸 때는 단순 공식은 틀리며, **Joseph 형식만이 항상 정확한 사후 오차 공분산이자 대칭 PSD를 보장**합니다.

> **고민 4. WNOA 연속시간 GP 모델($\ddot{p}(t) = w(t)$)에서 $L Q L^\top = \begin{bmatrix}0 & 0 \\ 0 & Q\end{bmatrix}$는 특이(Singular, 랭크 부족) 행렬인데, 왜 적분된 이산 공분산 $Q_k$는 양정치(가역)가 되는가?**
> - *생각해볼 점*: $Q_k = \begin{bmatrix}\frac{1}{3}\Delta t^3 Q & \frac{1}{2}\Delta t^2 Q \\ \frac{1}{2}\Delta t^2 Q & \Delta t Q\end{bmatrix}$의 행렬식(1D 스칼라 $Q=q>0$ 기준)을 직접 계산해 보고, 제어 이론의 **가제어성 그래미안(Controllability Gramian)**과 어떤 관계가 있는지 생각하라.
> - *핵심 힌트 및 해설*: $\det(Q_k) = (\frac{1}{3}\Delta t^3 q)(\Delta t q) - (\frac{1}{2}\Delta t^2 q)^2 = (\frac{1}{3} - \frac{1}{4})\Delta t^4 q^2 = \frac{1}{12}\Delta t^4 q^2 > 0$ ($\Delta t > 0$)입니다! 순간적으로는 가속도에만 잡음이 들어가지만, 시간 $\Delta t$ 동안 천이 행렬 $\Phi$를 통해 속도와 위치로 연속 적분되면서 $(A, L)$ 쌍이 **가제어(Controllable)**이기 때문에 $Q_k$는 가제어성 그래미안과 동일한 구조로 완전 계수(Positive-Definite)가 됩니다. 덕분에 $Q_k^{-1}$가 존재해 $\check{P}^{-1} = A^{-\top}Q^{-1}A^{-1}$이 성립합니다!

> **고민 5. 배치 MAP와 칼만 필터가 선형-가우시안에서는 완벽히 동치인데, 비선형 시스템(Ch. 4)으로 넘어가면 왜 배치 추정(Batch Gauss-Newton)이 EKF보다 근본적으로 유리해지는가?**
> - *생각해볼 점*: EKF는 시점 $k-1$의 선형화 지점 $\hat{x}_{k-1}$을 한 번 확정하고 주변화하면 다시 바꿀 수 없다. 배치 최적화에서는 무엇이 다른가?
> - *핵심 힌트 및 해설*: 선형 시스템에서는 자코비안 $A_k, C_k$가 상태 $x_k$에 무관한 상수이므로 전방 재귀로 과거 상태를 주변화해도 정보 손실이 전혀 없습니다. 그러나 비선형 시스템에서는 자코비안이 선형화 지점에 의존합니다. EKF는 부정확한 초기 추정에서 한 번 선형화하고 과거 상태를 영구 주변화(Marginalize)해 버려 선형화 오차가 고착되지만, 배치 최적화는 미래 측정(예: 루프 클로저)까지 모두 반영해 **전체 궤적의 선형화 지점을 반복적으로 재선형화(Re-linearization)**할 수 있습니다.

## 8. 논문 및 후속 챕터와의 연결 포인트
- [[book-state-estimation-ch04]]: 본 장의 배치 정규방정식 $(H^\top W^{-1}H)\hat{x} = H^\top W^{-1}z$가 비선형 문제에서는 반복 선형화인 **가우스-뉴턴(Gauss–Newton)** 및 **레벤버그-마쿼트(Levenberg–Marquardt)**로, 칼만 필터는 **EKF · IEKF · UKF · 파티클 필터**로 직접 확장됩니다.
- [[book-state-estimation-ch10]], [[book-state-estimation-ch11]]: 본 장의 블록 삼중대각 배치 구조에 루프 클로저(Loop Closure) 엣지가 추가되면 **포즈 그래프 SLAM(Ch. 10)**이 되고, 본 장의 정확히 희소한 연속시간 GP 사전분포를 $SE(3)$ 행렬 리 군 위로 들어 올리면 롤링 셔터 카메라·스캔 LiDAR용 **연속시간 3D 궤적 추정(Ch. 11)**이 완성됩니다.
- [[paper-2022-xu-fast-lio2]]: 고차원 상태에 대해 SMW 항등식을 적용한 역형식(Iterated Kalman Gain)으로 LiDAR 점군 측정 차원 $M \gg N$의 병목을 돌파하는 실전 논문으로, 본 장 Sec. 5.2의 정보 형식 ↔ 공분산 형식 SMW 변환이 핵심 가속 원리로 직결됩니다.

## 9. 핵심 정리 체크리스트
- [ ] 이산시간 운동·관측 모델로부터 리프티드 배치 MAP 정규방정식 $(H^\top W^{-1}H)\hat{x} = H^\top W^{-1}z$을 유도하고, $A^{-1}$의 이중대각성에서 $\hat{P}^{-1}$의 블록 삼중대각성을 증명할 수 있다.
- [ ] 초기 상태 사전 지식이 없을 때 행 기본연산과 케일리-해밀턴 정리로 칼만 가관측성 조건 $\text{rank}(\mathcal{O}) = N$을 유도할 수 있다.
- [ ] 촐레스키 스무더의 $O(K)$ 전방/후방 패스와 RTS 스무더가 SMW 항등식으로 동치임을 설명할 수 있다.
- [ ] 칼만 필터 5대 방정식을 MAP, 베이즈 추론, MMSE(Joseph 형식) 세 가지 관점에서 각각 유도하고 Joseph 형식의 수치적 장점을 설명할 수 있다.
- [ ] LTV SDE로부터 $\check{P}^{-1} = A^{-\top}Q^{-1}A^{-1}$의 정확한 블록 삼중대각성과 $O(1)$ GP 보간(WNOA → 3차 에르미트 스플라인)을 유도할 수 있다.
