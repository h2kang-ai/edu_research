---
id: "book-state-estimation-ch02"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 2"
title: "Ch. 2 확률론 기초 (Primer on Probability Theory: 가우시안 · 정보행렬 · 슈어 보완 · SMW · Stein 보조정리 · GP)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Gaussian", "Schur Complement", "Information Matrix", "SMW Identity", "Stein's Lemma", "KL Divergence", "CRLB", "FIM", "Mahalanobis", "Isserlis", "Gaussian Process"]
summary: "베이즈 상태추정의 수학적 도구 상자인 확률밀도·정보이론·CRLB, 슈어 보완을 통한 다변량 가우시안 조건부 추론과 정보 형식, 선형·비선형 변수 변환과 정규화 곱 융합, LDU/UDL 분해 기반 SMW 항등식, 2판 신설 Stein 보조정리·마할라노비스 거리·KL 발산, Isserlis 정리 및 연속시간 가우시안 프로세스(GP)를 단계별로 유도합니다."
relations:
  - target: "book-state-estimation-ch01"
    type: "builds_on"
    label: "확률적 상태 표현"
---

## 1. 챕터 핵심 요약
> 상태추정의 본질은 불확실성을 지닌 상태와 센서 측정을 **확률밀도함수(PDF)**로 표현하고, **베이즈 정리(Bayes' Rule)**를 통해 사후 밀도를 갱신하는 데 있습니다. 일반적인 PDF의 베이즈 추론은 고차원 적분(주변화) 때문에 계산이 불가능한 경우가 많지만, **다변량 가우시안(Multivariate Gaussian)**으로 제한하면 **슈어 보완(Schur Complement)**, **정보 형식(Information Form)**, **Sherman–Morrison–Woodbury(SMW) 항등식**을 통해 모든 추론·융합·선형 전파가 닫힌 선형대수 연산으로 환원됩니다. 나아가 2판에서 대폭 보강된 **KL 발산**, **마할라노비스 거리($\chi^2$)**, **Stein 보조정리(Stein's Lemma)**, 그리고 **가우시안 프로세스(GP)**는 Ch. 3의 연속시간 추정, Ch. 5의 일관성·이상치 검증, Ch. 6의 변분 추론(GVI)을 떠받치는 핵심 수학 엔진입니다.

## 2. 대표 블록다이어그램 (확률론·가우시안 추론 도구 체계)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 2 확률론 및 다변량 가우시안 추론 도구 연결 구조">
    <defs>
      <marker id="arr-se2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
      </marker>
    </defs>

    <!-- Left: General PDF Foundations -->
    <rect x="18" y="20" width="210" height="170" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="2"/>
    <text x="123" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">일반 확률밀도 (Sec. 2.1)</text>
    <text x="123" y="68" text-anchor="middle" font-size="11" fill="#334155">• Bayes' Rule &amp; Marginalization</text>
    <text x="123" y="88" text-anchor="middle" font-size="11" fill="#334155">• LOTUS &amp; Moments (μ, Σ)</text>
    <text x="123" y="108" text-anchor="middle" font-size="11" fill="#334155">• Entropy H, Mutual Info I</text>
    <text x="123" y="128" text-anchor="middle" font-size="11" fill="#334155">• KL Divergence D_KL(q ‖ p)</text>
    <text x="123" y="148" text-anchor="middle" font-size="11" fill="#334155">• CRLB &amp; Fisher Info (FIM)</text>
    <text x="123" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369a1">일반 적분 ∫ p(y|x)p(x)dx 난제</text>

    <!-- Center: Multivariate Gaussian Core -->
    <rect x="275" y="16" width="310" height="178" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="430" y="40" text-anchor="middle" font-size="13.5" font-weight="800" fill="#065f46">다변량 가우시안 핵심 대수 (Sec. 2.2)</text>

    <rect x="292" y="52" width="132" height="54" rx="7" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
    <text x="358" y="72" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">공분산 형식</text>
    <text x="358" y="92" text-anchor="middle" font-size="11" fill="#065f46">(μ, Σ) : 주변화 쉬움</text>

    <rect x="436" y="52" width="132" height="54" rx="7" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
    <text x="502" y="72" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">정보 형식 (2ed)</text>
    <text x="502" y="92" text-anchor="middle" font-size="11" fill="#065f46">(Σ⁻¹μ, Σ⁻¹) : 융합 쉬움</text>

    <rect x="292" y="116" width="276" height="64" rx="7" fill="#d1fae5" stroke="#059669" stroke-width="1.4"/>
    <text x="430" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">Schur Complement &amp; SMW (LDU = UDL)</text>
    <text x="430" y="154" text-anchor="middle" font-size="10.8" fill="#047857">• 조건부 p(x|y) 닫힌해 (칼만 필터 원형)</text>
    <text x="430" y="170" text-anchor="middle" font-size="10.8" fill="#047857">• 정규화 곱 융합 (Σ⁻¹ = ∑ Σₖ⁻¹) · 선형 전파</text>

    <!-- Right: Advanced Gaussian Tools -->
    <rect x="632" y="20" width="210" height="170" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="737" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">심화 가우시안 정리</text>
    <text x="737" y="68" text-anchor="middle" font-size="11" fill="#5b21b6">• Mahalanobis &amp; χ²(N) (2ed)</text>
    <text x="737" y="88" text-anchor="middle" font-size="11" fill="#5b21b6">• Stein's Lemma (2ed → Ch. 6)</text>
    <text x="737" y="108" text-anchor="middle" font-size="11" fill="#5b21b6">• Isserlis' Theorem (고차 모멘트)</text>
    <text x="737" y="128" text-anchor="middle" font-size="11" fill="#5b21b6">• 비선형 전파 (선형화 vs UT/MC)</text>
    <text x="737" y="148" text-anchor="middle" font-size="11" fill="#5b21b6">• Cholesky 다변량 샘플링</text>
    <text x="737" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#6d28d9">Ch. 4·5·6 비선형·일관성·GVI 토대</text>

    <!-- Bottom: Continuous-Time GP -->
    <rect x="130" y="228" width="600" height="72" rx="11" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="430" y="254" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">연속시간 확장: Gaussian Process (Sec. 2.3)</text>
    <text x="430" y="274" text-anchor="middle" font-size="11.5" fill="#1d4ed8">x(t) ~ GP(μ(t), Σ(t, t′))  |  백색잡음 w(t) ~ GP(0, Q δ(t − t′))</text>
    <text x="430" y="291" text-anchor="middle" font-size="10.5" fill="#3b82f6">임의 시점 τ 주변화 → x(τ) ~ N(μ(τ), Σ(τ, τ)) · Ch. 3.4 희소 GP 궤적 추정의 출발점</text>

    <!-- Arrows -->
    <line x1="228" y1="105" x2="275" y2="105" stroke="#334155" stroke-width="2" marker-end="url(#arr-se2)"/>
    <line x1="585" y1="105" x2="632" y2="105" stroke="#334155" stroke-width="2" marker-end="url(#arr-se2)"/>
    <line x1="430" y1="194" x2="430" y2="228" stroke="#334155" stroke-width="2" marker-end="url(#arr-se2)"/>
  </svg>
  <p class="diagram-caption">그림 1. 일반 확률밀도 공리에서 출발해 다변량 가우시안의 공분산·정보 이원 구조, 심화 정리, 연속시간 GP로 확장되는 Ch. 2 핵심 개념 지도</p>
</div>

## 3. 일반 확률밀도함수와 정보·추정 한계 (Sec. 2.1)

### 3.1 확률밀도 공리, 주변화, 베이즈 정리 (Sec. 2.1.1–2.1.2)
연속 확률변수 $x \in [a, b] \subset \mathbb{R}^N$의 **확률밀도함수(PDF)** $p(x) \ge 0$는 **전체 확률의 공리(Axiom of Total Probability)**를 만족합니다.

