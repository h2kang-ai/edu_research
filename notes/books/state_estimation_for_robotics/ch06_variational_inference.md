---
id: "book-state-estimation-ch06"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 6"
title: "Ch. 6 변분 추론 (Variational Inference: GVI · KL 발산 · 자연 경사 하강 · 정확 희소 ESGVI · EM 파라미터 학습)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["GVI", "ESGVI", "KL", "ELBO", "NGD", "EM", "Stein's Lemma"]
summary: "Barfoot 2판의 핵심 신설 챕터로, 역 KL 발산 최소화와 ELBO에 기반한 가우시안 변분 추론(GVI)을 자연 경사 하강(NGD)과 Stein 보조정리로 유도하고, 팩터 그래프의 정확한 희소성을 유지하는 ESGVI·Takahashi 재귀·미분 불필요 구적법·일반화 EM 파라미터 학습 및 비선형 스테레오 카메라 벤치마크까지 통합 정식화한다."
relations:
  - target: "book-state-estimation-ch02"
    type: "builds_on"
    label: "KL 발산 · Stein 보조정리"
  - target: "book-state-estimation-ch04"
    type: "extends"
    label: "MAP을 넘어선 변분 가우시안 근사"
---

## 1. 챕터 핵심 요약
> Ch. 3–5가 선형-가우시안(LG) 추정에서 출발해 비선형 근사(EKF·UKF·Gauss-Newton MAP)와 비이상성 보정(M-Estimation·공분산 추정)을 덧붙이는 **상향식(Bottom-Up)** 전개였다면, Barfoot 2판의 대표 신설 챕터인 Ch. 6은 **변분 추론(Variational Inference)**이라는 단 하나의 **하향식(Top-Down)** 원리로 비선형 상태추정과 모델 파라미터 학습을 모두 통합한다. 핵심 아이디어는 비가우시안 실제 사후 분포 $p(\mathbf{x} \mid \mathbf{z})$의 최빈값(Mode) 한 점만 찾는 MAP을 넘어, 역 쿨백-라이블러 발산(Reverse KL Divergence) $D_{\text{KL}}(q \Vert p)$을 최소화하여 **실제 사후 분포에 가장 가까운 가우시안 분포 $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ 전체를 동시에 최적화**하는 것이다. 이 과정에서 **Stein 보조정리(Stein's Lemma)**와 **자연 경사 하강(Natural Gradient Descent, NGD)**이 정확히 일치하는 뉴턴형 업데이트를 만들어내며, 팩터 그래프 구조를 활용하는 **ESGVI(Exactly Sparse Gaussian Variational Inference)**와 **Takahashi 재귀**를 통해 전체 밀집 공분산 $\boldsymbol{\Sigma}$를 역행렬 계산 없이 $O(N)$ 복잡도로 유지한다. 나아가 **일반화 EM(Generalized EM)**으로 확장되어 미지의 센서 잡음 공분산과 선형 시스템 행렬까지 정확한 희소성을 잃지 않고 데이터로부터 직접 학습할 수 있다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="가우시안 변분 추론(GVI), ESGVI 및 일반화 EM 파이프라인 블록다이어그램">
    <defs>
      <marker id="arrow6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <marker id="arrow6purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed"/>
      </marker>
    </defs>

    <!-- Header Banner -->
    <rect x="16" y="12" width="848" height="44" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="31" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Variational Objective: min_q D_KL(q(x) || p(x | z))  ⇔  min_q V(q) = E_q[φ(x)] + ½ ln det(Σ⁻¹)</text>
    <text x="440" y="48" text-anchor="middle" font-size="10.8" fill="#475569">Factored Joint Energy φ(x) = -ln p(x, z) = Σ_k φ_k(x_k),  x_k = P_k x  (Gaussian Approximation q(x) = N(μ, Σ))</text>

    <!-- Block 1: E-Step Optimization (NGD & Stein) -->
    <rect x="16" y="76" width="256" height="202" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="144" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1d4ed8">1. GVI Core (NGD + Stein)</text>
    <text x="144" y="114" text-anchor="middle" font-size="10.2" fill="#1e40af">Fisher Info Matrix I_α Preconditioning</text>

    <rect x="28" y="126" width="232" height="58" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
    <text x="144" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#1e3a8a">Newton-Like / NGD Update</text>
    <text x="144" y="160" text-anchor="middle" font-size="10" fill="#334155">Σ⁻¹_(i+1) = E_q[∇² φ(x)]</text>
    <text x="144" y="175" text-anchor="middle" font-size="10" fill="#334155">Σ⁻¹_(i+1) δμ = -E_q[∇ φ(x)]</text>

    <rect x="28" y="194" width="232" height="72" rx="6" fill="#dbeafe" stroke="#60a5fa" stroke-width="1.1"/>
    <text x="144" y="212" text-anchor="middle" font-size="11" font-weight="600" fill="#1e3a8a">Derivative-Free Form (Cubature)</text>
    <text x="144" y="229" text-anchor="middle" font-size="9.8" fill="#1e40af">Reverse Stein's Lemma on Marginal q_k</text>
    <text x="144" y="244" text-anchor="middle" font-size="9.8" fill="#1e40af">Gauss-Hermite / UT / Spherical Rule</text>
    <text x="144" y="259" text-anchor="middle" font-size="9.8" fill="#1e40af">Local Monotonic Descent: ΔV(q) ≤ 0</text>

    <!-- Block 2: Exact Sparsity (ESGVI + Takahashi) -->
    <rect x="302" y="76" width="276" height="202" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="1.8"/>
    <text x="440" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#047857">2. Exact Sparsity (ESGVI, O(N))</text>
    <text x="440" y="114" text-anchor="middle" font-size="10.2" fill="#065f46">No Mean-Field Approximation!</text>

    <rect x="316" y="126" width="248" height="44" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="440" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#064e3b">Sparse Precision Assembly</text>
    <text x="440" y="160" text-anchor="middle" font-size="10" fill="#334155">Σ⁻¹ = Σ_k P_kᵀ E_{q_k}[∇² φ_k(x_k)] P_k</text>

    <rect x="316" y="178" width="248" height="44" rx="6" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.2"/>
    <text x="440" y="196" text-anchor="middle" font-size="11" font-weight="600" fill="#064e3b">Sparse LDLᵀ Factorization</text>
    <text x="440" y="212" text-anchor="middle" font-size="10" fill="#334155">Solve Σ⁻¹ δμ = r  &amp;  ln det(Σ⁻¹) = Σ ln d_ii</text>

    <rect x="316" y="230" width="248" height="38" rx="6" fill="#d1fae5" stroke="#34d399" stroke-width="1.1"/>
    <text x="440" y="247" text-anchor="middle" font-size="10.8" font-weight="600" fill="#065f46">Takahashi Recursion (Partial Σ)</text>
    <text x="440" y="261" text-anchor="middle" font-size="9.6" fill="#064e3b">Compute ONLY Σ_kk on Nonzero Support of L</text>

    <!-- Block 3: Generalized EM & Extensions -->
    <rect x="608" y="76" width="256" height="202" rx="10" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="1.8"/>
    <text x="736" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#6d28d9">3. Extensions &amp; Generalized EM</text>
    <text x="736" y="114" text-anchor="middle" font-size="10.2" fill="#4c1d95">Latent State + Model Parameter Learning</text>

    <rect x="620" y="126" width="232" height="58" rx="6" fill="#ffffff" stroke="#c4b5fd" stroke-width="1.2"/>
    <text x="736" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#4c1d95">M-Step: min_θ E_q[φ(x | θ)]</text>
    <text x="736" y="160" text-anchor="middle" font-size="10" fill="#334155">Noise Cov: W = (1/K) Σ E_{q_k}[e_k e_kᵀ]</text>
    <text x="736" y="175" text-anchor="middle" font-size="10" fill="#334155">System ID: {A, B, C, P̌₀, Q, R}</text>

    <rect x="620" y="194" width="232" height="72" rx="6" fill="#ede9fe" stroke="#a78bfa" stroke-width="1.1"/>
    <text x="736" y="212" text-anchor="middle" font-size="11" font-weight="600" fill="#4c1d95">Special Cases &amp; Variants</text>
    <text x="736" y="229" text-anchor="middle" font-size="9.8" fill="#5b21b6">• M=1 point (Σ→0) ⇒ MAP + Laplace</text>
    <text x="736" y="244" text-anchor="middle" font-size="9.8" fill="#5b21b6">• Linear System ⇒ Exact Ch.3 Batch LG</text>
    <text x="736" y="259" text-anchor="middle" font-size="9.8" fill="#5b21b6">• ESGVI-GN ⇒ Statistical Jacobian (PSD)</text>

    <!-- Forward Arrows -->
    <line x1="272" y1="176" x2="300" y2="176" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow6)"/>
    <line x1="578" y1="176" x2="606" y2="176" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow6)"/>

    <!-- Inner E-step Iteration Loop (Takahashi marginals back to GVI cubature) -->
    <path d="M 440 278 L 440 306 L 144 306 L 144 281" fill="none" stroke="#059669" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#arrow6)"/>
    <text x="292" y="300" text-anchor="middle" font-size="10.2" font-weight="600" fill="#047857">E-Step Loop: Updated Marginals q_k = N(μ_k, Σ_kk)</text>

    <!-- Outer EM Loop -->
    <path d="M 736 278 L 736 334 L 96 334 L 96 281" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="6,3" marker-end="url(#arrow6purple)"/>
    <text x="440" y="328" text-anchor="middle" font-size="10.4" font-weight="600" fill="#6d28d9">Outer EM Loop: Updated Parameters θ → Re-run ESGVI E-Step to Minimize -ln p(z | θ)</text>
  </svg>
  <p class="diagram-caption">그림 1. Barfoot Ch. 6 변분 추론(GVI/ESGVI) 아키텍처: 역 KL 발산 최소화에서 NGD·Stein 보조정리, Takahashi 재귀 기반 정확한 희소성 유지, 그리고 일반화 EM 파라미터 학습으로 이어지는 통합 추론 루프</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 MAP을 넘어 변분 추론(Variational Inference)이 필요한가?
Ch. 4에서 살펴보았듯 비선형 모션·관측 모델이 개입하면 실제 사후 확률밀도함수(Posterior PDF) $p(\mathbf{x} \mid \mathbf{z})$는 비대칭(Skewed)하거나 꼬리가 두꺼운(Heavy-tailed) 비가우시안 분포가 된다. 이때 기존의 표준 배치 추정기인 **최대 사후 확률(MAP, Maximum A Posteriori)** 추정기는 다음 두 가지 구조적 한계를 가진다.

1. **최빈값 편향(Mode-Seeking Bias)**: MAP은 오직 밀도가 가장 높은 한 점 $\hat{\mathbf{x}}_{\text{map}} = \arg\max_{\mathbf{x}} p(\mathbf{x} \mid \mathbf{z})$만 찾는다. 비대칭 사후 분포에서는 최빈값(Mode)이 실제 사후 평균(Posterior Mean) $\bar{\mathbf{x}} = \mathbb{E}[\mathbf{x} \mid \mathbf{z}]$으로부터 크게 벗어날 수 있으며(예: 비선형 스테레오 카메라 깊이 추정에서 수십 cm의 체계적 편향 발생), 그 결과 추정 오차의 기대값이 0이 되지 않는다.
2. **국소 라플라스 공분산(Local Laplace Approximation)의 취약성**: MAP은 최빈값 한 점에서의 헤시안(Hessian) 역행렬 $\left(\nabla^2 \phi(\hat{\mathbf{x}}_{\text{map}})\right)^{-1}$을 사후 공분산으로 사후적(Post-hoc)에 붙인다. 최빈값 주변의 국소 곡률만 보기 때문에, 비선형성으로 인해 분포가 한쪽으로 길게 늘어진 영역의 불확실성을 포착하지 못해 **과신(Overconfidence)**을 유발한다.

반면 **가우시안 변분 추론(Gaussian Variational Inference, GVI)**은 "한 점 $\mathbf{x}$를 최적화"하는 대신 **"가우시안 확률분포 $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ 자체를 최적화"**한다. 즉, 평균 $\boldsymbol{\mu}$와 공분산 $\boldsymbol{\Sigma}$가 **단일 손실 범함수(Loss Functional)** $V(q)$ 안에서 결합되어 동시에 최적화되며, 한 점이 아닌 $q(\mathbf{x})$의 지지 영역 전체에 걸친 기댓값 $\mathbb{E}_q[\cdot]$을 통해 비선형 곡률과 비대칭성을 자연스럽게 반영한다. 더 놀라운 점은, 팩터 그래프의 희소성을 포기해야만 했던 기존 변분 기법(예: 평균장 근사, Mean-Field Approximation)과 달리, Barfoot et al. (2020)의 **ESGVI**는 **어떠한 추가 근사 없이도 MAP과 동일한 정확한 희소성(Exact Sparsity)과 $O(N)$ 계산 복잡도를 유지**한다는 것이다.

### 3.2 주요 기호 및 공간 정의 표

