---
id: "book-state-estimation-ch05"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 5"
title: "Ch. 5 비이상성 처리 (Handling Nonidealities: NEES/NIS 일관성 · 바이어스 추정 · 데이터 연관 · RANSAC · M-Estimation · 공분산 추정)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["NEES", "NIS", "Consistency", "Bias Estimation", "Observability", "Data Association", "RANSAC", "M-Estimation", "IRLS", "Huber", "Cauchy", "Covariance Estimation", "Inverse-Wishart"]
summary: "실제 로봇 시스템에서 가우시안·무편향·알려진 대응 가정이 깨질 때 발생하는 비이상성을 NEES/NIS 일관성 검정, 상태 증강 바이어스 추정 및 가관측성 분석, 마할라노비스 게이팅, RANSAC 반복 횟수 유도, IRLS 기반 M-Estimation, 그리고 역위샤트(Inverse-Wishart) MAP 공분산 추정(Cauchy 손실과의 동치성 포함)으로 정식화한다."
relations:
  - target: "book-state-estimation-ch04"
    type: "builds_on"
    label: "실전 비이상성 강인화"
---

## 1. 챕터 핵심 요약
> Ch. 3–4의 모든 추정기(KF, EKF, UKF, Gauss-Newton)는 "잡음은 평균 0의 알려진 가우시안이고, 센서 데이터와 랜드마크의 대응 관계가 완벽하며, 아웃라이어(Outlier)가 없다"는 이상적 가정을 깔고 있다. 실제 로봇 현장에서는 IMU 바이어스 드리프트, 휠 슬립, 동적 물체·오매칭으로 인한 거대한 아웃라이어, 그리고 잘못 튜닝된 노이즈 공분산이 추정기를 순식간에 발산시킨다. Barfoot Ch. 5(2판에서 성능 평가·공분산 추정이 대폭 신설됨)는 **일관성 진단(NEES/NIS)** → **바이어스 상태 증강 및 가관측성 판별** → **데이터 연관 및 RANSAC 전처리** → **IRLS 기반 M-Estimation 강인 최적화** → **적응형·MAP 공분산 추정**으로 이어지는 실전 강인 상태추정의 수학적 방어 체계를 완결한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="상태추정 비이상성 방어 파이프라인 블록다이어그램">
    <defs>
      <marker id="arrow5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
    </defs>

    <!-- Nonidealities Input -->
    <rect x="16" y="34" width="155" height="200" rx="10" fill="#fef2f2" stroke="#ef4444" stroke-width="1.8"/>
    <text x="93" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#b91c1c">Real-World</text>
    <text x="93" y="74" text-anchor="middle" font-size="12.5" font-weight="700" fill="#b91c1c">Nonidealities</text>
    <text x="93" y="102" text-anchor="middle" font-size="10.5" fill="#7f1d1d">• Sensor / Input Bias</text>
    <text x="93" y="128" text-anchor="middle" font-size="10.5" fill="#7f1d1d">• Unknown Corresp.</text>
    <text x="93" y="154" text-anchor="middle" font-size="10.5" fill="#7f1d1d">• Heavy Outliers</text>
    <text x="93" y="180" text-anchor="middle" font-size="10.5" fill="#7f1d1d">• Unknown Q, R Cov.</text>
    <text x="93" y="206" text-anchor="middle" font-size="10.5" fill="#7f1d1d">• Overconfidence</text>

    <!-- Stage 1: Front-end Gating & RANSAC -->
    <rect x="200" y="34" width="190" height="92" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="1.8"/>
    <text x="295" y="56" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c">Front-End Screening</text>
    <text x="295" y="76" text-anchor="middle" font-size="10.5" fill="#7c2d12">Mahalanobis Gate (χ²)</text>
    <text x="295" y="94" text-anchor="middle" font-size="10.5" fill="#7c2d12">Data Association (NN/JCBB)</text>
    <text x="295" y="112" text-anchor="middle" font-size="10.5" fill="#7c2d12">RANSAC: N = ln(1-p)/ln(1-w^s)</text>

    <!-- Stage 2: Augmented State Model -->
    <rect x="200" y="142" width="190" height="92" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="295" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8">Bias State Augmentation</text>
    <text x="295" y="184" text-anchor="middle" font-size="10.5" fill="#1e3a8a">x'_k = [x_k^T, b_k^T]^T</text>
    <text x="295" y="202" text-anchor="middle" font-size="10.5" fill="#1e3a8a">Observability Rank Check</text>
    <text x="295" y="220" text-anchor="middle" font-size="10.5" fill="#1e3a8a">rank(O) = dim(x')?</text>

    <!-- Stage 3: Robust Back-End Estimation -->
    <rect x="422" y="34" width="218" height="200" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="1.8"/>
    <text x="531" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#047857">Robust Back-End Estimator</text>

    <rect x="436" y="72" width="190" height="68" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="531" y="90" text-anchor="middle" font-size="11.5" font-weight="600" fill="#064e3b">M-Estimation (IRLS)</text>
    <text x="531" y="108" text-anchor="middle" font-size="10" fill="#334155">min Σ ρ(u_i) → w(u) = ψ(u)/u</text>
    <text x="531" y="124" text-anchor="middle" font-size="10" fill="#334155">Huber · Cauchy · Geman-McClure</text>

    <rect x="436" y="152" width="190" height="68" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="531" y="170" text-anchor="middle" font-size="11.5" font-weight="600" fill="#064e3b">Covariance Estimation</text>
    <text x="531" y="188" text-anchor="middle" font-size="10" fill="#334155">Supervised · Adaptive Innovation</text>
    <text x="531" y="204" text-anchor="middle" font-size="10" fill="#334155">Inverse-Wishart MAP ≡ Cauchy!</text>

    <!-- Stage 4: Consistency Diagnostics -->
    <rect x="672" y="34" width="190" height="200" rx="10" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="1.8"/>
    <text x="767" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#6d28d9">Consistency Audit</text>
    <text x="767" y="76" text-anchor="middle" font-size="10.5" fill="#4c1d95">(2ed New Framework)</text>

    <rect x="686" y="90" width="162" height="58" rx="6" fill="#ffffff" stroke="#c4b5fd" stroke-width="1.2"/>
    <text x="767" y="108" text-anchor="middle" font-size="11" font-weight="600" fill="#4c1d95">NEES (With GT)</text>
    <text x="767" y="125" text-anchor="middle" font-size="10" fill="#334155">ε = e^T P̂^{-1} e ~ χ²_N</text>
    <text x="767" y="140" text-anchor="middle" font-size="9.5" fill="#64748b">Unbiased &amp; E[ee^T] ≤ P̂</text>

    <rect x="686" y="160" width="162" height="58" rx="6" fill="#ffffff" stroke="#c4b5fd" stroke-width="1.2"/>
    <text x="767" y="178" text-anchor="middle" font-size="11" font-weight="600" fill="#4c1d95">NIS (Online, No GT)</text>
    <text x="767" y="195" text-anchor="middle" font-size="10" fill="#334155">ν = e_y^T S^{-1} e_y ~ χ²_M</text>
    <text x="767" y="210" text-anchor="middle" font-size="9.5" fill="#64748b">Detect Filter Divergence</text>

    <!-- Feedback Loop Bar -->
    <path d="M 767 234 L 767 284 L 295 284 L 295 238" fill="none" stroke="#6d28d9" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#arrow5)"/>
    <text x="531" y="276" text-anchor="middle" font-size="10.5" font-weight="600" fill="#5b21b6">Feedback: Retune Q, R / Trigger Outlier Gate / Switch Robust Kernel</text>

    <!-- Forward Arrows -->
    <line x1="171" y1="80" x2="198" y2="80" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow5)"/>
    <line x1="171" y1="188" x2="198" y2="188" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow5)"/>
    <line x1="390" y1="80" x2="420" y2="80" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow5)"/>
    <line x1="390" y1="188" x2="420" y2="188" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow5)"/>
    <line x1="640" y1="134" x2="670" y2="134" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow5)"/>
  </svg>
  <p class="diagram-caption">그림 1. Barfoot Ch. 5 비이상성 방어 체계: 전처리 게이팅/RANSAC, 바이어스 상태 증강, M-Estimation(IRLS)·공분산 추정, 그리고 NEES/NIS 일관성 감사 루프</p>