$$\int_a^b p(x)\,dx = 1, \qquad \Pr(c \le x \le d) = \int_c^d p(x)\,dx$$

누적분포함수(CDF)는 $P(x) = \Pr(x' \le x) = \int_{-\infty}^x p(x')\,dx'$이며, 연속 변수에서는 확률값 자체($\Pr$)가 아니라 **밀도(Density)** $p(x)$로 작업하므로 $p(x)$의 값은 $1$보다 클 수 있습니다(적분값만 $1$).

두 변수 $(x, y)$의 결합 밀도는 항상 조건부 밀도와 주변 밀도의 곱으로 인수분해됩니다.

$$p(x, y) = p(x \mid y)\,p(y) = p(y \mid x)\,p(x)$$

이 한 줄의 항등식에서 두 핵심 연산이 즉시 도출됩니다.
1. **주변화(Marginalization)**: 관심 없는 변수를 전체 영역에 대해 적분해 제거합니다.

$$p(y) = \int p(x, y)\,dx = \int p(x \mid y)\,p(y)\,dx = p(y)\underbrace{\int p(x \mid y)\,dx}_{=1}$$

2. **베이즈 정리(Bayes' Rule)**: 사전 밀도(Prior) $p(x)$와 센서 관측 모델(Likelihood) $p(y \mid x)$로부터 사후 밀도(Posterior) $p(x \mid y)$를 추론합니다.

$$p(x \mid y) = \frac{p(y \mid x)\,p(x)}{p(y)} = \frac{p(y \mid x)\,p(x)}{\int p(y \mid x)\,p(x)\,dx}$$

분모의 증거(Evidence) $p(y) = \int p(y \mid x)\,p(x)\,dx$는 고차원 비선형 문제에서 닫힌 적분이 불가능한 경우가 많아, 이후 챕터에서 가우시안 근사(Ch. 3–4), 샘플링(Ch. 4), 변분 추론(Ch. 6)을 도입하는 직접적 동기가 됩니다.

### 3.2 기댓값(LOTUS), 모멘트, 독립 vs 비상관 (Sec. 2.1.3–2.1.4)
확률변수 $x$의 임의 함수 $f(x)$에 대한 기댓값은 **LOTUS(Law of the Unconscious Statistician)**로 계산합니다.

$$\mathbb{E}[f(x)] = \int f(x)\,p(x)\,dx$$

행렬 함수 $F(x) = [f_{ij}(x)]$의 기댓값은 원소별 적분 $\mathbb{E}[F(x)] = [\mathbb{E}[f_{ij}(x)]]$으로 정의됩니다. 이를 이용해 핵심 모멘트를 정의합니다.
- **0차 모멘트**: $\int p(x)\,dx = 1$
- **1차 모멘트 (평균, Mean)**: $\mu = \mathbb{E}[x] = \int x\,p(x)\,dx \in \mathbb{R}^N$
- **2차 중심 모멘트 (공분산, Covariance)**: $\Sigma = \mathbb{E}[(x-\mu)(x-\mu)^\top] \in \mathbb{R}^{N\times N}$ (대칭 양반정치)
- **상호 공분산 (Cross-Covariance)**: $\text{cov}(x, y) = \mathbb{E}[(x - \mathbb{E}[x])(y - \mathbb{E}[y])^\top] = \mathbb{E}[xy^\top] - \mathbb{E}[x]\mathbb{E}[y]^\top$

**통계적 독립(Statistically Independent)**은 $p(x,y) = p(x)p(y)$를 뜻하고, **비상관(Uncorrelated)**은 $\text{cov}(x,y) = \mathbf{0}$(즉 $\mathbb{E}[xy^\top] = \mathbb{E}[x]\mathbb{E}[y]^\top$)을 뜻합니다. 일반적으로 `독립 ⇒ 비상관`이지만 역은 성립하지 않습니다(예: $x \sim \mathcal{N}(0,1), y = x^2$). 단, **결합 가우시안**에서는 둘이 완벽히 동치입니다(Sec. 4.1 참조).

> **표본 공분산과 베셀 보정(Bessel's Correction, Sec. 2.1.8)**: $N$개의 독립 표본 $\{x_{i,\text{meas}}\}_{i=1}^N$으로 평균과 공분산을 추정할 때 $\Sigma_{\text{meas}} = \frac{1}{N-1}\sum_{i=1}^N (x_{i,\text{meas}} - \mu_{\text{meas}})(x_{i,\text{meas}} - \mu_{\text{meas}})^\top$에서 분모에 $N$ 대신 $N-1$을 쓰는 이유는 표본 평균 $\mu_{\text{meas}}$ 자체가 같은 데이터로 계산되어 자유도가 1 줄어든 편향(Bias)을 제거해 불편 추정량(Unbiased Estimator)으로 만들기 위함입니다.

### 3.3 섀넌 엔트로피, 상호정보량, KL 발산 (Sec. 2.1.5–2.1.6, 2ed 신규)
확률밀도의 불확실성 크기와 두 분포 간 차이를 정량화하는 세 가지 핵심 정보이론 범함수(Functional)입니다.

1. **섀넌 엔트로피 (Shannon Information / Differential Entropy)**:

$$H(x) = -\mathbb{E}[\ln p(x)] = -\int p(x)\ln p(x)\,dx$$

2. **상호정보량 (Mutual Information)**: 한 변수를 관측했을 때 다른 변수의 불확실성이 얼마나 줄어드는지 측정합니다.

$$I(x, y) = \mathbb{E}\!\left[\ln \frac{p(x, y)}{p(x)p(y)}\right] = \iint p(x, y)\ln \frac{p(x, y)}{p(x)p(y)}\,dx\,dy = H(x) + H(y) - H(x, y) \ge 0$$

$x, y$가 독립이면 $\ln(1) = 0$이 되어 $I(x, y) = 0$입니다.

3. **쿨백-라이블러 발산 (KL Divergence, 2ed 신규)**: 기준 분포 $p(x)$ 대비 근사 분포 $q(x)$의 차이를 측정합니다(Barfoot 표기: $\text{KL}(p_2 \Vert p_1)$에서 $p_2 = q$, $p_1 = p$).

$$D_{\text{KL}}(q \Vert p) = -\int q(x)\ln\frac{p(x)}{q(x)}\,dx = \int q(x)\ln\frac{q(x)}{p(x)}\,dx \ge 0$$

- **핵심 성질**: $D_{\text{KL}}(q \Vert p) = 0 \iff q = p$ (거의 모든 곳). 그러나 **비대칭($D_{\text{KL}}(q \Vert p) \neq D_{\text{KL}}(p \Vert q)$)**이고 삼각부등식을 만족하지 않으므로 엄밀한 거리(Metric)가 아닙니다. 특히 **Reverse KL** $D_{\text{KL}}(q \Vert p)$는 Ch. 6 변분 추론(GVI)에서 $p$의 최빈값에 집중(Mode-Seeking)하는 가우시안 근사를 찾을 때 목적함수로 직접 최소화됩니다.

### 3.4 크래머-라오 하한(CRLB)과 피셔 정보행렬(FIM) (Sec. 2.1.10 & 2.2.14)
결정론적 참 파라미터 $\theta$에 의존하는 밀도 $p(x \mid \theta)$에서 표본 $x_{\text{meas}}$를 얻었을 때, 임의의 **불편 추정량(Unbiased Estimator)** $\hat{\theta}$ ($\mathbb{E}[\hat{\theta} - \theta] = \mathbf{0}$)이 달성할 수 있는 정밀도의 근본적 물리 하한이 **CRLB(Cramér–Rao Lower Bound)**입니다.

$$\text{cov}(\hat{\theta} \mid x_{\text{meas}}) = \mathbb{E}\!\left[(\hat{\theta}-\theta)(\hat{\theta}-\theta)^\top\right] \succeq I_\theta^{-1}$$

여기서 $A \succeq B$는 $A - B$가 양반정치(Positive-Semidefinite)임을 뜻하며, **피셔 정보행렬(Fisher Information Matrix, FIM)** $I_\theta$는 음의 로그-우도의 기댓값 헤시안(Expected Hessian)으로 정의됩니다.

$$I_\theta = \mathbb{E}\!\left[\frac{\partial^2 (-\ln p(x \mid \theta))}{\partial \theta^\top \partial \theta}\right] = \mathbb{E}\!\left[\left(\frac{\partial \ln p(x \mid \theta)}{\partial \theta}\right)^\top \left(\frac{\partial \ln p(x \mid \theta)}{\partial \theta}\right)\right]$$

- **물리적 직관**: 로그-우도 곡면의 곡률(Curvature)이 날카로울수록($I_\theta$가 클수록) 참값 $\theta$ 주변의 데이터가 제공하는 정보가 많고, 추정 오차 공분산의 하한 $I_\theta^{-1}$은 작아집니다.
- **가우시안 표본 평균의 효율성 검증 (Sec. 2.2.14)**: 독립 동분포 표본 $x_k \sim \mathcal{N}(\mu, \Sigma)$ ($k=1,\dots,K$)를 스택해 $x = (x_1,\dots,x_K)$라 두면 음의 로그-우도는 $-\ln p(x\mid\mu,\Sigma) = \frac{1}{2}(x - A\mu)^\top B^{-1}(x - A\mu) + \text{const}$ (단, $A = [\mathbf{1},\dots,\mathbf{1}]^\top, B = \text{diag}(\Sigma,\dots,\Sigma)$)입니다. 따라서 FIM은

$$I_\mu = \mathbb{E}[A^\top B^{-1} A] = K\Sigma^{-1} \implies \text{cov}(\hat{\mu}) \succeq \frac{1}{K}\Sigma$$

이때 표본 평균 $\hat{\mu} = \frac{1}{K}\sum_{k=1}^K x_{\text{meas},k}$는 $\mathbb{E}[\hat{\mu}] = \mu$이고 $\text{cov}(\hat{\mu}) = \frac{1}{K^2}\sum_{k=1}^K \Sigma = \frac{1}{K}\Sigma$이므로 **정확히 CRLB 등호를 달성하는 최소분산 불편 추정량(MVUE / Efficient Estimator)**입니다.

## 4. 다변량 가우시안의 핵심 대수: 슈어 보완 · 정보 형식 · 변환 · 융합 (Sec. 2.2)

$N$차원 다변량 가우시안 확률변수 $x \sim \mathcal{N}(\mu, \Sigma)$ ($\mu \in \mathbb{R}^N$, 대칭 양정치 $\Sigma \in \mathbb{R}^{N\times N}$)의 PDF는 다음과 같습니다.

$$p(x \mid \mu, \Sigma) = \frac{1}{\sqrt{(2\pi)^N \det\Sigma}} \exp\!\left(-\frac{1}{2}(x-\mu)^\top \Sigma^{-1} (x-\mu)\right)$$

### 4.1 슈어 보완을 통한 결합 가우시안 조건부 추론 유도 (Sec. 2.2.2)
상태 $x \in \mathbb{R}^N$와 측정 $y \in \mathbb{R}^M$의 결합 가우시안 밀도를 다음과 같이 정의합니다($\Sigma_{yx} = \Sigma_{xy}^\top$).

$$p(x, y) = \mathcal{N}\!\left(\begin{bmatrix}\mu_x \\ \mu_y\end{bmatrix},\; \begin{bmatrix}\Sigma_{xx} & \Sigma_{xy} \\ \Sigma_{yx} & \Sigma_{yy}\end{bmatrix}\right)$$

우리의 목표는 $p(x, y) = p(x \mid y)\,p(y)$로 분해해 **정확한 조건부 밀도 $p(x \mid y)$**를 유도하는 것입니다.

- **Step 1 — 블록 UDL 분해 (Block Factorization)**: 결합 공분산 행렬을 우측 하단 블록 $\Sigma_{yy}$의 **슈어 보완(Schur Complement)** $S = \Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx}$을 이용해 분해합니다(우변을 직접 곱해 좌변과 일치함을 확인하세요).

$$\begin{bmatrix}\Sigma_{xx} & \Sigma_{xy} \\ \Sigma_{yx} & \Sigma_{yy}\end{bmatrix} = \begin{bmatrix}\mathbf{1} & \Sigma_{xy}\Sigma_{yy}^{-1} \\ \mathbf{0} & \mathbf{1}\end{bmatrix} \begin{bmatrix}\Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx} & \mathbf{0} \\ \mathbf{0} & \Sigma_{yy}\end{bmatrix} \begin{bmatrix}\mathbf{1} & \mathbf{0} \\ \Sigma_{yy}^{-1}\Sigma_{yx} & \mathbf{1}\end{bmatrix}$$