| 기호 (Symbol) | 차원 / 공간 | 의미 및 물리적 해석 |
| :--- | :--- | :--- |
| $\mathbf{x}$ | $\mathbb{R}^N$ | 전체 잠재 상태 벡터 (배치 궤적 또는 SLAM 상태 + 랜드마크) |
| $\mathbf{z}$ | $\mathbb{R}^M$ | 전체 관측·입력 데이터 집합 (사전 정보, 주행거리, 센서 측정치) |
| $p(\mathbf{x} \mid \mathbf{z})$ | PDF on $\mathbb{R}^N$ | 실제(일반적으로 비가우시안인) 전체 베이즈 사후 확률밀도함수 |
| $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ | PDF on $\mathbb{R}^N$ | 실제 사후 분포를 근사하는 변분 가우시안 분포 (평균 $\boldsymbol{\mu}$, 공분산 $\boldsymbol{\Sigma}$) |
| $\boldsymbol{\Sigma}^{-1}$ | $\mathbb{S}_{++}^N$ | 변분 가우시안의 역공분산 행렬 (정밀도/정보 행렬, Precision Matrix) |
| $\phi(\mathbf{x})$ | $\mathbb{R}^N \to \mathbb{R}$ | 결합 음의 로그 우도 (에너지 함수), $\phi(\mathbf{x}) = -\ln p(\mathbf{x}, \mathbf{z})$ |
| $D_{\text{KL}}(q \Vert p)$ | $\mathbb{R}_{\ge 0}$ | 역 KL 발산, $\mathbb{E}_q[\ln q(\mathbf{x}) - \ln p(\mathbf{x} \mid \mathbf{z})]$ |
| $V(q)$ | Functional $\to \mathbb{R}$ | GVI 손실 범함수, $\mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\ln\det(\boldsymbol{\Sigma}^{-1})$ (상수 제외 $-\text{ELBO}$) |
| $\boldsymbol{\alpha}$ | $\mathbb{R}^{N + N^2}$ | 변분 파라미터 스택 벡터, $[\boldsymbol{\mu}^T, \operatorname{vec}(\boldsymbol{\Sigma}^{-1})^T]^T$ |
| $\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}}$ | $\mathbb{S}_{++}^{N + N^2}$ | 다변량 가우시안의 피셔 정보 행렬 (Fisher Information Matrix, FIM) |
| $\mathbf{x}_k = \mathbf{P}_k \mathbf{x}$ | $\mathbb{R}^{N_k}$ | $k$번째 팩터에 참여하는 국소 상태 부분벡터 ($\mathbf{P}_k \in \{0,1\}^{N_k \times N}$ 사영 행렬) |
| $q_k(\mathbf{x}_k)$ | $\mathcal{N}(\boldsymbol{\mu}_k, \boldsymbol{\Sigma}_{kk})$ | $q(\mathbf{x})$의 국소 주변(Marginal) 가우시안, $\boldsymbol{\mu}_k = \mathbf{P}_k\boldsymbol{\mu}$, $\boldsymbol{\Sigma}_{kk} = \mathbf{P}_k\boldsymbol{\Sigma}\mathbf{P}_k^T$ |
| $\mathbf{L}, \mathbf{D}$ | $\mathbb{R}^{N \times N}$ | 희소 분해 $\boldsymbol{\Sigma}^{-1} = \mathbf{L}\mathbf{D}\mathbf{L}^T$의 단위 하삼각 행렬 $\mathbf{L}$과 대각 행렬 $\mathbf{D}$ |
| $\boldsymbol{\theta}$ | Parameter Space | EM 알고리즘에서 학습할 미지의 모델/노이즈 파라미터 ($\mathbf{W}$, $\{\boldsymbol{A}, \boldsymbol{B}, \boldsymbol{C}, \check{\mathbf{P}}_0, \boldsymbol{Q}, \boldsymbol{R}\}$) |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 가우시안 변분 추론(GVI) 손실 범함수와 ELBO 증명 (Sec. 6.2.1)

#### 4.1.1 정방향 KL 발산 vs 역방향 KL 발산
전체 베이즈 사후 분포 $p(\mathbf{x} \mid \mathbf{z}) = \frac{p(\mathbf{x}, \mathbf{z})}{p(\mathbf{z})}$에 가장 가까운 가우시안 $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$를 찾기 위해 두 확률분포 사이의 비대칭 거리 척도인 **쿨백-라이블러 발산(KL Divergence)**을 사용한다. KL 발산은 인자의 순서에 따라 완전히 다른 성질을 가진다.

1. **정방향 KL 발산 (Forward / Inclusive KL)**:

$$D_{\text{KL}}(p \Vert q) = -\int_{-\infty}^{\infty} p(\mathbf{x} \mid \mathbf{z}) \ln\left(\frac{q(\mathbf{x})}{p(\mathbf{x} \mid \mathbf{z})}\right) d\mathbf{x} = \mathbb{E}_p\bigl[\ln p(\mathbf{x} \mid \mathbf{z}) - \ln q(\mathbf{x})\bigr]$$

   - $p(\mathbf{x} \mid \mathbf{z}) > 0$인 영역에서 $q(\mathbf{x}) \to 0$이 되면 적분값이 $+\infty$로 발산하므로, $q$는 실제 분포 $p$의 모든 봉우리(Mode)를 덮도록 넓게 퍼진다(**Mode-Covering / Mean-Seeking**).
   - 실제로 $D_{\text{KL}}(p \Vert q)$의 정확한 해는 $\boldsymbol{\mu} = \mathbb{E}_p[\mathbf{x}]$, $\boldsymbol{\Sigma} = \operatorname{Cov}_p(\mathbf{x})$ (Moment Matching)이지만, 기댓값 $\mathbb{E}_p[\cdot]$을 계산하려면 우리가 모르는 비가우시안 사후 분포 $p(\mathbf{x} \mid \mathbf{z})$로부터 적분·샘플링해야 하므로 일반적인 고차원 비선형 문제에서는 직접 계산이 불가능(Intractable)하다.

2. **역방향 KL 발산 (Reverse / Exclusive KL)**:

$$D_{\text{KL}}(q \Vert p) = -\int_{-\infty}^{\infty} q(\mathbf{x}) \ln\left(\frac{p(\mathbf{x} \mid \mathbf{z})}{q(\mathbf{x})}\right) d\mathbf{x} = \int_{-\infty}^{\infty} q(\mathbf{x}) \ln\left(\frac{q(\mathbf{x})}{p(\mathbf{x} \mid \mathbf{z})}\right) d\mathbf{x} = \mathbb{E}_q\bigl[\ln q(\mathbf{x}) - \ln p(\mathbf{x} \mid \mathbf{z})\bigr]$$

   - 기댓값의 기준 분포가 **우리가 파라미터 $(\boldsymbol{\mu}, \boldsymbol{\Sigma})$를 정확히 알고 있는 가우시안 $q(\mathbf{x})$**이므로, 수치 구적법(Cubature)이나 해석적 기댓값으로 효율적으로 계산할 수 있다!
   - $p(\mathbf{x} \mid \mathbf{z}) \approx 0$인 영역에서 $q(\mathbf{x}) > 0$이면 페널티가 커지므로, 다봉(Multimodal) 분포에서는 하나의 주요 봉우리에 집중하는 성질(**Mode-Seeking / Zero-Forcing**)을 보인다. 그러나 단봉이면서 비대칭인 분포(로보틱스 비선형 관측·모션 문제의 대다수)에서는 MAP과 달리 $q$의 전체 지지 영역에서 적분하므로 실제 사후 평균과 공분산에 매우 가깝게 수렴한다.

#### 4.1.2 역 KL 발산에서 GVI 손실 범함수 $V(q)$ 및 ELBO 유도
베이즈 정리 $p(\mathbf{x} \mid \mathbf{z}) = \frac{p(\mathbf{x}, \mathbf{z})}{p(\mathbf{z})}$를 역 KL 발산에 대입하여 전개한다.

$$D_{\text{KL}}(q \Vert p) = \int q(\mathbf{x}) \ln\frac{q(\mathbf{x}) \, p(\mathbf{z})}{p(\mathbf{x}, \mathbf{z})} \, d\mathbf{x} = \int q(\mathbf{x}) \ln q(\mathbf{x}) \, d\mathbf{x} - \int q(\mathbf{x}) \ln p(\mathbf{x}, \mathbf{z}) \, d\mathbf{x} + \ln p(\mathbf{z}) \underbrace{\int q(\mathbf{x}) \, d\mathbf{x}}_{= 1}$$

여기서 **증거 하한(Evidence Lower Bound, ELBO)**을 다음과 같이 정의하자.

$$\mathrm{ELBO}(q) \triangleq \mathbb{E}_q\bigl[\ln p(\mathbf{x}, \mathbf{z})\bigr] - \mathbb{E}_q\bigl[\ln q(\mathbf{x})\bigr] = -\mathbb{E}_q\bigl[\phi(\mathbf{x})\bigr] + H(q)$$

단, $\phi(\mathbf{x}) \triangleq -\ln p(\mathbf{x}, \mathbf{z})$는 결합 음의 로그 우도(Negative Log Joint Likelihood), $H(q) \triangleq -\mathbb{E}_q[\ln q(\mathbf{x})]$는 $q$의 미분 엔트로피(Differential Entropy)이다. 그러면 위 등식은 정확히 다음 핵심 항등식으로 정리된다.

$$\ln p(\mathbf{z}) = \mathrm{ELBO}(q) + D_{\text{KL}}(q \Vert p)$$

**ELBO 부등식 증명**: 볼록 함수 $-\ln(u)$에 젠센 부등식(Jensen's Inequality, 또는 Gibbs 부등식 $\ln u \le u - 1$)을 적용하면,

$$D_{\text{KL}}(q \Vert p) = \mathbb{E}_q\left[-\ln\frac{p(\mathbf{x} \mid \mathbf{z})}{q(\mathbf{x})}\right] \ge -\ln\left(\mathbb{E}_q\left[\frac{p(\mathbf{x} \mid \mathbf{z})}{q(\mathbf{x})}\right]\right) = -\ln\left(\int p(\mathbf{x} \mid \mathbf{z}) \, d\mathbf{x}\right) = -\ln(1) = 0$$

이 성립하며(등호는 $q(\mathbf{x}) = p(\mathbf{x} \mid \mathbf{z})$ a.e. 일 때만 성립), 따라서 로그 주변 우도(Log Evidence) $\ln p(\mathbf{z})$는 항상 $\mathrm{ELBO}(q)$ 이상이다.

$$\ln p(\mathbf{z}) = \mathrm{ELBO}(q) + D_{\text{KL}}(q \Vert p) \ge \mathrm{ELBO}(q)$$

데이터 $\mathbf{z}$가 고정되어 있을 때 $\ln p(\mathbf{z})$는 $q$에 무관한 상수이므로, **역 KL 발산 $D_{\text{KL}}(q \Vert p)$을 최소화하는 것은 $\mathrm{ELBO}(q)$를 최대화하는 것과 정확히 동치**이다!

이제 $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$의 미분 엔트로피 $H(q)$를 명시적으로 계산하자. 다변량 가우시안의 로그 밀도는 다음과 같다.

$$\ln q(\mathbf{x}) = -\frac{N}{2}\ln(2\pi) - \frac{1}{2}\ln|\boldsymbol{\Sigma}| - \frac{1}{2}(\mathbf{x} - \boldsymbol{\mu})^T \boldsymbol{\Sigma}^{-1}(\mathbf{x} - \boldsymbol{\mu})$$

여기에 기댓값 $\mathbb{E}_q[\cdot]$을 취하고 트레이스 트릭 $\mathbb{E}_q\bigl[(\mathbf{x}-\boldsymbol{\mu})^T\boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu})\bigr] = \operatorname{tr}\bigl(\boldsymbol{\Sigma}^{-1}\mathbb{E}_q[(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T]\bigr) = \operatorname{tr}(\mathbf{I}_N) = N$을 적용하면,

$$H(q) = -\mathbb{E}_q[\ln q(\mathbf{x})] = \frac{N}{2}\ln(2\pi) + \frac{1}{2}\ln|\boldsymbol{\Sigma}| + \frac{N}{2} = \frac{1}{2}\ln\bigl((2\pi e)^N |\boldsymbol{\Sigma}|\bigr)$$

이를 역 KL 발산 식에 대입하고, $|\boldsymbol{\Sigma}| = |\boldsymbol{\Sigma}^{-1}|^{-1} \implies -\frac{1}{2}\ln|\boldsymbol{\Sigma}| = +\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$임을 사용하면 다음을 얻는다.

$$D_{\text{KL}}(q \Vert p) = \mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}| - \frac{N}{2}\ln(2\pi e) + \ln p(\mathbf{z})$$

$q$에 무관한 상수항 $-\frac{N}{2}\ln(2\pi e) + \ln p(\mathbf{z})$를 제거하면 Barfoot Ch. 6의 핵심 목적 범함수인 **GVI 손실 범함수(Loss Functional)**가 완성된다 (Eq. 6.7).

$$V(q) = \mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|, \qquad \phi(\mathbf{x}) = -\ln p(\mathbf{x}, \mathbf{z})$$

