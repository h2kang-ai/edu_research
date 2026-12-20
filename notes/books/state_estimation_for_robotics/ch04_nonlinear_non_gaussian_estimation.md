---
id: "book-state-estimation-ch04"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 4"
title: "Ch. 4 비선형 비가우시안 상태추정 (Nonlinear Non-Gaussian Estimation: EKF · IEKF · UKF · Particle Filter · Gauss-Newton · SWF)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["EKF", "IEKF", "UKF", "SPKF", "ISPKF", "Particle Filter", "Gauss-Newton", "Levenberg-Marquardt", "SWF", "MAP", "Bayes Filter"]
summary: "비선형·비가우시안 환경에서 사후 평균(Full Bayesian)과 최빈값(MAP)의 괴리를 규명하고, Bayes Filter·EKF·IEKF(=1-스텝 Gauss-Newton MAP)·Particle Filter·Sigmapoint(UKF/ISPKF)·배치 비선형 최적화(Gauss-Newton/LM) 및 슬라이딩 윈도우 필터(SWF)를 수식으로 완전 유도한다."
relations:
  - target: "book-state-estimation-ch03"
    type: "builds_on"
    label: "선형 → 비선형 추정 확장"
---

## 1. 챕터 핵심 요약
> Ch. 3의 선형-가우시안(Linear-Gaussian, LG) 세계에서는 사후 분포(Posterior PDF)가 정확히 가우시안이며, **사후 평균(Full Bayesian Mean)**과 **사후 최빈값(MAP Mode)**이 정확히 일치한다. 하지만 실제 로봇의 모션 모델(삼각함수·회전)과 센서 모델(카메라 투영·거리/방위각)은 본질적으로 비선형이며, 가우시안 분포가 비선형 함수를 통과하는 순간 사후 분포는 비대칭(Skewed)하거나 다봉(Multimodal)한 비가우시안으로 변형된다. Barfoot Ch. 4는 이러한 비선형·비가우시안 추정의 모든 근사 기법을 **재귀 필터(EKF · IEKF · Particle Filter · SPKF/UKF/ISPKF)**, **배치 비선형 최적화(Gauss-Newton · Levenberg-Marquardt · Line Search)**, 그리고 두 패러다임의 절충안인 **슬라이딩 윈도우 필터(SWF)**라는 통일된 지도로 엮어내며, 특히 **IEKF가 정확히 1-타임스텝 Gauss-Newton MAP 추정기임**을 대수적으로 증명한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="비선형 비가우시안 상태추정 패러다임 및 알고리즘 계보">
    <defs>
      <marker id="arrow4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
    </defs>

    <!-- Title Bar -->
    <rect x="20" y="14" width="840" height="44" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">Nonlinear Non-Gaussian State Estimation: x_k = f(x_{k-1}, v_k, w_k),  y_k = g(x_k, n_k)</text>
    <text x="440" y="50" text-anchor="middle" font-size="11" fill="#475569">Exact Posterior p(x | z) is Non-Gaussian → Mean (Full Bayesian) ≠ Mode (MAP)</text>

    <!-- Branch 1: Recursive Filtering -->
    <rect x="20" y="84" width="265" height="236" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="152" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">1. Recursive Filters (Online, O(1))</text>
    <text x="152" y="122" text-anchor="middle" font-size="10.5" fill="#1e40af">Markov Assumption + 1-step Inference</text>

    <rect x="34" y="134" width="237" height="36" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
    <text x="152" y="150" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1e3a8a">EKF / IEKF (Linearization)</text>
    <text x="152" y="164" text-anchor="middle" font-size="10" fill="#475569">Jacobian F, G · IEKF = 1-step GN MAP</text>

    <rect x="34" y="180" width="237" height="42" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
    <text x="152" y="197" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1e3a8a">SPKF (UKF) / ISPKF (Sigmapoints)</text>
    <text x="152" y="212" text-anchor="middle" font-size="10" fill="#475569">2L+1 Deterministic Points · Mean-seeking</text>

    <rect x="34" y="232" width="237" height="42" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
    <text x="152" y="249" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1e3a8a">Particle Filter (SIR / Monte Carlo)</text>
    <text x="152" y="264" text-anchor="middle" font-size="10" fill="#475569">Multimodal PDF · Sample Impoverishment</text>

    <rect x="34" y="284" width="237" height="26" rx="6" fill="#dbeafe" stroke="#60a5fa" stroke-width="1"/>
    <text x="152" y="301" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1e40af">Linearization Locked per Timestep</text>

    <!-- Branch 2: Sliding Window Filter -->
    <rect x="307" y="84" width="266" height="236" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="1.8"/>
    <text x="440" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#047857">2. Sliding-Window Filter (SWF)</text>
    <text x="440" y="122" text-anchor="middle" font-size="10.5" fill="#065f46">Online, O(1) Compromise (Fixed Horizon)</text>

    <rect x="321" y="136" width="238" height="42" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="440" y="153" text-anchor="middle" font-size="11.5" font-weight="600" fill="#064e3b">Expand Right + Iterate Window</text>
    <text x="440" y="168" text-anchor="middle" font-size="10" fill="#475569">Relinearize Both Motion &amp; Obs in Window</text>

    <rect x="321" y="188" width="238" height="46" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="440" y="206" text-anchor="middle" font-size="11.5" font-weight="600" fill="#064e3b">Contract Left via Schur Complement</text>
    <text x="440" y="222" text-anchor="middle" font-size="10" fill="#475569">A_11 - A_10 A_00^{-1} A_10^T (Prior Info)</text>

    <rect x="321" y="244" width="238" height="66" rx="6" fill="#d1fae5" stroke="#34d399" stroke-width="1"/>
    <text x="440" y="263" text-anchor="middle" font-size="11" font-weight="700" fill="#065f46">Linearization-Point Locking (FEJ)</text>
    <text x="440" y="280" text-anchor="middle" font-size="10" fill="#064e3b">Keep marginalized state x_0 fixed</text>
    <text x="440" y="295" text-anchor="middle" font-size="10" fill="#064e3b">Preserve block-tridiagonal sparsity</text>

    <!-- Branch 3: Batch MAP Optimization -->
    <rect x="595" y="84" width="265" height="236" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="1.8"/>
    <text x="727" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c">3. Batch Nonlinear MAP</text>
    <text x="727" y="122" text-anchor="middle" font-size="10.5" fill="#9a3412">Full Trajectory 0:K · Mode-seeking</text>

    <rect x="609" y="136" width="237" height="44" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.2"/>
    <text x="727" y="154" text-anchor="middle" font-size="11.5" font-weight="600" fill="#7c2d12">Gauss-Newton Normal Eq.</text>
    <text x="727" y="169" text-anchor="middle" font-size="10" fill="#475569">(H^T W^{-1} H) δx* = H^T W^{-1} e(x_op)</text>

    <rect x="609" y="190" width="237" height="44" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.2"/>
    <text x="727" y="208" text-anchor="middle" font-size="11.5" font-weight="600" fill="#7c2d12">Levenberg-Marquardt &amp; Line Search</text>
    <text x="727" y="223" text-anchor="middle" font-size="10" fill="#475569">(H^T W^{-1} H + λ D) δx* · Global Conv.</text>

    <rect x="609" y="244" width="237" height="66" rx="6" fill="#ffedd5" stroke="#fb923c" stroke-width="1"/>
    <text x="727" y="263" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412">Sparsity &amp; Continuous-Time GP</text>
    <text x="727" y="280" text-anchor="middle" font-size="10" fill="#7c2d12">Block-tridiagonal Cholesky O(K)</text>
    <text x="727" y="295" text-anchor="middle" font-size="10" fill="#7c2d12">Iterated Nonlinear GP Regression</text>

    <!-- Connecting Arrows -->
    <line x1="152" y1="58" x2="152" y2="82" stroke="#475569" stroke-width="1.5" marker-end="url(#arrow4)"/>
    <line x1="440" y1="58" x2="440" y2="82" stroke="#475569" stroke-width="1.5" marker-end="url(#arrow4)"/>
    <line x1="727" y1="58" x2="727" y2="82" stroke="#475569" stroke-width="1.5" marker-end="url(#arrow4)"/>
    <line x1="285" y1="200" x2="305" y2="200" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow4)"/>
    <line x1="595" y1="200" x2="575" y2="200" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow4)"/>
  </svg>
  <p class="diagram-caption">그림 1. Barfoot Ch. 4 비선형·비가우시안 상태추정 기법의 통합 구조: 재귀 필터(EKF/IEKF/UKF/PF), 배치 MAP(Gauss-Newton/LM), 슬라이딩 윈도우 필터(SWF)</p>
</div>

## 3. 개념적 동기 및 물리적 직관
선형-가우시안(LG) 시스템에서는 가우시안 확률변수를 아핀 변환해도 여전히 가우시안이 유지되므로, 모든 사후 분포 $p(\mathbf{x} \mid \mathbf{z})$를 평균과 공분산만으로 **무손실(Exact)** 표현할 수 있었다. 그러나 로봇 공학의 실제 모션 모델과 관측 모델은 다음과 같은 비선형 형태를 갖는다.

$$\mathbf{x}_k = \mathbf{f}(\mathbf{x}_{k-1}, \mathbf{v}_k, \mathbf{w}_k), \qquad \mathbf{y}_k = \mathbf{g}(\mathbf{x}_k, \mathbf{n}_k)$$