- **Step 2 — 블록 역행렬 계산**: $(ABC)^{-1} = C^{-1}B^{-1}A^{-1}$ 및 단위 삼각행렬의 역행렬 성질 $\begin{bmatrix}\mathbf{1} & M \\ \mathbf{0} & \mathbf{1}\end{bmatrix}^{-1} = \begin{bmatrix}\mathbf{1} & -M \\ \mathbf{0} & \mathbf{1}\end{bmatrix}$을 적용합니다.

$$\begin{bmatrix}\Sigma_{xx} & \Sigma_{xy} \\ \Sigma_{yx} & \Sigma_{yy}\end{bmatrix}^{-1} = \begin{bmatrix}\mathbf{1} & \mathbf{0} \\ -\Sigma_{yy}^{-1}\Sigma_{yx} & \mathbf{1}\end{bmatrix} \begin{bmatrix}(\Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx})^{-1} & \mathbf{0} \\ \mathbf{0} & \Sigma_{yy}^{-1}\end{bmatrix} \begin{bmatrix}\mathbf{1} & -\Sigma_{xy}\Sigma_{yy}^{-1} \\ \mathbf{0} & \mathbf{1}\end{bmatrix}$$

- **Step 3 — 지수부 이차형식의 분리**: 결합 PDF의 지수부 $-\frac{1}{2}Q(x,y)$를 전개합니다. 이때 우측 삼각행렬이 오차 벡터에 작용하면

$$\begin{bmatrix}\mathbf{1} & -\Sigma_{xy}\Sigma_{yy}^{-1} \\ \mathbf{0} & \mathbf{1}\end{bmatrix} \begin{bmatrix}x - \mu_x \\ y - \mu_y\end{bmatrix} = \begin{bmatrix}(x - \mu_x) - \Sigma_{xy}\Sigma_{yy}^{-1}(y - \mu_y) \\ y - \mu_y\end{bmatrix}$$

이므로, 중앙의 블록 대각행렬을 끼고 이차형식이 두 개의 완전히 분리된 항의 합으로 쪼개집니다.

$$Q(x, y) = \big(x - \mu_{x\mid y}\big)^\top \Sigma_{x\mid y}^{-1} \big(x - \mu_{x\mid y}\big) + (y - \mu_y)^\top \Sigma_{yy}^{-1} (y - \mu_y)$$

- **Step 4 — 행렬식 분리 및 최종 조건부 가우시안 도출**: Step 1의 양변에 행렬식을 취하면 단위 삼각행렬의 행렬식은 $1$이므로 $\det\Sigma = \det(\Sigma_{x\mid y})\det(\Sigma_{yy})$가 정확히 성립합니다. 지수함수의 합은 곱으로 분리되므로, 다음 핵심 공식이 유도됩니다.

$$p(x, y) = p(x \mid y)\,p(y), \qquad p(y) = \mathcal{N}(\mu_y, \Sigma_{yy})$$