- **물리적·정보이론적 해석**:
  - 첫째 항 $\mathbb{E}_q[\phi(\mathbf{x})]$ (**기대 에너지 / 데이터 적합 항**): 확률 질량을 에너지 $\phi(\mathbf{x})$가 가장 낮은(즉, 결합 우도가 가장 높은) 영역으로 집중시키려 한다. 이 항만 단독으로 최소화하면 $q(\mathbf{x})$는 최빈값 $\hat{\mathbf{x}}_{\text{map}}$에 몰린 디랙 델타 함수 $\delta(\mathbf{x} - \hat{\mathbf{x}}_{\text{map}})$ ($\boldsymbol{\Sigma} \to \mathbf{0}$)로 붕괴한다.
  - 둘째 항 $\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}| = -\frac{1}{2}\ln|\boldsymbol{\Sigma}|$ (**음의 엔트로피 / 과신 방지 항**): 공분산이 0으로 수축하여 $\boldsymbol{\Sigma}^{-1} \to \infty$가 되면 $+\infty$로 발산하며 페널티를 부과해 $q(\mathbf{x})$가 적절한 불확실성(분산)을 유지하도록 밀어낸다.
  - 최적 가우시안 $q^*(\mathbf{x})$는 **"낮은 에너지 영역으로 집중하려는 힘"과 "엔트로피를 넓히려는 힘"의 정확한 균형점**이다.

---

### 4.2 최적화 기법, Stein 보조정리 및 자연 경사 하강(NGD) (Sec. 6.2.2–6.2.4)

이제 $V(q) = V(\boldsymbol{\mu}, \boldsymbol{\Sigma}^{-1})$를 최소화하는 반복적 최적화 법칙을 유도하자. Barfoot은 먼저 미분 없이 직접 미분하는 방식(Sec. 6.2.2)에서 출발해, 이것이 리만 기하학의 **자연 경사 하강(NGD)**과 동일함(Sec. 6.2.3)을 보이고, **Stein 보조정리**로 깔끔한 기대 기울기·기대 헤시안 형태(Sec. 6.2.4)로 정리한다.

#### 4.2.1 $V(q)$의 $\boldsymbol{\mu}$와 $\boldsymbol{\Sigma}^{-1}$에 대한 정확한 미분
기댓값 $\mathbb{E}_q[\phi(\mathbf{x})] = \int q(\mathbf{x})\phi(\mathbf{x})\,d\mathbf{x}$에서 파라미터 $(\boldsymbol{\mu}, \boldsymbol{\Sigma}^{-1})$는 오직 가우시안 밀도 $q(\mathbf{x})$ 내부에만 들어 있다. 라이프니츠 적분 법칙(Leibniz Integral Rule)으로 적분 기호 안쪽의 $q(\mathbf{x})$를 직접 미분하자.

먼저 $\ln q(\mathbf{x}) = -\frac{N}{2}\ln(2\pi) + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}| - \frac{1}{2}(\mathbf{x}-\boldsymbol{\mu})^T\boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu})$를 미분하면,

$$\frac{\partial q(\mathbf{x})}{\partial \boldsymbol{\mu}^T} = q(\mathbf{x}) \frac{\partial \ln q(\mathbf{x})}{\partial \boldsymbol{\mu}^T} = q(\mathbf{x})\,\boldsymbol{\Sigma}^{-1}(\mathbf{x} - \boldsymbol{\mu})$$

$$\frac{\partial^2 q(\mathbf{x})}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}} = q(\mathbf{x})\Bigl(\boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T\boldsymbol{\Sigma}^{-1} - \boldsymbol{\Sigma}^{-1}\Bigr)$$

$$\frac{\partial q(\mathbf{x})}{\partial \boldsymbol{\Sigma}^{-1}} = q(\mathbf{x})\frac{\partial \ln q(\mathbf{x})}{\partial \boldsymbol{\Sigma}^{-1}} = q(\mathbf{x})\left(\frac{1}{2}\boldsymbol{\Sigma} - \frac{1}{2}(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T\right)$$

(여기서 행렬 미분 항등식 $\frac{\partial \ln|\mathbf{A}|}{\partial \mathbf{A}} = \mathbf{A}^{-T}$와 $\frac{\partial (\mathbf{v}^T \mathbf{A} \mathbf{v})}{\partial \mathbf{A}} = \mathbf{v}\mathbf{v}^T$를 사용했다. 대칭 행렬 $\boldsymbol{\Sigma}^{-1}$의 대칭성 제약을 미분 시 명시적으로 반영하면 $\mathbf{G}_{\text{sym}} = \mathbf{G} + \mathbf{G}^T - \mathbf{G} \circ \mathbf{I}$가 되지만, 여기서는 계산된 $\mathbf{G}$ 자체가 이미 대칭이므로 $\mathbf{G}_{\text{sym}} = \mathbf{0} \iff \mathbf{G} = \mathbf{0}$이 되어 정류점 조건은 완전히 동일하다.)

이제 $\phi(\mathbf{x})$를 곱해 적분하고, $\frac{\partial}{\partial \boldsymbol{\Sigma}^{-1}}\left(\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|\right) = \frac{1}{2}\boldsymbol{\Sigma}$를 더하면 $V(q)$의 정확한 1차·2차 도함수를 얻는다 (Eqs. 6.8a–c).

$$\frac{\partial V(q)}{\partial \boldsymbol{\mu}^T} = \frac{\partial}{\partial \boldsymbol{\mu}^T}\mathbb{E}_q[\phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\bigl[(\mathbf{x} - \boldsymbol{\mu})\phi(\mathbf{x})\bigr]$$

$$\frac{\partial^2 V(q)}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}} = \frac{\partial^2}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}}\mathbb{E}_q[\phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\bigl[(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T\phi(\mathbf{x})\bigr]\boldsymbol{\Sigma}^{-1} - \boldsymbol{\Sigma}^{-1}\mathbb{E}_q[\phi(\mathbf{x})]$$

$$\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}} = \frac{\partial}{\partial \boldsymbol{\Sigma}^{-1}}\mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\boldsymbol{\Sigma} = -\frac{1}{2}\mathbb{E}_q\bigl[(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T\phi(\mathbf{x})\bigr] + \frac{1}{2}\boldsymbol{\Sigma}\mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\boldsymbol{\Sigma}$$

두 번째 식과 세 번째 식을 나란히 비교해 보면 **매우 놀라운 대수적 항등식(Eq. 6.9)**이 즉시 드러난다! 세 번째 식의 양변 앞뒤에 $-2\boldsymbol{\Sigma}^{-1}$과 $\boldsymbol{\Sigma}^{-1}$을 곱하면:

$$-2\boldsymbol{\Sigma}^{-1}\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}}\boldsymbol{\Sigma}^{-1} = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\bigl[(\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T\phi(\mathbf{x})\bigr]\boldsymbol{\Sigma}^{-1} - \boldsymbol{\Sigma}^{-1}\mathbb{E}_q[\phi(\mathbf{x})] - \boldsymbol{\Sigma}^{-1} = \frac{\partial^2 V(q)}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}} - \boldsymbol{\Sigma}^{-1}$$

정리하면:

$$\frac{\partial^2 V(q)}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}} = \boldsymbol{\Sigma}^{-1} - 2\boldsymbol{\Sigma}^{-1}\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}}\boldsymbol{\Sigma}^{-1}$$

#### 4.2.2 뉴턴형 업데이트와 국소 단조 감소 증명
정류점(최적해)에서는 $\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}} = \mathbf{0}$이어야 하므로, 위 항등식에서 즉시 고정점(Fixed-Point) 형태의 정밀도 업데이트와 평균 뉴턴 스텝을 얻는다 (Eqs. 6.11–6.13).

$$\boldsymbol{\Sigma}^{-1}_{(i+1)} = \left.\frac{\partial^2 V(q)}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}}\right|_{q^{(i)}} = \boldsymbol{\Sigma}^{-1}_{(i)} + \delta\boldsymbol{\Sigma}^{-1}, \qquad \delta\boldsymbol{\Sigma}^{-1} = -2\boldsymbol{\Sigma}^{-1}_{(i)}\left.\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}}\right|_{q^{(i)}}\boldsymbol{\Sigma}^{-1}_{(i)}$$

$$\boldsymbol{\Sigma}^{-1}_{(i+1)} \delta\boldsymbol{\mu} = -\left.\frac{\partial V(q)}{\partial \boldsymbol{\mu}^T}\right|_{q^{(i)}}, \qquad \boldsymbol{\mu}^{(i+1)} = \boldsymbol{\mu}^{(i)} + \delta\boldsymbol{\mu}$$

**국소 수렴성(단조 감소) 증명**: 현재 반복점 $q^{(i)}$ 주변에서 $V(q^{(i+1)})$을 $\delta\boldsymbol{\mu}$에 대해서는 2차까지, $\delta\boldsymbol{\Sigma}^{-1}$에 대해서는 1차까지 테일러 전개하면 (Eq. 6.10):

$$V(q^{(i+1)}) - V(q^{(i)}) \approx \left(\frac{\partial V}{\partial \boldsymbol{\mu}^T}\right)^T \delta\boldsymbol{\mu} + \frac{1}{2}\delta\boldsymbol{\mu}^T \left(\frac{\partial^2 V}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}}\right)\delta\boldsymbol{\mu} + \operatorname{tr}\left(\frac{\partial V}{\partial \boldsymbol{\Sigma}^{-1}}\delta\boldsymbol{\Sigma}^{-1}\right)$$

위 업데이트 법칙 $\frac{\partial V}{\partial \boldsymbol{\mu}^T} = -\boldsymbol{\Sigma}^{-1}_{(i+1)}\delta\boldsymbol{\mu}$, $\frac{\partial^2 V}{\partial \boldsymbol{\mu}^T\partial\boldsymbol{\mu}} = \boldsymbol{\Sigma}^{-1}_{(i+1)}$, 그리고 $\frac{\partial V}{\partial \boldsymbol{\Sigma}^{-1}} = -\frac{1}{2}\boldsymbol{\Sigma}_{(i)}\delta\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{(i)}$를 대입하면:

$$V(q^{(i+1)}) - V(q^{(i)}) \approx -\frac{1}{2}\delta\boldsymbol{\mu}^T \boldsymbol{\Sigma}^{-1}_{(i+1)}\delta\boldsymbol{\mu} - \frac{1}{2}\operatorname{tr}\bigl(\boldsymbol{\Sigma}_{(i)}\delta\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma}_{(i)}\delta\boldsymbol{\Sigma}^{-1}\bigr)$$

크로네커 곱(Kronecker Product) 항등식 $\operatorname{tr}(\mathbf{A}\mathbf{B}\mathbf{A}\mathbf{B}) = \operatorname{vec}(\mathbf{B})^T (\mathbf{A} \otimes \mathbf{A})\operatorname{vec}(\mathbf{B})$를 적용하자. $\boldsymbol{\Sigma}_{(i)} \succ 0$이면 $\boldsymbol{\Sigma}_{(i)} \otimes \boldsymbol{\Sigma}_{(i)} \succ 0$이고, $\boldsymbol{\Sigma}^{-1}_{(i+1)} \succ 0$인 국소 영역에서는 두 항 모두 음이 아닌 이차형식에 마이너스가 붙어 있으므로:

$$V(q^{(i+1)}) - V(q^{(i)}) \approx -\frac{1}{2}\delta\boldsymbol{\mu}^T \boldsymbol{\Sigma}^{-1}_{(i+1)}\delta\boldsymbol{\mu} - \frac{1}{2}\operatorname{vec}(\delta\boldsymbol{\Sigma}^{-1})^T \bigl(\boldsymbol{\Sigma}_{(i)} \otimes \boldsymbol{\Sigma}_{(i)}\bigr)\operatorname{vec}(\delta\boldsymbol{\Sigma}^{-1}) \le 0$$

등호는 오직 $\delta\boldsymbol{\mu} = \mathbf{0}$이고 $\delta\boldsymbol{\Sigma}^{-1} = \mathbf{0}$인 정류점에서만 성립하므로, 이 업데이트는 국소적으로 $V(q)$를 반드시 감소시키는 강하 방향(Descent Direction)임이 증명된다!

#### 4.2.3 자연 경사 하강(Natural Gradient Descent, NGD)과의 정확한 동치성 (Sec. 6.2.3)
일반적인 유클리드 경사 하강 $\delta\boldsymbol{\alpha} = -\eta \frac{\partial V}{\partial \boldsymbol{\alpha}^T}$은 파라미터 공간의 유클리드 거리를 기준으로 스텝을 제한하지만, 확률분포 공간에서는 **파라미터 표현(예: $\boldsymbol{\Sigma}$ vs $\boldsymbol{\Sigma}^{-1}$)에 불변하는 리만 계량(Riemannian Metric)**인 KL 발산의 2차 근사 — 즉 **피셔 정보 행렬(Fisher Information Matrix, FIM)** $\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}}$로 거리를 재야 한다.