</div>

## 3. 개념적 동기 및 물리적 직관
강인한 추정기를 설계하기 전, 먼저 *"추정기가 잘 작동하고 있다는 것은 수학적으로 무엇을 뜻하는가?"*를 정의해야 한다. 단순히 평균 오차(RMSE)만 작다고 좋은 추정기가 아니다. 로봇 제어기나 경로계획기는 추정기 출력 $\hat{\mathbf{x}}$뿐 아니라 **불확실성 공분산 $\hat{\mathbf{P}}$**을 믿고 충돌 회피 마진과 안전 제어를 결정하기 때문이다. 만약 실제 오차는 큰데 추정기가 $\hat{\mathbf{P}}$를 지나치게 작게 보고(**과신, Overconfident**)한다면 로봇은 치명적 충돌로 이어진다.

| 기호 | 차원 | 물리적·통계적 의미 |
| :--- | :--- | :--- |
| $\mathbf{e}_k = \hat{\mathbf{x}}_k - \mathbf{x}_k$ | $\mathbb{R}^N$ | 시각 $k$의 상태 추정 오차 (Ground Truth 필요) |
| $\tilde{\mathbf{y}}_k = \mathbf{y}_k - \check{\mathbf{y}}_k$ | $\mathbb{R}^{M_y}$ | 혁신(Innovation) 또는 측정 잔차 (Ground Truth 불필요) |
| $\mathbf{S}_k = \mathbf{C}_k\check{\mathbf{P}}_k\mathbf{C}_k^\top + \mathbf{R}_k$ | $\mathbb{R}^{M_y \times M_y}$ | 혁신 공분산(Innovation Covariance) |
| $\epsilon_k, \nu_k$ | $\mathbb{R}_{\ge 0}$ | NEES (정규화 추정 오차 제곱) 및 NIS (정규화 혁신 제곱) |
| $\mathbf{b}_v, \mathbf{b}_y$ | $\mathbb{R}^N, \mathbb{R}^{M_y}$ | 미모델링된 입력 바이어스 및 측정 바이어스 |
| $\mathcal{O}$ | $\mathbb{R}^{K M_y \times N'}$ | 선형 시스템의 가관측성 행렬(Observability Matrix) |
| $\rho(u), \psi(u), w(u)$ | $\mathbb{R} \to \mathbb{R}$ | M-Estimator 손실 함수, 영향 함수($\rho'$), IRLS 가중치 함수($\psi(u)/u$) |
| $\mathcal{W}^{-1}(\boldsymbol{\Psi}, \nu)$ | $\mathbb{S}_{++}^{D}$ | 공분산 행렬의 켤레 사전 분포인 역위샤트(Inverse-Wishart) 분포 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 추정기 성능 및 일관성 검정 (Estimator Performance: NEES & NIS, 2ed New)

#### 4.1.1 무편향성(Unbiasedness)과 일관성(Consistency)의 엄밀한 정의
추정기 출력 $(\hat{\mathbf{x}}, \hat{\mathbf{P}})$와 참 상태 $\mathbf{x}$ 사이의 추정 오차 $\mathbf{e} = \hat{\mathbf{x}} - \mathbf{x} \in \mathbb{R}^N$에 대해 두 가지 핵심 통계 기준을 정의한다.

1. **무편향성 (Unbiasedness)**:

$$\mathbb{E}[\mathbf{e}] = \mathbb{E}[\hat{\mathbf{x}} - \mathbf{x}] = \mathbf{0}$$

2. **일관성 (Consistency / Exact Covariance Matching)**: 추정기가 보고하는 공분산 $\hat{\mathbf{P}}$가 실제 오차의 2차 모멘트와 일치해야 한다.

$$\mathbb{E}[\mathbf{e}\mathbf{e}^\top] = \hat{\mathbf{P}}$$

실제 비선형 시스템에서는 완벽한 등호 달성이 어려우므로, Barfoot(2024)은 안전 공학적 관점에서 **보수적(Conservative) 일관성** 조건을 강조한다.

$$\hat{\mathbf{P}} - \mathbb{E}[\mathbf{e}\mathbf{e}^\top] \succeq \mathbf{0} \quad (\text{양의 준정부호, PSD})$$

- **과신 (Overconfident / Optimistic)**: $\hat{\mathbf{P}} \prec \mathbb{E}[\mathbf{e}\mathbf{e}^\top]$ — 실제 오차보다 공분산을 작게 보고함. 새 센서 측정치를 무시하게 되어 필터 발산(Filter Divergence)의 주원인이 된다.
- **과소신 (Underconfident / Pessimistic)**: $\hat{\mathbf{P}} \succ \mathbb{E}[\mathbf{e}\mathbf{e}^\top]$ — 안전하지만 지나치게 보수적이면 제어 성능과 센서 융합 효율이 저하된다.

#### 4.1.2 NEES (Normalized Estimation Error Squared) 검정
오차가 $\mathbf{e}_k \sim \mathcal{N}(\mathbf{0}, \hat{\mathbf{P}}_k)$를 따른다고 가정(귀무가설 $H_0$)할 때, 백색화 벡터 $\mathbf{z}_k = \hat{\mathbf{P}}_k^{-1/2}\mathbf{e}_k \sim \mathcal{N}(\mathbf{0}, \mathbf{1}_N)$의 제곱 노름을 **NEES**라 정의한다.

$$\epsilon_k = \mathbf{e}_k^\top \hat{\mathbf{P}}_k^{-1}\mathbf{e}_k = \mathbf{z}_k^\top \mathbf{z}_k = \sum_{j=1}^N z_{k,j}^2 \sim \chi^2_N$$

자유도 $N$인 카이제곱($\chi^2_N$) 분포의 성질로부터 기댓값과 분산이 즉시 나온다.

$$\mathbb{E}[\epsilon_k] = N, \qquad \operatorname{Var}(\epsilon_k) = 2N$$

- **평균 NEES (ANEES)**: $M$회의 독립 몬테카를로 시뮬레이션(실행 $m = 1, \dots, M$)에 대해 평균을 취하면:

$$\bar{\epsilon}_k = \frac{1}{M}\sum_{m=1}^M \epsilon_{k,m}, \qquad M\bar{\epsilon}_k \sim \chi^2_{MN}$$

  신뢰수준 $1-\alpha$ (예: 95%, $\alpha = 0.05$)에 대해 양측 신뢰구간 $[r_1, r_2]$를 $\frac{1}{M}\chi^2_{MN}(\alpha/2) \le \bar{\epsilon}_k \le \frac{1}{M}\chi^2_{MN}(1-\alpha/2)$로 설정한다. (차원 정규화 형태인 $\bar{\epsilon}_k / N$은 이상적일 때 **1** 주변에 머문다.)
  - $\bar{\epsilon}_k / N > 1$ (상한 초과): **과신(Overconfident)** 또는 바이어스 존재!
  - $\bar{\epsilon}_k / N < 1$ (하한 미달): **보수적/과소신(Underconfident)** (잡음 공분산 과대 설정).

#### 4.1.3 NIS (Normalized Innovation Squared) 검정 — Ground Truth 없는 온라인 진단
실제 로봇 운용 중에는 참 상태 $\mathbf{x}_k$를 알 수 없어 NEES를 계산할 수 없다. 대신 매 시각 관측 혁신(Innovation) $\mathbf{e}_{y,k} = \mathbf{y}_k - \check{\mathbf{y}}_k = \mathbf{y}_k - \mathbf{g}(\check{\mathbf{x}}_k, \mathbf{0}) \in \mathbb{R}^{M_y}$과 예측 혁신 공분산 $\mathbf{S}_k = \mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}'_k$을 이용해 **NIS**를 정의한다.

$$\nu_k = \mathbf{e}_{y,k}^\top \mathbf{S}_k^{-1}\mathbf{e}_{y,k} \sim \chi^2_{M_y}, \qquad \mathbb{E}[\nu_k] = M_y$$

- **핵심 활용**: 필터가 일관적이고 모델이 정확하다면 혁신 시퀀스 $\{\mathbf{e}_{y,k}\}$는 시간적으로 무상관(White)이며 $\nu_k \sim \chi^2_{M_y}$를 따른다. 따라서 온라인으로 시간 평균 NIS $\bar{\nu} = \frac{1}{K}\sum_{k=1}^K \nu_k$를 감시하면, 참값 없이도 (i) 개별 아웃라이어 탐지(단일 $\nu_k$ 급등), (ii) $\mathbf{Q}, \mathbf{R}$ 튜닝 오류 및 필터 발산(지속적 $\bar{\nu} > M_y$)을 실시간 진단할 수 있다.

---

### 4.2 바이어스 추정 (Bias Estimation)과 가관측성 분석

#### 4.2.1 미모델링된 바이어스가 칼만 필터 오차 평균을 오염시키는 메커니즘
실제 선형 시스템에 알려지지 않은 상수 입력 바이어스 $\mathbf{b}_v$와 측정 바이어스 $\mathbf{b}_y$가 존재한다고 하자.

$$\mathbf{x}_k = \mathbf{A}_{k-1}\mathbf{x}_{k-1} + \mathbf{v}_k + \mathbf{b}_v + \mathbf{w}_k, \qquad \mathbf{y}_k = \mathbf{C}_k\mathbf{x}_k + \mathbf{b}_y + \mathbf{n}_k$$

그러나 표준 칼만 필터는 바이어스를 모른 채 $\check{\mathbf{x}}_k = \mathbf{A}_{k-1}\hat{\mathbf{x}}_{k-1} + \mathbf{v}_k$, $\hat{\mathbf{x}}_k = \check{\mathbf{x}}_k + \mathbf{K}_k(\mathbf{y}_k - \mathbf{C}_k\check{\mathbf{x}}_k)$를 수행한다. 이제 추정 오차 $\hat{\mathbf{e}}_k = \hat{\mathbf{x}}_k - \mathbf{x}_k$를 단계별로 전개해 보자.

먼저 예측 오차 $\check{\mathbf{e}}_k = \check{\mathbf{x}}_k - \mathbf{x}_k$는:

$$\check{\mathbf{e}}_k = \mathbf{A}_{k-1}(\hat{\mathbf{x}}_{k-1} - \mathbf{x}_{k-1}) - \mathbf{b}_v - \mathbf{w}_k = \mathbf{A}_{k-1}\hat{\mathbf{e}}_{k-1} - \mathbf{b}_v - \mathbf{w}_k$$

다음으로 보정 오차 $\hat{\mathbf{e}}_k = \hat{\mathbf{x}}_k - \mathbf{x}_k = \check{\mathbf{e}}_k + \mathbf{K}_k(\mathbf{C}_k\mathbf{x}_k + \mathbf{b}_y + \mathbf{n}_k - \mathbf{C}_k\check{\mathbf{x}}_k)$를 정리하면:

$$\hat{\mathbf{e}}_k = (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\check{\mathbf{e}}_k + \mathbf{K}_k\mathbf{b}_y + \mathbf{K}_k\mathbf{n}_k = (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\mathbf{A}_{k-1}\hat{\mathbf{e}}_{k-1} - (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\mathbf{b}_v + \mathbf{K}_k\mathbf{b}_y - (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\mathbf{w}_k + \mathbf{K}_k\mathbf{n}_k$$

양변에 기댓값을 취하면($\mathbb{E}[\mathbf{w}_k]=\mathbf{0}, \mathbb{E}[\mathbf{n}_k]=\mathbf{0}$):

$$\mathbb{E}[\hat{\mathbf{e}}_k] = (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\mathbf{A}_{k-1}\mathbb{E}[\hat{\mathbf{e}}_{k-1}] - (\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\mathbf{b}_v + \mathbf{K}_k\mathbf{b}_y$$

- **물리적 통찰**:
  - 잡음이 완벽히 평균 0이더라도 미모델링된 바이어스 때문에 추정기는 **정상상태 편향(Steady-State Bias)**을 갖게 된다.
  - 칼만 게인 $\mathbf{K}_k$를 키우면(센서를 더 신뢰하면) 입력 바이어스 항 $-(\mathbf{1}-\mathbf{K}_k\mathbf{C}_k)\mathbf{b}_v$는 줄어들지만, 측정 바이어스 항 $+\mathbf{K}_k\mathbf{b}_y$는 그대로 추정 오차로 유입되는 트레이드오프가 발생한다.

#### 4.2.2 상태 증강 (State Augmentation)과 가관측성(Observability) 검증
미지의 바이어스를 온라인으로 함께 추정하는 표준 해법은 바이어스를 상태 벡터에 편입하는 **상태 증강(State Augmentation)**이다. 예를 들어 입력 바이어스 $\mathbf{b}_{v,k}$가 랜덤 워크(Random Walk) $\mathbf{b}_{v,k} = \mathbf{b}_{v,k-1} + \mathbf{w}_{b,k}$ ($\mathbf{w}_{b,k} \sim \mathcal{N}(\mathbf{0}, \mathbf{Q}_b)$)로 천천히 변한다고 모델링하면 증강 상태 $\mathbf{x}'_k = [\mathbf{x}_k^\top, \mathbf{b}_{v,k}^\top]^\top$의 선형 모델은 다음과 같다.

$$\underbrace{\begin{bmatrix} \mathbf{x}_k \\ \mathbf{b}_{v,k} \end{bmatrix}}_{\mathbf{x}'_k} = \underbrace{\begin{bmatrix} \mathbf{A}_{k-1} & \mathbf{1} \\ \mathbf{0} & \mathbf{1} \end{bmatrix}}_{\mathbf{A}'_{k-1}} \begin{bmatrix} \mathbf{x}_{k-1} \\ \mathbf{b}_{v,k-1} \end{bmatrix} + \begin{bmatrix} \mathbf{v}_k \\ \mathbf{0} \end{bmatrix} + \begin{bmatrix} \mathbf{w}_k \\ \mathbf{w}_{b,k} \end{bmatrix}, \qquad \mathbf{y}_k = \underbrace{\begin{bmatrix} \mathbf{C}_k & \mathbf{0} \end{bmatrix}}_{\mathbf{C}'_k} \begin{bmatrix} \mathbf{x}_k \\ \mathbf{b}_{v,k} \end{bmatrix} + \mathbf{n}_k$$

그런데 **증강한 바이어스가 실제로 추정 가능한가?** 이는 시불변(LTI) 시스템의 **가관측성 행렬(Observability Matrix)** $\mathcal{O} = [\mathbf{C}^{\prime\top}, (\mathbf{C}'\mathbf{A}')^\top, \dots, (\mathbf{C}'\mathbf{A}^{\prime N'-1})^\top]^\top$의 랭크(Rank)로 판별된다! Barfoot의 1D 이동 로봇($x_k = x_{k-1} + v_k + w_k$, 위치 관측 $y_k = x_k + n_k$)에서 두 경우를 직접 비교해 보자.

1. **Case A — 입력 바이어스 $b_v$ (예: 휠 오도메트리 바이어스)**:
   $\mathbf{A}' = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $\mathbf{C}' = \begin{bmatrix} 1 & 0 \end{bmatrix}$이므로,

$$\mathcal{O}_v = \begin{bmatrix} \mathbf{C}' \\ \mathbf{C}'\mathbf{A}' \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \implies \det(\mathcal{O}_v) = 1 \neq 0 \implies \operatorname{rank}(\mathcal{O}_v) = 2 \quad (\text{완전 가관측!})$$

   - *직관*: 연속된 두 위치 측정의 차분 $y_k - y_{k-1} \approx x_k - x_{k-1} = v_k + b_v$로부터 $b_v$를 유일하게 분리해낼 수 있다.

2. **Case B — 상수 측정 바이어스 $b_y$ (예: 거리계 영점 오차)**:
   $x_k = x_{k-1} + v_k + w_k$, $y_k = x_k + b_y + n_k$이므로 $\mathbf{A}' = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$, $\mathbf{C}' = \begin{bmatrix} 1 & 1 \end{bmatrix}$이다.

$$\mathcal{O}_y = \begin{bmatrix} \mathbf{C}' \\ \mathbf{C}'\mathbf{A}' \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \implies \det(\mathcal{O}_y) = 0 \implies \operatorname{rank}(\mathcal{O}_y) = 1 < 2 \quad (\text{비가관측!})$$

   - *직관*: 상태와 바이어스를 $(x_k + c, b_y - c)$로 동시에 평행이동해도 모든 시각의 관측치 $y_k = (x_k+c) + (b_y-c) + n_k$가 완벽히 동일하다! 따라서 상수 측정 바이어스는 **초기 위치에 대한 정확한 사전 정보($\check{x}_0, \check{P}_0$)**가 있거나, **다른 무편향 센서(또는 비선형 기하 제약)**가 추가되지 않는 한 관측 데이터만으로는 절대 분리 추정할 수 없다.

---

### 4.3 데이터 연관 (Data Association)과 마할라노비스 게이팅
로봇이 여러 랜드마크 중 어떤 특징점을 관측했는지 모를 때(**미지 대응, Unknown Correspondences**), 외부 데이터 연관(시각 기술자 매칭 등)과 내부 데이터 연관(추정기 예측 기반 매칭)을 조합한다.

- **마할라노비스 거리 검증 게이트 (Mahalanobis Validation Gate)**:
  예측 상태 $\check{\mathbf{x}}_k$로부터 후보 랜드마크 $j$의 예측 관측치 $\check{\mathbf{y}}_{k,j}$와 혁신 공분산 $\mathbf{S}_{k,j} = \mathbf{G}_{k,j}\check{\mathbf{P}}_k\mathbf{G}_{k,j}^\top + \mathbf{R}_k$를 계산한다. 실제 관측 $\mathbf{y}_k$와의 마할라노비스 제곱 거리가 카이제곱 임계값보다 작을 때만 후보로 수락한다.

$$d_{M}^2(k, j) = \left(\mathbf{y}_k - \check{\mathbf{y}}_{k,j}\right)^\top \mathbf{S}_{k,j}^{-1}\left(\mathbf{y}_k - \check{\mathbf{y}}_{k,j}\right) < \chi^2_{M_y, \, 1-\alpha}$$

  이는 앞서 유도한 **NIS 통계량**과 수식적으로 완전히 동일하다!
- **단일 매칭 vs 결합 매칭**: 게이트를 통과한 후보 중 $d_M^2$가 가장 작은 랜드마크를 고르는 **최근접 이웃(Nearest Neighbor, NN)**은 빠르지만, 로봇 포즈 불확실성이 커서 여러 랜드마크의 게이트가 겹치면 개별적으로 가장 가까워 보이는 조합이 기하학적으로 모순될 수 있다. 이 경우 여러 관측치의 상호 기하 일관성을 동시에 검사하는 **JCBB (Joint Compatibility Branch and Bound)**나 **RANSAC**이 필수적이다.

---

### 4.4 아웃라이어 제거: RANSAC과 M-Estimation (IRLS)

#### 4.4.1 RANSAC (Random Sample Consensus) 반복 횟수 유도
데이터 집합에 전체 비율 $w \in (0, 1]$만큼의 정상 데이터(**인라이어, Inlier**)와 $1-w$ 비율의 심각한 오매칭(**아웃라이어, Outlier**)이 섞여 있을 때, 모델을 결정하는 최소 표본 크기(Minimal Sample Size)를 $s$라 하자(예: 2D 직선 $s=2$, 3D 강체 정합 SVD/P3P $s=3$, Essential Matrix $s=5$ 또는 $8$).

1. 무작위로 $s$개의 표본을 뽑았을 때 **모두 인라이어일 확률** (복원 근사): $P(\text{all inliers}) = w^s$.
2. 단 1회 시도에서 **적어도 1개의 아웃라이어가 포함되어 실패할 확률**: $1 - w^s$.
3. 독립적으로 $N_{\text{iter}}$회 반복했을 때 **모든 시도가 전부 실패할 확률**: $(1 - w^s)^{N_{\text{iter}}}$.
4. 적어도 1회 이상 순수 인라이어 표본을 뽑아 성공할 확률이 목표치 $p$ (예: $p = 0.99$) 이상이 되려면:

$$1 - (1 - w^s)^{N_{\text{iter}}} \ge p \iff (1 - w^s)^{N_{\text{iter}}} \le 1 - p$$

양변에 자연로그를 취한다($\ln(1 - w^s) < 0$이므로 부등호 방향이 뒤집힘에 주의!).

$$N_{\text{iter}} \ge \frac{\ln(1 - p)}{\ln(1 - w^s)}$$

| 성공확률 $p = 0.99$ | $s = 2$ (직선) | $s = 3$ (3D SVD / P3P) | $s = 5$ (5-pt Essential) | $s = 8$ (8-pt Fundamental) |
| :--- | :---: | :---: | :---: | :---: |
| $w = 0.7$ (아웃라이어 30%) | 7회 | 11회 | 26회 | 78회 |
| $w = 0.5$ (아웃라이어 50%) | 17회 | 35회 | 146회 | 1,177회 |
| $w = 0.3$ (아웃라이어 70%) | 49회 | 169회 | 1,893회 | 70,188회 |

- **핵심 통찰**: 필요한 반복 횟수는 $s$에 대해 **지수적으로 폭발**한다($w^{-s}$ 스케일링). 따라서 비전/라이다 프론트엔드에서는 모델의 최소 표본 수 $s$를 줄이는 것(예: IMU로 중력/회전 방향을 고정해 3-pt를 1-pt 또는 2-pt RANSAC으로 축소)이 실시간성의 결정적 열쇠이다.

#### 4.4.2 M-Estimation과 IRLS (Iteratively Reweighted Least Squares) 완전 유도
RANSAC이 아웃라이어를 이진(0/1)으로 쳐내는 전처리라면, **M-Estimation (Maximum-Likelihood-Type Estimation)**은 백엔드 비선형 최적화 내부에서 큰 잔차의 영향력을 연속적으로 줄여주는 강인 손실 함수(Robust Loss / Kernel) 기법이다.

표준 최소제곱의 이차 손실 $\frac{1}{2}u_i^2$ 대신, 꼬리가 완만하게 증가하는 대칭 함수 $\rho(u_i)$를 최소화하자. 여기서 $u_i(\mathbf{x})$는 각 팩터의 백색화 스칼라 오차(또는 마할라노비스 노름 $u_i(\mathbf{x}) = \sqrt{\mathbf{e}_i(\mathbf{x})^\top \mathbf{W}_i^{-1}\mathbf{e}_i(\mathbf{x})}$)이다.

$$J(\mathbf{x}) = \sum_{i=1}^M \rho(u_i(\mathbf{x}))$$

최적성 1차 필요조건 $\frac{\partial J}{\partial \mathbf{x}^\top} = \mathbf{0}$을 연쇄법칙(Chain Rule)으로 전개한다.

$$\frac{\partial J}{\partial \mathbf{x}^\top} = \sum_{i=1}^M \underbrace{\frac{d\rho(u_i)}{d u_i}}_{\psi(u_i)} \frac{\partial u_i}{\partial \mathbf{x}^\top} = \mathbf{0}$$

여기서 $\psi(u) = \frac{d\rho(u)}{du}$를 **영향 함수(Influence Function)**라 부른다(잔차 $u$가 해를 자기 쪽으로 끌어당기는 힘의 크기). 이제 **가중치 함수(Weight Function)** $y(u)$ (또는 $w(u)$)를 다음과 같이 정의하자.

$$w(u) \triangleq \frac{\psi(u)}{u} = \frac{1}{u}\frac{d\rho(u)}{du} \implies \psi(u) = w(u)\,u$$

$u_i^2 = \mathbf{e}_i^\top \mathbf{W}_i^{-1}\mathbf{e}_i$를 미분하면 $u_i \frac{\partial u_i}{\partial \mathbf{x}^\top} = \frac{1}{2}\frac{\partial (u_i^2)}{\partial \mathbf{x}^\top} = \left(\frac{\partial \mathbf{e}_i}{\partial \mathbf{x}}\right)^\top \mathbf{W}_i^{-1}\mathbf{e}_i$이므로, 원래 비이차(Non-quadratic) 최적화의 1차 최적성 조건이 정확히 다음과 같이 변환된다!

$$\sum_{i=1}^M w(u_i(\mathbf{x})) \left(\frac{\partial \mathbf{e}_i}{\partial \mathbf{x}}\right)^\top \mathbf{W}_i^{-1}\mathbf{e}_i(\mathbf{x}) = \mathbf{0}$$

이는 현재 동작점 $\mathbf{x}_{\text{op}}$에서 가중치 $\mathbf{Y}(\mathbf{x}_{\text{op}}) = \operatorname{diag}\!\left(w(u_1(\mathbf{x}_{\text{op}}))\mathbf{1}, \dots, w(u_M(\mathbf{x}_{\text{op}}))\mathbf{1}\right)$를 고정한 **가중 Gauss-Newton 문제**와 정확히 같다!

$$\left(\mathbf{H}^\top \mathbf{W}^{-1}\mathbf{Y}(\mathbf{x}_{\text{op}})\mathbf{H}\right)\delta\mathbf{x}^\star = \mathbf{H}^\top \mathbf{W}^{-1}\mathbf{Y}(\mathbf{x}_{\text{op}})\mathbf{e}(\mathbf{x}_{\text{op}})$$

이처럼 매 반복마다 현재 잔차 $u_i$로 가중치 $w(u_i)$를 재계산하고 가중 최소제곱을 푸는 알고리즘을 **IRLS (Iteratively Reweighted Least Squares)**라 한다.

| 커널 (M-Estimator) | 손실 함수 $\rho(u)$ | 영향 함수 $\psi(u) = \rho'(u)$ | IRLS 가중치 $w(u) = \psi(u)/u$ | 볼록성 & Redescending 특성 |
| :--- | :--- | :--- | :--- | :--- |
| **Quadratic ($L_2$)** | $\frac{1}{2}u^2$ | $u$ (무한 발산) | $1$ | 볼록; 단일 아웃라이어에 붕괴 |
| **Huber** ($k$: 경계) | $\frac{1}{2}u^2$ ($\Vert u\Vert  \le k$)<br>$k(\Vert u\Vert  - \frac{k}{2})$ ($\Vert u\Vert  > k$) | $u$ ($\Vert u\Vert  \le k$)<br>$k\operatorname{sgn}(u)$ ($\Vert u\Vert  > k$) | $1$ ($\Vert u\Vert  \le k$)<br>$\frac{k}{\Vert u\Vert }$ ($\Vert u\Vert  > k$) | **볼록(전역 최적 보장)**; 영향이 상수 $k$로 유계이나 0이 되진 않음 |
| **Cauchy (Lorentzian)** | $\frac{c^2}{2}\ln\!\left(1 + \frac{u^2}{c^2}\right)$ | $\frac{u}{1 + (u/c)^2}$ | $\frac{1}{1 + (u/c)^2}$ | 비볼록; **Redescending** ($u \to \infty$ 시 $\psi \to 0$) |
| **Geman-McClure** | $\frac{u^2 / 2}{1 + u^2 / c^2}$ | $\frac{u}{(1 + u^2/c^2)^2}$ | $\frac{1}{(1 + u^2/c^2)^2}$ | 비볼록; 강한 Redescending (거대 아웃라이어 거의 무시) |
| **Tukey's Biweight** | $\frac{c^2}{6}\left[1 - \left(1 - \frac{u^2}{c^2}\right)^3\right]$ ($\Vert u\Vert  \le c$)<br>$\frac{c^2}{6}$ ($\Vert u\Vert  > c$) | $u\left(1 - \frac{u^2}{c^2}\right)^2$ ($\Vert u\Vert  \le c$)<br>$0$ ($\Vert u\Vert  > c$) | $\left(1 - \frac{u^2}{c^2}\right)^2$ ($\Vert u\Vert  \le c$)<br>$0$ ($\Vert u\Vert  > c$) | 비볼록; Hard Redescending ($\Vert u\Vert  > c$에서 완전 가중치 0) |

*(주의: 위 표의 $\|u\|$는 스칼라 절대값을 의미한다. Huber는 볼록해서 초기값에 덜 민감하지만 거대 아웃라이어가 상수 편향을 남기고, Cauchy/Geman-McClure/Tukey는 거대 아웃라이어를 완전히 무력화하는 대신 비볼록하여 **국소 최솟값(Local Minima)**에 빠질 수 있으므로 실무에서는 Huber나 Graduated Non-Convexity(GNC)로 초기화한 뒤 Geman-McClure/Cauchy로 전환한다.)*

---

### 4.5 공분산 추정 (Covariance Estimation, 2ed New)
센서 노이즈 공분산 $\mathbf{R}$이나 프로세스 잡음 공분산 $\mathbf{Q}$를 수동으로 튜닝하는 대신 데이터로부터 직접 추정하는 3가지 패러다임을 Barfoot Sec. 5.5에 따라 유도한다.

#### 4.5.1 지도 공분산 추정 (Supervised Covariance Estimation)
캘리브레이션 환경에서 참 상태 $\mathbf{x}_k$를 알고 있을 때, 관측 잔차 $\mathbf{e}_k = \mathbf{y}_k - \mathbf{g}(\mathbf{x}_k, \mathbf{0}) \sim \mathcal{N}(\mathbf{0}, \mathbf{R})$에 대한 음의 로그우도 $J(\mathbf{R}) = \frac{K}{2}\ln\det(\mathbf{R}) + \frac{1}{2}\sum_{k=1}^K \mathbf{e}_k^\top \mathbf{R}^{-1}\mathbf{e}_k$를 $\mathbf{R}^{-1}$에 대해 미분한다($\frac{\partial \ln\det(\mathbf{R})}{\partial \mathbf{R}^{-1}} = -\mathbf{R}$, $\frac{\partial (\mathbf{e}^\top \mathbf{R}^{-1}\mathbf{e})}{\partial \mathbf{R}^{-1}} = \mathbf{e}\mathbf{e}^\top$).

$$\frac{\partial J}{\partial \mathbf{R}^{-1}} = -\frac{K}{2}\mathbf{R} + \frac{1}{2}\sum_{k=1}^K \mathbf{e}_k\mathbf{e}_k^\top = \mathbf{0} \implies \hat{\mathbf{R}}_{\text{ML}} = \frac{1}{K}\sum_{k=1}^K \mathbf{e}_k\mathbf{e}_k^\top$$

(만약 평균도 데이터로부터 추정한 경우 자유도 1을 빼는 Bessel 보정 $\frac{1}{K-1}$을 적용해 무편향 추정량으로 만든다.)

#### 4.5.2 적응형 공분산 추정 (Adaptive / Innovation-Based Covariance Estimation)
참 상태 없이 온라인으로 $\mathbf{R}_k$를 추정할 때는 최근 $W$스텝의 혁신 시퀀스 $\mathbf{e}_{y,j} = \mathbf{y}_j - \mathbf{C}_j\check{\mathbf{x}}_j$의 표본 공분산 $\hat{\mathbf{S}}_k = \frac{1}{W}\sum_{j=k-W+1}^k \mathbf{e}_{y,j}\mathbf{e}_{y,j}^\top$과 이론적 혁신 공분산 $\mathbf{S}_k = \mathbf{C}_k\check{\mathbf{P}}_k\mathbf{C}_k^\top + \mathbf{R}_k$을 일치시킨다.

$$\hat{\mathbf{R}}_k = \hat{\mathbf{S}}_k - \mathbf{C}_k\check{\mathbf{P}}_k\mathbf{C}_k^\top$$

- **치명적 함정과 대안**: 두 양의 정부호 행렬의 **뺄셈**이므로 유한 표본 $W$에서 $\hat{\mathbf{R}}_k$가 음의 고유값을 가져 비양정치(Non-PD)가 될 수 있다! 이를 해결하기 위해 사후 잔차(Residual) $\hat{\mathbf{e}}_{y,j} = \mathbf{y}_j - \mathbf{C}_j\hat{\mathbf{x}}_j$를 사용하면 $\mathbb{E}[\hat{\mathbf{e}}_{y,j}\hat{\mathbf{e}}_{y,j}^\top] = \mathbf{R}_k - \mathbf{C}_k\hat{\mathbf{P}}_k\mathbf{C}_k^\top$가 되어 **덧셈 형태**로 PD가 항상 보장된다.

$$\hat{\mathbf{R}}_k = \frac{1}{W}\sum_{j=k-W+1}^k \hat{\mathbf{e}}_{y,j}\hat{\mathbf{e}}_{y,j}^\top + \mathbf{C}_k\hat{\mathbf{P}}_k\mathbf{C}_k^\top \succ \mathbf{0}$$

#### 4.5.3 핵심 유도 (Barfoot Sec. 5.5.3): 역위샤트(Inverse-Wishart) MAP 공분산 추정 $\equiv$ Cauchy M-Estimator!
상태 $\mathbf{x}$와 각 측정치의 미지 공분산 $\mathbf{M}_i \in \mathbb{S}_{++}^{D_i}$를 **동시에 MAP 추정**하면 놀라운 결과가 나타난다. 각 $\mathbf{M}_i$에 공분산 행렬의 켤레 사전 분포인 **역위샤트(Inverse-Wishart) 분포** $\mathbf{M}_i \sim \mathcal{W}^{-1}(\boldsymbol{\Psi}_i, \nu_i)$를 부여하자.

$$p(\mathbf{M}_i) \propto \det(\mathbf{M}_i)^{-\frac{\nu_i + D_i + 1}{2}} \exp\!\left(-\frac{1}{2}\operatorname{tr}(\boldsymbol{\Psi}_i \mathbf{M}_i^{-1})\right)$$

그러면 결합 음의 로그 사후 확률 $J(\mathbf{x}, \{\mathbf{M}_i\}) = -\ln p(\mathbf{x}, \{\mathbf{M}_i\} \mid \mathbf{z})$는 다음과 같다($\alpha_i \triangleq \nu_i + D_i + 2$로 정의).

$$J(\mathbf{x}, \{\mathbf{M}_i\}) = \frac{1}{2}\sum_{i=1}^M \left[ \alpha_i \ln\det(\mathbf{M}_i) + \operatorname{tr}\!\left(\left(\boldsymbol{\Psi}_i + \mathbf{e}_i(\mathbf{x})\mathbf{e}_i(\mathbf{x})^\top\right)\mathbf{M}_i^{-1}\right) \right] + \text{const}$$

**Step 1. $\mathbf{x}$를 고정하고 $\mathbf{M}_i^{-1}$에 대해 최소화**:

$$\frac{\partial J}{\partial \mathbf{M}_i^{-1}} = -\frac{\alpha_i}{2}\mathbf{M}_i + \frac{1}{2}\left(\boldsymbol{\Psi}_i + \mathbf{e}_i(\mathbf{x})\mathbf{e}_i(\mathbf{x})^\top\right) = \mathbf{0} \implies \mathbf{M}_i^\star(\mathbf{x}) = \frac{1}{\alpha_i}\left(\boldsymbol{\Psi}_i + \mathbf{e}_i(\mathbf{x})\mathbf{e}_i(\mathbf{x})^\top\right)$$

**Step 2. $\mathbf{M}_i^\star(\mathbf{x})$를 목적함수 $J$에 역대입**:
대각합 항은 $\operatorname{tr}((\boldsymbol{\Psi}_i + \mathbf{e}_i\mathbf{e}_i^\top)(\mathbf{M}_i^\star)^{-1}) = \operatorname{tr}(\alpha_i \mathbf{1}_{D_i}) = \alpha_i D_i$로 **$\mathbf{x}$에 무관한 상수**가 된다! 남는 것은 오직 로그-행렬식 항뿐이다.

$$J'(\mathbf{x}) = \frac{1}{2}\sum_{i=1}^M \alpha_i \ln\det\!\left(\boldsymbol{\Psi}_i + \mathbf{e}_i(\mathbf{x})\mathbf{e}_i(\mathbf{x})^\top\right) + \text{const}$$

**Step 3. 행렬식 보조정리(Matrix Determinant Lemma) 적용**:
임의의 가역 행렬 $\boldsymbol{\Psi}_i$와 벡터 $\mathbf{e}_i$에 대해 $\det(\boldsymbol{\Psi}_i + \mathbf{e}_i\mathbf{e}_i^\top) = \det(\boldsymbol{\Psi}_i)\left(1 + \mathbf{e}_i^\top \boldsymbol{\Psi}_i^{-1}\mathbf{e}_i\right)$가 성립한다! 이를 대입하면 $\ln\det(\boldsymbol{\Psi}_i)$는 상수로 흡수되고 다음과 같이 정리된다.

$$J'(\mathbf{x}) = \frac{1}{2}\sum_{i=1}^M \alpha_i \ln\!\left(1 + \mathbf{e}_i(\mathbf{x})^\top \boldsymbol{\Psi}_i^{-1}\mathbf{e}_i(\mathbf{x})\right) + \text{const}$$

- **경이로운 통찰**: 다변량 가우시안 측정치의 공분산 $\mathbf{M}_i$가 미지라고 두고 역위샤트 사전 분포 하에 결합 MAP 추정을 풀면, 정확히 **Cauchy(Lorentzian) M-Estimator**로 환원된다! 즉, M-Estimation은 단순한 휴리스틱 가중치 트릭이 아니라 *"아웃라이어 관측치는 본질적으로 거대한 미지 공분산 $\mathbf{M}_i$를 갖는 가우시안에서 나왔다"*는 베이지안 계층 모델(Scale Mixture of Gaussians)의 정확한 귀결이다. (단, 결합 MAP는 상태 불확실성 $\hat{\mathbf{P}}$를 적분하지 않고 점추정 $\mathbf{x}$만 쓰므로 추정 공분산이 과소추정될 수 있으며, 이를 완벽히 보정하는 EM 기반 공분산 학습은 **Ch. 6**에서 다룬다.)

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 필터가 과신(Overconfident, $\hat{\mathbf{P}} \prec \mathbb{E}[\mathbf{e}\mathbf{e}^\top]$)할 때가 과소신(Underconfident)할 때보다 실무에서 훨씬 치명적인가?**
> - *생각해볼 점*: 칼만 게인 $\mathbf{K}_k = \check{\mathbf{P}}_k \mathbf{G}_k^\top (\mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}_k)^{-1}$과 마할라노비스 게이트 $d_M^2 = \mathbf{e}_{y,k}^\top (\mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}_k)^{-1}\mathbf{e}_{y,k}$에서 $\check{\mathbf{P}}_k$가 비정상적으로 작아지면 어떤 연쇄 반응이 일어나는가?
> - *핵심 힌트 및 해설*: 두 가지 파국적 양성 피드백이 동시에 작동한다. 첫째, $\check{\mathbf{P}}_k \to \mathbf{0}$이면 칼만 게인 $\mathbf{K}_k \to \mathbf{0}$이 되어 필터가 새로운 센서 측정치를 무시하고 틀린 모델 예측만 고집한다. 둘째, 혁신 공분산 $\mathbf{S}_k = \mathbf{G}_k\check{\mathbf{P}}_k\mathbf{G}_k^\top + \mathbf{R}_k$가 실제보다 너무 작게 계산되므로, **정상적인 인라이어 측정치조차 마할라노비스 게이트($d_M^2 > \chi^2$)에서 아웃라이어로 오인되어 전부 기각**된다! 그 결과 보정 기회를 영구 상실하고 필터가 완전히 발산한다.

> **고민 2. 1D 로봇에서 상수 측정 바이어스 $b_y$는 비가관측이었지만, 만약 로봇이 2D 평면에서 회전하며 랜드마크까지의 거리·방위각을 측정한다면 방위각 바이어스나 IMU 자이로 바이어스는 가관측해질까?**
> - *생각해볼 점*: 선형 1D 모델에서 $(x_k + c, b_y - c)$가 구분 불가능했던 이유는 변환 대칭성(Gauge Symmetry) 때문이다. 비선형 모델이나 가속·회전 기동이 들어가면 이 대칭성이 어떻게 깨지는가?
> - *핵심 힌트 및 해설*: IMU 자이로 바이어스 $\mathbf{b}_g$는 정지 상태나 시각 관측과 결합될 때 연속 프레임 간 회전 변화량(모션 차분)으로부터 직접 비교되므로 쉽게 가관측(Case A와 유사한 입력 바이어스)해진다. 반면 IMU 가속도계 바이어스 $\mathbf{b}_a$는 중력 벡터 $\mathbf{g}$와 결합되어 있어 로봇이 정지하거나 등속 직진만 하면 $z$축 가속도계 바이어스와 중력 크기를 구분할 수 없으나, 로봇이 **3축으로 회전·가속 기동**을 수행하면 바디 프레임에서 중력 방향이 변하면서 $\mathbf{b}_a$가 비로소 가관측해진다(비선형 Lie Derivative 가관측성 분석).

> **고민 3. RANSAC 반복 횟수 공식 $N_{\text{iter}} = \frac{\ln(1 - p)}{\ln(1 - w^s)}$에서 $w$를 사전에 모른다면 실무에서는 어떻게 멈추는가?**
> - *생각해볼 점*: 실제 카메라 영상 매칭에서는 인라이어 비율 $w$가 프레임마다 10%에서 90%까지 급변한다. 최악의 $w = 0.1$을 가정하면 매 프레임 수만 번을 돌려야 하는데, 이를 어떻게 적응적으로 줄이는가?
> - *핵심 힌트 및 해설*: **적응형 RANSAC (Adaptive RANSAC)**을 사용한다! 초기에는 $N_{\text{iter}} = \infty$로 시작해, 매 반복마다 지금까지 발견한 최대 인라이어 집합의 비율 $\hat{w} = \frac{\text{best\_inliers}}{M}$로 $w$의 하한을 갱신하고, 즉시 $N_{\text{iter}} \leftarrow \frac{\ln(1 - p)}{\ln(1 - \hat{w}^s)}$를 재계산하여 현재 반복 횟수가 $N_{\text{iter}}$에 도달하면 조기 종료한다. 인라이어가 많은 정상 프레임에서는 단 10~20회 만에 종료되어 연산량을 극적으로 줄인다.

> **고민 4. Huber 커널과 Cauchy 커널 중 어떤 상황에서 Cauchy가 압도적으로 유리하며, 반대로 Cauchy가 위험해지는 상황은 언제인가?**
> - *생각해볼 점*: 아웃라이어가 $u_i = 1000\sigma$처럼 엄청나게 멀리 떨어져 있을 때 두 커널의 영향 함수 $\psi(u_i)$ 값을 비교하고, 목적함수의 볼록성(Convexity)을 떠올려 보자.
> - *핵심 힌트 및 해설*: $u_i = 1000$일 때 Huber의 영향 함수는 여전히 상수 $\psi(1000) = k \neq 0$이므로, 극단적 아웃라이어가 전체 해를 자기 쪽으로 일정한 힘 $k$로 계속 끌어당겨 최종 추정에 편향을 남긴다. 반면 Cauchy는 $\psi(1000) \approx c^2/1000 \approx 0$으로 아웃라이어를 사실상 완전 무력화한다. 그러나 Cauchy는 비볼록(Non-convex)이므로 **초기 추정값 $\mathbf{x}_{\text{op}}$가 크게 틀려 인라이어들마저 초기에 큰 잔차 $u_i \gg c$를 갖는다면**, IRLS가 인라이어의 가중치까지 0에 가깝게 죽여버려 잘못된 국소 최솟값에 갇힌다! 따라서 RANSAC이나 Huber로 대략적 해를 잡은 뒤 Cauchy/Geman-McClure로 정밀화하는 2단계 전략이 표준이다.

> **고민 5. Sec. 4.5.2의 적응형 공분산 추정에서 왜 사후 잔차(Residual) $\hat{\mathbf{e}}_{y,k}$의 표본 공분산만 쓰면 $\mathbf{R}_k$가 과소추정되고, 반드시 $+\mathbf{C}_k\hat{\mathbf{P}}_k\mathbf{C}_k^\top$를 더해주어야 하는가?**
> - *생각해볼 점*: 사후 상태 추정치 $\hat{\mathbf{x}}_k$는 이미 현재 측정치 $\mathbf{y}_k$를 흡수해 $\mathbf{y}_k$ 쪽으로 당겨진 값이다. $\hat{\mathbf{e}}_{y,k} = \mathbf{y}_k - \mathbf{C}_k\hat{\mathbf{x}}_k$를 $\mathbf{n}_k$와 $\check{\mathbf{e}}_k$로 전개해 $\mathbb{E}[\hat{\mathbf{e}}_{y,k}\hat{\mathbf{e}}_{y,k}^\top]$를 직접 계산해 보자!
> - *핵심 힌트 및 해설*: $\hat{\mathbf{e}}_{y,k} = \mathbf{y}_k - \mathbf{C}_k(\check{\mathbf{x}}_k + \mathbf{K}_k(\mathbf{y}_k - \mathbf{C}_k\check{\mathbf{x}}_k)) = (\mathbf{1} - \mathbf{C}_k\mathbf{K}_k)\mathbf{e}_{y,k}$이다. 이때 $\mathbf{1} - \mathbf{C}_k\mathbf{K}_k = \mathbf{R}_k\mathbf{S}_k^{-1}$이므로 $\mathbb{E}[\hat{\mathbf{e}}_{y,k}\hat{\mathbf{e}}_{y,k}^\top] = \mathbf{R}_k\mathbf{S}_k^{-1}\mathbf{S}_k\mathbf{S}_k^{-1}\mathbf{R}_k = \mathbf{R}_k\mathbf{S}_k^{-1}\mathbf{R}_k$이다. 여기에 SMW 항등식을 적용하면 $\mathbf{R}_k - \mathbf{R}_k\mathbf{S}_k^{-1}\mathbf{R}_k = \mathbf{C}_k(\mathbf{1} - \mathbf{K}_k\mathbf{C}_k)\check{\mathbf{P}}_k\mathbf{C}_k^\top = \mathbf{C}_k\hat{\mathbf{P}}_k\mathbf{C}_k^\top$이 정확히 도출된다! 즉, $\hat{\mathbf{x}}_k$가 측정 잡음 $\mathbf{n}_k$에 일부 과적합(Overfitting)되어 잔차가 줄어들기 때문에, 그 줄어든 분산만큼 $+\mathbf{C}_k\hat{\mathbf{P}}_k\mathbf{C}_k^\top$를 되돌려 더해주어야 $\mathbf{R}_k$의 무편향 추정이 성립한다. 이는 Ch. 6 EM 알고리즘의 M-스텝 공식과 정확히 동일한 원리이다!

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 6 (변분 추론 & 일반화 EM)**: 본 챕터 5.5절의 공분산 추정에서 제기된 핵심 문제(점추정 기반 MAP 공분산 추정의 과소추정/수축 문제)가 Ch. 6의 **ESGVI + Generalized EM**에서 사후 상태 공분산 $\boldsymbol{\Sigma}_{kk}$를 자동으로 포함하는 완벽한 수식으로 승화된다.
- **현대 SLAM · VIO · LiDAR 관성 추정기**:
  - **FAST-LIO2** (`paper-2022-xu-fast-lio2`): IMU 가속도계·자이로 바이어스 $(\mathbf{b}_a, \mathbf{b}_g)$를 상태 벡터에 증강해 온라인 추정하고, 매니폴드 IEKF에서 잔차 게이팅과 노이즈 튜닝으로 일관성을 확보한다.
  - **강인 백엔드 SLAM (GTSAM / Ceres / GNC)**: 본 챕터의 Huber·Cauchy·Geman-McClure M-Estimator(IRLS)가 현대 Factor Graph SLAM에서 잘못된 루프 클로저(False Loop Closure)를 방어하는 표준 도구로 내장되어 있다.

## 7. 핵심 정리 체크리스트
- [ ] NEES와 NIS의 수식, 카이제곱 자유도, 그리고 Ground Truth 유무에 따른 실무 활용 차이를 설명하고 과신/과소신을 판별할 수 있다.
- [ ] 미모델링된 입력·측정 바이어스가 칼만 필터 오차 평균에 미치는 전파 방정식을 유도하고, 1D 예제에서 입력 바이어스(가관측)와 상수 측정 바이어스(비가관측)의 가관측성 랭크 차이를 증명할 수 있다.
- [ ] RANSAC 반복 횟수 공식 $N_{\text{iter}} \ge \frac{\ln(1-p)}{\ln(1-w^s)}$을 확률 논리로 직접 유도하고 $s$와 $w$에 대한 민감도를 설명할 수 있다.
- [ ] 일반 강인 손실 $\sum \rho(u_i)$의 1차 최적성 조건에서 가중치 $w(u) = \psi(u)/u$를 유도하여 IRLS 가중 Gauss-Newton 정규 방정식을 도출할 수 있다.
- [ ] 역위샤트 사전 분포 하의 결합 MAP 공분산 추정이 행렬식 보조정리를 거쳐 정확히 Cauchy M-Estimator와 동치임을 단계별로 유도할 수 있다.