$$p(x \mid y) = \mathcal{N}\!\Big(\underbrace{\mu_x + \Sigma_{xy}\Sigma_{yy}^{-1}(y - \mu_y)}_{\mu_{x\mid y}},\; \underbrace{\Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx}}_{\Sigma_{x\mid y}}\Big)$$

- **물리적·알고리즘적 의미**: 이것이 바로 **가우시안 추론과 칼만 필터 업데이트의 원형**입니다!
  - $\Sigma_{xy}\Sigma_{yy}^{-1}$이 곧 **칼만 게인(Kalman Gain)**의 일반형이며, 측정 잔차(Innovation) $(y - \mu_y)$에 비례해 사전 평균 $\mu_x$를 보정합니다.
  - 조건부 공분산 $\Sigma_{x\mid y} = \Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx} \preceq \Sigma_{xx}$는 양반정치 행렬을 빼주므로 **측정을 관측하면 불확실성은 항상 줄어들거나 유지되며, 특히 놀랍게도 $\Sigma_{x\mid y}$는 측정값 $y$의 실제 수치에 무관**합니다(사전 계획/센서 배치 최적화 가능).
  - 만약 $x, y$가 비상관($\Sigma_{xy} = \mathbf{0}$)이면 $p(x\mid y) = \mathcal{N}(\mu_x, \Sigma_{xx}) = p(x)$가 되어 결합 가우시안에서는 **비상관 $\iff$ 통계적 독립**이 즉시 증명됩니다(Sec. 2.2.3).

### 4.2 가우시안의 정보 형식(Information Form)과 이중성 (Sec. 2.2.4–2.2.5, 2ed 신규)
공분산 형식 $(\mu, \Sigma)$와 쌍대(Dual)를 이루는 표현이 **정보 형식(Information Form / Inverse-Covariance Form)**입니다. 선형 치환 $u = \Sigma^{-1} x$를 취하면 $u \sim \mathcal{N}(\Sigma^{-1}\mu, \Sigma^{-1})$가 되며, 여기서
- **정보 행렬(Information / Precision Matrix)**: $\Lambda = \Sigma^{-1}$
- **정보 벡터(Information Vector)**: $\eta = \Sigma^{-1}\mu$

정보 형식의 결정적 장점은 **무한대 불확실성(사전 정보 전무, $\Sigma \to \infty$)을 $\Sigma^{-1} = \mathbf{0}$으로 깔끔하게 표현**할 수 있으며, 센서 융합(정규화 곱)과 조건화가 단순 덧셈·블록 추출로 바뀐다는 점입니다. 결합 가우시안의 정보 행렬과 정보 벡터를 다음과 같이 분할합시다.

$$\Sigma^{-1} = \begin{bmatrix}A_{xx} & A_{xy} \\ A_{yx} & A_{yy}\end{bmatrix}, \qquad \Sigma^{-1}\mu = \begin{bmatrix}b_x \\ b_y\end{bmatrix}$$

Step 2의 블록 역행렬과 대조하면 정보 형식에서의 **주변화(Marginalization)**에 다시 슈어 보완이 등장함을 알 수 있습니다.

$$\Sigma_{xx}^{-1} = A_{xx} - A_{xy}A_{yy}^{-1}A_{yx}, \qquad \Sigma_{xx}^{-1}\mu_x = b_x - A_{xy}A_{yy}^{-1}b_y$$

반면 정보 형식에서의 **조건화(Conditioning, $y$를 고정)**는 지수부 전개에서 $x$에 대한 이차항과 일차항 계수만 읽으면 되므로 역행렬 없이 즉시 얻어집니다: $\Sigma_{x\mid y}^{-1} = A_{xx}$, $\Sigma_{x\mid y}^{-1}\mu_{x\mid y} = b_x - A_{xy}y$.

| 연산 | 공분산 형식 (Covariance Form: $\mu, \Sigma$) | 정보 형식 (Information Form: $\Sigma^{-1}\mu, \Sigma^{-1}$) |
| :--- | :--- | :--- |
| **주변화** $p(x) = \int p(x,y)\,dy$ | **매우 쉬움** (블록 추출: $\mu_x, \Sigma_{xx}$) | **어려움** (슈어 보완: $A_{xx} - A_{xy}A_{yy}^{-1}A_{yx}$) |
| **조건화** $p(x \mid y)$ | **어려움** (슈어 보완: $\Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx}$) | **매우 쉬움** (블록 추출: $A_{xx},\; b_x - A_{xy}y$) |
| **독립 정보 융합** $p_1(x)p_2(x)$ | 역행렬 필요 | **단순 덧셈** ($\Sigma_1^{-1}+\Sigma_2^{-1}$) |
| **희소 그래프(SLAM) 표현** | 조밀(Dense) 행렬 ($\Sigma$) | **희소(Sparse) 행렬** ($\Sigma^{-1}$, Ch. 3 블록 삼중대각!) |

### 4.3 선형 및 비선형 변수 변환 (Sec. 2.2.6–2.2.7)

#### (1) 선형 변환 $y = Gx$ ($G \in \mathbb{R}^{M \times N}$)
$x \sim \mathcal{N}(\mu_x, \Sigma_{xx})$에 대해 기댓값의 선형성을 직접 적용하면:

$$\mu_y = \mathbb{E}[Gx] = G\mu_x, \qquad \Sigma_{yy} = \mathbb{E}[G(x-\mu_x)(x-\mu_x)^\top G^\top] = G\Sigma_{xx}G^\top$$

가역 정방행렬($M=N$)인 경우 미소 체적 변환 $dy = |\det G|\,dx$를 PDF 적분에 대입해도 $\det(G\Sigma_{xx}G^\top) = (\det G)^2 \det\Sigma_{xx}$가 정확히 상쇄되어 동일한 가우시안 $y \sim \mathcal{N}(G\mu_x, G\Sigma_{xx}G^\top)$을 얻습니다.
반대로 $M < N$인 저차원 측정 $y$로부터 고차원 상태 $x$로 **역팽창(Dilation)**할 때는 공분산이 무한대로 발산하므로 정보 형식을 사용합니다: $v = G^\top u$ ($\Sigma_{xx}^{-1}x = G^\top \Sigma_{yy}^{-1}y$)를 취하면

$$\Sigma_{xx}^{-1}\mu_x = G^\top \Sigma_{yy}^{-1}\mu_y, \qquad \Sigma_{xx}^{-1} = G^\top \Sigma_{yy}^{-1} G$$

이 정보 행렬은 계수 부족(Rank-Deficient)이지만 여러 센서 측정을 합산(정규화 곱)하면 완전 계수(Full Rank)가 복구됩니다.

#### (2) 비선형 확률 변환 $p(y) = \int p(y \mid x)p(x)\,dx$
센서 모델 $p(y \mid x) = \mathcal{N}(g(x), R)$와 사전 분포 $p(x) = \mathcal{N}(\mu_x, \Sigma_{xx})$를 통과한 출력 밀도 $p(y)$는 일반적으로 **더 이상 가우시안이 아닙니다**.
- **스칼라 결정론적 예시 ($y = \exp(x), x \sim \mathcal{N}(0,\sigma^2)$)**: $x = \ln y$, $dx = \frac{1}{y}\,dy$이므로 변수 변환에 의해 **로그-정규(Log-Normal)** 밀도가 됩니다.

$$p(y) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(\ln y)^2}{2\sigma^2}\right)\frac{1}{y} \quad (y > 0)$$