변분 파라미터를 $\boldsymbol{\alpha} = \begin{bmatrix} \boldsymbol{\mu} \\ \operatorname{vec}(\boldsymbol{\Sigma}^{-1}) \end{bmatrix}$로 쌓을 때, 다변량 가우시안 $q(\mathbf{x}; \boldsymbol{\alpha})$의 FIM $\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}} = \mathbb{E}_q\left[\frac{\partial \ln q}{\partial \boldsymbol{\alpha}^T}\frac{\partial \ln q}{\partial \boldsymbol{\alpha}}\right]$은 다음과 같은 블록 대각 행렬이 된다 (Appendix C.1, Eq. 6.19).

$$\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}} = \begin{bmatrix} \boldsymbol{\Sigma}^{-1} & \mathbf{0} \\ \mathbf{0} & \frac{1}{2}(\boldsymbol{\Sigma} \otimes \boldsymbol{\Sigma}) \end{bmatrix}$$

단위 스텝 크기의 **자연 경사 하강(NGD)** 업데이트 $\delta\boldsymbol{\alpha} = -\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}}^{-1}\frac{\partial V(q)}{\partial \boldsymbol{\alpha}^T}$를 전개하면 (Eqs. 6.20–6.22):

$$\begin{bmatrix} \delta\boldsymbol{\mu} \\ \operatorname{vec}(\delta\boldsymbol{\Sigma}^{-1}) \end{bmatrix} = -\begin{bmatrix} \boldsymbol{\Sigma} & \mathbf{0} \\ \mathbf{0} & 2(\boldsymbol{\Sigma}^{-1} \otimes \boldsymbol{\Sigma}^{-1}) \end{bmatrix} \begin{bmatrix} \frac{\partial V(q)}{\partial \boldsymbol{\mu}^T} \\ \operatorname{vec}\left(\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}}\right) \end{bmatrix}$$

- **상단 블록(평균 업데이트)**: $\delta\boldsymbol{\mu} = -\boldsymbol{\Sigma}\frac{\partial V}{\partial \boldsymbol{\mu}^T} \iff \boldsymbol{\Sigma}^{-1}\delta\boldsymbol{\mu} = -\frac{\partial V}{\partial \boldsymbol{\mu}^T}$
- **하단 블록(정밀도 업데이트)**: $\operatorname{vec}(\delta\boldsymbol{\Sigma}^{-1}) = -2(\boldsymbol{\Sigma}^{-1} \otimes \boldsymbol{\Sigma}^{-1})\operatorname{vec}\left(\frac{\partial V}{\partial \boldsymbol{\Sigma}^{-1}}\right)$에 크로네커 항등식 $\operatorname{vec}(\mathbf{A}\mathbf{B}\mathbf{C}) = (\mathbf{C}^T \otimes \mathbf{A})\operatorname{vec}(\mathbf{B})$를 역적용하면,

$$\delta\boldsymbol{\Sigma}^{-1} = -2\boldsymbol{\Sigma}^{-1}\frac{\partial V(q)}{\partial \boldsymbol{\Sigma}^{-1}}\boldsymbol{\Sigma}^{-1}$$

즉, 앞서 대수적 항등식(Eq. 6.9)으로 유도한 뉴턴형 업데이트는 정확히 **다변량 가우시안 통계 다양체(Statistical Manifold) 위에서의 단위 스텝 자연 경사 하강(NGD)**과 일치한다! (유일한 차이는 평균 스텝에 갱신된 $\boldsymbol{\Sigma}^{-1}_{(i+1)}$을 즉시 쓰는 Gauss-Seidel/Newton 변형인지 $\boldsymbol{\Sigma}^{-1}_{(i)}$를 쓰는 동시 NGD인지뿐이며, 정류점과 2차 수렴 구조는 완전히 동일하다.)

#### 4.2.4 Stein 보조정리(Stein's Lemma) 적용과 핵심 GVI 업데이트 공식 (Sec. 6.2.4)
$\phi(\mathbf{x})$가 두 번 미분 가능하고 $|\mathbf{x}| \to \infty$일 때 $q(\mathbf{x})\phi(\mathbf{x}) \to 0$, $q(\mathbf{x})\nabla\phi(\mathbf{x}) \to \mathbf{0}$을 만족한다고 하자. 부분적분(Integration by Parts)을 적용하면 다변량 **Stein 보조정리(Bonnet 정리 & Price 정리, Ch. 2 Sec. 2.2.16)**가 성립한다.