여기서 $\mathbf{f}(\cdot), \mathbf{g}(\cdot)$가 비선형이면 두 가지 근본적 문제가 즉시 발생한다.
1. **비정규성(Non-Gaussianity) 및 다봉성(Multimodality)**: 사전 분포가 완벽한 가우시안이더라도 비선형 함수를 통과한 사후 분포는 한쪽으로 치우친(Skewed) 분포나 여러 봉우리를 가진 분포가 된다.
2. **추정 목표의 분열 (Posterior Mean vs MAP Mode)**: 가우시안에서는 분포의 평균(Mean)과 최빈값(Mode)이 동일하지만, 비대칭 분포에서는 두 값이 서로 달라진다. 따라서 근사 알고리즘을 설계할 때 **사후 평균(Full Bayesian Mean)**을 근사할 것인지, **사후 최빈값(MAP Mode)**을 찾을 것인지가 근본적으로 갈린다.

| 기호 (Barfoot 표기) | 차원 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $\mathbf{x}_k, \check{\mathbf{x}}_k, \hat{\mathbf{x}}_k$ | $\mathbb{R}^N$ | 시각 $k$의 참 상태, 예측(Prior) 평균, 보정(Posterior) 평균 |
| $\check{\mathbf{P}}_k, \hat{\mathbf{P}}_k$ | $\mathbb{R}^{N \times N}$ | 예측(Prior) 공분산 및 보정(Posterior) 공분산 |
| $\mathbf{v}_k, \mathbf{w}_k \sim \mathcal{N}(\mathbf{0}, \mathbf{Q}_k)$ | $\mathbb{R}^{U}, \mathbb{R}^{N_w}$ | 제어 입력(Odometry/IMU) 및 프로세스 잡음 |
| $\mathbf{y}_k, \mathbf{n}_k \sim \mathcal{N}(\mathbf{0}, \mathbf{R}_k)$ | $\mathbb{R}^M, \mathbb{R}^{M_n}$ | 센서 관측치 및 측정 잡음 |
| $\mathbf{F}_{k-1}, \mathbf{G}_k$ | $\mathbb{R}^{N \times N}, \mathbb{R}^{M \times N}$ | 모션 모델 자코비안 $\frac{\partial \mathbf{f}}{\partial \mathbf{x}_{k-1}}$ 및 관측 모델 자코비안 $\frac{\partial \mathbf{g}}{\partial \mathbf{x}_k}$ |
| $\mathbf{Q}'_k, \mathbf{R}'_k$ | $\mathbb{R}^{N \times N}, \mathbb{R}^{M \times M}$ | 잡음 자코비안을 반영한 유효 잡음 공분산 ($\frac{\partial \mathbf{f}}{\partial \mathbf{w}_k}\mathbf{Q}_k\frac{\partial \mathbf{f}}{\partial \mathbf{w}_k}^\top$ 등) |
| $\mathbf{x}_{\text{op}}, \delta\mathbf{x}$ | $\mathbb{R}^{N(K+1)}$ | 선형화 동작점(Operating Point) 및 반복 섭동량(Perturbation) |
| $\mathbf{1}$ (또는 $\mathbf{I}$) | $\mathbb{R}^{N \times N}$ | 항등행렬 (Barfoot 원서는 볼드체 $\mathbf{1}$ 표기를 사용) |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 Full Bayesian Posterior Mean vs MAP Mode (스테레오 카메라 예시)
Barfoot Ch. 4 전체를 관통하는 대표 예제는 **1D 스테레오 카메라 깊이 추정(Stereo Camera Depth Estimation)**이다. 랜드마크까지의 깊이 $x > 0$에 대해 사전 분포와 시차(Disparity) 관측 모델이 다음과 같이 주어진다.

$$p(x) = \mathcal{N}(\check{x}, \check{P}), \qquad y = g(x) + n = \frac{f b}{x} + n, \qquad n \sim \mathcal{N}(0, R)$$

여기서 $f$는 초점 거리(Focal Length), $b$는 베이스라인(Baseline)이다. 베이즈 정리로 구한 정확한 사후 분포는 다음과 같다.

$$p(x \mid y) = \frac{p(y \mid x)\,p(x)}{p(y)} = \frac{1}{\eta} \exp\!\left(-\frac{1}{2}\frac{(y - fb/x)^2}{R} - \frac{1}{2}\frac{(x - \check{x})^2}{\check{P}}\right)$$

정규화 상수 $\eta = \int p(y \mid x)p(x)\,dx$는 $1/x$의 비선형성 때문에 해석적으로 닫힌 형태가 존재하지 않는다. 더욱 중요한 점은 $g(x) = fb/x$의 역수 비선형성 때문에 사후 분포 $p(x \mid y)$가 **오른쪽으로 긴 꼬리(Right-skewed)**를 갖는다는 것이다(멀리 있을수록 시차 변화가 작아져 불확실성이 급격히 커짐). 이로 인해 두 대표 추정량이 뚜렷하게 갈라진다.

1. **Full Bayesian Posterior Mean (사후 평균, MMSE 최적)**:

$$\bar{x} = \mathbb{E}[x \mid y] = \int x\,p(x \mid y)\,dx$$

2. **MAP Estimator (사후 최빈값, Mode)**:

$$\hat{x}_{\text{map}} = \arg\max_{x} p(x \mid y) = \arg\min_{x} \left[ \frac{1}{2}\frac{(y - fb/x)^2}{R} + \frac{1}{2}\frac{(x - \check{x})^2}{\check{P}} \right]$$

- **물리적·통계적 직관**: 분포가 오른쪽으로 치우쳐 있으므로, 봉우리 위치인 $\hat{x}_{\text{map}}$은 긴 꼬리의 무게중심인 $\bar{x}$보다 항상 **왼쪽(더 짧은 깊이 방향)**에 치우치게 된다. 즉, MAP 추정기는 비선형 관측 하에서 **체계적 편향(Systematic Bias)**을 가질 수 있다. 또한 사후 분포가 다봉(Multimodal)할 경우, 평균 $\bar{x}$는 두 봉우리 사이의 확률 밀도가 0에 가까운 영역에 놓일 수 있어 물리적으로 무의미할 수도 있다.

---

### 4.2 일반 베이즈 필터 (Bayes Filter)의 재귀 구조
마르코프 가정(Markov Assumption) 하에서 시각 $k-1$의 사후 분포 $p(\mathbf{x}_{k-1} \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k-1}, \mathbf{y}_{0:k-1})$로부터 시각 $k$의 사후 분포를 구하는 정확한 2단계 재귀 식을 유도한다.

**Step 1. 예측 단계 (Prediction / Chapman-Kolmogorov 적분)**

상태 $\mathbf{x}_{k-1}$을 주변화(Marginalization)하고 마르코프 성질 $p(\mathbf{x}_k \mid \mathbf{x}_{k-1}, \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1}) = p(\mathbf{x}_k \mid \mathbf{x}_{k-1}, \mathbf{v}_k)$를 적용한다.

$$p(\mathbf{x}_k \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1}) = \int p(\mathbf{x}_k \mid \mathbf{x}_{k-1}, \mathbf{v}_k)\, p(\mathbf{x}_{k-1} \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k-1}, \mathbf{y}_{0:k-1})\, d\mathbf{x}_{k-1}$$

**Step 2. 보정 단계 (Correction / Bayes' Rule)**

새로운 관측 $\mathbf{y}_k$가 들어오면 조건부 독립성 $p(\mathbf{y}_k \mid \mathbf{x}_k, \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1}) = p(\mathbf{y}_k \mid \mathbf{x}_k)$를 이용해 갱신한다.

$$p(\mathbf{x}_k \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k}) = \eta\, p(\mathbf{y}_k \mid \mathbf{x}_k)\, p(\mathbf{x}_k \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1})$$

여기서 정규화 상수 $\eta^{-1} = \int p(\mathbf{y}_k \mid \mathbf{x}_k)\,p(\mathbf{x}_k \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1})\,d\mathbf{x}_k$이다.

- **핵심 병목**: 위 두 식은 어떤 비선형·비가우시안 시스템에도 **정확(Exact)**하게 성립하지만, 고차원 연속 공간에서 적분을 닫힌 형태로 풀 수 없다. 따라서 이후 모든 재귀 필터는 (i) 사후 분포를 어떻게 표현할 것인가(가우시안 vs 입자 집합), (ii) 비선형 함수를 통해 분포를 어떻게 통과시킬 것인가(선형화 vs 몬테카를로 vs 시그마포인트)의 선택에 따라 분기한다.

---

### 4.3 EKF와 IEKF, 그리고 핵심 증명: "IEKF는 Gauss-Newton MAP 추정기다"

#### 4.3.1 일반화 가우시안 필터 (Generalized Gaussian Filter)
사후 분포를 가우시안으로 가정하면, 예측된 사전 분포 $p(\mathbf{x}_k \mid \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1}) = \mathcal{N}(\check{\mathbf{x}}_k, \check{\mathbf{P}}_k)$와 최신 관측 $\mathbf{y}_k$의 결합 가우시안(Joint Gaussian)을 다음과 같이 쓸 수 있다.

$$p(\mathbf{x}_k, \mathbf{y}_k \mid \check{\mathbf{x}}_0, \mathbf{v}_{1:k}, \mathbf{y}_{0:k-1}) = \mathcal{N}\!\left( \begin{bmatrix} \boldsymbol{\mu}_{x,k} \\ \boldsymbol{\mu}_{y,k} \end{bmatrix}, \begin{bmatrix} \boldsymbol{\Sigma}_{xx,k} & \boldsymbol{\Sigma}_{xy,k} \\ \boldsymbol{\Sigma}_{yx,k} & \boldsymbol{\Sigma}_{yy,k} \end{bmatrix} \right)$$