여기서 야코비안 인자 $\frac{1}{y}$를 누락하면 적분이 $1$이 되지 않아 유효한 PDF가 깨집니다.
- **선형화(Linearization) 기반 가우시안 근사 유도 (eq. 2.83–2.88)**:
  1. 평균 $\mu_x$ 주변에서 1차 테일러 전개: $g(x) \approx \mu_y + G(x - \mu_x)$, 단 $\mu_y = g(\mu_x),\; G = \left.\frac{\partial g}{\partial x}\right|_{x=\mu_x}$.
  2. 적분 $p(y) = \int p(y\mid x)p(x)\,dx$의 지수부에서 $x - \mu_x$에 대한 **완전제곱식(Completing the Square)**을 구성합니다($F^\top(G^\top R^{-1}G + \Sigma_{xx}^{-1}) = R^{-1}G$ 정의).
  3. $x$에 대한 가우시안 적분은 상수로 흡수되고, $y$에 남는 이차형식의 가중 행렬은 $R^{-1} - R^{-1}G(G^\top R^{-1}G + \Sigma_{xx}^{-1})^{-1}G^\top R^{-1}$가 됩니다.
  4. 아래 Sec. 5.1의 **SMW 항등식 (2.124b)**를 적용하면 이 복잡한 행렬이 정확히 $(R + G\Sigma_{xx}G^\top)^{-1}$로 축약됩니다!

$$y \sim \mathcal{N}\!\left(g(\mu_x),\; R + G\Sigma_{xx}G^\top\right)$$

- **비선형 전파 3대 기법 미리보기 (Ch. 4 연결)**: (1) **선형화(Linearization / EKF)**: 빠르지만 강한 비선형성에서 평균 편향 및 공분산 왜곡 발생 → (2) **시그마 포인트 변환(Unscented Transform / UKF)**: 결정론적 대표점 $2N+1$개를 비선형 함수에 직접 통과시켜 2차(대칭 시 3차) 모멘트까지 정확 포착 → (3) **몬테카를로(Monte Carlo / Particle Filter)**: 다수의 무작위 표본으로 임의의 비가우시안·다봉 밀도 근사.

### 4.4 가우시안의 정규화 곱(Normalized Product)과 정보 융합 (Sec. 2.1.9 & 2.2.8)
동일한 상태 $x$에 대한 $K$개의 조건부 독립 측정(균일 사전 분포 가정)을 융합하면 $p(x \mid y_{1:K}) = \eta \prod_{k=1}^K p(x \mid y_k)$가 됩니다. 각 인자가 선형 관측을 포함한 가우시안 $\exp\!\big(-\frac{1}{2}(G_k x - \mu_k)^\top \Sigma_k^{-1}(G_k x - \mu_k)\big)$일 때, 지수부의 합을 전개해 $x$의 이차항과 일차항 계수를 비교하면 **가우시안의 정규화 곱은 다시 가우시안**이며 정보 형식에서 단순 합산이 됩니다.

$$\sum_{k=1}^K (G_k x - \mu_k)^\top \Sigma_k^{-1}(G_k x - \mu_k) = x^\top\!\left(\sum_{k=1}^K G_k^\top \Sigma_k^{-1} G_k\right)x - 2x^\top\!\left(\sum_{k=1}^K G_k^\top \Sigma_k^{-1}\mu_k\right) + \text{const}$$

$$\implies \Sigma^{-1} = \sum_{k=1}^K G_k^\top \Sigma_k^{-1} G_k, \qquad \Sigma^{-1}\mu = \sum_{k=1}^K G_k^\top \Sigma_k^{-1}\mu_k$$

특수 경우($G_k = \mathbf{1}$)에서는 $\Sigma^{-1} = \sum_{k=1}^K \Sigma_k^{-1}$와 $\Sigma^{-1}\mu = \sum_{k=1}^K \Sigma_k^{-1}\mu_k$가 되며, 1차원에서 $\frac{1}{\sigma^2} = \frac{1}{\sigma_1^2} + \frac{1}{\sigma_2^2}$처럼 **정밀도(분산의 역수)가 더해져 불확실성이 항상 감소**합니다. Barfoot의 통찰대로 칼만 필터의 **관측 갱신(Normalized Product)은 정보의 창조(Creation of Information)**, **예측 전파($R + G\Sigma_{xx}G^\top$)는 정보의 소멸(Destruction of Information)**에 해당합니다.

## 5. 마할라노비스 거리 · 가우시안 정보이론 · SMW · Stein · Isserlis (Sec. 2.2.9–2.2.17)

### 5.1 마할라노비스 거리, $\chi^2(N)$ 분포, 가우시안 엔트로피 및 KL 발산 (2ed 신규)
$x \sim \mathcal{N}(\mu, \Sigma)$ ($x \in \mathbb{R}^N$)에 대해 공분산 역행렬로 가중된 통계적 제곱 거리를 **제곱 마할라노비스 거리(Squared Mahalanobis Distance)**라 정의합니다.

$$y = (x - \mu)^\top \Sigma^{-1} (x - \mu) \sim \chi^2(N)$$

- **기댓값 증명 (트레이스 트릭, eq. 2.95–2.97)**: 스칼라는 자신의 대각합(Trace)과 같고 $\text{tr}(AB)=\text{tr}(BA)$이므로,

$$\mathbb{E}[y] = \mathbb{E}\!\left[\text{tr}\!\left(\Sigma^{-1}(x-\mu)(x-\mu)^\top\right)\right] = \text{tr}\!\left(\Sigma^{-1}\underbrace{\mathbb{E}[(x-\mu)(x-\mu)^\top]}_{\Sigma}\right) = \text{tr}(\mathbf{1}_N) = N$$

(분산 $\text{Var}(y) = 2N$은 아래 Isserlis 정리로 즉시 증명됩니다.) 이는 Ch. 5에서 추정기가 과신(Overconfident)하지 않고 통계적으로 일관된지 검사하는 **NEES(Normalized Estimation Error Squared) 검정**과 이상치 기각(Chi-squared Gating)의 핵심 통계량입니다.

- **가우시안의 섀넌 엔트로피 (eq. 2.98–2.99)**: 위 $\mathbb{E}[y] = N$을 바로 대입하면 깔끔한 닫힌식이 나옵니다.

$$H(x) = -\mathbb{E}[\ln p(x)] = \frac{1}{2}\ln\big((2\pi)^N \det\Sigma\big) + \frac{1}{2}\underbrace{\mathbb{E}[(x-\mu)^\top\Sigma^{-1}(x-\mu)]}_{=N} = \frac{1}{2}\ln\!\left((2\pi e)^N \det\Sigma\right)$$

기하학적으로 등확률 타원체 $(x-\mu)^\top \Sigma^{-1}(x-\mu) = M^2$의 체적은 $\sqrt{\det\Sigma}$에 비례하므로(2D 면적 $A = M^2\pi\sqrt{\det\Sigma}$), 엔트로피는 불확실성 타원체 체적의 로그 측정치입니다. 또한 결합 가우시안의 상호정보량은 $\det\Sigma = \det\Sigma_{xx}\det(\Sigma_{yy}-\Sigma_{yx}\Sigma_{xx}^{-1}\Sigma_{xy})$와 Sylvester 행렬식 정리($\det(\mathbf{1}-AB)=\det(\mathbf{1}-BA)$)로부터

$$I(x, y) = -\frac{1}{2}\ln\frac{\det\Sigma}{\det\Sigma_{xx}\det\Sigma_{yy}} = -\frac{1}{2}\ln\det\!\left(\mathbf{1} - \Sigma_{xx}^{-1}\Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx}\right)$$

- **두 가우시안 간 KL 발산 유도 (Sec. 2.2.12, eq. 2.107)**: $p_1 = \mathcal{N}(\mu_1, \Sigma_1)$, $p_2 = \mathcal{N}(\mu_2, \Sigma_2)$일 때, $\mathbb{E}_{p_2}[(x-\mu_1)^\top \Sigma_1^{-1}(x-\mu_1)] = \text{tr}(\Sigma_1^{-1}\mathbb{E}_{p_2}[(x-\mu_2+\mu_2-\mu_1)(x-\mu_2+\mu_2-\mu_1)^\top]) = \text{tr}(\Sigma_1^{-1}\Sigma_2) + (\mu_2-\mu_1)^\top\Sigma_1^{-1}(\mu_2-\mu_1)$을 대입하면 다음 핵심 공식을 얻습니다.