1. **1차 Stein 보조정리 (Bonnet's Theorem)**: $\frac{\partial q}{\partial \mathbf{x}^T} = -q(\mathbf{x})\boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu})$를 이용한 부분적분:

$$\frac{\partial}{\partial \boldsymbol{\mu}^T}\mathbb{E}_q[\phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\bigl[(\mathbf{x}-\boldsymbol{\mu})\phi(\mathbf{x})\bigr] = -\int \frac{\partial q(\mathbf{x})}{\partial \mathbf{x}^T}\phi(\mathbf{x})\,d\mathbf{x} = \int q(\mathbf{x})\frac{\partial \phi(\mathbf{x})}{\partial \mathbf{x}^T}\,d\mathbf{x} = \mathbb{E}_q\bigl[\nabla \phi(\mathbf{x})\bigr]$$

2. **2차 Stein 보조정리 (Price's Theorem)**: 1차 보조정리를 $\nabla\phi(\mathbf{x})$에 한 번 더 적용하면,

$$\frac{\partial^2}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}}\mathbb{E}_q[\phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\Bigl[\bigl((\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T - \boldsymbol{\Sigma}\bigr)\phi(\mathbf{x})\Bigr]\boldsymbol{\Sigma}^{-1} = \mathbb{E}_q\bigl[\nabla^2 \phi(\mathbf{x})\bigr]$$

또한 행렬 미분 연쇄법칙 $\frac{\partial f}{\partial \boldsymbol{\Sigma}} = -\boldsymbol{\Sigma}^{-1}\frac{\partial f}{\partial \boldsymbol{\Sigma}^{-1}}\boldsymbol{\Sigma}^{-1}$을 결합하면 $\boldsymbol{\Sigma}$에 대한 미분 역시 헤시안 기댓값으로 깔끔하게 표현된다.

$$\frac{\partial}{\partial \boldsymbol{\Sigma}}\mathbb{E}_q[\phi(\mathbf{x})] = -\boldsymbol{\Sigma}^{-1}\left(\frac{\partial}{\partial \boldsymbol{\Sigma}^{-1}}\mathbb{E}_q[\phi(\mathbf{x})]\right)\boldsymbol{\Sigma}^{-1} = \frac{1}{2}\frac{\partial^2}{\partial \boldsymbol{\mu}^T \partial \boldsymbol{\mu}}\mathbb{E}_q[\phi(\mathbf{x})] = \frac{1}{2}\mathbb{E}_q\bigl[\nabla^2 \phi(\mathbf{x})\bigr]$$

이를 4.2.2절의 뉴턴형/NGD 업데이트에 대입하면 **GVI의 표준 반복 공식(Eqs. 6.23a–c)**이 완성된다!

$$\boldsymbol{\Sigma}^{-1}_{(i+1)} = \mathbb{E}_{q_i}\bigl[\nabla^2 \phi(\mathbf{x})\bigr]$$

$$\boldsymbol{\Sigma}^{-1}_{(i+1)} \delta\boldsymbol{\mu} = -\mathbb{E}_{q_i}\bigl[\nabla \phi(\mathbf{x})\bigr], \qquad \boldsymbol{\mu}_{(i+1)} = \boldsymbol{\mu}_{(i)} + \delta\boldsymbol{\mu}$$

- **극한 검증 (MAP + Laplace 복원)**: 만약 위 두 기댓값을 $q_i(\mathbf{x})$의 평균 한 점 $\boldsymbol{\mu}_{(i)}$에서만 평가한다면(즉 $\boldsymbol{\Sigma}_{(i)} \to \mathbf{0}$, 1-시그마포인트 근사), $\boldsymbol{\Sigma}^{-1}_{(i+1)} = \nabla^2\phi(\boldsymbol{\mu}_{(i)})$와 $\nabla^2\phi(\boldsymbol{\mu}_{(i)})\delta\boldsymbol{\mu} = -\nabla\phi(\boldsymbol{\mu}_{(i)})$가 되어 **Ch. 4의 MAP 뉴턴법 + 라플라스 공분산 근사**가 정확히 복원된다! 즉, **GVI는 MAP을 일반화하여 기울기와 헤시안을 한 점이 아닌 현재 불확실성 $q_i$ 전체에 걸쳐 가우시안 스무딩(기댓값)한 추정기**이다.

#### 4.2.5 미분 불필요(Derivative-Free) 정식화와 가우스-에르미트 구적법 (Sec. 6.3.3–6.3.4)
만약 $\phi(\mathbf{x})$가 불연속적이거나(예: 절단 손실, 충돌 비용) 도함수 $\nabla\phi, \nabla^2\phi$를 구하기 번거롭다면, Stein 보조정리를 **역방향(Reverse Stein's Lemma)**으로 읽거나(Eqs. 6.52–6.53) $V(q)$를 애초에 4.2.1절의 도함수 없는 형태 그대로 직접 최적화(Sec. 6.3.4, Fig. 6.2의 시계 방향 경로 — $\phi$의 미분 가능성 가정 자체가 불필요!)하면 된다.

$$\mathbb{E}_q[\nabla \phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\bigl[(\mathbf{x} - \boldsymbol{\mu})\phi(\mathbf{x})\bigr]$$

$$\mathbb{E}_q[\nabla^2 \phi(\mathbf{x})] = \boldsymbol{\Sigma}^{-1}\mathbb{E}_q\Bigl[\bigl((\mathbf{x}-\boldsymbol{\mu})(\mathbf{x}-\boldsymbol{\mu})^T - \boldsymbol{\Sigma}\bigr)\phi(\mathbf{x})\Bigr]\boldsymbol{\Sigma}^{-1}$$

이 기댓값들은 가우시안 시그마포인트 / **구적법(Gaussian Cubature)** $\mathbf{x}_\ell = \boldsymbol{\mu} + \sqrt{\boldsymbol{\Sigma}}\,\boldsymbol{\xi}_\ell$ (가중치 $w_\ell$, $\sum_\ell w_\ell = 1$)으로 평가한다.

- **Unscented Transformation (UT)**: $2N_k + 1$개 점, $w_0 = \frac{\kappa}{N_k + \kappa}$, $w_\ell = \frac{1}{2(N_k + \kappa)}$ ($\ell = 1, \dots, 2N_k$).
- **Spherical Cubature**: $2N_k$개 점, $w_\ell = \frac{1}{2N_k}$, $\boldsymbol{\xi}_\ell = \pm \sqrt{N_k}\mathbf{1}_\ell$ ($\kappa = 0$인 UT와 동일).
- **$M$차 가우스-에르미트 구적법 (Gauss-Hermite Cubature)**: 1차원당 $M$개 점의 텐서 곱으로 $M^{N_k}$개의 점을 생성하며, 각 변수별 차수 $d_i \le 2M - 1$인 다항식 적분을 **정확하게(Exact)** 계산한다.
- **중요 주의점**: 전체 상태 차원 $N$이 수천~수만인 배치 추정에서는 $M^N$이 지수 폭발하여 불가능하지만, 바로 다음 절의 **ESGVI**에서는 팩터 하나의 국소 차원 $N_k$ (예: 2~12)에만 적용하므로 $M^{N_k}$가 완전히 실용적이다!

---

### 4.3 정확한 희소성(ESGVI)과 Takahashi 재귀 (Sec. 6.3.1–6.3.2)

#### 4.3.1 팩터 그래프 분해가 보장하는 정확한 희소성 (No Approximation!)
로보틱스 상태추정(배치 궤적 추정, SLAM)에서 결합 확률분포는 국소 팩터들의 곱 $p(\mathbf{x}, \mathbf{z}) = \prod_{k=1}^K p(\mathbf{x}_k, \mathbf{z}_k)$으로 분해되므로, 결합 에너지 $\phi(\mathbf{x}) = -\ln p(\mathbf{x}, \mathbf{z})$는 다음과 같이 팩터별 합으로 분해된다 (Eqs. 6.32, 6.34).

$$\phi(\mathbf{x}) = \sum_{k=1}^K \phi_k(\mathbf{x}_k), \qquad \mathbf{x}_k = \mathbf{P}_k \mathbf{x}$$

여기서 $\mathbf{P}_k \in \{0, 1\}^{N_k \times N}$는 전체 상태 $\mathbf{x}$에서 $k$번째 팩터에 속한 소수의 변수 $\mathbf{x}_k$만 추출하는 사영 행렬(Projection Matrix)이다. 기댓값의 선형성과 연쇄법칙 $\nabla_{\mathbf{x}}\phi_k(\mathbf{P}_k\mathbf{x}) = \mathbf{P}_k^T \nabla_{\mathbf{x}_k}\phi_k(\mathbf{x}_k)$을 적용하고, $\phi_k(\mathbf{x}_k)$가 $\mathbf{x}_k$ 이외의 변수에는 의존하지 않으므로 나머지 변수를 적분 소거(Marginalize Out)하면, **어떠한 근사도 없이** 전체 기댓값이 국소 주변 가우시안 $q_k(\mathbf{x}_k) = \mathcal{N}(\boldsymbol{\mu}_k, \boldsymbol{\Sigma}_{kk})$에 대한 저차원 기댓값으로 축약된다!

$$q_k(\mathbf{x}_k) = \mathcal{N}(\boldsymbol{\mu}_k, \boldsymbol{\Sigma}_{kk}), \qquad \boldsymbol{\mu}_k = \mathbf{P}_k \boldsymbol{\mu}, \qquad \boldsymbol{\Sigma}_{kk} = \mathbf{P}_k \boldsymbol{\Sigma} \mathbf{P}_k^T$$

$$\mathbb{E}_q[\phi(\mathbf{x})] = \sum_{k=1}^K \mathbb{E}_{q_k}\bigl[\phi_k(\mathbf{x}_k)\bigr]$$

$$\mathbb{E}_q\bigl[\nabla \phi(\mathbf{x})\bigr] = \sum_{k=1}^K \mathbf{P}_k^T \, \mathbb{E}_{q_k}\bigl[\nabla_{\mathbf{x}_k}\phi_k(\mathbf{x}_k)\bigr]$$

$$\boldsymbol{\Sigma}^{-1} = \mathbb{E}_q\bigl[\nabla^2 \phi(\mathbf{x})\bigr] = \sum_{k=1}^K \mathbf{P}_k^T \, \mathbb{E}_{q_k}\bigl[\nabla^2_{\mathbf{x}_k}\phi_k(\mathbf{x}_k)\bigr]\mathbf{P}_k$$

이 세 식이 바로 **ESGVI(Exactly Sparse Gaussian Variational Inference)**의 핵심 정리이다!
1. **정확한 희소성(Exact Sparsity)**: $\boldsymbol{\Sigma}^{-1}$의 희소 패턴(Sparsity Pattern)은 $\mathbf{P}_k^T (\cdot) \mathbf{P}_k$의 합으로만 결정되므로, MAP(Gauss-Newton)의 정보 행렬과 **완벽히 동일한 희소 구조**(예: 배치 궤적 추정의 블록 삼중대각 행렬, SLAM의 화살촉 행렬)를 모든 반복에서 일정하게 유지한다.
2. **국소 블록만의 필요성**: $\mathbb{E}_{q_k}[\cdot]$을 계산하기 위해 필요한 공분산 정보는 전체 밀집 행렬 $\boldsymbol{\Sigma}$가 아니라 **오직 $\boldsymbol{\Sigma}^{-1}$의 0이 아닌 블록 위치에 해당하는 주변 공분산 블록 $\boldsymbol{\Sigma}_{kk} = \mathbf{P}_k\boldsymbol{\Sigma}\mathbf{P}_k^T$뿐**이다!
3. 또한 미분 불필요 역 Stein 공식도 각 팩터의 주변 분포 $q_k$ 수준에서 독립적으로 적용할 수 있으므로, **미분 불필요 + 정확한 희소성**을 동시에 달성한다!

#### 4.3.2 Takahashi 재귀(Takahashi's Recursion): 전체 역행렬 없이 $O(N)$으로 주변 공분산 추출 (Sec. 6.3.2)
ESGVI에서 유일하게 남은 병목은 "희소 정밀도 행렬 $\boldsymbol{\Sigma}^{-1}$로부터 어떻게 전체 밀집 역행렬 $\boldsymbol{\Sigma}$를 구하지 않고 필요한 주변 블록 $\boldsymbol{\Sigma}_{kk}$만 빠르게 계산할 것인가?"이다. 해답은 고전 수치선형대수의 보석인 **Takahashi 재귀(Takahashi et al., 1973)**이다.

먼저 매 반복마다 선형 시스템 $\boldsymbol{\Sigma}^{-1}\delta\boldsymbol{\mu} = \mathbf{r}$을 풀기 위해 희소 $\mathbf{L}\mathbf{D}\mathbf{L}^T$ 분해(또는 Cholesky 분해 $\boldsymbol{\Sigma}^{-1} = \tilde{\mathbf{L}}\tilde{\mathbf{L}}^T$, 단 $\tilde{\mathbf{L}} = \mathbf{L}\mathbf{D}^{1/2}$)를 이미 수행한다.

$$\boldsymbol{\Sigma}^{-1} = \mathbf{L}\mathbf{D}\mathbf{L}^T$$

여기서 $\mathbf{L}$은 주대각이 1인 희소 단위 하삼각 행렬(Unit Lower-Triangular), $\mathbf{D}$는 대각(또는 블록 대각) 행렬이다. 이 분해 하나로 다음 세 가지를 한 번에 얻는다.
- **평균 업데이트**: $(\mathbf{L}\mathbf{D})\mathbf{v} = \mathbf{r}$ (전진 대입) 후 $\mathbf{L}^T\delta\boldsymbol{\mu} = \mathbf{v}$ (후진 대입).
- **손실 함수의 로그 행렬식(공짜!)**: $\ln|\mathbf{L}| = 0$이므로,

$$\ln|\boldsymbol{\Sigma}^{-1}| = \ln|\mathbf{L}\mathbf{D}\mathbf{L}^T| = \ln|\mathbf{D}| = \sum_{i=1}^N \ln d_{ii}$$

- **Takahashi 방정식 유도**: 정의 $\mathbf{L}\mathbf{D}\mathbf{L}^T\boldsymbol{\Sigma} = \mathbf{I}$에서 양변 왼쪽에 $\mathbf{D}^{-1}\mathbf{L}^{-1}$을 곱하면 $\mathbf{L}^T\boldsymbol{\Sigma} = \mathbf{D}^{-1}\mathbf{L}^{-1}$이고, 양변을 전치하면 $\boldsymbol{\Sigma}\mathbf{L} = \mathbf{L}^{-T}\mathbf{D}^{-1}$이다. 이제 양변에 $\boldsymbol{\Sigma} - \boldsymbol{\Sigma}\mathbf{L}$을 더하면 **Takahashi 방정식(Eq. 6.45)**을 얻는다.

$$\boldsymbol{\Sigma} = \mathbf{L}^{-T}\mathbf{D}^{-1} + \boldsymbol{\Sigma}(\mathbf{I} - \mathbf{L})$$

이 방정식의 구조가 경이로운 이유는 두 행렬의 삼각 구조 때문이다.
- $\mathbf{L}$이 단위 하삼각 행렬이므로 $\mathbf{L}^{-T}$는 **주대각이 모두 1인 상삼각 행렬**이다. 따라서 $\mathbf{L}^{-T}\mathbf{D}^{-1}$은 **엄격한 하삼각 영역($j > k$)에서는 완전히 0이고, 주대각($j = k$)에서는 정확히 $\mathbf{D}_{k,k}^{-1}$**이다! 즉, $\mathbf{L}^{-T}$를 아예 계산할 필요가 없다!
- $\mathbf{I} - \mathbf{L}$은 **엄격한 하삼각 행렬**이므로, 아래에서 위로(인덱스 $K$부터 $1$까지) 후진 대입(Backward Substitution)하면 $\boldsymbol{\Sigma}$의 하삼각 및 대각 블록($j \ge k$)이 순차적으로 계산된다 (Eq. 6.48d).

$$\boldsymbol{\Sigma}_{j,k} = \delta(j, k)\mathbf{D}_{j,k}^{-1} - \sum_{\ell = k+1}^{K} \boldsymbol{\Sigma}_{j,\ell}\mathbf{L}_{\ell,k} \qquad (j \ge k)$$

(단, $\boldsymbol{\Sigma}$는 대칭이므로 상삼각 블록은 $\boldsymbol{\Sigma}_{j,\ell} = \boldsymbol{\Sigma}_{\ell,j}^T$로 즉시 참조한다. 블록 삼중대각 궤적 문제에서는 $\boldsymbol{\Sigma}_{K,K} = \mathbf{D}_{K,K}^{-1}$, $\boldsymbol{\Sigma}_{K,K-1} = -\boldsymbol{\Sigma}_{K,K}\mathbf{L}_{K,K-1}$, $\boldsymbol{\Sigma}_{K-1,K-1} = \mathbf{D}_{K-1,K-1}^{-1} - \boldsymbol{\Sigma}_{K-1,K}\mathbf{L}_{K,K-1}$ 순서로 $O(N)$ 만에 완료된다!)

**Erisman & Tinney (1975) 닫힘 성질(Closure Property)**: 위 합계에서 $\mathbf{L}_{\ell,k} \neq \mathbf{0}$인 항만 살아남는다. 그렇다면 $\mathbf{L}$의 0이 아닌 위치 $(j, k)$에 해당하는 $\boldsymbol{\Sigma}_{j,k}$만 계산할 때, 우변에 등장하는 모든 $\boldsymbol{\Sigma}_{j,\ell}$ 역시 **반드시 $\mathbf{L}$의 0이 아닌 위치 집합에 속할까?** 그렇다! Cholesky/$\mathbf{L}\mathbf{D}\mathbf{L}^T$ 소거 규칙("사각형의 네 꼭짓점 규칙")에 의해, 동일한 열 $k$에서 $\mathbf{L}_{\ell,k} \neq \mathbf{0}$이고 $\mathbf{L}_{j,k} \neq \mathbf{0}$이라면 소거 과정에서 반드시 채움(Fill-in)이 일어나 $\mathbf{L}_{j,\ell} \neq \mathbf{0}$ (또는 $j < \ell$이면 $\mathbf{L}_{\ell,j} \neq \mathbf{0}$)이 이미 성립한다. 따라서 **$\mathbf{L}$의 비영(Nonzero) 지지 집합 위에서 Takahashi 재귀는 완벽히 닫혀 있으며**, $\boldsymbol{\Sigma}^{-1}$의 모든 비영 블록은 $\mathbf{L}$의 비영 집합의 부분집합이므로, **ESGVI에 필요한 모든 $\boldsymbol{\Sigma}_{kk}$를 전체 $\boldsymbol{\Sigma}$를 절대 계산하지 않고 $\mathbf{L}\mathbf{D}\mathbf{L}^T$와 동일한 점근적 복잡도(궤적 추정 시 $O(N)$)로 추출**할 수 있다!

---

### 4.4 확장 이론: 대안 손실 범함수(ESGVI-GN), 공분산 양정치 제약 및 일반화 EM (Sec. 6.4)

#### 4.4.1 대안 손실 범함수와 ESGVI-GN (Sec. 6.4.1)
비선형 최소제곱 형태 $\phi(\mathbf{x}) = \frac{1}{2}\mathbf{e}(\mathbf{x})^T \mathbf{W}^{-1} \mathbf{e}(\mathbf{x})$에서 젠센 부등식(Jensen's Inequality)을 적용하면,

$$\frac{1}{2}\mathbb{E}_q[\mathbf{e}(\mathbf{x})]^T \mathbf{W}^{-1} \mathbb{E}_q[\mathbf{e}(\mathbf{x})] \le \frac{1}{2}\mathbb{E}_q\bigl[\mathbf{e}(\mathbf{x})^T \mathbf{W}^{-1} \mathbf{e}(\mathbf{x})\bigr]$$

이 성립한다(양변의 차이를 양의 **젠센 갭(Jensen Gap)**이라 한다). 기댓값을 이차형식 안쪽으로 밀어 넣은 대안 손실 범함수 $V'(q)$를 정의하자 (Eq. 6.69).

$$V'(q) = \frac{1}{2}\mathbb{E}_q[\mathbf{e}(\mathbf{x})]^T \mathbf{W}^{-1} \mathbb{E}_q[\mathbf{e}(\mathbf{x})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$$

기대 오차를 $\mathbb{E}_{q^{(i+1)}}[\mathbf{e}(\mathbf{x})] \approx \bar{\mathbf{e}}^{(i)} + \bar{\mathbf{E}}^{(i)}\delta\boldsymbol{\mu}$로 선형화하면(여기서 $\bar{\mathbf{e}}^{(i)} = \mathbb{E}_{q_i}[\mathbf{e}(\mathbf{x})]$, $\bar{\mathbf{E}}^{(i)} = \mathbb{E}_{q_i}\left[\frac{\partial \mathbf{e}(\mathbf{x})}{\partial \mathbf{x}}\right]$), **ESGVI-GN** 업데이트를 얻는다 (Eqs. 6.74–6.75).

$$\boldsymbol{\Sigma}^{-1}_{(i+1)} = \bar{\mathbf{E}}^{(i)T} \mathbf{W}^{-1} \bar{\mathbf{E}}^{(i)}, \qquad \boldsymbol{\Sigma}^{-1}_{(i+1)}\delta\boldsymbol{\mu} = -\bar{\mathbf{E}}^{(i)T}\mathbf{W}^{-1}\bar{\mathbf{e}}^{(i)}$$

이 변형의 3가지 실무적 장점:
1. **통계적 자코비안(Statistical Jacobian)으로 구적 차수 절반 절감**: Stein 보조정리로 $\bar{\mathbf{E}}_k = \mathbb{E}_{q_k}\left[\frac{\partial \mathbf{e}_k}{\partial \mathbf{x}_k}\right] = \mathbb{E}_{q_k}\bigl[\mathbf{e}_k(\mathbf{x}_k)(\mathbf{x}_k - \boldsymbol{\mu}_k)^T\bigr]\boldsymbol{\Sigma}_{kk}^{-1}$를 계산하면, 피적분함수가 $\mathbf{e}_k^T \mathbf{W}_k^{-1} \mathbf{e}_k$ (오차의 제곱) 대신 $\mathbf{e}_k$ (1차)만 포함하므로 가우스-에르미트 구적법의 필요 차수 $M$이 크게 줄어든다.
2. **양정치성(PSD) 자동 보장**: $\bar{\mathbf{E}}^T\mathbf{W}^{-1}\bar{\mathbf{E}} \succeq \mathbf{0}$이므로 초기 추정치가 나빠도 역공분산이 부정치(Indefinite)로 깨지지 않는다.
3. **보수적(Conservative) 공분산**: 임의의 비영 벡터 $\mathbf{a}$에 대해 젠센 부등식을 한 번 더 적용하면 (Eq. 6.80),

$$0 < \mathbf{a}^T \underbrace{\mathbb{E}_q\left[\frac{\partial \mathbf{e}}{\partial \mathbf{x}}\right]^T \mathbf{W}^{-1} \mathbb{E}_q\left[\frac{\partial \mathbf{e}}{\partial \mathbf{x}}\right]}_{\boldsymbol{\Sigma}^{-1}\text{ from }V'(q)} \mathbf{a} \;\le\; \mathbf{a}^T \mathbb{E}_q\left[\frac{\partial \mathbf{e}}{\partial \mathbf{x}}^T \mathbf{W}^{-1} \frac{\partial \mathbf{e}}{\partial \mathbf{x}}\right]\mathbf{a} \;\approx\; \mathbf{a}^T \underbrace{\mathbb{E}_q\left[\frac{\partial^2 \phi}{\partial \mathbf{x}^T \partial \mathbf{x}}\right]}_{\boldsymbol{\Sigma}^{-1}\text{ from }V(q)}\mathbf{a}$$

즉, ESGVI-GN의 정보 행렬은 전체 ESGVI보다 작으므로 공분산은 더 크고 보수적이며(역 KL의 과신 경향을 완화), 전체 ESGVI를 위한 빠르고 미분 불필요한 전처리기(Preprocessor)로 매우 유용하다.

#### 4.4.2 정밀도 행렬의 양정치성 제약 (Sec. 6.4.3)
표준 GVI는 비제약 최적화로 정식화되어 있어, 초기 추정치가 최적해에서 매우 멀리 떨어져 있으면 $\mathbb{E}_{q_i}[\nabla^2 \phi(\mathbf{x})]$가 양정치(Positive Definite)가 되지 않을 수 있다. 실무에서는 두 가지 해법을 사용한다.
1. **MAP + Laplace 웜스타트(Warm-Start)**: 먼저 Ch. 4의 MAP(Gauss-Newton/LM)으로 수렴시킨 뒤 라플라스 공분산으로 초기화하여 GVI를 소수 반복만 실행한다(매우 빠르고 안정적).
2. **제약된 자연 경사 하강 (Constrained NGD, Goudar et al. 2022)**: NGD 기하학을 활용해 리만 스텝 크기(Backtracking Line Search)나 지수 사상(Retraction)으로 $\boldsymbol{\Sigma}^{-1} \succ 0$을 매 반복 엄격히 유지한다.

#### 4.4.3 일반화 EM(Generalized EM) 기반 파라미터 학습 (Sec. 6.4.2)
이제 상태 $\mathbf{x}$뿐만 아니라 센서 잡음 공분산, 바이어스, 동역학 행렬 같은 미지의 파라미터 $\boldsymbol{\theta}$까지 동시에 학습하자. 관측 데이터의 음의 로그 주변 우도 $-\ln p(\mathbf{z} \mid \boldsymbol{\theta})$는 4.1.2절의 ELBO 항등식에 의해 다음과 같이 정확히 분해된다 (Eq. 6.81).

$$-\ln p(\mathbf{z} \mid \boldsymbol{\theta}) = \underbrace{-D_{\text{KL}}\bigl(q(\mathbf{x}) \Vert p(\mathbf{x} \mid \mathbf{z}, \boldsymbol{\theta})\bigr)}_{\le 0} + \underbrace{V(q \mid \boldsymbol{\theta})}_{-\mathrm{ELBO}(q, \boldsymbol{\theta})}$$

여기서 $V(q \mid \boldsymbol{\theta}) = \mathbb{E}_q[\phi(\mathbf{x} \mid \boldsymbol{\theta})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$는 $-\ln p(\mathbf{z} \mid \boldsymbol{\theta})$의 상한(Upper Bound)이다. 따라서 **기댓값 최대화(Expectation-Maximization, EM)** 알고리즘은 $V(q \mid \boldsymbol{\theta})$를 교대 최소화함으로써 데이터의 음의 로그 우도 $-\ln p(\mathbf{z} \mid \boldsymbol{\theta})$를 단조 감소시킨다.

1. **E-Step (Expectation Step)**: 현재 파라미터 $\boldsymbol{\theta}$를 고정하고, **ESGVI**를 실행해 $\min_q V(q \mid \boldsymbol{\theta})$를 풀어 잠재 상태의 가우시안 근사 사후 분포 $q(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$와 주변 블록 $q_k(\mathbf{x}_k)$를 구한다.
2. **M-Step (Minimization Step)**: $q(\mathbf{x})$를 고정하고 $\boldsymbol{\theta}$에 대해 $V(q \mid \boldsymbol{\theta})$를 최소화한다. 엔트로피 항 $\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$은 $\boldsymbol{\theta}$에 무관하므로, 팩터 분해 $\phi(\mathbf{x} \mid \boldsymbol{\theta}) = \sum_{k=1}^K \phi_k(\mathbf{x}_k \mid \boldsymbol{\theta})$를 대입하면 **M-Step 역시 정확한 희소성을 그대로 유지**한다 (Eq. 6.84)!

$$\frac{\partial V(q \mid \boldsymbol{\theta})}{\partial \boldsymbol{\theta}} = \frac{\partial}{\partial \boldsymbol{\theta}}\mathbb{E}_q\bigl[\phi(\mathbf{x} \mid \boldsymbol{\theta})\bigr] = \sum_{k=1}^K \mathbb{E}_{q_k}\left[\frac{\partial}{\partial \boldsymbol{\theta}}\phi_k(\mathbf{x}_k \mid \boldsymbol{\theta})\right] = \mathbf{0}$$

- **구체적 예 — 미지의 관측 잡음 공분산 $\mathbf{W}$ 학습 (Eqs. 6.85–6.87)**:
  $\phi(\mathbf{x} \mid \mathbf{W}) = \frac{1}{2}\sum_{k=1}^K \bigl(\mathbf{e}_k(\mathbf{x}_k)^T \mathbf{W}^{-1}\mathbf{e}_k(\mathbf{x}_k) - \ln|\mathbf{W}^{-1}|\bigr)$을 $\mathbf{W}^{-1}$로 미분해 0으로 놓으면,

$$\frac{\partial V(q \mid \mathbf{W})}{\partial \mathbf{W}^{-1}} = \frac{1}{2}\sum_{k=1}^K \mathbb{E}_{q_k}\bigl[\mathbf{e}_k(\mathbf{x}_k)\mathbf{e}_k(\mathbf{x}_k)^T\bigr] - \frac{K}{2}\mathbf{W} = \mathbf{0} \implies \mathbf{W} = \frac{1}{K}\sum_{k=1}^K \mathbb{E}_{q_k}\bigl[\mathbf{e}_k(\mathbf{x}_k)\mathbf{e}_k(\mathbf{x}_k)^T\bigr]$$

  전체 $\boldsymbol{\Sigma}$ 없이 E-Step에서 Takahashi 재귀로 이미 구해둔 국소 주변 분포 $q_k$와 구적법만으로 닫힌 형태(Closed-Form) 업데이트가 끝난다!

---

### 4.5 선형 시스템 복원, 시스템 식별 및 비선형 스테레오 카메라 벤치마크 (Sec. 6.5–6.6)

#### 4.5.1 Ch. 3 배치 선형-가우시안(LG) 해의 정확한 복원 (Sec. 6.5.1)
리프팅된(Lifted) 선형-가우시안 배치 모델 $\mathbf{x} = \mathbf{A}(\mathbf{B}\mathbf{u} + \mathbf{w})$, $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{n}$ ($\mathbf{w} \sim \mathcal{N}(\mathbf{0}, \mathbf{Q})$, $\mathbf{n} \sim \mathcal{N}(\mathbf{0}, \mathbf{R})$)의 결합 에너지는 이차 함수이다.

$$\phi(\mathbf{x}) = \frac{1}{2}(\mathbf{B}\mathbf{u} - \mathbf{A}^{-1}\mathbf{x})^T \mathbf{Q}^{-1}(\mathbf{B}\mathbf{u} - \mathbf{A}^{-1}\mathbf{x}) + \frac{1}{2}(\mathbf{y} - \mathbf{C}\mathbf{x})^T \mathbf{R}^{-1}(\mathbf{y} - \mathbf{C}\mathbf{x})$$

$q(\mathbf{x}) = \mathcal{N}(\hat{\mathbf{x}}, \hat{\mathbf{P}})$에 대해 GVI 조건 $\hat{\mathbf{P}}^{-1} = \mathbb{E}_q[\nabla^2\phi]$와 $\mathbb{E}_q[\nabla\phi] = \mathbf{0}$을 해석적으로 계산하면 (Eqs. 6.91a–b):

$$\hat{\mathbf{P}}^{-1} = \underbrace{\mathbf{A}^{-T}\mathbf{Q}^{-1}\mathbf{A}^{-1} + \mathbf{C}^T\mathbf{R}^{-1}\mathbf{C}}_{\text{block-tridiagonal}}, \qquad \hat{\mathbf{P}}^{-1}\hat{\mathbf{x}} = \mathbf{A}^{-T}\mathbf{Q}^{-1}\mathbf{B}\mathbf{u} + \mathbf{C}^T\mathbf{R}^{-1}\mathbf{y}$$

이는 **Ch. 3의 배치 LG 추정기 및 RTS 스무더(Rauch-Tung-Striebel Smoother)와 단 한 글자도 다르지 않게 정확히 일치**한다! 선형-가우시안 세계에서는 실제 사후 분포가 가우시안이므로 $D_{\text{KL}}(q^* \Vert p) = 0$이 되어 GVI, MAP, Full Bayesian이 완전히 합치한다.

#### 4.5.2 EM 기반 선형 시불변(LTI) 시스템 식별 (System Identification, Sec. 6.5.2)
이산시간 LTI 시스템 $\mathbf{x}_k = \boldsymbol{A}\mathbf{x}_{k-1} + \boldsymbol{B}\mathbf{u}_k + \mathbf{w}_k$ ($\mathbf{w}_k \sim \mathcal{N}(\mathbf{0}, \boldsymbol{Q})$), $\mathbf{y}_k = \boldsymbol{C}\mathbf{x}_k + \mathbf{n}_k$ ($\mathbf{n}_k \sim \mathcal{N}(\mathbf{0}, \boldsymbol{R})$), 초기 사전 $\check{\mathbf{x}}_0 = \mathbf{x}_0 + \mathbf{w}_0$ ($\mathbf{w}_0 \sim \mathcal{N}(\mathbf{0}, \check{\mathbf{P}}_0)$)에서 미지의 시스템 파라미터 전체 $\boldsymbol{\theta} = \{\boldsymbol{A}, \boldsymbol{B}, \boldsymbol{C}, \check{\mathbf{P}}_0, \boldsymbol{Q}, \boldsymbol{R}\}$를 입출력 데이터만으로 학습하는 문제(Shumway & Stoffer 1982; Ghahramani & Hinton 1996 — 연속 상태 HMM의 Baum-Welch 알고리즘)가 ESGVI-EM의 특수 사례로 풀린다.

- **E-Step**: 고정된 $\boldsymbol{\theta}$로 RTS/Cholesky 스무더(ESGVI)를 풀어 궤적 평균 $\hat{\mathbf{x}}_k$와 **주대각 블록 $\hat{\mathbf{P}}_k$ 및 1칸 인접 부대각 블록 $\hat{\mathbf{P}}_{k,k-1}$**만 추출한다.
- **M-Step**: $\mathbb{E}_q[\mathbf{x}_k\mathbf{x}_k^T] = \hat{\mathbf{x}}_k\hat{\mathbf{x}}_k^T + \hat{\mathbf{P}}_k$와 $\mathbb{E}_q[\mathbf{x}_k\mathbf{x}_{k-1}^T] = \hat{\mathbf{x}}_k\hat{\mathbf{x}}_{k-1}^T + \hat{\mathbf{P}}_{k,k-1}$을 대입해 $\mathbb{E}_q[\partial\phi/\partial\boldsymbol{\theta}] = \mathbf{0}$을 풀면 다음 닫힌 형태 업데이트를 얻는다 (Eqs. 6.99, 6.101).

$$\begin{bmatrix} \boldsymbol{A} & \boldsymbol{B} \end{bmatrix} = \begin{bmatrix} \sum_{k=1}^K \bigl(\hat{\mathbf{x}}_k\hat{\mathbf{x}}_{k-1}^T + \hat{\mathbf{P}}_{k,k-1}\bigr) & \sum_{k=1}^K \hat{\mathbf{x}}_k\mathbf{u}_k^T \end{bmatrix} \begin{bmatrix} \sum_{k=1}^K \bigl(\hat{\mathbf{x}}_{k-1}\hat{\mathbf{x}}_{k-1}^T + \hat{\mathbf{P}}_{k-1}\bigr) & \sum_{k=1}^K \hat{\mathbf{x}}_{k-1}\mathbf{u}_k^T \\ \sum_{k=1}^K \mathbf{u}_k\hat{\mathbf{x}}_{k-1}^T & \sum_{k=1}^K \mathbf{u}_k\mathbf{u}_k^T \end{bmatrix}^{-1}$$

$$\boldsymbol{C} = \left(\sum_{k=0}^K \mathbf{y}_k \hat{\mathbf{x}}_k^T\right)\left(\sum_{k=0}^K \bigl(\hat{\mathbf{x}}_k\hat{\mathbf{x}}_k^T + \hat{\mathbf{P}}_k\bigr)\right)^{-1}$$

$$\check{\mathbf{P}}_0 = (\hat{\mathbf{x}}_0 - \check{\mathbf{x}}_0)(\hat{\mathbf{x}}_0 - \check{\mathbf{x}}_0)^T + \hat{\mathbf{P}}_0$$

$$\boldsymbol{Q} = \frac{1}{K}\sum_{k=1}^K \Bigl((\hat{\mathbf{x}}_k - \boldsymbol{A}\hat{\mathbf{x}}_{k-1} - \boldsymbol{B}\mathbf{u}_k)(\hat{\mathbf{x}}_k - \boldsymbol{A}\hat{\mathbf{x}}_{k-1} - \boldsymbol{B}\mathbf{u}_k)^T + \hat{\mathbf{P}}_k - \hat{\mathbf{P}}_{k,k-1}\boldsymbol{A}^T - \boldsymbol{A}\hat{\mathbf{P}}_{k,k-1}^T + \boldsymbol{A}\hat{\mathbf{P}}_{k-1}\boldsymbol{A}^T\Bigr)$$

$$\boldsymbol{R} = \frac{1}{K+1}\sum_{k=0}^K \Bigl((\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)(\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)^T + \boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T\Bigr)$$

- **Ch. 5 적응형 공분산 추정과의 결정적 부호 차이 (p. 230)**: Ch. 5의 혁신(Innovation) 기반 추정에서는 관측 오차와 **비상관(Uncorrelated)**인 예측 상태 $\check{\mathbf{x}}_k$를 쓰므로 $\boldsymbol{R} \approx \frac{1}{K}\sum \mathbf{e}_{y,k}\mathbf{e}_{y,k}^T - \boldsymbol{C}\check{\mathbf{P}}_k\boldsymbol{C}^T$처럼 상태 공분산을 **빼주어 축소(Deflation)**한다. 반면 EM에서는 이미 관측 $\mathbf{y}_k$를 반영해 오차와 **상관된(Correlated)** 스무딩 상태 $\hat{\mathbf{x}}_k$를 쓰므로 잔차 외적이 과소추정되어 있으며, 이를 보상하기 위해 $+\boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T$를 **더해주어 팽창(Inflation)**한다!

#### 4.5.3 칼만 필터 보정 단계와 비선형 스테레오 카메라 벤치마크 (Sec. 6.6)
단일 타임스텝의 칼만 필터 보정 단계($\phi(\mathbf{x}) = \frac{1}{2}(\mathbf{x}-\check{\mathbf{x}})^T\check{\mathbf{P}}^{-1}(\mathbf{x}-\check{\mathbf{x}}) + \frac{1}{2}(\mathbf{y}-\mathbf{g}(\mathbf{x}))^T\mathbf{R}^{-1}(\mathbf{y}-\mathbf{g}(\mathbf{x}))$)에 GVI와 ESGVI-GN을 적용하면 Ch. 4 필터들과의 정확한 위계 관계가 드러난다 (Eqs. 6.105–6.108).

- **전체 GVI 보정 단계**:
  $\mathbf{P}_{\text{op}} \leftarrow \bigl(\check{\mathbf{P}}^{-1} + \mathbb{E}_q[\mathbf{G}^T\mathbf{R}^{-1}\mathbf{G}]\bigr)^{-1}$, $\mathbf{x}_{\text{op}} \leftarrow \mathbf{x}_{\text{op}} + \mathbf{P}_{\text{op}}\bigl(\mathbb{E}_q[\mathbf{G}^T\mathbf{R}^{-1}(\mathbf{y}-\mathbf{g}(\mathbf{x}))] + \check{\mathbf{P}}^{-1}(\check{\mathbf{x}}-\mathbf{x}_{\text{op}})\bigr)$
- **ESGVI-GN (SMW 항등식 변환 칼만 형태)**:
  기대 관측 $\bar{\mathbf{g}} = \mathbb{E}_q[\mathbf{g}(\mathbf{x})]$와 통계적 자코비안 $\bar{\mathbf{G}} = \mathbb{E}_q\left[\frac{\partial\mathbf{g}}{\partial\mathbf{x}}\right] = \mathbb{E}_q\bigl[(\mathbf{g}(\mathbf{x})-\bar{\mathbf{g}})(\mathbf{x}-\mathbf{x}_{\text{op}})^T\bigr]\mathbf{P}_{\text{op}}^{-1}$을 사용하면,

$$\mathbf{K} = \check{\mathbf{P}}\bar{\mathbf{G}}^T\bigl(\mathbf{R} + \bar{\mathbf{G}}\check{\mathbf{P}}\bar{\mathbf{G}}^T\bigr)^{-1}, \qquad \mathbf{P}_{\text{op}} \leftarrow (\mathbf{I} - \mathbf{K}\bar{\mathbf{G}})\check{\mathbf{P}}, \qquad \mathbf{x}_{\text{op}} \leftarrow \check{\mathbf{x}} + \mathbf{K}\bigl(\mathbf{y} - \bar{\mathbf{g}} - \bar{\mathbf{G}}(\check{\mathbf{x}} - \mathbf{x}_{\text{op}})\bigr)$$

- **ISPKF vs GVI의 본질적 차이**: Ch. 4의 반복 시그마포인트 칼만 필터(ISPKF)는 시그마포인트를 **사전 공분산 $\check{\mathbf{P}}$**로부터 생성하는 **사전 통계적 선형화(Prior Statistical Linearization)**인 반면, GVI는 반복마다 점차 정밀해지는 **사후 공분산 $\mathbf{P}_{\text{op}}$**로부터 시그마포인트를 생성하는 **사후 통계적 선형화(Posterior Statistical Linearization, García-Fernández et al. 2015)**이다!

**비선형 스테레오 카메라 정량 벤치마크 (Sec. 6.6.2, Figs. 6.3–6.5)**:
Ch. 4.1.1의 대표 비선형 벤치마크 $y_{\text{meas}} = \frac{fb}{x_{\text{true}}} - 0.6\,\text{[pixel]}$ ($x_{\text{true}} = 26\,\text{[m]}$)에 대해 GVI($M=3$ 가우스-에르미트 시그마포인트), MAP/IEKF($M=1$), ISPKF, 그리고 실제 베이즈 사후 분포 $p(x \mid y)$를 비교한 결과는 다음과 같다.

| 추정기 (Estimator) | 단일 시행 사후 평균 추정치 $\hat{x}$ [m] | 실제 사후 평균 $\bar{x} = 24.7770$ 대비 오차 | 100,000회 몬테카를로 평균 편향 $\hat{e}_{\text{mean}}$ | 비고 (후방 분포 근사 특성) |
| :--- | :---: | :---: | :---: | :--- |
| **True Full Bayesian ($\bar{x}$)** | `24.7770` | `0.0000` | `~0 cm` | 비대칭 비가우시안 실제 사후 분포 |
| **MAP / IEKF ($M=1$)** | `24.5694` | `-0.2076` | **`-33.0 cm`** | 최빈값만 탐색 → 강한 체계적 편향 및 $V(q)$ 최적점 미달 |
| **ISPKF (Prior Stat. Lin.)** | `24.7414` | `-0.0356` | **`-3.84 cm`** | 사전 공분산 $\check{P}$ 기반 선형화로 MAP보다 크게 개선 |
| **GVI ($M=3$ Cubature)** | **`24.7792`** | **`+0.0022`** | **`+0.28 cm`** | **편향 100배 이상 감소**, 평균 제곱 오차 $\hat{e}_{\text{sq}} \approx 4.28\,\text{m}^2$, 실제 사후 PDF 형상과 시각적 최근접 |

특히 Fig. 6.3의 $(\mu, \sigma^{-2})$ 등고선 그래프에서 MAP은 $V(q)$의 진짜 최솟값에 도달하지 못한 채 빗겨나 멈추는 반면, GVI는 평균과 역분산을 결합 최적화하여 $V(q)$의 정확한 최솟값에 수렴한다. MAP/IEKF와 GVI의 유일한 구현 차이는 기댓값 평가에 쓰는 시그마포인트 개수($M=1$ vs $M \ge 3$)뿐이라는 점에서, **GVI는 MAP보다 근사 정도가 훨씬 적은 자연스러운 상위 일반화**임을 확인할 수 있다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 변분 추론에서 정방향 KL $D_{\text{KL}}(p \Vert q)$ 대신 역방향 KL $D_{\text{KL}}(q \Vert p)$을 쓰는가? 그리고 $V(q)$에서 $\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$ 항이 빠지면 어떤 파국이 일어나는가?**
> - *생각해볼 점*: 정방향 KL의 이론적 해(Moment Matching)는 매우 매력적인데 왜 실전 알고리즘에서는 역방향 KL을 택하는가? 또한 $V(q) = \mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$에서 엔트로피 항을 지우면 $\boldsymbol{\Sigma}$는 어떻게 변하는가?
> - *핵심 힌트 및 해설*: $D_{\text{KL}}(p \Vert q) = \mathbb{E}_p[\ln p - \ln q]$는 알지 못하는 비가우시안 사후 분포 $p(\mathbf{x} \mid \mathbf{z})$에 대해 기댓값을 취해야 하므로 고차원 문제에서 직접 계산이 불가능하다. 반면 $D_{\text{KL}}(q \Vert p)$는 기댓값이 우리가 아는 가우시안 $q(\mathbf{x})$에 대해 취해지고, 미지의 정규화 상수 $\ln p(\mathbf{z})$가 덧셈 상수로 분리되어 소거된다. 만약 $\frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$ 항을 제거하고 $\mathbb{E}_q[\phi(\mathbf{x})]$만 최소화하면, $\phi(\mathbf{x})$가 최소인 점 $\hat{\mathbf{x}}_{\text{map}}$에 모든 확률 질량을 몰아넣는 것이 항상 유리하므로 $\boldsymbol{\Sigma} \to \mathbf{0}$ (디랙 델타 분포)로 붕괴하며, 결국 점 추정(MAP)으로 퇴화한다.

> **고민 2. Stein 보조정리 공식 $\boldsymbol{\Sigma}^{-1}_{(i+1)} = \mathbb{E}_{q_i}[\nabla^2 \phi(\mathbf{x})]$에서 어떤 극한 조건을 취하면 고전 MAP + Laplace 근사가 정확히 복원되는가? 반대로 $\phi(\mathbf{x})$가 이차(선형-가우시안)일 때는 왜 $\boldsymbol{\Sigma}$의 크기에 무관하게 1번에 정확한 해가 나오는가?**
> - *생각해볼 점*: $q_i(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}_i, \boldsymbol{\Sigma}_i)$의 공분산 $\boldsymbol{\Sigma}_i$가 기댓값에 미치는 영향을 테일러 전개 관점에서 따져보라.
> - *핵심 힌트 및 해설*: $\nabla\phi(\mathbf{x})$와 $\nabla^2\phi(\mathbf{x})$를 $\boldsymbol{\mu}_i$ 주변에서 테일러 전개해 기댓값을 취하면, 1차 홀수 모멘트는 0이고 2차 짝수 모멘트 $\frac{1}{2}\operatorname{tr}(\boldsymbol{\Sigma}_i \nabla^3\phi)$ 및 $\frac{1}{2}\operatorname{tr}(\boldsymbol{\Sigma}_i \nabla^4\phi)$ 항이 살아남는다. (1) $\boldsymbol{\Sigma}_i \to \mathbf{0}$ 극한(또는 $M=1$ 시그마포인트)을 취하면 모든 고차 보정항이 사라져 정확히 MAP 뉴턴 스텝과 라플라스 헤시안으로 환원된다. (2) 반대로 선형-가우시안 시스템에서는 $\phi(\mathbf{x})$가 정확한 2차 다항식이므로 $\nabla^3\phi \equiv 0$, $\nabla^4\phi \equiv 0$이며, $\boldsymbol{\Sigma}_i$ 값과 무관하게 기댓값이 점 평가와 일치하여 단 1스텝 만에 Ch. 3의 정확한 배치 LG 해에 도달한다.

> **고민 3. 기존 변분 추론의 대표 기법인 평균장 근사(Mean-Field VI: $q(\mathbf{x}) = \prod_i q_i(x_i)$)는 변수 간 상관관계를 인위적으로 끊어 공분산을 심각하게 과소추정한다. 반면 ESGVI는 어떻게 "완전히 밀집된 공분산 $\boldsymbol{\Sigma}$를 허용하면서도" 정확한 희소성($O(N)$)을 잃지 않는가?**
> - *생각해볼 점*: $\boldsymbol{\Sigma}^{-1}$이 희소해도 그 역행렬 $\boldsymbol{\Sigma}$는 거의 모든 성분이 0이 아닌 밀집 행렬이다. 그런데 왜 ESGVI는 $\boldsymbol{\Sigma}$ 전체가 필요 없는가?
> - *핵심 힌트 및 해설*: 비밀은 **조건부 독립(정밀도 행렬 $\boldsymbol{\Sigma}^{-1}$의 희소성)과 주변 공분산의 국소성**에 있다. $\phi(\mathbf{x}) = \sum_k \phi_k(\mathbf{x}_k)$가 국소 팩터 합으로 분해되므로, $\mathbb{E}_q[\nabla^2\phi_k(\mathbf{x}_k)]$를 계산할 때 $k$번째 팩터에 참여하는 변수 $\mathbf{x}_k$ 이외의 모든 변수는 확률적분 성질에 의해 **근사 없이 정확하게** 적분 소거되어 국소 주변 분포 $q_k(\mathbf{x}_k) = \mathcal{N}(\boldsymbol{\mu}_k, \boldsymbol{\Sigma}_{kk})$만 남는다. 즉, ESGVI는 $\boldsymbol{\Sigma}$의 비대각 원소들을 0으로 강제하지 않으므로(Mean-Field와 달리 변수 간 장거리 상관관계를 모두 유지!) 과소추정이 없으며, 계산 시에는 Takahashi 재귀로 $\mathbf{L}$의 비영 패턴에 해당하는 $\boldsymbol{\Sigma}_{kk}$ 블록만 뽑아 쓰므로 $O(N)$ 복잡도를 지킨다.

> **고민 4. Takahashi 방정식 $\boldsymbol{\Sigma} = \mathbf{L}^{-T}\mathbf{D}^{-1} + \boldsymbol{\Sigma}(\mathbf{I} - \mathbf{L})$에서 왜 $\mathbf{L}^{-T}$를 전혀 계산하지 않고도 $\boldsymbol{\Sigma}$의 하삼각 블록을 정확히 구할 수 있는가? $2 \times 2$ 블록 행렬로 직접 손검증해 보라.**
> - *생각해볼 점*: $\mathbf{L} = \begin{bmatrix} \mathbf{I} & \mathbf{0} \\ \mathbf{L}_{21} & \mathbf{I} \end{bmatrix}$, $\mathbf{D} = \operatorname{diag}(\mathbf{D}_1, \mathbf{D}_2)$일 때 $\boldsymbol{\Sigma}^{-1} = \mathbf{L}\mathbf{D}\mathbf{L}^T$의 역행렬 블록 $\boldsymbol{\Sigma}_{22}, \boldsymbol{\Sigma}_{21}, \boldsymbol{\Sigma}_{11}$을 Takahashi 공식으로 계산하고, 직접 블록 역행렬과 대조해 보라.
> - *핵심 힌트 및 해설*: $\mathbf{L}^{-T} = \begin{bmatrix} \mathbf{I} & -\mathbf{L}_{21}^T \\ \mathbf{0} & \mathbf{I} \end{bmatrix}$이므로 $\mathbf{L}^{-T}\mathbf{D}^{-1} = \begin{bmatrix} \mathbf{D}_1^{-1} & -\mathbf{L}_{21}^T\mathbf{D}_2^{-1} \\ \mathbf{0} & \mathbf{D}_2^{-1} \end{bmatrix}$가 되어 하삼각 $(2,1)$ 위치는 0, 주대각은 각각 $\mathbf{D}_1^{-1}, \mathbf{D}_2^{-1}$이다. 이제 후진 대입하면 (1) $\boldsymbol{\Sigma}_{22} = \mathbf{D}_2^{-1}$, (2) $\boldsymbol{\Sigma}_{21} = -\boldsymbol{\Sigma}_{22}\mathbf{L}_{21} = -\mathbf{D}_2^{-1}\mathbf{L}_{21}$, (3) $\boldsymbol{\Sigma}_{11} = \mathbf{D}_1^{-1} - \boldsymbol{\Sigma}_{12}\mathbf{L}_{21} = \mathbf{D}_1^{-1} + \mathbf{L}_{21}^T\mathbf{D}_2^{-1}\mathbf{L}_{21}$을 얻는다. 실제로 $\boldsymbol{\Sigma}^{-1} = \begin{bmatrix} \mathbf{D}_1 & \mathbf{D}_1\mathbf{L}_{21}^T \\ \mathbf{L}_{21}\mathbf{D}_1 & \mathbf{L}_{21}\mathbf{D}_1\mathbf{L}_{21}^T + \mathbf{D}_2 \end{bmatrix}$에 이 $\boldsymbol{\Sigma}$를 곱하면 정확히 $\mathbf{I}$가 나온다!

> **고민 5. EM 기반 LTI 시스템 식별(Sec. 6.5.2)의 관측 잡음 공분산 추정식 $\boldsymbol{R} = \frac{1}{K+1}\sum_{k=0}^K \bigl((\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)(\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)^T + \boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T\bigr)$에서 $+\boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T$ 항의 부호가 왜 마이너스($-$)가 아니라 플러스($+$)인가?**
> - *생각해볼 점*: 참 상태 $\mathbf{x}_k$를 알 때의 잔차 $\mathbf{n}_k = \mathbf{y}_k - \boldsymbol{C}\mathbf{x}_k$와 스무딩 추정치 $\hat{\mathbf{x}}_k$를 넣은 잔차 $\hat{\mathbf{n}}_k = \mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k$의 관계를 $\mathbf{x}_k = \hat{\mathbf{x}}_k + \delta\mathbf{x}_k$ ($\delta\mathbf{x}_k \sim \mathcal{N}(\mathbf{0}, \hat{\mathbf{P}}_k)$)로 전개해 기댓값을 취해 보라.
> - *핵심 힌트 및 해설*: $\mathbf{y}_k - \boldsymbol{C}\mathbf{x}_k = (\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k) - \boldsymbol{C}\delta\mathbf{x}_k$이므로, $q(\mathbf{x}_k) = \mathcal{N}(\hat{\mathbf{x}}_k, \hat{\mathbf{P}}_k)$ 하에서 기댓값을 취하면 교차항 $\mathbb{E}_q[\delta\mathbf{x}_k] = \mathbf{0}$이 사라지고 $\mathbb{E}_q[(\mathbf{y}_k - \boldsymbol{C}\mathbf{x}_k)(\mathbf{y}_k - \boldsymbol{C}\mathbf{x}_k)^T] = (\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)(\mathbf{y}_k - \boldsymbol{C}\hat{\mathbf{x}}_k)^T + \boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T$가 된다. 물리적으로도 스무더 추정치 $\hat{\mathbf{x}}_k$는 관측치 $\mathbf{y}_k$에 이미 맞춰져(과적합 방향으로 끌어당겨져) 있으므로 경험적 잔차 외적만 쓰면 $\boldsymbol{R}$이 실제보다 작게 추정된다. 따라서 사후 불확실성 $+\boldsymbol{C}\hat{\mathbf{P}}_k\boldsymbol{C}^T$를 더해 편향을 정확히 보정한다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **선행 챕터 토대**: [Ch. 2 확률론 기초](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch02_probability_primer.md) (`book-state-estimation-ch02`)의 KL 발산, 미분 엔트로피, Stein 보조정리가 Ch. 6의 직접적 수학 도구이며, [Ch. 3 선형-가우시안 추정](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch03_linear_gaussian_estimation.md) (`book-state-estimation-ch03`)의 블록 삼중대각 배치 해와 RTS 스무더는 Ch. 6의 정확한 선형 특수 사례로 복원된다.
- **Ch. 4–5와의 패러다임 대비**: [Ch. 4 비선형 비가우시안 추정](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch04_nonlinear_non_gaussian_estimation.md) (`book-state-estimation-ch04`)의 MAP/IEKF(1-점 근사) 및 ISPKF(사전 통계적 선형화)를 사후 통계적 선형화 기반의 GVI로 일반화하며, [Ch. 5 비이상성 처리](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch05_handling_nonidealities.md) (`book-state-estimation-ch05`)의 M-Estimation 및 적응형 공분산 추정을 단일 변분 EM 프레임워크 안에서 파라미터 학습 문제로 통합한다.
- **후속 3D 리 군(Lie Group) 및 연속시간 확장**: 본 챕터의 유클리드 공간 ESGVI는 [Ch. 8 행렬 리 군](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch08_matrix_lie_groups.md) (`book-state-estimation-ch08`)의 $SE(3)$ 집중 가우시안(Concentrated Gaussian) 위에서의 변분 추론(Barfoot et al. 2020, Wong et al. 2020) 및 [Ch. 11 연속시간 상태추정](file:///home/robot/projects/edu_ws/notes/books/state_estimation_for_robotics/ch11_continuous_time_estimation.md) (`book-state-estimation-ch11`)의 가우시안 프로세스(GP) 궤적 변분 추정으로 자연스럽게 확장된다.
- **최신 로보틱스·AI 논문 연결**:
  - **로봇 SLAM·LIO**: [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/2022_xu_fast_lio2.md) (`paper-2022-xu-fast-lio2`)와 같은 고속 반복 확장 칼만 필터(IEKF) 백엔드는 1-시그마포인트 GVI에 해당하며, 비선형성·불확실성 정합이 극심한 LiDAR-관성·UWB-시각 융합에서는 ESGVI 기반의 제약 NGD 추정기가 공분산 일관성을 획기적으로 개선한다.
  - **생성형 로봇 정책·변분 오토인코더**: ELBO 최대화와 역 KL 최소화 원리는 VAE, 변분 스코어 기반 확산 모델([Diffusion Policy](file:///home/robot/projects/edu_ws/notes/papers/2024_chi_diffusion_policy.md), `paper-2024-chi-diffusion-policy`), 그리고 리만 기하학 기반 자연 정책 경사(NPG/TRPO)의 핵심 이론적 뿌리이다.

## 7. 핵심 정리 체크리스트
- [ ] 역 KL 발산 $D_{\text{KL}}(q \Vert p)$로부터 $\ln p(\mathbf{z}) = \mathrm{ELBO}(q) + D_{\text{KL}}(q \Vert p) \ge \mathrm{ELBO}(q)$와 $V(q) = \mathbb{E}_q[\phi(\mathbf{x})] + \frac{1}{2}\ln|\boldsymbol{\Sigma}^{-1}|$을 막힘없이 유도할 수 있다.
- [ ] 다변량 가우시안의 FIM $\boldsymbol{\mathcal{I}}_{\boldsymbol{\alpha}} = \operatorname{blkdiag}(\boldsymbol{\Sigma}^{-1}, \frac{1}{2}(\boldsymbol{\Sigma}\otimes\boldsymbol{\Sigma}))$을 이용한 NGD가 뉴턴형 GVI 업데이트와 일치함을 보이고, Stein 보조정리로 $\boldsymbol{\Sigma}^{-1}_{(i+1)} = \mathbb{E}_{q_i}[\nabla^2\phi]$, $\boldsymbol{\Sigma}^{-1}_{(i+1)}\delta\boldsymbol{\mu} = -\mathbb{E}_{q_i}[\nabla\phi]$를 유도할 수 있다.
- [ ] 역 Stein 보조정리와 가우스-에르미트 구적법으로 미분 불필요(Derivative-Free) GVI를 구성하는 원리를 설명할 수 있다.
- [ ] 팩터 분해 $\phi(\mathbf{x}) = \sum_k \phi_k(\mathbf{P}_k\mathbf{x})$ 하에서 ESGVI가 평균장 근사 없이 정확한 희소성을 유지하는 이유와, Takahashi 재귀가 $\mathbf{L}\mathbf{D}\mathbf{L}^T$로부터 $O(N)$ 복잡도로 필요한 주변 블록 $\boldsymbol{\Sigma}_{kk}$만 추출하는 원리(닫힘 성질)를 설명할 수 있다.
- [ ] ESGVI-GN의 통계적 자코비안·보수적 공분산 성질, 일반화 EM을 통한 미지의 노이즈 공분산 및 LTI 시스템 식별, 그리고 비선형 스테레오 카메라 벤치마크에서 GVI가 MAP/IEKF·ISPKF보다 월등히 낮은 편향을 달성하는 이유를 설명할 수 있다.