Ch. 2의 가우시안 조건부 분포 공식(Schur Complement)을 적용하면 일반화 가우시안 보정 단계가 즉시 얻어진다($\boldsymbol{\mu}_{x,k} = \check{\mathbf{x}}_k$, $\boldsymbol{\Sigma}_{xx,k} = \check{\mathbf{P}}_k$).

$$\mathbf{K}_k = \boldsymbol{\Sigma}_{xy,k}\boldsymbol{\Sigma}_{yy,k}^{-1}$$

$$\hat{\mathbf{P}}_k = \check{\mathbf{P}}_k - \mathbf{K}_k\boldsymbol{\Sigma}_{xy,k}^\top$$

$$\hat{\mathbf{x}}_k = \check{\mathbf{x}}_k + \mathbf{K}_k(\mathbf{y}_k - \boldsymbol{\mu}_{y,k})$$

EKF, IEKF, SPKF/UKF는 모두 **이 동일한 일반화 가우시안 보정 식**을 사용하며, 단지 모멘트 $(\boldsymbol{\mu}_{y,k}, \boldsymbol{\Sigma}_{yy,k}, \boldsymbol{\Sigma}_{xy,k})$를 어떻게 근사하는지만 다르다!

#### 4.3.2 EKF (Extended Kalman Filter) 유도
모션 모델 $\mathbf{f}(\mathbf{x}_{k-1}, \mathbf{v}_k, \mathbf{w}_k)$를 이전 사후 평균 $\hat{\mathbf{x}}_{k-1}$과 $\mathbf{w}_k = \mathbf{0}$ 주변에서 1차 테일러 전개한다.

$$\mathbf{f}(\mathbf{x}_{k-1}, \mathbf{v}_k, \mathbf{w}_k) \approx \mathbf{f}(\hat{\mathbf{x}}_{k-1}, \mathbf{v}_k, \mathbf{0}) + \mathbf{F}_{k-1}(\mathbf{x}_{k-1} - \hat{\mathbf{x}}_{k-1}) + \mathbf{w}'_k$$

여기서 $\mathbf{F}_{k-1} = \left.\frac{\partial \mathbf{f}}{\partial \mathbf{x}_{k-1}}\right|_{\hat{\mathbf{x}}_{k-1}, \mathbf{v}_k, \mathbf{0}}$, $\mathbf{w}'_k = \left.\frac{\partial \mathbf{f}}{\partial \mathbf{w}_k}\right|_{\hat{\mathbf{x}}_{k-1}, \mathbf{v}_k, \mathbf{0}}\mathbf{w}_k \sim \mathcal{N}(\mathbf{0}, \mathbf{Q}'_k)$이다. 따라서 **EKF 예측 단계**는 다음과 같다.

$$\check{\mathbf{P}}_k = \mathbf{F}_{k-1}\hat{\mathbf{P}}_{k-1}\mathbf{F}_{k-1}^\top + \mathbf{Q}'_k, \qquad \check{\mathbf{x}}_k = \mathbf{f}(\hat{\mathbf{x}}_{k-1}, \mathbf{v}_k, \mathbf{0})$$

관측 모델 $\mathbf{g}(\mathbf{x}_k, \mathbf{n}_k)$를 임의의 동작점 $\mathbf{x}_{\text{op},k}$와 $\mathbf{n}_k = \mathbf{0}$ 주변에서 선형화하면,

$$\mathbf{g}(\mathbf{x}_k, \mathbf{n}_k) \approx \mathbf{y}_{\text{op},k} + \mathbf{G}_k(\mathbf{x}_k - \mathbf{x}_{\text{op},k}) + \mathbf{n}'_k$$

여기서 $\mathbf{y}_{\text{op},k} = \mathbf{g}(\mathbf{x}_{\text{op},k}, \mathbf{0})$, $\mathbf{G}_k = \left.\frac{\partial \mathbf{g}}{\partial \mathbf{x}_k}\right|_{\mathbf{x}_{\text{op},k}, \mathbf{0}}$, $\mathbf{n}'_k \sim \mathcal{N}(\mathbf{0}, \mathbf{R}'_k)$이다. 이를 통해 결합 모멘트를 계산하면 $\boldsymbol{\mu}_{y,k} = \mathbf{y}_{\text{op},k} + \mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k})$, $\boldsymbol{\Sigma}_{yy,k} = \mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}'_k$, $\boldsymbol{\Sigma}_{xy,k} = \check{\mathbf{P}}_k\mathbf{G}_k^\top$이 되어 **IEKF 보정 방정식**을 얻는다.

$$\mathbf{K}_k = \check{\mathbf{P}}_k\mathbf{G}_k^\top\left(\mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}'_k\right)^{-1}$$

$$\hat{\mathbf{P}}_k = (\mathbf{1} - \mathbf{K}_k\mathbf{G}_k)\check{\mathbf{P}}_k$$

$$\hat{\mathbf{x}}_k = \check{\mathbf{x}}_k + \mathbf{K}_k\left(\mathbf{y}_k - \mathbf{y}_{\text{op},k} - \mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k})\right)$$

- **EKF vs IEKF**: $\mathbf{x}_{\text{op},k} = \check{\mathbf{x}}_k$로 한 번만 평가하면 $\mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}) = \mathbf{0}$이 되어 표준 **EKF**가 된다. 반대로 $\mathbf{x}_{\text{op},k} \leftarrow \hat{\mathbf{x}}_k$로 동작점을 갱신하며 수렴할 때까지 반복(단, $\hat{\mathbf{P}}_k$는 수렴 후 마지막에 1회만 계산)하면 **IEKF (Iterated Extended Kalman Filter)**가 된다.

#### 4.3.3 핵심 증명 (Barfoot Sec. 4.2.6 & 4.3.1): IEKF = 1-스텝 Gauss-Newton MAP 추정기
왜 IEKF가 수렴하면 사후 평균이 아니라 **정확히 사후 최빈값(MAP Mode)**에 도달하는가? 단일 시각 $k$에서의 MAP 목적 함수를 직접 세우고 Gauss-Newton 업데이트를 유도해 보자.

사전 분포 $\mathbf{x}_k \sim \mathcal{N}(\check{\mathbf{x}}_k, \check{\mathbf{P}}_k)$와 우도 $p(\mathbf{y}_k \mid \mathbf{x}_k) = \mathcal{N}(\mathbf{g}(\mathbf{x}_k, \mathbf{0}), \mathbf{R}'_k)$에 대해 음의 로그 사후 확률(Negative Log-Posterior)은 다음과 같다.

$$J(\mathbf{x}_k) = \frac{1}{2}(\mathbf{x}_k - \check{\mathbf{x}}_k)^\top \check{\mathbf{P}}_k^{-1}(\mathbf{x}_k - \check{\mathbf{x}}_k) + \frac{1}{2}\left(\mathbf{y}_k - \mathbf{g}(\mathbf{x}_k, \mathbf{0})\right)^\top \mathbf{R}_k^{\prime -1}\left(\mathbf{y}_k - \mathbf{g}(\mathbf{x}_k, \mathbf{0})\right)$$

동작점 $\mathbf{x}_{\text{op},k}$ 주변에서 $\mathbf{x}_k = \mathbf{x}_{\text{op},k} + \delta\mathbf{x}_k$로 치환하고 $\mathbf{g}(\mathbf{x}_{\text{op},k} + \delta\mathbf{x}_k, \mathbf{0}) \approx \mathbf{y}_{\text{op},k} + \mathbf{G}_k\delta\mathbf{x}_k$를 대입해 이차 근사 $\tilde{J}(\delta\mathbf{x}_k)$를 구성한다.

$$\tilde{J}(\delta\mathbf{x}_k) = \frac{1}{2}\left(\delta\mathbf{x}_k - (\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k})\right)^\top \check{\mathbf{P}}_k^{-1}\left(\delta\mathbf{x}_k - (\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k})\right) + \frac{1}{2}\left((\mathbf{y}_k - \mathbf{y}_{\text{op},k}) - \mathbf{G}_k\delta\mathbf{x}_k\right)^\top \mathbf{R}_k^{\prime -1}\left((\mathbf{y}_k - \mathbf{y}_{\text{op},k}) - \mathbf{G}_k\delta\mathbf{x}_k\right)$$

$\frac{\partial \tilde{J}}{\partial \delta\mathbf{x}_k^\top} = \mathbf{0}$으로 놓으면 **1-스텝 Gauss-Newton 정규 방정식**을 얻는다.

$$\left(\check{\mathbf{P}}_k^{-1} + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{G}_k\right)\delta\mathbf{x}_k^\star = \check{\mathbf{P}}_k^{-1}(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}) + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}(\mathbf{y}_k - \mathbf{y}_{\text{op},k})$$

이제 양변에 $\left(\check{\mathbf{P}}_k^{-1} + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{G}_k\right)^{-1}$을 곱하고 **Sherman-Morrison-Woodbury (SMW) 항등식** 두 가지를 적용하자.
1. $\left(\check{\mathbf{P}}_k^{-1} + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{G}_k\right)^{-1} = (\mathbf{1} - \mathbf{K}_k\mathbf{G}_k)\check{\mathbf{P}}_k$
2. $\left(\check{\mathbf{P}}_k^{-1} + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{G}_k\right)^{-1}\mathbf{G}_k^\top \mathbf{R}_k^{\prime -1} = \mathbf{K}_k$