$$D_{\text{KL}}(p_2 \Vert p_1) = \frac{1}{2}\!\left((\mu_2 - \mu_1)^\top \Sigma_1^{-1} (\mu_2 - \mu_1) + \ln\left|\Sigma_1 \Sigma_2^{-1}\right| + \text{tr}(\Sigma_1^{-1}\Sigma_2) - N\right)$$

- **다변량 가우시안 무작위 샘플링 (Sec. 2.2.13, 2ed 신규)**: 1차원 표준정규 표본 $x_i = \sqrt{2}\,\text{erf}^{-1}(2u_i - 1)$ ($u_i \leftarrow \mathcal{U}[0,1]$)을 $N$개 쌓아 $x \sim \mathcal{N}(\mathbf{0}, \mathbf{1})$을 만든 뒤, 공분산의 촐레스키/제곱근 분해 $\Sigma = V V^\top$을 이용해 $z = \mu + V x$를 계산하면 $\mathbb{E}[z] = \mu$, $\text{cov}(z) = V \mathbf{1} V^\top = \Sigma$인 정확한 다변량 표본이 생성됩니다.

### 5.2 Sherman–Morrison–Woodbury(SMW) 항등식 유도 (Sec. 2.2.15)
상태추정에서 공분산 형식과 정보 형식(예: 칼만 필터와 배치 MAP/RTS 스무더) 사이를 자유자재로 오가는 만능 열쇠가 **SMW 항등식(Matrix Inversion Lemma)**입니다. Barfoot는 하나의 블록 행렬을 **LDU**와 **UDL** 두 가지 방식으로 분해·역변환해 **4개의 항등식을 동시에 유도**합니다.

- **Step 1 — LDU 및 UDL 동시 분해 (eq. 2.121)**:

$$\begin{bmatrix}A^{-1} & -B \\ C & D\end{bmatrix} = \underbrace{\begin{bmatrix}\mathbf{1} & \mathbf{0} \\ CA & \mathbf{1}\end{bmatrix}\begin{bmatrix}A^{-1} & \mathbf{0} \\ \mathbf{0} & D+CAB\end{bmatrix}\begin{bmatrix}\mathbf{1} & -AB \\ \mathbf{0} & \mathbf{1}\end{bmatrix}}_{\text{LDU}} = \underbrace{\begin{bmatrix}\mathbf{1} & -BD^{-1} \\ \mathbf{0} & \mathbf{1}\end{bmatrix}\begin{bmatrix}A^{-1}+BD^{-1}C & \mathbf{0} \\ \mathbf{0} & D\end{bmatrix}\begin{bmatrix}\mathbf{1} & \mathbf{0} \\ D^{-1}C & \mathbf{1}\end{bmatrix}}_{\text{UDL}}$$

- **Step 2 — 각 분해의 역행렬 전개 (eq. 2.122–2.123)**:
  - LDU 역행렬:

$$\begin{bmatrix}A^{-1} & -B \\ C & D\end{bmatrix}^{-1} = \begin{bmatrix}A - AB(D+CAB)^{-1}CA & AB(D+CAB)^{-1} \\ -(D+CAB)^{-1}CA & (D+CAB)^{-1}\end{bmatrix}$$

  - UDL 역행렬:

$$\begin{bmatrix}A^{-1} & -B \\ C & D\end{bmatrix}^{-1} = \begin{bmatrix}(A^{-1}+BD^{-1}C)^{-1} & (A^{-1}+BD^{-1}C)^{-1}BD^{-1} \\ -D^{-1}C(A^{-1}+BD^{-1}C)^{-1} & D^{-1} - D^{-1}C(A^{-1}+BD^{-1}C)^{-1}BD^{-1}\end{bmatrix}$$

- **Step 3 — 4개 블록 일치 비교 (eq. 2.124a–d)**:

$$(A^{-1} + BD^{-1}C)^{-1} \equiv A - AB(D + CAB)^{-1}CA$$

$$(D + CAB)^{-1} \equiv D^{-1} - D^{-1}C(A^{-1} + BD^{-1}C)^{-1}BD^{-1}$$

$$AB(D + CAB)^{-1} \equiv (A^{-1} + BD^{-1}C)^{-1}BD^{-1}$$

$$(D + CAB)^{-1}CA \equiv D^{-1}C(A^{-1} + BD^{-1}C)^{-1}$$

- **실전 위력 미리보기**: Ch. 3 칼만 필터에서 $A = \check{P}_k$, $B = C_k^\top$, $C = C_k$, $D = R_k$를 대입하면 첫 번째 식은 $\hat{P}_k = (\check{P}_k^{-1} + C_k^\top R_k^{-1} C_k)^{-1} = (\mathbf{1} - K_k C_k)\check{P}_k$가 되고, 세 번째 식은 칼만 게인의 두 동치 표현 $K_k = \check{P}_k C_k^\top (C_k \check{P}_k C_k^\top + R_k)^{-1} = \hat{P}_k C_k^\top R_k^{-1}$을 **단 한 줄로 증명**합니다!

### 5.3 Stein 보조정리(Stein's Lemma, Sec. 2.2.16, 2ed 신규 — Ch. 6 GVI 핵심!)
2판에서 새로 도입된 **Stein 보조정리**는 가우시안 확률변수 $x \sim \mathcal{N}(\mu, \Sigma)$와 미분 가능한 함수 $f(x)$의 곱에 대한 기댓값을 **도함수의 기댓값**으로 바꿔주는 놀라운 항등식입니다.

- **1차 Stein 보조정리 유도 (부분적분)**: 다변량 가우시안 PDF $p(x)$를 $x$로 미분하면 지수부 미분 때문에 다음의 핵심 항등식이 성립합니다.

$$\frac{\partial p(x)}{\partial x^\top} = -\Sigma^{-1}(x - \mu)\,p(x) \iff (x - \mu)\,p(x) = -\Sigma\,\frac{\partial p(x)}{\partial x^\top}$$

양변에 미분 가능한 스칼라 함수 $f(x)$를 곱하고 $\mathbb{R}^N$ 전체에 대해 적분한 뒤, $x \to \pm\infty$에서 가우시안 꼬리가 지수적으로 소멸한다는 성질을 써서 **부분적분(Integration by Parts)**을 수행하면:

$$\mathbb{E}[(x - \mu)f(x)] = \int (x - \mu)f(x)\,p(x)\,dx = -\Sigma \int f(x)\,\frac{\partial p(x)}{\partial x^\top}\,dx = \Sigma \int \frac{\partial f(x)}{\partial x^\top}\,p(x)\,dx = \Sigma\,\mathbb{E}\!\left[\frac{\partial f(x)}{\partial x^\top}\right]$$

- **벡터 함수 확장 및 2차·결합 Stein 보조정리 (eq. 2.125–2.127)**:
  - **벡터 함수 $g(x) \in \mathbb{R}^M$**: 각 성분에 1차 정리를 적용해 열로 쌓으면 $\mathbb{E}[(x-\mu)g(x)^\top] = \Sigma\,\mathbb{E}\!\left[\nabla g(x)^\top\right]$ (단, $[\nabla g]_{ij} = \partial g_i / \partial x_j$).
  - **2차 Stein 보조정리** (1차 정리를 $(x-\mu)f(x)$에 한 번 더 적용):

$$\mathbb{E}\!\left[(x-\mu)(x-\mu)^\top f(x)\right] = \Sigma\,\mathbb{E}\!\left[\frac{\partial^2 f(x)}{\partial x^\top \partial x}\right]\Sigma + \Sigma\,\mathbb{E}[f(x)]$$

  - **결합 가우시안 $(x, y)$ 확장**: $\text{cov}(y, f(x)) = \text{cov}(y, x)\,\mathbb{E}\!\left[\frac{\partial f(x)}{\partial x^\top}\right]$.