(여기서 $\mathbf{K}_k = \check{\mathbf{P}}_k\mathbf{G}_k^\top(\mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}'_k)^{-1}$이다.) 이를 대입하여 $\hat{\mathbf{x}}_k = \mathbf{x}_{\text{op},k} + \delta\mathbf{x}_k^\star$를 정리하면:

$$\begin{aligned}
\hat{\mathbf{x}}_k &= \mathbf{x}_{\text{op},k} + (\mathbf{1} - \mathbf{K}_k\mathbf{G}_k)\check{\mathbf{P}}_k \check{\mathbf{P}}_k^{-1}(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}) + \mathbf{K}_k(\mathbf{y}_k - \mathbf{y}_{\text{op},k}) \\
&= \mathbf{x}_{\text{op},k} + (\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}) - \mathbf{K}_k\mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}) + \mathbf{K}_k(\mathbf{y}_k - \mathbf{y}_{\text{op},k}) \\
&= \check{\mathbf{x}}_k + \mathbf{K}_k\left(\mathbf{y}_k - \mathbf{y}_{\text{op},k} - \mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k})\right)
\end{aligned}$$

- **결론 (Q.E.D.)**: IEKF의 매 반복 갱신식은 단일 시각 MAP 목적함수 $J(\mathbf{x}_k)$에 대한 **Gauss-Newton 업데이트와 대수적으로 항등**이다! 또한 수렴점($\delta\mathbf{x}_k^\star = \mathbf{0}$)에서는 정확히 $\nabla J(\hat{\mathbf{x}}_k) = \mathbf{0}$을 만족하므로, IEKF는 사후 평균 $\bar{\mathbf{x}}_k$가 아닌 **국소 MAP 최빈값 $\hat{\mathbf{x}}_{\text{map},k}$**으로 수렴한다. 반면 단 1회만 수행하는 EKF는 MAP 해와도, 사후 평균과도 직접적 관계를 보장하지 못한다.

---

### 4.4 몬테카를로 방법과 파티클 필터 (Particle Filter / SIR)
가우시안 가정을 완전히 포기하고, 사후 분포를 $M$개의 가중 입자(Particles) 집합으로 근사하는 **비모수(Non-parametric) 베이즈 필터**이다.

#### 4.4.1 중요도 샘플링 (Importance Sampling)
목표 분포 $p(\mathbf{x})$에서 직접 샘플링하기 어렵지만, 제안 분포(Proposal Distribution) $q(\mathbf{x})$에서는 쉽게 샘플 $\mathbf{x}_m \sim q(\mathbf{x})$를 뽑을 수 있을 때 임의의 함수 $h(\mathbf{x})$의 기댓값은 다음과 같이 변형된다.

$$\mathbb{E}_p[h(\mathbf{x})] = \int h(\mathbf{x})p(\mathbf{x})\,d\mathbf{x} = \int h(\mathbf{x})\frac{p(\mathbf{x})}{q(\mathbf{x})}q(\mathbf{x})\,d\mathbf{x} \approx \sum_{m=1}^M \tilde{w}_m h(\mathbf{x}_m)$$

여기서 정규화된 중요도 가중치(Normalized Importance Weight)는 $w_m = \frac{p(\mathbf{x}_m)}{q(\mathbf{x}_m)}$, $\tilde{w}_m = \frac{w_m}{\sum_{j=1}^M w_j}$이다.

#### 4.4.2 순차 중요도 리샘플링 (SIR: Sequential Importance Resampling)
시각 $k-1$의 사후 입자 집합 $\{\hat{\mathbf{x}}_{k-1,m}\}_{m=1}^M$이 주어졌을 때, 베이즈 필터의 예측·보정 단계는 3단계로 실행된다.
1. **예측 (Propagation)**: 각 입자에 대해 독립적인 프로세스 잡음 $\mathbf{w}_{k,m} \sim \mathcal{N}(\mathbf{0}, \mathbf{Q}_k)$를 샘플링하여 모션 모델을 그대로 통과시킨다(제안 분포로 상태 전이 모델 $p(\mathbf{x}_k \mid \mathbf{x}_{k-1}, \mathbf{v}_k)$를 사용).

$$\check{\mathbf{x}}_{k,m} = \mathbf{f}(\hat{\mathbf{x}}_{k-1,m}, \mathbf{v}_k, \mathbf{w}_{k,m}), \qquad m = 1, \dots, M$$

2. **가중치 갱신 (Weighting)**: 각 예측 입자의 관측 우도(Measurement Likelihood)를 평가하여 중요도 가중치를 계산한다.

$$w_{k,m} = p(\mathbf{y}_k \mid \check{\mathbf{x}}_{k,m}), \qquad \tilde{w}_{k,m} = \frac{w_{k,m}}{\sum_{j=1}^M w_{k,j}}$$

3. **리샘플링 (Resampling)**: 정규화 가중치 $\{\tilde{w}_{k,m}\}$에 비례하는 확률로 $M$개의 입자를 복원 추출(Draw with Replacement)하여 동일 가중치 사후 입자 집합 $\{\hat{\mathbf{x}}_{k,m}\}_{m=1}^M$을 생성한다.

- **핵심 한계 — 입자 퇴화(Particle Degeneracy)와 표본 빈곤화(Sample Impoverishment)**:
  - 리샘플링을 하지 않으면 시간이 지남에 따라 가중치의 분산이 무한정 커져 단 하나의 입자만 가중치 $\approx 1$을 갖고 나머지는 모두 0이 되는 **입자 퇴화**가 발생한다.
  - 반대로 매 스텝 리샘플링을 수행하면 높은 가중치의 소수 입자만 반복 복제되어 입자 다양성이 급감하는 **표본 빈곤화**가 생긴다(특히 프로세스 잡음 $\mathbf{Q}_k$가 작거나 관측 잡음 $\mathbf{R}_k$가 매우 뾰족할 때).
  - **실무 대응**: 유효 표본 크기(Effective Sample Size) $N_{\text{eff}} = \frac{1}{\sum_{m=1}^M \tilde{w}_{k,m}^2}$가 임계치 이하일 때만 리샘플링하거나, 체계적/저분산 리샘플링(Low-Variance Resampling), 혹은 인공 잡음 주입(Roughening)을 사용한다. 또한 상태 차원 $N$이 커질수록 필요한 입자 수 $M$이 지수적으로 폭발(**차원의 저주**)한다.

---

### 4.5 시그마포인트 변환 (Unscented Transformation)과 SPKF / UKF / ISPKF
몬테카를로의 과도한 연산량과 선형화의 1차 오차 사이에서 절묘한 균형을 잡는 방법이 Julier & Uhlmann(1996)의 **시그마포인트 변환(Sigmapoint / Unscented Transformation)**이다. 핵심 철학은 *"비선형 함수를 근사하는 것보다, 확률 분포를 소수의 결정론적 점들로 근사하는 것이 더 쉽다"*는 것이다.

#### 4.5.1 $2L+1$ 시그마포인트 구성과 모멘트 정합성 증명
입력 가우시안 $\mathbf{x} \sim \mathcal{N}(\boldsymbol{\mu}_x, \boldsymbol{\Sigma}_{xx})$ (차원 $L = \dim(\boldsymbol{\mu}_x)$)에 대해 Cholesky 분해 $\mathbf{L}\mathbf{L}^\top = \boldsymbol{\Sigma}_{xx}$를 수행하고, $2L+1$개의 결정론적 시그마포인트와 가중치를 다음과 같이 정의한다.

$$\mathbf{x}_0 = \boldsymbol{\mu}_x, \qquad \mathbf{x}_i = \boldsymbol{\mu}_x + \sqrt{L + \kappa}\,\operatorname{col}_i\mathbf{L}, \qquad \mathbf{x}_{i+L} = \boldsymbol{\mu}_x - \sqrt{L + \kappa}\,\operatorname{col}_i\mathbf{L} \quad (i = 1, \dots, L)$$

$$\alpha_0 = \frac{\kappa}{L + \kappa}, \qquad \alpha_i = \alpha_{i+L} = \frac{1}{2(L + \kappa)} \quad (i = 1, \dots, L)$$

가중치의 합은 $\alpha_0 + 2L \cdot \frac{1}{2(L+\kappa)} = \frac{\kappa + L}{L + \kappa} = 1$이다. 이제 이 점들이 입력 분포의 1차·2차 모멘트를 **정확히** 재현하는지 직접 검증하자.

- **평균 검증**: 대칭성($\mathbf{x}_i - \boldsymbol{\mu}_x = -(\mathbf{x}_{i+L} - \boldsymbol{\mu}_x)$)에 의해 $\sum_{i=0}^{2L} \alpha_i \mathbf{x}_i = \boldsymbol{\mu}_x$.
- **공분산 검증**:

$$\sum_{i=0}^{2L} \alpha_i (\mathbf{x}_i - \boldsymbol{\mu}_x)(\mathbf{x}_i - \boldsymbol{\mu}_x)^\top = 2 \sum_{i=1}^L \frac{1}{2(L+\kappa)} (L+\kappa)\,(\operatorname{col}_i\mathbf{L})(\operatorname{col}_i\mathbf{L})^\top = \sum_{i=1}^L \boldsymbol{\ell}_i \boldsymbol{\ell}_i^\top = \mathbf{L}\mathbf{L}^\top = \boldsymbol{\Sigma}_{xx}$$

그다음 각 시그마포인트를 비선형 함수에 그대로 통과시켜 $\mathbf{y}_i = \mathbf{g}(\mathbf{x}_i)$를 얻고, 출력 평균과 공분산, 교차 공분산을 계산한다.

$$\boldsymbol{\mu}_y = \sum_{i=0}^{2L} \alpha_i \mathbf{y}_i, \qquad \boldsymbol{\Sigma}_{yy} = \sum_{i=0}^{2L} \alpha_i (\mathbf{y}_i - \boldsymbol{\mu}_y)(\mathbf{y}_i - \boldsymbol{\mu}_y)^\top, \qquad \boldsymbol{\Sigma}_{xy} = \sum_{i=0}^{2L} \alpha_i (\mathbf{x}_i - \boldsymbol{\mu}_x)(\mathbf{y}_i - \boldsymbol{\mu}_y)^\top$$

#### 4.5.2 왜 시그마포인트는 2차/3차 모멘트까지 정확한가? (Barfoot Example 4.1: $y = x^2$)
입력 $x \sim \mathcal{N}(\mu_x, \sigma_x^2)$ ($L=1$)이 비선형 함수 $y = x^2$를 통과할 때 세 기법의 출력 평균과 분산을 비교해 보자.

1. **정확한 해 (Exact / Monte Carlo 극한)**: $x = \mu_x + \delta x$ ($\mathbb{E}[\delta x^2]=\sigma_x^2$, $\mathbb{E}[\delta x^3]=0$, $\mathbb{E}[\delta x^4]=3\sigma_x^4$ by Isserlis' theorem).

$$\mu_y^{\text{exact}} = \mathbb{E}[(\mu_x + \delta x)^2] = \mu_x^2 + \sigma_x^2$$

$$\sigma_{y,\text{exact}}^2 = \mathbb{E}\!\left[(2\mu_x\delta x + \delta x^2 - \sigma_x^2)^2\right] = 4\mu_x^2\sigma_x^2 + 2\sigma_x^4$$

2. **선형화 (Linearization / EKF)**: $g'(\mu_x) = 2\mu_x$이므로

$$\mu_y^{\text{lin}} = \mu_x^2 \quad (\text{오차 } -\sigma_x^2!), \qquad \sigma_{y,\text{lin}}^2 = 4\mu_x^2\sigma_x^2 \quad (\text{오차 } -2\sigma_x^4!)$$

3. **시그마포인트 (SP)**: $x_0 = \mu_x$, $x_{1,2} = \mu_x \pm \sqrt{1+\kappa}\,\sigma_x$를 대입하면:

$$\mu_y^{\text{sp}} = \frac{\kappa}{1+\kappa}\mu_x^2 + \frac{1}{2(1+\kappa)}\left[(\mu_x + \sqrt{1+\kappa}\,\sigma_x)^2 + (\mu_x - \sqrt{1+\kappa}\,\sigma_x)^2\right] = \mu_x^2 + \sigma_x^2 \quad (\text{완벽히 일치!})$$

$$\sigma_{y,\text{sp}}^2 = 4\mu_x^2\sigma_x^2 + \kappa\sigma_x^4$$

- **매개변수 $\kappa$의 기하학적 의미**: 위 분산 식에서 $\kappa = 2$ (일반 차원 $L$에서는 **$L + \kappa = 3$**, 즉 $\kappa = 3 - L$)로 두면 가우시안의 4차 모멘트(첨도, Kurtosis = $3\sigma^4$)가 정확히 일치하여 $\sigma_{y,\text{sp}}^2 = 4\mu_x^2\sigma_x^2 + 2\sigma_x^4$까지 완벽히 복원된다! 일반적으로 시그마포인트 변환은 자코비안 계산 없이도 임의의 매끄러운 비선형 함수에 대해 평균을 **3차(테일러 전개 3차항 홀수 모멘트는 0)**, 공분산을 **2차(가우시안의 경우 $\kappa = 3-L$ 선택 시 4차 항 일부까지)** 정확도로 근사한다. (단, $L > 3$일 때 $\kappa = 3-L < 0$이 되어 $\alpha_0 < 0$으로 공분산이 양의 준정부호성을 잃을 수 있으므로, 실무에서는 $\kappa \ge 0$을 두거나 Scaled Unscented Transform을 사용한다.)

#### 4.5.3 SPKF (UKF)와 ISPKF: 왜 ISPKF는 MAP이 아니라 Posterior Mean을 추구하는가?
- **SPKF (Sigmapoint Kalman Filter = UKF)**:
  - **예측 단계**: 증강 상태 $\mathbf{z}_{k-1} = [\mathbf{x}_{k-1}^\top, \mathbf{w}_k^\top]^\top$의 결합 가우시안에 대해 $2L+1$ 시그마포인트를 생성하고 $\mathbf{f}(\cdot)$를 통과시켜 $(\check{\mathbf{x}}_k, \check{\mathbf{P}}_k)$를 얻는다.
  - **보정 단계**: 증강 상태 $\mathbf{z}_k = [\mathbf{x}_k^\top, \mathbf{n}_k^\top]^\top$의 시그마포인트를 $\mathbf{g}(\cdot)$에 통과시켜 $(\boldsymbol{\mu}_{y,k}, \boldsymbol{\Sigma}_{yy,k}, \boldsymbol{\Sigma}_{xy,k})$를 얻은 뒤, 일반화 가우시안 필터 식 (4.3.1)으로 $(\hat{\mathbf{x}}_k, \hat{\mathbf{P}}_k)$를 갱신한다.
- **ISPKF (Iterated SPKF)와 통계적 선형화(Statistical Linearization)**:
  - IEKF가 **국소 테일러 선형화(점 $\mathbf{x}_{\text{op},k}$에서의 접선 기울기 $\mathbf{G}_k$)**를 반복하는 것과 달리, ISPKF는 $\mathbf{x}_{\text{op},k}$ 주변에 퍼진 시그마포인트 구름을 통해 **통계적 선형 회귀(Statistical Linearization)** 기울기 $\mathbf{G}_k^{\text{SL}} = \boldsymbol{\Sigma}_{xy,k}^\top \check{\mathbf{P}}_k^{-1}$를 구해 반복 갱신한다.
  - **핵심 차이**: IEKF는 점에서의 국소 기울기만 보므로 비대칭 분포의 **봉우리(MAP Mode)**로 수렴한다. 반면 ISPKF는 사전 공분산 $\check{\mathbf{P}}_k$ 폭만큼 퍼진 시그마포인트들이 비선형 곡률(2차 도함수 정보)을 평균화하여 반영하므로, 스테레오 카메라처럼 치우친 분포에서 **MAP 최빈값이 아니라 실제 사후 평균(Posterior Mean)에 훨씬 가깝게 수렴**한다! (Ch. 6의 GVI에서는 여기서 한 발 더 나아가 *사전* 공분산이 아닌 *사후* 공분산으로 시그마포인트를 퍼뜨리는 Posterior Statistical Linearization으로 완벽한 사후 평균에 도달한다.)

---

### 4.6 배치 비선형 MAP 최적화 (Batch Nonlinear MAP Estimation)
재귀 필터는 매 시각 과거 상태의 선형화점을 영구 고정(Lock-in)하기 때문에 비선형성이 강할수록 누적 오차가 커진다. 전체 궤적 $\mathbf{x} = [\mathbf{x}_0^\top, \mathbf{x}_1^\top, \dots, \mathbf{x}_K^\top]^\top$을 한꺼번에 최적화하는 **배치 MAP 추정**을 유도하자.

#### 4.6.1 오차 벡터와 MAP 목적 함수
시각 $k = 0, \dots, K$의 모션 오차와 관측 오차를 정의한다.

$$\mathbf{e}_{v,k}(\mathbf{x}) = \begin{cases} \check{\mathbf{x}}_0 - \mathbf{x}_0 & (k = 0) \\ \mathbf{f}(\mathbf{x}_{k-1}, \mathbf{v}_k, \mathbf{0}) - \mathbf{x}_k & (k = 1, \dots, K) \end{cases}, \qquad \mathbf{e}_{y,k}(\mathbf{x}) = \mathbf{y}_k - \mathbf{g}(\mathbf{x}_k, \mathbf{0})$$

모든 오차를 하나의 벡터 $\mathbf{e}(\mathbf{x}) = [\mathbf{e}_v(\mathbf{x})^\top, \mathbf{e}_y(\mathbf{x})^\top]^\top$로 쌓고, 블록 대각 공분산 $\mathbf{W} = \operatorname{diag}(\check{\mathbf{P}}_0, \mathbf{Q}'_1, \dots, \mathbf{Q}'_K, \mathbf{R}'_0, \dots, \mathbf{R}'_K)$를 정의하면 전체 배치 MAP 목적 함수는 가중 비선형 최소제곱(Weighted Nonlinear Least Squares)이 된다.

$$J(\mathbf{x}) = \frac{1}{2}\mathbf{e}(\mathbf{x})^\top \mathbf{W}^{-1}\mathbf{e}(\mathbf{x})$$

#### 4.6.2 Gauss-Newton 정규 방정식 유도 (Newton법과의 비교)
동작점 $\mathbf{x}_{\text{op}}$에서 섭동 $\mathbf{x} = \mathbf{x}_{\text{op}} + \delta\mathbf{x}$를 가하고 오차 벡터를 1차 테일러 전개한다. (Barfoot의 부호 규약 $\mathbf{H} = -\left.\frac{\partial \mathbf{e}}{\partial \mathbf{x}}\right|_{\mathbf{x}_{\text{op}}}$을 사용하면 식이 매우 깔끔해진다.)

$$\mathbf{e}(\mathbf{x}_{\text{op}} + \delta\mathbf{x}) \approx \mathbf{e}(\mathbf{x}_{\text{op}}) - \mathbf{H}\,\delta\mathbf{x}$$

여기서 $\mathbf{H} = \begin{bmatrix} \mathbf{F}^{-1} \\ \mathbf{G} \end{bmatrix}$이며, $\mathbf{F}^{-1}$은 하삼각 이중대각(Block Bi-diagonal) 행렬($\text{diag}(\mathbf{1})$ 및 부대각 $-\mathbf{F}_{k-1}$), $\mathbf{G} = \operatorname{diag}(\mathbf{G}_0, \dots, \mathbf{G}_K)$이다. 이를 $J(\mathbf{x}_{\text{op}} + \delta\mathbf{x})$에 대입한다.

$$J(\mathbf{x}_{\text{op}} + \delta\mathbf{x}) \approx \frac{1}{2}\left(\mathbf{e}(\mathbf{x}_{\text{op}}) - \mathbf{H}\delta\mathbf{x}\right)^\top \mathbf{W}^{-1}\left(\mathbf{e}(\mathbf{x}_{\text{op}}) - \mathbf{H}\delta\mathbf{x}\right)$$

$$= \frac{1}{2}\mathbf{e}(\mathbf{x}_{\text{op}})^\top \mathbf{W}^{-1}\mathbf{e}(\mathbf{x}_{\text{op}}) - \mathbf{e}(\mathbf{x}_{\text{op}})^\top \mathbf{W}^{-1}\mathbf{H}\delta\mathbf{x} + \frac{1}{2}\delta\mathbf{x}^\top \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H}\delta\mathbf{x}$$