- **왜 Ch. 6(GVI)에서 결정적인가?**: 가우시안 변분 추론(GVI)에서는 자유에너지(ELBO / KL 발산)의 기댓값 $\mathbb{E}_q[\phi(x)]$를 변분 파라미터 $(\mu, \Sigma)$로 미분해야 합니다. 이때 $\frac{\partial}{\partial \mu}\mathbb{E}_q[\phi(x)]$와 $\frac{\partial}{\partial \Sigma^{-1}}\mathbb{E}_q[\phi(x)]$를 Stein 보조정리로 변환하면 **함수의 1차·2차 도함수를 쓰지 않고도(Derivative-Free)** 또는 **가우스-뉴턴 곡률 형태로 깔끔하게** 기댓값 기울기/헤시안을 계산할 수 있습니다!

### 5.4 Isserlis 정리와 가우시안 고차 모멘트 (Sec. 2.2.17)
평균이 0인 결합 가우시안 $x = (x_1, \dots, x_{2M}) \sim \mathcal{N}(\mathbf{0}, \Sigma)$의 짝수 차수 곱의 기댓값은 모든 가능한 쌍(Pair) 분할의 곱의 합과 같습니다(총 $\frac{(2M)!}{2^M M!}$개 항, 홀수 차수는 대칭성에 의해 $0$).

$$\mathbb{E}[x_1 x_2 \cdots x_{2M}] = \sum_{\text{all pairings}} \prod \mathbb{E}[x_i x_j]$$

특히 $M=2$(4차 모멘트)의 경우 3개 쌍으로 분해됩니다:

$$\mathbb{E}[x_i x_j x_k x_\ell] = \mathbb{E}[x_i x_j]\mathbb{E}[x_k x_\ell] + \mathbb{E}[x_i x_k]\mathbb{E}[x_j x_\ell] + \mathbb{E}[x_i x_\ell]\mathbb{E}[x_j x_k]$$

이를 이용해 로보틱스 리 군 불확실성 전파(Ch. 8의 4차 섭동 공분산)에 필수적인 행렬 4차 모멘트 공식(eq. 2.131, 2.137)을 유도할 수 있습니다. 임의의 정방행렬 $A$에 대해 $(i,j)$ 원소를 전개하면:

$$\mathbb{E}\!\left[x x^\top A x x^\top\right] = \left[\sum_{k,\ell} a_{k\ell}\mathbb{E}[x_i x_j x_k x_\ell]\right]_{ij} = \Sigma\,\text{tr}(A\Sigma) + \Sigma A\Sigma + \Sigma A^\top \Sigma$$

$A = \mathbf{1}$이면 $\mathbb{E}[x x^\top x x^\top] = \Sigma(\text{tr}(\Sigma)\mathbf{1} + 2\Sigma)$가 되며, 1차원 스칼라 $x \sim \mathcal{N}(0,\sigma^2)$에서는 잘 알려진 $\mathbb{E}[x^4] = 3\sigma^4$을 즉시 회수합니다.

## 6. 연속시간 확률과정: 가우시안 프로세스 (Gaussian Processes, Sec. 2.3)

이산 시점의 상태 벡터 $x \in \mathbb{R}^N$는 다변량 가우시안 $x \sim \mathcal{N}(\mu, \Sigma)$로 표현되지만, 실제 로봇의 궤적 $x(t)$는 연속시간 함수입니다. **가우시안 프로세스(GP)**는 유한 차원 벡터가 아니라 **함수 공간(Function Space) 위에 정의된 가우시안 분포**입니다.