$\delta\mathbf{x}$에 대해 미분하여 $\mathbf{0}$으로 놓으면 **Gauss-Newton 정규 방정식(Normal Equations)**을 얻는다.

$$\left(\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H}\right)\delta\mathbf{x}^\star = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{e}(\mathbf{x}_{\text{op}})$$

(참고: 일반 최적화 문헌처럼 자코비안을 $\mathbf{J}_e = +\frac{\partial \mathbf{e}}{\partial \mathbf{x}} = -\mathbf{H}$로 정의하면 우변에 마이너스가 붙어 $(\mathbf{J}_e^\top \mathbf{W}^{-1}\mathbf{J}_e)\delta\mathbf{x}^\star = -\mathbf{J}_e^\top \mathbf{W}^{-1}\mathbf{e}(\mathbf{x}_{\text{op}})$가 되며 완전히 동일한 식이다.)

- **정확한 Newton 헤시안(Hessian)과의 차이**: $J(\mathbf{x})$를 직접 두 번 미분하면 다음과 같다.

$$\nabla^2 J(\mathbf{x}) = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H} + \sum_{i} \left[\mathbf{W}^{-1}\mathbf{e}(\mathbf{x})\right]_i \nabla^2 e_i(\mathbf{x})$$

  Gauss-Newton은 잔차의 2차 도함수 항 $\sum [\mathbf{W}^{-1}\mathbf{e}]_i \nabla^2 e_i$를 의도적으로 생략한다.
  1. **장점 1 (계산 효율)**: 2차 편미분 텐서 $\nabla^2 e_i$ 계산이 불필요하다.
  2. **장점 2 (양의 준정부호 보장)**: $\mathbf{W}^{-1} \succ \mathbf{0}$이므로 근사 헤시안 $\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H} \succeq \mathbf{0}$이 항상 보장되어, 해가 존재할 때 $\delta\mathbf{x}^\star$는 반드시 **하강 방향(Descent Direction)**이 된다(정확한 Newton 헤시안은 안장점 근처에서 부정치가 되어 오르막으로 튈 수 있음).
  3. **장점 3 (블록 삼중대각 희소성)**: $\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H} = \mathbf{F}^{-\top}\mathbf{Q}^{\prime -1}\mathbf{F}^{-1} + \mathbf{G}^\top \mathbf{R}^{\prime -1}\mathbf{G}$는 정확히 **블록 삼중대각(Block-Tridiagonal)** 구조를 유지하므로 희소 Cholesky 분해로 **$O(K)$** 선형 시간에 풀 수 있다.
  4. **수렴 속도**: 최적해에서 잔차 $\mathbf{e}(\mathbf{x}^\star) \approx \mathbf{0}$이면 2차 항이 소멸하여 Newton법과 같은 2차 수렴(Quadratic Convergence)에 가까워지지만, 잡음이나 아웃라이어로 잔차가 크면 선형 수렴으로 느려진다.

#### 4.6.3 Levenberg-Marquardt (LM) 감쇠와 선 탐색 (Line Search)
순수 Gauss-Newton은 초기 동작점이 해에서 멀거나 $\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H}$가 특이(Singular/Ill-conditioned)할 때 발산할 수 있다. 이를 해결하기 위해 두 가지 전역화(Globalization) 장치를 결합한다.

1. **Levenberg-Marquardt (LM) 감쇠**: 좌변 행렬에 양의 대각 감쇠항 $\lambda \mathbf{D}$ ($\lambda \ge 0$, $\mathbf{D} = \mathbf{1}$ 또는 $\mathbf{D} = \operatorname{diag}(\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H})$)를 추가한다.

$$\left(\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H} + \lambda \mathbf{D}\right)\delta\mathbf{x}^\star = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{e}(\mathbf{x}_{\text{op}})$$

   - $\lambda \to 0$: 순수 Gauss-Newton 스텝 (해 근처에서 빠른 수렴).
   - $\lambda \to \infty$: $\delta\mathbf{x}^\star \approx \frac{1}{\lambda}\mathbf{D}^{-1}\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{e} = -\frac{1}{\lambda}\mathbf{D}^{-1}\nabla J$로 **최급강하법(Steepest Descent)**의 짧은 안전한 스텝으로 전환된다.
   - 스텝이 실제 비용 $J$를 감소시키면 수락하고 $\lambda$를 줄이며, 비용이 증가하면 기각하고 $\lambda$를 키운다.
2. **선 탐색 (Backtracking Line Search)**: 방향 $\delta\mathbf{x}^\star$가 정해졌을 때 스텝 크기 $\alpha \in (0, 1]$를 조절하여 $\mathbf{x}_{\text{op}} \leftarrow \mathbf{x}_{\text{op}} + \alpha\,\delta\mathbf{x}^\star$가 $J$를 확실히 줄이도록(예: Armijo 조건) 보장한다.

#### 4.6.4 최대우도/MAP 추정기의 체계적 편향 (Barfoot Sec. 4.3.3)
비선형 관측 모델 $\mathbf{y}_k = \mathbf{g}_k(\mathbf{x}) + \mathbf{n}_k$에서 잡음 $\mathbf{n}_k$가 평균 0이더라도, 2차 테일러 전개까지 추적하면 배치 ML/MAP 추정 오차의 기댓값은 0이 아니라 곡률 $\mathbf{G}_{jk} = \nabla^2 g_{k,j}(\mathbf{x})$에 비례하는 2차 편향을 갖는다.

$$\mathbb{E}[\delta\mathbf{x}] \approx -\frac{1}{2}\mathbf{W}(\mathbf{x})^{-1}\sum_k \mathbf{G}_k(\mathbf{x})^\top \mathbf{R}_k^{-1} \sum_j \mathbf{1}_j \operatorname{tr}\!\left(\mathbf{G}_{jk}(\mathbf{x})\mathbf{W}(\mathbf{x})^{-1}\right)$$

여기서 $\mathbf{W}(\mathbf{x}) = \sum_k \mathbf{G}_k^\top \mathbf{R}_k^{-1}\mathbf{G}_k$는 피셔 정보 행렬이다. 모델이 선형이면 $\mathbf{G}_{jk} = \mathbf{0}$이므로 편향이 정확히 0이 되지만, 비선형 곡률이 크고 공분산 $\mathbf{W}(\mathbf{x})^{-1}$이 클수록 편향이 커진다.

---

### 4.7 슬라이딩 윈도우 필터 (SWF, 2ed Update)와 슈어 보완 주변화
배치 Gauss-Newton은 전체 궤적을 재선형화하므로 정확하지만 온라인 상수 시간($O(1)$) 실행이 불가능하다. 반대로 EKF/IEKF는 $O(1)$이지만 단일 스텝만 반복하여 과거 선형화 오차를 수정할 수 없다. **슬라이딩 윈도우 필터(Sliding-Window Filter, SWF)**는 고정 크기 윈도우(예: $W = 4$ 스텝) 내에서만 배치 Gauss-Newton을 수렴까지 반복하고, 윈도우가 전진할 때 가장 오래된 상태를 **주변화(Marginalization)**한다.

#### 4.7.1 윈도우 확장 → 수축: 단순 삭제 vs 슈어 보완(Schur Complement)
윈도우 $\{\mathbf{x}_0, \mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3\}$을 수렴시킨 뒤 새 상태 $\mathbf{x}_4$를 추가하여 확장한 정규 방정식은 블록 삼중대각 구조를 갖는다.

$$\begin{bmatrix} \mathbf{A}_{00} & \mathbf{A}_{10}^\top & \mathbf{0} & \mathbf{0} & \mathbf{0} \\ \mathbf{A}_{10} & \mathbf{A}_{11} & \mathbf{A}_{21}^\top & \mathbf{0} & \mathbf{0} \\ \mathbf{0} & \mathbf{A}_{21} & \mathbf{A}_{22} & \mathbf{A}_{32}^\top & \mathbf{0} \\ \mathbf{0} & \mathbf{0} & \mathbf{A}_{32} & \mathbf{A}_{33} & \mathbf{A}_{43}^\top \\ \mathbf{0} & \mathbf{0} & \mathbf{0} & \mathbf{A}_{43} & \mathbf{A}_{44} \end{bmatrix} \begin{bmatrix} \delta\mathbf{x}_0^\star \\ \delta\mathbf{x}_1^\star \\ \delta\mathbf{x}_2^\star \\ \delta\mathbf{x}_3^\star \\ \delta\mathbf{x}_4^\star \end{bmatrix} = \begin{bmatrix} \mathbf{b}_0 \\ \mathbf{b}_1 \\ \mathbf{b}_2 \\ \mathbf{b}_3 \\ \mathbf{b}_4 \end{bmatrix}$$

여기서 $\mathbf{x}_0$의 행과 열을 단순히 잘라버리면 초기 사전 정보($\check{\mathbf{P}}_0^{-1}$)와 과거 관측 정보가 영구 소실된다. 대신 정보 형태(Information Form)의 결합 가우시안에서 $\delta\mathbf{x}_0^\star$를 **슈어 보완(Schur Complement)**으로 소거한다(1행에서 $\delta\mathbf{x}_0^\star = \mathbf{A}_{00}^{-1}(\mathbf{b}_0 - \mathbf{A}_{10}^\top \delta\mathbf{x}_1^\star)$을 구해 2행에 대입).

$$\begin{bmatrix} \mathbf{A}_{11} - \mathbf{A}_{10}\mathbf{A}_{00}^{-1}\mathbf{A}_{10}^\top & \mathbf{A}_{21}^\top & \mathbf{0} & \mathbf{0} \\ \mathbf{A}_{21} & \mathbf{A}_{22} & \mathbf{A}_{32}^\top & \mathbf{0} \\ \mathbf{0} & \mathbf{A}_{32} & \mathbf{A}_{33} & \mathbf{A}_{43}^\top \\ \mathbf{0} & \mathbf{0} & \mathbf{A}_{43} & \mathbf{A}_{44} \end{bmatrix} \begin{bmatrix} \delta\mathbf{x}_1^\star \\ \delta\mathbf{x}_2^\star \\ \delta\mathbf{x}_3^\star \\ \delta\mathbf{x}_4^\star \end{bmatrix} = \begin{bmatrix} \mathbf{b}_1 - \mathbf{A}_{10}\mathbf{A}_{00}^{-1}\mathbf{b}_0 \\ \mathbf{b}_2 \\ \mathbf{b}_3 \\ \mathbf{b}_4 \end{bmatrix}$$

#### 4.7.2 재귀적 사전 정보 갱신과 선형화점 고정 (FEJ 직관)
$\mathbf{A}_{00} = \check{\mathbf{P}}_0^{-1} + \mathbf{F}_0^\top \mathbf{Q}_1^{\prime -1}\mathbf{F}_0 + \mathbf{G}_0^\top \mathbf{R}_0^{\prime -1}\mathbf{G}_0$ 및 $\mathbf{A}_{10} = -\mathbf{Q}_1^{\prime -1}\mathbf{F}_0$를 대입하면, 일반적인 시각 $k$의 윈도우 최좌단 블록 $\bar{\mathbf{A}}_{kk}, \bar{\mathbf{b}}_k$가 다음과 같은 아름다운 재귀식으로 정리된다.

$$\bar{\mathbf{A}}_{kk} = \check{\mathbf{P}}_k^{-1} + \mathbf{F}_k^\top \mathbf{Q}_{k+1}^{\prime -1}\mathbf{F}_k + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{G}_k, \qquad \bar{\mathbf{b}}_k = \mathbf{c}_k + \check{\mathbf{P}}_k^{-1}\mathbf{e}_{v,k} - \mathbf{F}_k^\top \mathbf{Q}_{k+1}^{\prime -1}\mathbf{e}_{v,k+1} + \mathbf{G}_k^\top \mathbf{R}_k^{\prime -1}\mathbf{e}_{y,k}$$

$$\check{\mathbf{P}}_k^{-1} = \mathbf{Q}_k^{\prime -1} - \mathbf{Q}_k^{\prime -1}\mathbf{F}_{k-1}\bar{\mathbf{A}}_{k-1,k-1}^{-1}\mathbf{F}_{k-1}^\top \mathbf{Q}_k^{\prime -1}$$

$$\mathbf{c}_k = \mathbf{Q}_k^{\prime -1}\mathbf{F}_{k-1}\bar{\mathbf{A}}_{k-1,k-1}^{-1}\left(\mathbf{c}_{k-1} + \check{\mathbf{P}}_{k-1}^{-1}\mathbf{e}_{v,k-1} + \mathbf{G}_{k-1}^\top \mathbf{R}_{k-1}^{\prime -1}\mathbf{e}_{y,k-1}\right)$$

- **선형화점 고정(Linearization-Point Locking)과 First-Estimates Jacobian (FEJ)**:
  - 위 식에서 $\check{\mathbf{P}}_k^{-1}$과 $\mathbf{c}_k$는 이미 윈도우를 떠난 $\mathbf{x}_{k-1}$에 의존하므로, 새 윈도우를 반복 최적화할 때 **상수로 고정(Lock-in)**해야 한다.
  - 만약 새 윈도우에서 $\mathbf{x}_k$가 갱신될 때 주변화 사전 항(Marginalization Prior)과 남은 팩터들이 서로 다른 선형화점을 사용하면, SLAM/VIO에서 원래 관측 불가능한 전역 위치·요(Yaw) 자유도에 **가짜 정보(Spurious Information)**가 유입되어 필터가 과신(Overconfident)해진다. 이를 막기 위해 주변화된 변수와 연결된 자코비안을 최초 추정 시점의 선형화점에 고정하는 기법이 **FEJ (First-Estimates Jacobian)**이다!
- **연속시간 확장 (Sec. 4.4 요약)**: 비선형 연속시간 SDE $\dot{\mathbf{x}}(t) = \mathbf{f}(\mathbf{x}(t), \mathbf{v}(t), \mathbf{w}(t), t)$도 전체 궤적 $\mathbf{x}_{\text{op}}(t)$ 주변에서 LTV 시스템으로 선형화한 뒤, Ch. 3의 희소 GP 회귀와 반복 Gauss-Newton을 결합하여 $O(K)$ 배치 추정 및 $O(1)$ 임의 시각 보간이 가능하다.

---

### 4.8 주요 비선형 추정 기법 비교 요약

| 기법 | 추정 목표 | 사후 분포 표현 | 자코비안 필요 | 계산 복잡도 | 핵심 장단점 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EKF** | 근사 (비명확) | 단일 가우시안 | 필요 ($\mathbf{F}, \mathbf{G}$) | $O(N^3)$ / 스텝 | 초고속·단순; 강비선형 시 발산 및 불일치 |
| **IEKF** | 1-스텝 MAP Mode | 단일 가우시안 | 필요 (반복 평가) | $O(I \cdot N^3)$ / 스텝 | 1-스텝 GN과 항등; 과거 선형화점 고정 |
| **SPKF / UKF** | 근사 Posterior Mean | 단일 가우시안 | 불필요 ($2L+1$ 점) | $O(L^3)$ / 스텝 | 2차/3차 모멘트 정합; 구현 간결 |
| **ISPKF** | 통계적 선형화 Mean | 단일 가우시안 | 불필요 | $O(I \cdot L^3)$ / 스텝 | MAP 편향 감소; 여전히 단일 가우시안 한계 |
| **Particle Filter** | Full Bayesian PDF | $M$개 입자 집합 | 불필요 | $O(M)$ / 스텝 | 다봉·비가우시안 처리; 고차원 시 차원의 저주 |
| **SWF** | 윈도우 MAP Mode | 윈도우 가우시안 | 필요 | $O(W \cdot N^3)$ / 스텝 | 온라인 $O(1)$ + 다중 스텝 재선형화; FEJ 주의 |
| **Batch GN / LM** | 전역 궤적 MAP Mode | 전체 궤적 가우시안 | 필요 | $O(I \cdot K N^3)$ | 최고 정확도(블록 삼중대각); 오프라인/비상수 시간 |

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 EKF는 한 번만 계산하면 MAP도 아니고 사후 평균도 아닌 어정쩡한 지점에 멈추는가?**
> - *생각해볼 점*: IEKF의 갱신식 $\hat{\mathbf{x}}_k = \check{\mathbf{x}}_k + \mathbf{K}_k(\mathbf{y}_k - \mathbf{y}_{\text{op},k} - \mathbf{G}_k(\check{\mathbf{x}}_k - \mathbf{x}_{\text{op},k}))$에서 1회차($\mathbf{x}_{\text{op},k} = \check{\mathbf{x}}_k$)가 정확히 EKF이다. 그렇다면 EKF가 도대체 무엇을 최소화한 해인지 생각해 보자.
> - *핵심 힌트 및 해설*: EKF는 원래 MAP 목적함수 $J(\mathbf{x}_k)$가 아니라, 사전 평균 $\check{\mathbf{x}}_k$에서 단 한 번 선형화한 대리 이차 함수 $\tilde{J}_{\check{\mathbf{x}}_k}(\mathbf{x}_k)$의 정확한 최솟값을 구한다. 비선형성이 강하거나 혁신(Innovation) $\mathbf{y}_k - \mathbf{g}(\check{\mathbf{x}}_k, \mathbf{0})$이 크면, 대리 이차 함수의 최솟값이 실제 $J(\mathbf{x}_k)$의 최솟값($\nabla J = 0$)과 크게 어긋나며, 심지어 $J(\hat{\mathbf{x}}_{\text{ekf}}) > J(\check{\mathbf{x}}_k)$가 되어 비용이 오히려 증가할 수도 있다! IEKF는 동작점을 갱신해 $\nabla J(\hat{\mathbf{x}}_k) = \mathbf{0}$에 도달할 때까지 반복함으로써 이 괴리를 제거한다.