$$x(t) \sim \mathcal{GP}\!\left(\mu(t),\; \Sigma(t, t')\right)$$

- **평균 함수(Mean Function)** $\mu(t) = \mathbb{E}[x(t)]$: 궤적의 명목(Nominal) 평균 경로.
- **공분산/커널 함수(Covariance / Kernel Function)** $\Sigma(t, t') = \mathbb{E}[(x(t)-\mu(t))(x(t')-\mu(t'))^\top]$: 서로 다른 두 시각 $t$와 $t'$ 사이의 상관관계(궤적의 매끄러움 정도)를 지배합니다.
- **유한 차원 주변화 성질**: 임의의 유한 시점 집합 $\{t_1, \dots, t_K\}$(또는 단일 질의 시점 $\tau$)에서 함수를 평가하면, 다른 무한히 많은 시점을 모두 주변화한 결과가 정확히 다변량 가우시안이 됩니다.

$$x(\tau) \sim \mathcal{N}\!\left(\mu(\tau),\; \Sigma(\tau, \tau)\right)$$

- **연속시간 백색잡음 과정(White Noise Process)**: Ch. 3.4의 확률미분방정식(SDE) 구동 항으로 핵심적으로 쓰이는 정상(Stationary) GP입니다.

$$w(t) \sim \mathcal{GP}\!\left(\mathbf{0},\; Q\,\delta(t - t')\right)$$

여기서 $Q$는 **전력스펙트럼밀도(Power Spectral Density, PSD) 행렬**, $\delta(\cdot)$는 디랙 델타 함수입니다. 서로 다른 시점 $t \neq t'$에서는 상관이 완전히 $0$이고 동일 시점에서는 분산이 무한대(적분했을 때만 유한 분산 $Q\Delta t$를 가짐)라는 물리적 의미를 지닙니다.

## 7. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 조건부 가우시안 공분산 $\Sigma_{x\mid y} = \Sigma_{xx} - \Sigma_{xy}\Sigma_{yy}^{-1}\Sigma_{yx}$는 왜 실제 측정값 $y$에 의존하지 않는가?**
> - *생각해볼 점*: 센서가 매우 이상한(평균 $\mu_y$에서 크게 벗어난) 측정값 $y$를 내놓더라도 선형-가우시안 모델에서는 사후 공분산 $\Sigma_{x\mid y}$가 전혀 변하지 않는다. 이 성질은 언제 축복이고, 언제 치명적 함정이 되는가?
> - *핵심 힌트 및 해설*: 선형-가우시안 시스템에서는 사후 공분산이 센서 배치와 노이즈 공분산 구조에만 의존하므로, 실제 주행 전에 미리 **최적 경로·센서 배치(Active Sensing / Offline Covariance Analysis)**를 계산할 수 있다는 엄청난 장점이 있습니다. 반대로 실제 로봇에서 **이상치(Outlier)나 센서 고장**이 발생하면, 잔차 $y - \mu_y$가 매우 큰데도 표준 가우시안 추정기는 $\Sigma_{x\mid y}$를 그대로 줄여버려 **틀린 평균에 과신(Overconfident)**하게 됩니다. 그래서 Ch. 5에서 마할라노비스 거리 기반 $\chi^2$ 게이팅과 강인 M-추정(IRLS)이 필수적으로 도입됩니다.

> **고민 2. 비상관(Uncorrelated)이지만 통계적으로 독립이 아닌 반례를 직접 만들어 보고, 왜 결합 가우시안에서는 반례가 불가능한지 확인하라.**
> - *생각해볼 점*: $x \sim \mathcal{N}(0, 1)$이고 $y = x^2$일 때 $\text{cov}(x, y)$를 계산해 보라. 왜 결합 가우시안에서는 $\Sigma_{xy} = \mathbf{0}$만으로도 $p(x,y) = p(x)p(y)$가 보장되는가?
> - *핵심 힌트 및 해설*: $x \sim \mathcal{N}(0,1)$은 대칭이므로 홀수 모멘트 $\mathbb{E}[x] = 0$, $\mathbb{E}[x^3] = 0$입니다. 따라서 $\text{cov}(x, x^2) = \mathbb{E}[x^3] - \mathbb{E}[x]\mathbb{E}[x^2] = 0$으로 비상관이지만, $y$는 $x$에 의해 완벽히 결정되므로 강하게 종속입니다. 반면 결합 가우시안 PDF는 오직 1차·2차 모멘트($\mu, \Sigma$)만으로 완전히 결정되므로, $\Sigma_{xy} = \mathbf{0}$이면 결합 공분산이 블록 대각이 되고 지수부가 정확히 $(x-\mu_x)^\top\Sigma_{xx}^{-1}(x-\mu_x) + (y-\mu_y)^\top\Sigma_{yy}^{-1}(y-\mu_y)$로 쪼개져 $p(x,y)=p(x)p(y)$가 강제됩니다.

> **고민 3. $D_{\text{KL}}(q \Vert p)$와 $D_{\text{KL}}(p \Vert q)$의 비대칭성이 가우시안 근사 결과에 미치는 기하학적 차이는?**
> - *생각해볼 점*: 참 사후 분포 $p(x)$가 두 개의 봉우리를 가진 이봉(Bimodal) 분포일 때, 단일 가우시안 $q(x)$로 $\min_q D_{\text{KL}}(q \Vert p)$를 푸는 경우와 $\min_q D_{\text{KL}}(p \Vert q)$를 푸는 경우 $q(x)$의 모양은 어떻게 달라지는가?
> - *핵심 힌트 및 해설*: $D_{\text{KL}}(q \Vert p) = \int q(x)\ln\frac{q(x)}{p(x)}\,dx$에서는 $p(x) \approx 0$인 골짜기 영역에 $q(x) > 0$을 두면 $\ln(q/p) \to +\infty$로 막대한 벌점이 가해집니다(Zero-Forcing). 따라서 $q$는 두 봉우리 중 하나에만 날카롭게 안착하는 **Mode-Seeking** 거동을 보입니다(Ch. 6 GVI). 반대로 $D_{\text{KL}}(p \Vert q) = \int p(x)\ln\frac{p(x)}{q(x)}\,dx$에서는 $p(x) > 0$인 모든 영역을 $q(x)$가 덮어야 하므로 두 봉우리를 모두 아우르는 넓은 **Mean-Seeking / Moment-Matching** 가우시안이 됩니다.

> **고민 4. Isserlis 정리를 사용해 제곱 마할라노비스 거리 $y = (x-\mu)^\top\Sigma^{-1}(x-\mu) \sim \chi^2(N)$의 분산이 정확히 $2N$임을 직접 증명하라.**
> - *생각해볼 점*: 백색화 변수 $z = \Sigma^{-1/2}(x-\mu) \sim \mathcal{N}(\mathbf{0}, \mathbf{1}_N)$을 도입하면 $y = z^\top z = \sum_{i=1}^N z_i^2$이다. $\text{Var}(y) = \mathbb{E}[y^2] - (\mathbb{E}[y])^2$를 전개해 보라.
> - *핵심 힌트 및 해설*: $\mathbb{E}[y] = N$은 이미 증명했습니다. $\mathbb{E}[y^2] = \sum_{i=1}^N \sum_{j=1}^N \mathbb{E}[z_i^2 z_j^2]$에서, (i) $i=j$인 $N$개 항은 Isserlis 정리로 $\mathbb{E}[z_i^4] = 3(\mathbb{E}[z_i^2])^2 = 3$이고, (ii) $i \neq j$인 $N(N-1)$개 항은 독립이므로 $\mathbb{E}[z_i^2]\mathbb{E}[z_j^2] = 1$입니다. 따라서 $\mathbb{E}[y^2] = 3N + N(N-1) = N^2 + 2N$이며, $\text{Var}(y) = (N^2 + 2N) - N^2 = 2N$이 정확히 증명됩니다! (더 일반적인 행렬 공식 $\mathbb{E}[z^\top z z^\top z] = \text{tr}(\mathbb{E}[z z^\top z z^\top]) = \text{tr}(\mathbf{1}(\text{tr}(\mathbf{1})\mathbf{1} + 2\mathbf{1})) = N(N+2)$로도 한 줄에 확인됩니다.)

> **고민 5. Stein 보조정리에서 왜 1차 도함수만으로 가우시안 공분산과 비선형 함수의 상호공분산을 연결할 수 있는가?**
> - *생각해볼 점*: 선형 함수 $g(x) = Gx + b$를 Stein 보조정리 $\mathbb{E}[(x-\mu)g(x)^\top] = \Sigma\,\mathbb{E}[\nabla g(x)^\top]$에 대입해 보고, 일반 비선형 함수 $g(x)$에서 선형화 근사 $\Sigma G^\top$과 Stein 정확식 $\Sigma\,\mathbb{E}[\nabla g(x)^\top]$의 차이를 비교하라.
> - *핵심 힌트 및 해설*: $g(x) = Gx + b$이면 $\nabla g(x) = G$로 상수이므로 $\text{cov}(x, g(x)) = \Sigma G^\top$이 정확히 환원됩니다. 일반 비선형 함수 $g(x)$에서 단순 선형화(EKF)는 **평균 한 점**에서의 자코비안 $G(\mu)$만 취하는 반면, Stein 보조정리는 **가우시안 분포 전체에 걸친 자코비안의 기댓값** $\mathbb{E}[\nabla g(x)^\top]$을 취해야 정확한 상호공분산이 됨을 보여줍니다! 이것이 바로 Ch. 4의 통계적 선형화(Statistical Linearization)와 Ch. 6의 GVI가 단순 점 선형화(EKF)보다 월등히 정확한 이론적 근거입니다.

## 8. 논문 및 후속 챕터와의 연결 포인트
- [[book-state-estimation-ch03]]: 본 장의 슈어 보완, 정보 형식, 정규화 곱, SMW 항등식을 그대로 동적 시스템 궤적에 적용하면 배치 MAP, RTS 스무더, 칼만 필터, 그리고 연속시간 희소 GP 추정이 하나의 일관된 대수 구조로 완성됩니다.
- [[book-state-estimation-ch04]], [[book-state-estimation-ch05]]: 비선형 확률 변환(선형화 vs 시그마 포인트 vs 파티클), 마할라노비스 거리 기반 $\chi^2$ 일관성(NEES) 검정과 이상치 강인 추정의 토대가 됩니다.
- [[book-state-estimation-ch06]]: 본 장에서 2판 신규로 도입된 KL 발산과 1·2차 Stein 보조정리가 정확히 가우시안 변분 추론(ESGVI)의 최적화 업데이트 법칙을 유도하는 핵심 도구로 직결됩니다.
- [[book-state-estimation-ch08]]: Isserlis 정리의 4차 행렬 모멘트 공식이 $SE(3)$ 리 군 위에서 두 불확실 포즈를 합성(Compounding)할 때 4차 공분산 보정항을 계산하는 데 직접 사용됩니다.

## 9. 핵심 정리 체크리스트
- [ ] 결합 가우시안 공분산 행렬의 블록 UDL 분해(슈어 보완)를 손으로 전개해 조건부 평균과 공분산 공식을 유도할 수 있다.
- [ ] 공분산 형식과 정보 형식에서 주변화(Marginalization)와 조건화(Conditioning)의 난이도 이중성을 표로 설명할 수 있다.
- [ ] 블록 행렬의 LDU = UDL 역행렬 등식으로부터 SMW 항등식 4가지를 직접 도출할 수 있다.
- [ ] 부분적분을 이용해 1차 Stein 보조정리를 증명하고, EKF의 점 선형화와 통계적 선형화의 차이를 설명할 수 있다.
- [ ] 제곱 마할라노비스 거리의 기댓값($N$)과 분산($2N$), 그리고 가우시안의 엔트로피·KL 발산 공식을 유도할 수 있다.