> **고민 2. Gauss-Newton의 근사 헤시안 $\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H}$에서 생략된 2차 잔차 항은 언제 문제를 일으키는가?**
> - *생각해볼 점*: 정확한 Newton 헤시안 $\nabla^2 J = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H} + \sum_i [\mathbf{W}^{-1}\mathbf{e}]_i \nabla^2 e_i$에서 두 번째 항이 무시할 수 없을 만큼 커지는 물리적 상황은 무엇인가?
> - *핵심 힌트 및 해설*: 두 가지 조건이 동시에 겹칠 때이다: (1) 관측 모델의 곡률 $\nabla^2 e_i$가 크고, (2) 최적해에서도 잔차 $\mathbf{e}(\mathbf{x}^\star)$가 크다(예: 강한 측정 잡음, 모델 불일치, 혹은 아웃라이어 존재). 이 경우 Gauss-Newton은 2차 수렴을 잃고 느린 선형 수렴을 하거나 진동할 수 있으며, 더 심각하게는 $\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H}$의 역행렬로 근사한 사후 공분산 $\hat{\mathbf{P}}$가 실제 사후 분포의 곡률(Laplace 공분산 $(\nabla^2 J)^{-1}$)과 달라져 필터 일관성이 깨질 수 있다.

> **고민 3. 시그마포인트 변환에서 $L = 6$ (3D 포즈)일 때 $\kappa = 3 - L = -3$을 그대로 쓰면 어떤 수학적 재앙이 발생할 수 있는가?**
> - *생각해볼 점*: 가중치 공식 $\alpha_0 = \frac{\kappa}{L+\kappa}$과 공분산 계산식 $\boldsymbol{\Sigma}_{yy} = \sum_{i=0}^{2L}\alpha_i(\mathbf{y}_i - \boldsymbol{\mu}_y)(\mathbf{y}_i - \boldsymbol{\mu}_y)^\top$에 $L=6, \kappa=-3$을 대입해 보자.
> - *핵심 힌트 및 해설*: $\alpha_0 = \frac{-3}{6-3} = -1 < 0$이 된다! 공분산 합에 음수 가중치 $\alpha_0 < 0$이 포함되면, 비선형 함수 $\mathbf{g}(\cdot)$의 곡률이 클 때 결과 행렬 $\boldsymbol{\Sigma}_{yy}$가 양의 정부호성(Positive Definiteness)을 잃어 **음의 고유값**을 가질 수 있고, 다음 스텝의 Cholesky 분해 $\mathbf{L}\mathbf{L}^\top = \mathbf{P}$가 즉시 크래시(NaN)한다. 이 때문에 Barfoot은 $\kappa \ge 0$ (예: $\kappa = 0$ 또는 $\kappa = 2$)을 권장하거나, 평균과 공분산 가중치를 분리하는 Scaled UT(Merwe) 또는 Ch. 6의 Gauss-Hermite 구적법을 사용한다.

> **고민 4. IEKF는 "윈도우 크기 $W = 1$인 SWF"와 정확히 같은가?**
> - *생각해볼 점*: Barfoot Sec. 4.3.4 마지막 문단의 지적을 수식으로 검증해 보자. IEKF와 $W=1$ SWF는 어떤 항을 반복 갱신하는가?
> - *핵심 힌트 및 해설*: 완전히 같지는 않다! 표준 IEKF는 **예측 단계의 모션 선형화($\mathbf{F}_{k-1}$)는 고정한 채 보정 단계의 관측 모델($\mathbf{G}_k$)만** 반복 재선형화한다. 반면 SWF는 윈도우 크기 $W \ge 2$일 때 윈도우 내부의 **모션 모델($\mathbf{F}$)과 관측 모델($\mathbf{G}$)을 모두 함께** 재선형화한다. 즉, 로봇의 회전각 추정이 나쁜 상태에서 오도메트리 예측이 크게 틀어졌을 때, IEKF는 이미 굳어진 예측 평균 $\check{\mathbf{x}}_k$를 되돌릴 수 없지만, SWF는 윈도우 내 이전 시각의 회전각 $\mathbf{x}_{k-1}$까지 수정하며 모션 예측 자체를 교정할 수 있다.

> **고민 5. SWF에서 슈어 보완 주변화를 수행할 때, 왜 블록 삼중대각 희소성(Block-Tridiagonal Sparsity)이 깨지지 않고 유지되는가? 만약 SLAM에서 랜드마크를 주변화한다면 어떻게 될까?**
> - *생각해볼 점*: 식 (4.7.1)에서 $\mathbf{A}_{00}$이 연결된 블록을 확인하고, $\mathbf{A}_{10}\mathbf{A}_{00}^{-1}\mathbf{A}_{10}^\top$이 어느 위치에 더해지는지 보자.
> - *핵심 힌트 및 해설*: 1차원 시계열(마르코프 체인)에서는 가장 오래된 상태 $\mathbf{x}_0$이 오직 바로 다음 상태 $\mathbf{x}_1$하고만 모션 팩터($\mathbf{A}_{10}$)로 연결되어 있다. 따라서 $\mathbf{x}_0$을 슈어 보완으로 소거해도 채움(Fill-in)이 오직 $\mathbf{A}_{11}$ 블록 내부에서만 발생하여 블록 삼중대각 구조가 완벽히 유지된다! 반면 Visual SLAM/VIO에서 오래된 포즈 $\mathbf{x}_0$이 윈도우 안의 여러 랜드마크 $\mathbf{l}_1, \dots, \mathbf{l}_m$을 동시에 관측했다면, $\mathbf{x}_0$을 주변화할 때 그 랜드마크들 사이에 조밀한(Dense) 연결(Fill-in)이 생기므로, VIO에서는 보통 랜드마크를 먼저 주변화하거나 키프레임 기반 희소화(Marginalization Sparsification)를 적용한다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 5 (비이상성 처리)**: 본 챕터의 Gauss-Newton과 EKF/IEKF는 모두 잡음이 가우시안이고 아웃라이어·바이어스가 없다는 이상적 가정에 서 있다. Ch. 5에서는 이를 NEES/NIS 일관성 검증, 바이어스 상태 증강, RANSAC, 그리고 IRLS 기반 M-Estimation으로 실전 강인화한다.
- **Ch. 6 (변분 추론, 2ed 신설)**: 본 챕터에서 드러난 근본 딜레마 — *Gauss-Newton/IEKF는 MAP 최빈값을 찾아 편향이 생기고, ISPKF는 사전 공분산 기반이라 근사적이며, 배치로 확장하기 어렵다* — 를 KL 발산 최소화와 정확 희소 변분 추론(ESGVI)으로 단숨에 해결한다.
- **Ch. 7–11 (매니폴드/리 군 상태추정) 및 현대 SLAM/VIO**: 본 챕터의 IEKF, Gauss-Newton, LM, SWF는 유클리드 공간 $\mathbb{R}^N$에서 유도되었지만, $SO(3)/SE(3)$ 리 대수 섭동 $\delta\boldsymbol{\xi}$을 도입하면 FAST-LIO2(`paper-2022-xu-fast-lio2`의 매니폴드 IEKF), VINS-Mono/OKVIS(SWF + FEJ), GTSAM/g2o(희소 배치 LM)로 직결된다.

## 7. 핵심 정리 체크리스트
- [ ] 스테레오 카메라 예시($y = fb/x + n$)에서 Full Bayesian 사후 평균 $\bar{x}$과 MAP 최빈값 $\hat{x}_{\text{map}}$이 왜, 어느 방향으로 벌어지는지 설명할 수 있다.
- [ ] 1-스텝 MAP 목적함수에 Gauss-Newton과 SMW 항등식을 적용하여 IEKF 갱신식과 정확히 일치함을 직접 유도할 수 있다.
- [ ] $2L+1$ 시그마포인트가 입력 평균·공분산을 정확히 복원함을 증명하고, $y=x^2$에서 EKF 선형화와 SP 변환의 차이를 손으로 계산할 수 있다.
- [ ] Gauss-Newton 정규 방정식 $(\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{H})\delta\mathbf{x}^\star = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{e}$가 정확한 Newton법에서 어떤 항을 생략했는지, 그리고 LM 감쇠 $\lambda \mathbf{D}$가 어떤 역할을 하는지 설명할 수 있다.
- [ ] SWF에서 가장 오래된 상태 $\mathbf{x}_0$을 단순 삭제하지 않고 슈어 보완($\mathbf{A}_{11} - \mathbf{A}_{10}\mathbf{A}_{00}^{-1}\mathbf{A}_{10}^\top$)으로 주변화해야 하는 이유와 선형화점 고정(FEJ)의 필요성을 설명할 수 있다.
