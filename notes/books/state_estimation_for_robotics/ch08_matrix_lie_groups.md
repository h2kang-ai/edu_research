---
id: "book-state-estimation-ch08"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 8"
title: "Ch. 8 행렬 리 군 (Matrix Lie Groups: SO(3)/SE(3) · 지수사상 · BCH · 리만 최적화 · SE(3) 불확실성 전파 · 불변 EKF)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav", "manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Matrix Lie Groups", "SO(3)", "SE(3)", "Lie Algebra", "Exponential Map", "Left Jacobian", "Adjoint", "BCH Formula", "Riemannian Optimization", "Concentrated Gaussian", "Banana Distribution", "Pose Compounding", "Pose Fusion", "Invariant EKF", "Equivariance"]
summary: "교재 전체의 수학적 심장부로서 SO(3)·SE(3) 리 군과 리 대수, 지수·로그 사상과 좌측 야코비안·6x6 수반 표현, BCH 공식과 1차 근사, 동차점 연산자와 리만 다양체 최적화(2판 신설), 리 군 기구학 선형화, Barfoot의 대표 기여인 SE(3) 집중 가우시안(바나나 분포)·4차 BCH 자세 합성·자세 융합·스테레오 카메라 불확실성 전파, 그리고 대칭성·불변성·등변성과 불변 EKF(IEKF, 2판 신설)를 단계별로 엄밀 유도"
relations:
  - target: "book-state-estimation-ch07"
    type: "builds_on"
    label: "3D 기하 → 리 군 대수"
  - target: "book-modern-robotics-ch03"
    type: "extends"
    label: "리 군 미적분·확률 확장"
---

## 1. 챕터 핵심 요약
> **Ch. 8은 *State Estimation for Robotics* 전체의 수학적 심장부(Crown Jewel)**이다. Ch. 7에서 확인한 3차원 회전·자세의 비선형 제약($C^\top C = \mathbf{1}$)과 특이점(짐벌 락) 문제를 근본적으로 해결하기 위해, 회전군 $SO(3)$와 강체변환군 $SE(3)$를 **행렬 리 군(Matrix Lie Groups)**과 평탄한 접공간인 **리 대수(Lie Algebras $\mathfrak{so}(3), \mathfrak{se}(3)$)**의 쌍으로 체계화한다. 지수/로그 사상($\exp, \ln$), 좌측 야코비안($\mathcal{J}$), 수반 표현($\mathrm{Ad}, \mathrm{ad}$), 그리고 **BCH(Baker-Campbell-Hausdorff) 공식**을 토대로 미적분·가우스-뉴턴 최적화·**리만 다양체 최적화(2판 신설)** 및 기구학 선형화를 정립한다. 나아가 Barfoot의 대표적 학술 기여인 **$SE(3)$ 위의 집중 가우시안(바나나 분포)**, 2차 및 **4차 BCH 보정 자세 합성**, 상관/역자세 연산(2판), 자세 융합, 스테레오 카메라 불확실성 전파를 완성하고, 마지막으로 **대칭성·불변성·등변성 및 불변 EKF(IEKF, 2판 신설)**가 왜 상태에 무관한 선형화 오차 동역학을 제공하는지 증명한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 900 370" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 8 행렬 리 군 대수·최적화·확률론·불변 EKF 통합 구조도">
    <defs>
      <marker id="arr08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Banner -->
    <rect x="18" y="12" width="864" height="36" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="450" y="35" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">Ch. 8 행렬 리 군(SO(3), SE(3)): 대수 · BCH 미적분 · 리만 최적화 · 매니폴드 확률론 · 불변 EKF</text>

    <!-- Left Core: Manifold vs Tangent Space -->
    <rect x="18" y="64" width="275" height="196" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="155" y="86" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">1. 리 군 매니폴드 ↔ 리 대수 접공간</text>
    <!-- Curved manifold arc -->
    <path d="M 42 225 Q 155 155 268 225" fill="none" stroke="#1d4ed8" stroke-width="2.5"/>
    <text x="236" y="242" font-size="11" font-weight="700" fill="#1e3a8a">SE(3)</text>
    <!-- Tangent plane line -->
    <line x1="48" y1="145" x2="262" y2="145" stroke="#059669" stroke-width="2" stroke-dasharray="5,3"/>
    <circle cx="155" cy="190" r="4.5" fill="#dc2626"/>
    <text x="155" y="208" text-anchor="middle" font-size="10.5" font-weight="600" fill="#991b1b">동작점 T̄</text>
    <circle cx="155" cy="145" r="4" fill="#059669"/>
    <text x="155" y="135" text-anchor="middle" font-size="10.5" font-weight="600" fill="#065f46">접공간 𝔰𝔢(3) ≅ ℝ⁶ (ξ = [ρᵀ, φᵀ]ᵀ)</text>
    <!-- exp / ln arrows -->
    <path d="M 122 150 Q 108 170 124 188" fill="none" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arr08)"/>
    <text x="82" y="173" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f766e">exp(ξ∧)</text>
    <path d="M 188 188 Q 204 170 188 150" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr08)"/>
    <text x="228" y="173" text-anchor="middle" font-size="10.5" font-weight="700" fill="#b45309">ln(·)∨</text>
    <text x="155" y="110" text-anchor="middle" font-size="10.5" fill="#334155">좌측 야코비안 𝒥(ξ) · 수반 𝒯 = Ad(T)</text>

    <!-- Arrow 1 -> 2 & 3 -->
    <line x1="293" y1="118" x2="322" y2="118" stroke="#334155" stroke-width="1.8" marker-end="url(#arr08)"/>
    <line x1="293" y1="208" x2="322" y2="208" stroke="#334155" stroke-width="1.8" marker-end="url(#arr08)"/>

    <!-- Middle Top: BCH, Calculus, Riemannian Opt -->
    <rect x="325" y="64" width="275" height="92" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="462" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">2. BCH · 미적분 · 리만 최적화 (2ed)</text>
    <text x="462" y="104" text-anchor="middle" font-size="10.5" fill="#047857">ln(exp(δξ∧)exp(ξ∧))∨ ≈ ξ + 𝒥(ξ)⁻¹ δξ</text>
    <text x="462" y="122" text-anchor="middle" font-size="10.5" fill="#334155">동차점: Tp ≈ T̄p + (T̄p)⊙ ε, 리트랙션 exp(ε∧)T̄</text>
    <text x="462" y="140" text-anchor="middle" font-size="10.5" fill="#334155">기구학: Ṫ = ϖ∧ T ⇒ δξ̇ = ϖ̄⋏ δξ + δϖ</text>

    <!-- Middle Bottom: SE(3) Probability & Statistics -->
    <rect x="325" y="168" width="275" height="92" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="462" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">3. SE(3) 확률·통계 (Barfoot 시그니처)</text>
    <text x="462" y="208" text-anchor="middle" font-size="10.5" fill="#c2410c">집중 가우시안: T = exp(ξ∧)T̄, ξ ~ N(0, Σ)</text>
    <text x="462" y="226" text-anchor="middle" font-size="10.5" fill="#334155">직교좌표계의 바나나 분포(Banana Distribution)</text>
    <text x="462" y="244" text-anchor="middle" font-size="10.5" fill="#334155">4차 BCH 합성 · 상관/역자세 · 융합 · 스테레오 전파</text>

    <!-- Arrows to Right Pillar -->
    <line x1="600" y1="118" x2="628" y2="140" stroke="#334155" stroke-width="1.8" marker-end="url(#arr08)"/>
    <line x1="600" y1="208" x2="628" y2="186" stroke="#334155" stroke-width="1.8" marker-end="url(#arr08)"/>

    <!-- Right Pillar: Symmetry, Invariance & IEKF -->
    <rect x="630" y="64" width="252" height="196" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="2"/>
    <text x="756" y="88" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9d174d">4. 대칭성 · 불변 EKF (2ed New)</text>
    <text x="756" y="112" text-anchor="middle" font-size="11" fill="#be185d">불변성: f(g·x) = f(x)</text>
    <text x="756" y="130" text-anchor="middle" font-size="11" fill="#be185d">등변성: f(g·x) = g·f(x)</text>
    <line x1="648" y1="142" x2="864" y2="142" stroke="#fbcfe8" stroke-width="1.2"/>
    <text x="756" y="162" text-anchor="middle" font-size="10.5" font-weight="600" fill="#831843">좌불변 오차 η_L = T⁻¹T̄ (우측 섭동)</text>
    <text x="756" y="180" text-anchor="middle" font-size="10.5" font-weight="600" fill="#831843">우불변 오차 η_R = TT̄⁻¹ (좌측 섭동)</text>
    <text x="756" y="204" text-anchor="middle" font-size="10.5" fill="#334155">Group-Affine 기구학 ⇒</text>
    <text x="756" y="222" text-anchor="middle" font-size="10.5" font-weight="700" fill="#be185d">상태 무관 야코비안 (F'=1, G'=p⊙)</text>
    <text x="756" y="242" text-anchor="middle" font-size="10" fill="#475569">Log-Linear Error &amp; 국소 안정성 보장</text>

    <!-- Bottom Summary Bar -->
    <rect x="18" y="276" width="864" height="78" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="450" y="299" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">Ch. 8 핵심 설계 철학: "글로벌 상태는 매니폴드(SE(3))에, 국소 섭동·확률·최적화는 접공간(ℝ⁶)에!"</text>
    <text x="450" y="320" text-anchor="middle" font-size="11" fill="#4c1d95">• 특이점 없음 (오일러 각 배제)   • 직교성 자동 보존 (지수 사상 업데이트)   • 비선형 4차 공분산 보정 (BCH 전개)</text>
    <text x="450" y="339" text-anchor="middle" font-size="11" fill="#4c1d95">• Ch. 9(점군 정합·추적·Pose-Graph·관성항법/IMU 사전적분), Ch. 10(BA·SLAM), Ch. 11(연속시간 STEAM)의 공통 엔진</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 8 행렬 리 군의 4대 기둥(지수/수반 대수, BCH·리만 최적화, SE(3) 확률론, 대칭성·불변 EKF)과 통합 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 "매니폴드 위의 상태 + 접공간의 섭동" 패러다임인가?
Ch. 7에서 우리는 3차원 회전의 딜레마를 목격했다.
- **최소 3변수 표현(오일러 각 등)**은 자유도가 딱 맞지만 **짐벌 락(Singularity)**이 존재한다.
- **과잉 표현(회전행렬 $C \in \mathbb{R}^{3\times 3}$, 쿼터니언 $q \in \mathbb{R}^4$)**은 특이점이 없지만 $C^\top C = \mathbf{1}$이라는 **비선형 제약** 때문에 덧셈 업데이트($\bar{C} + \delta C$)와 유클리드 가우시안 분포가 깨진다.

**행렬 리 군(Matrix Lie Groups)** 이론은 두 세계의 장점만을 완벽히 결합하는 해답을 제공한다.
1. **전역 상태(Mean / Operating Point)**는 특이점이 전혀 없는 행렬 군 원소 $\bar{T} \in SE(3)$ (또는 $\bar{C} \in SO(3)$)로 저장한다.
2. **국소 섭동(Perturbation), 오차, 확률 잡음, 최적화 스텝**은 제약이 전혀 없는 평탄한 최소 차원 벡터 공간 $\xi \in \mathbb{R}^6$ (또는 $\phi \in \mathbb{R}^3$)에서 다루고, **지수 사상(Exponential Map)**을 통해 군으로 매끄럽게 감아 올린다($T = \exp(\xi^\wedge)\bar{T}$).

### 주요 연산자·공간 및 Barfoot vs. Lynch & Park 표기 비교표

| 기호 / 개념 | Barfoot Ch. 8 정의 | Lynch & Park (*Modern Robotics* Ch. 3) | 차원 / 핵심 성질 |
| :--- | :--- | :--- | :--- |
| $SO(3)$ / $\mathfrak{so}(3)$ | $C \in SO(3)$, $\phi^\wedge \in \mathfrak{so}(3)$ | $R \in SO(3)$, $[\omega]\theta \in \mathfrak{so}(3)$ | $3\times 3$ 회전군 / 반대칭 행렬 |
| $SE(3)$ / $\mathfrak{se}(3)$ | $T = \begin{bmatrix} C & r \\ 0^\top & 1 \end{bmatrix}$, $\xi^\wedge = \begin{bmatrix} \phi^\wedge & \rho \\ 0^\top & 0 \end{bmatrix}$ | $T = \begin{bmatrix} R & p \\ 0^\top & 1 \end{bmatrix}$, $[\mathcal{S}]\theta = \begin{bmatrix} [\omega] & v \\ 0^\top & 0 \end{bmatrix}\theta$ | $4\times 4$ 강체변환군 / 리 대수 |
| **6D 리 대수 벡터 순서 (매우 중요!)** | **$\xi = \begin{bmatrix} \rho \\ \phi \end{bmatrix}$ (병진 $\rho$ 먼저, 회전 $\phi$ 나중)** | **$\mathcal{S} = \begin{bmatrix} \omega \\ v \end{bmatrix}$ (회전 $\omega$ 먼저, 병진 $v$ 나중)** | 블록 행렬 위치($\mathrm{Ad}, \mathcal{J}$)가 상하좌우 반전됨! |
| 역연산자(Vee) | $(\xi^\wedge)^\vee = \xi$, $(\phi^\wedge)^\vee = \phi$ | 명시적 기호 없음 | 행렬 $\to \mathbb{R}^6 / \mathbb{R}^3$ 복원 |
| $6\times 6$ 수반 표현(Adjoint) | $\boldsymbol{\mathcal{T}} = \mathrm{Ad}(T) = \begin{bmatrix} C & r^\wedge C \\ 0 & C \end{bmatrix}$ | $[\mathrm{Ad}_T] = \begin{bmatrix} R & 0 \\ [p]R & R \end{bmatrix}$ | 상삼각(Barfoot) vs 하삼각(L&P) |
| 리 대수 수반 연산자(ad) | $\xi^\curlywedge = \mathrm{ad}(\xi) = \begin{bmatrix} \phi^\wedge & \rho^\wedge \\ 0 & \phi^\wedge \end{bmatrix}$ | $[\mathrm{ad}_{\mathcal{V}}] = \begin{bmatrix} [\omega] & 0 \\ [v] & [\omega] \end{bmatrix}$ | $[\xi_1^\wedge, \xi_2^\wedge] = (\xi_1^\curlywedge \xi_2)^\wedge$ |
| 동차점 연산자 | $p^\odot = \begin{bmatrix} \eta\mathbf{1} & -\varepsilon^\wedge \\ 0^\top & 0^\top \end{bmatrix}$ ($4\times 6$) | 미사용 | $\xi^\wedge p = p^\odot \xi$ (야코비안 핵심) |
| 좌측 야코비안(Left Jacobian) | $\mathcal{J}(\phi) \in \mathbb{R}^{3\times 3}$, $\mathcal{J}(\xi) \in \mathbb{R}^{6\times 6}$ | $G(\theta) = \theta\mathcal{J}(\phi)$ ($SO(3)$만 등장) | $\exp(\xi^\wedge)$의 병진부와 BCH의 핵심 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 행렬 리 군($SO(3), SE(3)$)과 리 대수($\mathfrak{so}(3), \mathfrak{se}(3)$)

#### 1) 군(Group) 공리와 매끄러운 다양체(Smooth Manifold)
집합 $\mathcal{G}$와 이항 연산 $\circ$가 다음 4가지 공리를 만족할 때 **군(Group)**이라 부른다.
1. **닫힘성(Closure)**: $X, Y \in \mathcal{G} \implies X \circ Y \in \mathcal{G}$.
2. **결합법칙(Associativity)**: $(X \circ Y) \circ Z = X \circ (Y \circ Z)$.
3. **항등원(Identity)**: $E \circ X = X \circ E = X$인 $E \in \mathcal{G}$ 존재.
4. **역원(Invertibility)**: $X \circ X^{-1} = X^{-1} \circ X = E$인 $X^{-1} \in \mathcal{G}$ 존재.

**리 군(Lie Group)**은 이 군 구조가 동시에 **매끄러운 미분 다양체(Smooth Manifold)**여서 군 곱셈과 역원 연산이 무한 번 미분 가능한 공간이다. 로보틱스의 두 핵심 행렬 리 군은 다음과 같다.

$$SO(3) = \big\{ C \in \mathbb{R}^{3\times 3} \;\big|\; C C^\top = \mathbf{1},\; \det C = 1 \big\}$$

$$SE(3) = \left\{ T = \begin{bmatrix} C & r \\ 0^\top & 1 \end{bmatrix} \in \mathbb{R}^{4\times 4} \;\middle|\; C \in SO(3),\; r \in \mathbb{R}^3 \right\}$$

$T \in SE(3)$의 역원은 닫혀 있으며 $T^{-1} = \begin{bmatrix} C^\top & -C^\top r \\ 0^\top & 1 \end{bmatrix} \in SE(3)$이다.

#### 2) 리 대수(Lie Algebra): 항등원에서의 접공간
항등원 $\mathbf{1}$을 지나는 매끄러운 곡선 $C(t) \in SO(3)$ ($C(0) = \mathbf{1}$)에 대해 $C(t) C(t)^\top = \mathbf{1}$을 $t = 0$에서 미분하면 $\dot{C}(0) + \dot{C}(0)^\top = 0$을 얻는다. 즉 항등원에서의 접공간(Tangent Space)은 모든 $3\times 3$ **반대칭 행렬(Skew-Symmetric Matrices)**의 벡터 공간이며, 이를 리 대수 $\mathfrak{so}(3)$라 부른다.

$$\mathfrak{so}(3) = \big\{ \Phi = \phi^\wedge \in \mathbb{R}^{3\times 3} \;\big|\; \phi \in \mathbb{R}^3 \big\}, \qquad \phi^\wedge = \begin{bmatrix} 0 & -\phi_3 & \phi_2 \\ \phi_3 & 0 & -\phi_1 \\ -\phi_2 & \phi_1 & 0 \end{bmatrix}$$

마찬가지로 $SE(3)$의 리 대수 $\mathfrak{se}(3)$는 Barfoot 규약(**병진 $\rho$ 먼저, 회전 $\phi$ 나중**)에 따라 다음과 같이 정의된다.

$$\mathfrak{se}(3) = \left\{ \Xi = \xi^\wedge = \begin{bmatrix} \phi^\wedge & \rho \\ 0^\top & 0 \end{bmatrix} \in \mathbb{R}^{4\times 4} \;\middle|\; \xi = \begin{bmatrix} \rho \\ \phi \end{bmatrix} \in \mathbb{R}^6,\; \rho, \phi \in \mathbb{R}^3 \right\}$$

리 대수에는 두 행렬의 비가환성을 측정하는 쌍선형 연산인 **리 괄호(Lie Bracket / Commutator)**가 정의되며, 리 대수 안에서 닫혀 있다.

$$[A, B] \triangleq A B - B A$$

실제로 $\mathfrak{so}(3)$에서는 $[\phi_1^\wedge, \phi_2^\wedge] = (\phi_1^\wedge \phi_2)^\wedge = (\phi_1 \times \phi_2)^\wedge \in \mathfrak{so}(3)$이고, $\mathfrak{se}(3)$에서는 직접 블록 곱을 계산해 보면:

$$[\xi_1^\wedge, \xi_2^\wedge] = \begin{bmatrix} \phi_1^\wedge & \rho_1 \\ 0^\top & 0 \end{bmatrix}\begin{bmatrix} \phi_2^\wedge & \rho_2 \\ 0^\top & 0 \end{bmatrix} - \begin{bmatrix} \phi_2^\wedge & \rho_2 \\ 0^\top & 0 \end{bmatrix}\begin{bmatrix} \phi_1^\wedge & \rho_1 \\ 0^\top & 0 \end{bmatrix} = \begin{bmatrix} (\phi_1^\wedge \phi_2)^\wedge & \phi_1^\wedge \rho_2 - \phi_2^\wedge \rho_1 \\ 0^\top & 0 \end{bmatrix} = \big(\xi_1^\curlywedge \xi_2\big)^\wedge$$

여기서 $\phi_1^\wedge \rho_2 - \phi_2^\wedge \rho_1 = \phi_1^\wedge \rho_2 + \rho_1^\wedge \phi_2$이므로 4.2절에서 다룰 $6\times 6$ 연산자 $\xi^\curlywedge$가 필연적으로 등장한다!

---

### 4.2 지수·로그 사상, 좌측 야코비안($\mathcal{J}$), 수반 표현($\mathrm{Ad}$)

#### 1) $SO(3)$ 지수 사상과 로그 사상 유도
행렬 지수 함수 $\exp(A) = \sum_{n=0}^\infty \frac{1}{n!} A^n$를 $\phi^\wedge = \phi\, a^\wedge$ ($\phi = \Vert\phi\Vert \ge 0$, $\Vert a \Vert = 1$)에 적용하자. 단위축 $a$에 대해 $(a^\wedge)^2 = a a^\top - \mathbf{1}$이고, 한 번 더 곱하면 $(a^\wedge)^3 = a(a^\top a^\wedge) - a^\wedge = -a^\wedge$이다. 따라서 거듭제곱이 **주기 4로 순환**한다!

$$(a^\wedge)^3 = -a^\wedge, \quad (a^\wedge)^4 = -(a^\wedge)^2, \quad (a^\wedge)^5 = +a^\wedge, \quad \cdots$$

지수 급수를 홀수항과 짝수항으로 분리하면:

$$C = \exp(\phi^\wedge) = \mathbf{1} + \underbrace{\left(\phi - \frac{\phi^3}{3!} + \frac{\phi^5}{5!} - \cdots\right)}_{\sin\phi} a^\wedge + \underbrace{\left(\frac{\phi^2}{2!} - \frac{\phi^4}{4!} + \frac{\phi^6}{6!} - \cdots\right)}_{1 - \cos\phi} (a^\wedge)^2$$

여기에 $(a^\wedge)^2 = a a^\top - \mathbf{1}$을 대입하면 로드리게스 공식의 폐형식(Closed Form)이 완성된다.

$$C = \exp(\phi^\wedge) = \cos\phi\,\mathbf{1} + (1 - \cos\phi)\, a a^\top + \sin\phi\, a^\wedge$$

- **전사성(Surjectivity)과 로그 사상**: $\exp : \mathfrak{so}(3) \to SO(3)$는 전사(Onto)이지만 단사(One-to-one)는 아니다($\phi$와 $\phi + 2\pi k$가 같은 $C$로 매핑). 주치(Principal Branch) $\phi \in [0, \pi)$로 제한하면 역매핑(Logarithmic Map)은 다음과 같다.

$$\phi = \cos^{-1}\!\left(\frac{\mathrm{tr}(C) - 1}{2}\right), \qquad a^\wedge = \frac{1}{2\sin\phi}(C - C^\top), \qquad \ln(C)^\vee = \phi a$$

#### 2) $SO(3)$ 좌측 야코비안 $\mathcal{J}(\phi)$ 및 역행렬 $\mathcal{J}(\phi)^{-1}$ 유도
$SE(3)$ 지수 사상과 BCH 공식의 핵심 부품인 **$SO(3)$ 좌측 야코비안(Left Jacobian)**은 다음과 같은 멱급수(동치적으로 적분 $\int_0^1 \exp(\alpha\phi^\wedge)\,d\alpha$)로 정의된다.

$$\mathcal{J}(\phi) \triangleq \int_0^1 C^\alpha\, d\alpha = \sum_{n=0}^\infty \frac{1}{(n+1)!} (\phi^\wedge)^n$$

똑같이 $(a^\wedge)^3 = -a^\wedge$ 주기성을 써서 홀수항과 짝수항을 묶어 보자.

$$\mathcal{J}(\phi) = \mathbf{1} + \left(\frac{\phi}{2!} - \frac{\phi^3}{4!} + \frac{\phi^5}{6!} - \cdots\right) a^\wedge + \left(\frac{\phi^2}{3!} - \frac{\phi^4}{5!} + \frac{\phi^6}{7!} - \cdots\right) (a^\wedge)^2$$

각 괄호에 $\phi$를 곱하고 나누면 정확히 $\frac{1 - \cos\phi}{\phi}$와 $\frac{\phi - \sin\phi}{\phi}$가 된다! $(a^\wedge)^2 = a a^\top - \mathbf{1}$을 대입해 정리하면:

$$\mathcal{J}(\phi) = \frac{\sin\phi}{\phi}\mathbf{1} + \left(1 - \frac{\sin\phi}{\phi}\right) a a^\top + \frac{1 - \cos\phi}{\phi} a^\wedge$$

- **역행렬 $\mathcal{J}(\phi)^{-1}$ 유도**: $\mathcal{J}(\phi)$는 기저 $\{\mathbf{1}, a a^\top, a^\wedge\}$의 선형결합이므로 역행렬도 같은 형태 $\mathcal{J}(\phi)^{-1} = \alpha\mathbf{1} + \beta a a^\top + \gamma a^\wedge$로 가정하고 $\mathcal{J}(\phi)\mathcal{J}(\phi)^{-1} = \mathbf{1}$의 계수를 맞추면(단, $(a a^\top) a^\wedge = 0$, $(a^\wedge)^2 = a a^\top - \mathbf{1}$):
  1. $a^\wedge$ 계수: $\frac{\sin\phi}{\phi}\gamma + \frac{1-\cos\phi}{\phi}\alpha = 0$
  2. $\mathbf{1}$ 계수: $\frac{\sin\phi}{\phi}\alpha - \frac{1-\cos\phi}{\phi}\gamma = 1$
  3. $a a^\top$ 계수: $\alpha + \beta = 1$ (고유값 $1$에 대응하는 축 $a$에서 $\mathcal{J}(\phi)a = a \implies \mathcal{J}(\phi)^{-1}a = a$)

  1번과 2번 연립방정식을 $\sin^2\phi + (1-\cos\phi)^2 = 2(1-\cos\phi) = 4\sin^2(\phi/2)$ 및 $\frac{\sin\phi}{2(1-\cos\phi)} = \frac{1}{2}\cot\frac{\phi}{2}$를 이용해 풀면 $\alpha = \frac{\phi}{2}\cot\frac{\phi}{2}$, $\gamma = -\frac{\phi}{2}$, $\beta = 1 - \alpha$가 얻어진다!

$$\mathcal{J}(\phi)^{-1} = \frac{\phi}{2}\cot\frac{\phi}{2}\,\mathbf{1} + \left(1 - \frac{\phi}{2}\cot\frac{\phi}{2}\right) a a^\top - \frac{\phi}{2} a^\wedge$$

- **핵심 항등식과 극한 검증**:
  - $\phi \to 0$ 극한에서 $\mathcal{J}(0) = \mathbf{1}$, $\mathcal{J}(0)^{-1} = \mathbf{1}$ (작은 각도에서는 $\mathcal{J}(\phi) \approx \mathbf{1} + \frac{1}{2}\phi^\wedge$, $\mathcal{J}(\phi)^{-1} \approx \mathbf{1} - \frac{1}{2}\phi^\wedge$).
  - 우측 야코비안(Right Jacobian)과의 관계: $\mathcal{J}_r(\phi) = \mathcal{J}(-\phi) = \mathcal{J}(\phi)^\top = C^\top \mathcal{J}(\phi)$ 및 $C = \mathcal{J}(\phi)\mathcal{J}(-\phi)^{-1}$.
  - **특이점**: $\phi = 2\pi k$ ($k \neq 0$)에서 $\cot(\phi/2)$가 발산하므로 $\mathcal{J}(\phi)^{-1}$이 존재하지 않는다(지수 사상의 미분이 퇴화하는 Cut Locus).

#### 3) $SE(3)$ 지수 사상과 로그 사상 유도
$\xi^\wedge = \begin{bmatrix} \phi^\wedge & \rho \\ 0^\top & 0 \end{bmatrix}$의 거듭제곱을 계산해 보면 블록 상삼각 구조 덕분에 $n \ge 1$에 대해 다음이 성립한다.

$$(\xi^\wedge)^n = \begin{bmatrix} (\phi^\wedge)^n & (\phi^\wedge)^{n-1}\rho \\ 0^\top & 0 \end{bmatrix}$$

이를 지수 급수 $\exp(\xi^\wedge) = \mathbf{1} + \sum_{n=1}^\infty \frac{1}{n!}(\xi^\wedge)^n$에 대입하면 우상단 블록에서 정확히 $\mathcal{J}(\phi)$가 튀어나온다!

$$T = \exp(\xi^\wedge) = \begin{bmatrix} \sum_{n=0}^\infty \frac{1}{n!}(\phi^\wedge)^n & \left(\sum_{n=0}^\infty \frac{1}{(n+1)!}(\phi^\wedge)^n\right)\rho \\ 0^\top & 1 \end{bmatrix} = \begin{bmatrix} C & \mathcal{J}(\phi)\rho \\ 0^\top & 1 \end{bmatrix}$$

- **결정적 주의**: $T$의 평행이동 블록 $r$은 $\rho$가 아니라 **$r = \mathcal{J}(\phi)\rho$**이다! 기하학적으로 강체가 일정한 스크류 운동(동시에 회전하며 병진)을 하면 궤적이 직선이 아니라 원호/나선(Helix)을 그리므로, 직선 변위 $r$이 회전각 $\phi$에 의해 $\mathcal{J}(\phi)$만큼 휘어져 결합(Coupling)되기 때문이다.
- **$SE(3)$ 로그 사상**: 주어진 $T = \begin{bmatrix} C & r \\ 0^\top & 1 \end{bmatrix}$로부터 먼저 $SO(3)$ 로그 사상으로 $\phi = \ln(C)^\vee$를 구한 뒤, $\mathcal{J}(\phi)^{-1}$을 계산해 $\rho = \mathcal{J}(\phi)^{-1} r$로 복원한다.

#### 4) $6\times 6$ 수반 표현(Adjoint: $\mathrm{Ad}(T), \mathrm{ad}(\xi)$)과 $SE(3)$ 좌측 야코비안 $\mathcal{J}(\xi)$
행렬 $T \in SE(3)$와 리 대수 원소 $\xi^\wedge \in \mathfrak{se}(3)$에 대해 켤레 변환(Conjugation) $T \xi^\wedge T^{-1}$을 직접 계산해 보자.

$$T \xi^\wedge T^{-1} = \begin{bmatrix} C & r \\ 0^\top & 1 \end{bmatrix} \begin{bmatrix} \phi^\wedge & \rho \\ 0^\top & 0 \end{bmatrix} \begin{bmatrix} C^\top & -C^\top r \\ 0^\top & 1 \end{bmatrix} = \begin{bmatrix} C\phi^\wedge C^\top & -C\phi^\wedge C^\top r + C\rho \\ 0^\top & 0 \end{bmatrix}$$

여기서 $C\phi^\wedge C^\top = (C\phi)^\wedge$이고, $-(C\phi)^\wedge r = r^\wedge (C\phi)$이므로 우상단 열벡터는 $C\rho + r^\wedge C\phi$이다! 따라서 6차원 벡터 공간에서의 선형 변환인 **$6\times 6$ 수반 행렬(Adjoint Matrix)** $\boldsymbol{\mathcal{T}} = \mathrm{Ad}(T)$가 유도된다.

$$\big(T \xi^\wedge T^{-1}\big)^\vee = \underbrace{\begin{bmatrix} C & r^\wedge C \\ 0 & C \end{bmatrix}}_{\boldsymbol{\mathcal{T}} = \mathrm{Ad}(T)} \begin{bmatrix} \rho \\ \phi \end{bmatrix} = \boldsymbol{\mathcal{T}} \xi$$

지수 급수의 켤레 성질 $T \exp(\xi^\wedge) T^{-1} = \exp(T \xi^\wedge T^{-1})$에 의해 상태추정에서 수도 없이 쓰이는 **핵심 스왑 항등식(Swap Identity)**이 얻어진다.

$$T \exp(\xi^\wedge) = \exp\big((\boldsymbol{\mathcal{T}}\xi)^\wedge\big) T, \qquad T^{-1} \exp(\xi^\wedge) = \exp\big((\boldsymbol{\mathcal{T}}^{-1}\xi)^\wedge\big) T^{-1}$$

한편 4.1절의 리 괄호 $[\xi_1^\wedge, \xi_2^\wedge] = (\xi_1^\curlywedge \xi_2)^\wedge$에서 등장한 **리 대수 수반 행렬(Adjoint of $\mathfrak{se}(3)$)**은 다음과 같다.

$$\xi^\curlywedge = \mathrm{ad}(\xi) = \begin{bmatrix} \phi^\wedge & \rho^\wedge \\ 0 & \phi^\wedge \end{bmatrix} \in \mathbb{R}^{6\times 6}$$

중요한 사실은 수반 행렬의 집합 $\mathrm{Ad}(SE(3)) = \{\boldsymbol{\mathcal{T}} \in \mathbb{R}^{6\times 6}\}$ 자체가 $SE(3)$와 동형인 행렬 리 군을 이루며, 그 지수 사상이 정확히 일치한다는 점이다.

$$\mathrm{Ad}\big(\exp(\xi^\wedge)\big) = \exp(\xi^\curlywedge)$$

이제 $SO(3)$와 완벽히 동일한 정의로 **$SE(3)$ 좌측 야코비안 $\mathcal{J}(\xi) \in \mathbb{R}^{6\times 6}$**을 정의하고 전개하자.

$$\mathcal{J}(\xi) \triangleq \int_0^1 \boldsymbol{\mathcal{T}}^\alpha\, d\alpha = \sum_{n=0}^\infty \frac{1}{(n+1)!} (\xi^\curlywedge)^n = \begin{bmatrix} \mathcal{J}(\phi) & \mathcal{Q}(\xi) \\ 0 & \mathcal{J}(\phi) \end{bmatrix}$$

여기서 우상단 $3\times 3$ 결합 블록 $\mathcal{Q}(\xi)$는 $\xi^\curlywedge$의 최소 다항식(Minimal Polynomial: $(\xi^\curlywedge)^5 + 2\phi^2(\xi^\curlywedge)^3 + \phi^4\xi^\curlywedge = 0$, Barfoot Eq. 8.85)을 이용해 닫힌 형태로 구할 수 있다(Barfoot Eq. 8.86).

$$\mathcal{Q}(\xi) = \frac{1}{2}\rho^\wedge + \frac{\phi - \sin\phi}{\phi^3}\big(\phi^\wedge\rho^\wedge + \rho^\wedge\phi^\wedge + \phi^\wedge\rho^\wedge\phi^\wedge\big) + \frac{\phi^2 + 2\cos\phi - 2}{2\phi^4}\big((\phi^\wedge)^2\rho^\wedge + \rho^\wedge(\phi^\wedge)^2 - 3\phi^\wedge\rho^\wedge\phi^\wedge\big) + \frac{2\phi - 3\sin\phi + \phi\cos\phi}{2\phi^5}\big(\phi^\wedge\rho^\wedge(\phi^\wedge)^2 + (\phi^\wedge)^2\rho^\wedge\phi^\wedge\big)$$

그리고 블록 상삼각 행렬의 역행렬 공식에 의해 $SE(3)$ 좌측 야코비안의 역행렬은 $\mathcal{J}(\phi)^{-1}$과 $\mathcal{Q}(\xi)$만으로 즉시 계산된다!

$$\mathcal{J}(\xi)^{-1} = \begin{bmatrix} \mathcal{J}(\phi)^{-1} & -\mathcal{J}(\phi)^{-1} \mathcal{Q}(\xi) \mathcal{J}(\phi)^{-1} \\ 0 & \mathcal{J}(\phi)^{-1} \end{bmatrix}$$

---

### 4.3 Baker-Campbell-Hausdorff (BCH) 공식과 선형 근사

스칼라에서는 $\ln(e^a e^b) = a + b$이지만, 행렬은 곱셈이 교환하지 않으므로($AB \neq BA$) 두 지수 행렬의 곱의 로그는 무한 개의 중첩 리 괄호(교환자) 급수로 전개된다. 이것이 **BCH 공식(Baker-Campbell-Hausdorff Formula)**이다.

$$\ln\!\big(\exp(A)\exp(B)\big) = A + B + \frac{1}{2}[A, B] + \frac{1}{12}[A, [A, B]] - \frac{1}{12}[B, [A, B]] - \frac{1}{24}[B, [A, [A, B]]] + \cdots$$

$SE(3)$에 적용해 $A = \xi_1^\wedge$, $B = \xi_2^\wedge$로 놓고 $[\xi_1^\wedge, \xi_2^\wedge] = (\xi_1^\curlywedge \xi_2)^\wedge$를 대입하면 벡터 형태의 BCH 공식이 된다.

$$\ln\!\big(\exp(\xi_1^\wedge)\exp(\xi_2^\wedge)\big)^\vee = \xi_1 + \xi_2 + \frac{1}{2}\xi_1^\curlywedge \xi_2 + \frac{1}{12}\xi_1^\curlywedge \xi_1^\curlywedge \xi_2 + \frac{1}{12}\xi_2^\curlywedge \xi_2^\curlywedge \xi_1 - \frac{1}{24}\xi_2^\curlywedge \xi_1^\curlywedge \xi_1^\curlywedge \xi_2 + \cdots$$

#### 한 항이 미소할 때의 1차 근사 — 왜 $\mathcal{J}(\xi)^{-1}$이 모든 곳에 등장하는가?
이제 $\xi_1 = \delta\xi$가 **매우 작고**($\Vert\delta\xi\Vert \ll 1$), $\xi_2 = \xi$는 **임의로 큰 유한 벡터**인 상황을 생각해 보자. $\delta\xi$에 대해 2차 이상인 항($\delta\xi$가 두 번 이상 등장하는 항)을 모두 버리고 $\delta\xi$에 대해 1차인 항들만 끝까지 수집하면, 그 계수가 놀랍게도 **베르누이 수(Bernoulli Numbers, $B_0 = 1, B_1 = -\frac{1}{2}, B_2 = \frac{1}{6}, B_3 = 0, B_4 = -\frac{1}{30}, \dots$)**로 정확히 정리된다! (반교환성 $\delta\xi^\curlywedge \xi = -\xi^\curlywedge \delta\xi$ 활용!)

$$\ln\!\big(\exp(\delta\xi^\wedge)\exp(\xi^\wedge)\big)^\vee \approx \xi + \left(\mathbf{1} - \frac{1}{2}\xi^\curlywedge + \frac{1}{12}(\xi^\curlywedge)^2 - \frac{1}{720}(\xi^\curlywedge)^4 + \cdots\right)\delta\xi = \xi + \underbrace{\left(\sum_{n=0}^\infty \frac{B_n}{n!}(\xi^\curlywedge)^n\right)}_{\mathcal{J}(\xi)^{-1}} \delta\xi$$

이 급수가 정확히 $\mathcal{J}(\xi)^{-1}$인 이유는 생성함수(Generating Function) 항등식 $\left(\frac{e^x - 1}{x}\right)^{-1} = \frac{x}{e^x - 1} = \sum_{n=0}^\infty \frac{B_n}{n!} x^n$에서 $x = \xi^\curlywedge$를 대입하면 $\left(\sum_{n=0}^\infty \frac{(\xi^\curlywedge)^n}{(n+1)!}\right)^{-1} = \mathcal{J}(\xi)^{-1}$이기 때문이다!

이로써 Ch. 8~11의 모든 미분·최적화·필터링을 지배하는 **4대 핵심 선형 BCH 근사 공식**이 확립된다.

$$\ln\!\big(\exp(\delta\xi^\wedge)\exp(\xi^\wedge)\big)^\vee \approx \xi + \mathcal{J}(\xi)^{-1}\delta\xi \qquad (\text{좌측 미소 섭동})$$

$$\ln\!\big(\exp(\xi^\wedge)\exp(\delta\xi^\wedge)\big)^\vee \approx \xi + \mathcal{J}(-\xi)^{-1}\delta\xi \qquad (\text{우측 미소 섭동})$$

$$\exp\!\big((\xi + \delta\xi)^\wedge\big) \approx \exp\!\big((\mathcal{J}(\xi)\delta\xi)^\wedge\big)\exp(\xi^\wedge) \approx \exp(\xi^\wedge)\exp\!\big((\mathcal{J}(-\xi)\delta\xi)^\wedge\big)$$

- **기하학적 직관**: 왜 $\mathcal{J}(\xi)^{-1}$이 자꾸 등장하는가?
  리 대수 공간의 점 $\xi$에서 미세하게 $\delta\xi$만큼 움직인 지점 $\xi + \delta\xi$를 지수 사상으로 매니폴드에 내리면, $\exp(\xi^\wedge)$ 지점에서의 좌측 접벡터는 $\delta\xi$ 자체가 아니라 곡률 때문에 비틀린 $\mathcal{J}(\xi)\delta\xi$가 된다. 반대로 매니폴드에서 좌측 섭동 $\exp(\delta\xi^\wedge)$을 곱하면 리 대수 좌표 $\xi$는 $\mathcal{J}(\xi)^{-1}\delta\xi$만큼 변한다! 따라서 Pose-Graph SLAM의 상대자세 오차 $e_{ij} = \ln(T_{ij} T_j T_i^{-1})^\vee$를 미분하거나, 두 불확실한 자세를 융합(Sec. 8.3.6)하거나, 리 군 기구학을 리 대수로 적분할 때($\dot{\xi} = \mathcal{J}(\xi)^{-1}\varpi$) **어김없이 $\mathcal{J}(\xi)^{-1}$이 야코비안으로 등장**한다.

---

### 4.4 리 군 위의 미적분, 최적화 및 리만 다양체(Riemannian Manifolds — 2판 신설)

#### 1) 동차점 연산자 $(\cdot)^\odot$와 좌측 섭동 선형화
$SE(3)$ 자세 $T$가 3차원 동차점 $p = \begin{bmatrix} \varepsilon \\ \eta \end{bmatrix} \in \mathbb{R}^4$ (보통 $\eta = 1$, $\varepsilon = r \in \mathbb{R}^3$)에 작용하는 $Tp$를 $T$의 미소 좌측 섭동 $\epsilon \in \mathbb{R}^6$에 대해 미분하자.
먼저 $\xi^\wedge p$를 전개하면 $\xi = [\rho^\top, \phi^\top]^\top$를 오른쪽으로 분리해 낼 수 있다.

$$\xi^\wedge p = \begin{bmatrix} \phi^\wedge & \rho \\ 0^\top & 0 \end{bmatrix} \begin{bmatrix} \varepsilon \\ \eta \end{bmatrix} = \begin{bmatrix} \eta\rho + \phi^\wedge\varepsilon \\ 0 \end{bmatrix} = \begin{bmatrix} \eta\rho - \varepsilon^\wedge\phi \\ 0 \end{bmatrix} = \underbrace{\begin{bmatrix} \eta\mathbf{1} & -\varepsilon^\wedge \\ 0^\top & 0^\top \end{bmatrix}}_{p^\odot \in \mathbb{R}^{4\times 6}} \begin{bmatrix} \rho \\ \phi \end{bmatrix} = p^\odot \xi$$

이제 좌측 섭동 $T = \exp(\epsilon^\wedge)\bar{T} \approx (\mathbf{1} + \epsilon^\wedge)\bar{T}$를 대입하면 단 한 줄로 선형화 야코비안이 완성된다!

$$T p = \exp(\epsilon^\wedge)\bar{T}p \approx (\mathbf{1} + \epsilon^\wedge)\bar{T}p = \bar{T}p + (\bar{T}p)^\odot \epsilon$$

또한 아주 유용한 항등식 $(Tp)^\odot = T p^\odot \boldsymbol{\mathcal{T}}^{-1}$이 성립한다(실제로 $T p^\odot \boldsymbol{\mathcal{T}}^{-1}\xi = T (\boldsymbol{\mathcal{T}}^{-1}\xi)^\wedge p = T (T^{-1}\xi^\wedge T) p = \xi^\wedge (Tp) = (Tp)^\odot \xi$). 이 항등식이 4.7절 불변 EKF(IEKF)에서 상태 의존 야코비안을 상수 $p^\odot$로 날려버리는 핵심 열쇠가 된다!

#### 2) $SE(3)$ 위에서의 가우스-뉴턴(Gauss-Newton) 최적화
비선형 최소제곱 비용함수 $J(T) = \frac{1}{2} e(T)^\top W^{-1} e(T)$를 $T \in SE(3)$ 위에서 최소화하자(예: 점군 정합, 카메라 재투영 오차, Pose-Graph).
1. 현재 동작점 $\bar{T} \in SE(3)$에서 제약 없는 6차원 좌측 섭동 $T = \exp(\epsilon^\wedge)\bar{T}$를 도입한다.
2. 오차 함수를 1차 선형화한다: $e\big(\exp(\epsilon^\wedge)\bar{T}\big) \approx e(\bar{T}) + E\,\epsilon$ (여기서 $E = \left.\frac{\partial e(\exp(\epsilon^\wedge)\bar{T})}{\partial \epsilon}\right|_{\epsilon=0}$).
3. 근사 비용함수 $J(\epsilon) \approx \frac{1}{2}\big(e(\bar{T}) + E\epsilon\big)^\top W^{-1}\big(e(\bar{T}) + E\epsilon\big)$를 $\epsilon$에 대해 미분해 0으로 두면 선형 정규방정식을 얻는다.

$$\big(E^\top W^{-1} E\big) \epsilon^* = -E^\top W^{-1} e(\bar{T})$$

4. 구한 최적 섭동 $\epsilon^* \in \mathbb{R}^6$을 지수 사상으로 매니폴드에 **정확히 반영(Update)**한다.

$$\bar{T} \leftarrow \exp(\epsilon^{*\wedge}) \bar{T}$$

5. $\Vert\epsilon^*\Vert$가 수렴 기준 이하가 될 때까지 반복한다. 모든 반복에서 $\bar{T} \in SE(3)$가 기계 정밀도까지 엄밀히 유지되며, 어떠한 라그랑주 승수나 제약 조건도 필요 없다!

#### 3) 리만 다양체 최적화와의 연결 (Optimization on Riemannian Manifolds — 2판 신설, Sec. 8.1.10)
Barfoot 2판은 앞서 유도한 리 군 섭동 최적화를 현대 미분기하학의 **리만 최적화(Riemannian Optimization, Boumal / Absil-Mahony-Sepulchre 프레임워크)**와 엄밀하게 연결한다.
- 매끄러운 다양체 $\mathcal{M} = SE(3)$의 한 점 $\bar{T}$에서의 접공간 $T_{\bar{T}}\mathcal{M} = \{\epsilon^\wedge \bar{T} \mid \epsilon \in \mathbb{R}^6\}$에 **리만 계량(Riemannian Metric, 내적)** $\langle \epsilon_1^\wedge \bar{T}, \epsilon_2^\wedge \bar{T} \rangle_{\bar{T}} \triangleq \epsilon_1^\top \epsilon_2$ (우불변 계량)를 부여하면 리만 다양체가 된다.
- 함수 $J : \mathcal{M} \to \mathbb{R}$의 **리만 그래디언트(Riemannian Gradient)** $\mathrm{grad}\,J(\bar{T}) \in T_{\bar{T}}\mathcal{M}$는 임의의 접벡터 $V = \epsilon^\wedge\bar{T}$에 대해 방향도함수 $DJ(\bar{T})[V] = \langle \mathrm{grad}\,J(\bar{T}), V \rangle_{\bar{T}}$를 만족하는 유일한 접벡터이다. 즉 유클리드 공간에 매장된 그래디언트 $\nabla J(\bar{T})$를 접공간으로 직교 사영(Projection)한 것이다.
- 접공간의 이동 벡터를 다시 다양체 위로 되돌리는 사상을 **리트랙션(Retraction)** $R_{\bar{T}} : T_{\bar{T}}\mathcal{M} \to \mathcal{M}$이라 하며, $SE(3)$에서는 지수 사상 $R_{\bar{T}}(\epsilon^\wedge\bar{T}) = \exp(\epsilon^\wedge)\bar{T}$가 가장 자연스러운 2차 리트랙션(지오데식 Geodesic에 대응)이다.
- **리만 뉴턴(Riemannian Newton) vs. 리 군 가우스-뉴턴**: 일반 리만 뉴턴법은 레비-치비타 접속(Levi-Civita Connection)과 곡률 항(Christoffel Symbols)을 포함한 리만 헤시안 $\mathrm{Hess}\,J(\bar{T})$을 요구하지만, 최소제곱 문제에서 잔차 $e(\bar{T}) \approx 0$일 때 곡률 보정항이 사라져 **Barfoot의 좌측 섭동 가우스-뉴턴이 정확히 리만 가우스-뉴턴(Riemannian Gauss-Newton)과 일치**한다! 리 군 구조를 활용하면 복잡한 Christoffel 기호 없이도 동일한 2차 국소 수렴을 깔끔한 행렬 대수로 얻을 수 있다.

---

### 4.5 리 군 위의 기구학(Kinematics on Lie Groups)과 선형화

#### 1) $SO(3)$와 $SE(3)$ 연속시간 기구학
Ch. 7의 회전·자세 기구학을 Barfoot Ch. 8의 통일 표기($C = C_{vi}, T = T_{vi}$ 또는 일반 리 군 원소)로 쓰면 다음과 같다.

$$\dot{C} = \omega^\wedge C, \qquad \dot{T} = \varpi^\wedge T \quad \left(\varpi = \begin{bmatrix} \nu \\ \omega \end{bmatrix} \in \mathbb{R}^6\right)$$

이제 $T(t) = \exp(\xi(t)^\wedge)$로 두고 양변을 시간 미분해 보자. $t$에서 $t + dt$로 진행할 때 $T(t + dt) = \exp((\varpi\,dt)^\wedge) T(t) = \exp((\varpi\,dt)^\wedge)\exp(\xi^\wedge)$이다. 4.3절의 좌측 BCH 1차 근사를 그대로 대입하면:

$$\xi(t + dt) = \ln\!\big(\exp((\varpi\,dt)^\wedge)\exp(\xi^\wedge)\big)^\vee \approx \xi(t) + \mathcal{J}(\xi)^{-1} \varpi\, dt$$

양변을 $dt$로 나누고 $dt \to 0$ 극한을 취하면 **리 대수 좌표에서의 정확한 비선형 기구학 방정식**이 도출된다!

$$\dot{\phi} = \mathcal{J}(\phi)^{-1}\omega \quad (SO(3)), \qquad \dot{\xi} = \mathcal{J}(\xi)^{-1}\varpi \quad (SE(3))$$

Ch. 7의 오일러 각 기구학 $\dot{\theta} = S(\theta)^{-1}\omega$와 비교해 보라! 오일러 각의 $S^{-1}$ 역할을 리 군에서는 **좌측 야코비안 역행렬 $\mathcal{J}^{-1}$**이 수행하며, $\phi = 0$ 근방에서 완벽히 잘 정의된다($\mathcal{J}(0)^{-1} = \mathbf{1}$).

#### 2) 선형화 섭동 기구학(Linearized Perturbation Kinematics) 단계별 유도
실제 시스템에서 속도 입력에 노이즈나 섭동 $\varpi(t) = \bar{\varpi}(t) + \delta\varpi(t)$가 가해질 때, 참 자세 $T(t) = \exp(\delta\xi(t)^\wedge)\bar{T}(t)$의 오차 $\delta\xi(t)$가 어떻게 시간에 따라 전파되는지 유도하자(EKF 예측 단계 및 연속시간 GP 사전분포의 핵심!).

$T = \exp(\delta\xi^\wedge)\bar{T} \approx (\mathbf{1} + \delta\xi^\wedge)\bar{T}$를 $\dot{T} = \varpi^\wedge T$에 대입한다.
- 좌변:
$$\dot{T} \approx \dot{\delta\xi}^\wedge \bar{T} + (\mathbf{1} + \delta\xi^\wedge)\dot{\bar{T}} = \dot{\delta\xi}^\wedge \bar{T} + (\mathbf{1} + \delta\xi^\wedge)\bar{\varpi}^\wedge\bar{T}$$

- 우변:
$$\varpi^\wedge T \approx (\bar{\varpi}^\wedge + \delta\varpi^\wedge)(\mathbf{1} + \delta\xi^\wedge)\bar{T} \approx \bar{\varpi}^\wedge \bar{T} + \bar{\varpi}^\wedge \delta\xi^\wedge \bar{T} + \delta\varpi^\wedge \bar{T}$$

양변에서 0차 항($\dot{\bar{T}} = \bar{\varpi}^\wedge \bar{T}$)을 소거하고, 오른쪽의 가역행렬 $\bar{T}$를 소거한 뒤 1차 항만 정리하자.

$$\dot{\delta\xi}^\wedge = \bar{\varpi}^\wedge \delta\xi^\wedge - \delta\xi^\wedge \bar{\varpi}^\wedge + \delta\varpi^\wedge = [\bar{\varpi}^\wedge, \delta\xi^\wedge] + \delta\varpi^\wedge = \big(\bar{\varpi}^\curlywedge \delta\xi + \delta\varpi\big)^\wedge$$

양변에 $(\cdot)^\vee$를 취하면 **선형 시변(LTV) 섭동 기구학 미분방정식(Barfoot Eq. 8.177)**이 놀랍도록 깔끔하게 완성된다!

$$\dot{\bar{T}} = \bar{\varpi}^\wedge \bar{T} \quad (\text{공칭 궤적}), \qquad \dot{\delta\xi} = \bar{\varpi}^\curlywedge \delta\xi + \delta\varpi \quad (\text{섭동 전파})$$

- **정확한 상태 천이 행렬(State Transition Matrix)**: $\frac{d}{dt}\mathrm{Ad}(\bar{T}(t)) = \bar{\varpi}^\curlywedge \mathrm{Ad}(\bar{T}(t))$이므로(직접 확인 가능!), 위 LTV 시스템의 상태 천이 행렬 $\Phi(t, s)$는 별도의 수치적분 없이 **공칭 자세의 상대 수반 행렬**로 닫힌 형태가 주어진다!

$$\Phi(t, s) = \boldsymbol{\mathcal{T}}(t, s) = \mathrm{Ad}\big(\bar{T}(t)\bar{T}(s)^{-1}\big) \implies \delta\xi(t) = \boldsymbol{\mathcal{T}}(t, t_0)\delta\xi(t_0) + \int_{t_0}^t \boldsymbol{\mathcal{T}}(t, s)\,\delta\varpi(s)\,ds$$

---

### 4.6 $SE(3)$ 위의 확률과 통계 (Barfoot의 시그니처 기여!)

#### 1) 집중 가우시안 분포(Concentrated Gaussian on $SE(3)$)와 "바나나 분포(Banana Distribution)"
$SE(3)$ 위에서 확률 변수 $T$를 정의할 때, 원소별로 가우시안 잡음을 더하면 $SE(3)$ 밖으로 벗어난다. 대신 Barfoot (Barfoot & Furgale, 2014)은 **리 대수 접공간에 영평균 가우시안 확률 변수 $\xi \sim \mathcal{N}(0, \Sigma)$를 정의하고 지수 사상으로 매니폴드에 감아 올리는** 방식을 채택한다.

$$T = \exp(\xi^\wedge)\bar{T}, \qquad \xi \sim \mathcal{N}(0, \Sigma), \quad \Sigma \in \mathbb{R}^{6\times 6}$$

불확실성이 과도하게 크지 않아 매니폴드를 한 바퀴 감아 겹치지 않을 때(Concentrated Gaussian 가정), $T$의 확률밀도함수(PDF)는 리 대수 오차 $\xi = \ln(T\bar{T}^{-1})^\vee$를 이용해 정의된다.

$$p(T) = \eta \exp\!\left(-\frac{1}{2}\ln(T\bar{T}^{-1})^{\vee\top} \Sigma^{-1} \ln(T\bar{T}^{-1})^\vee\right)$$

- **왜 직교좌표계(Cartesian Space)에서 "바나나 모양(Banana-Shaped)" 분포가 나오는가?**
  2차원 평면 로봇이 앞으로 $x = 1\,\text{m}$ 전진했는데 방향각(Yaw) $\phi$에 비교적 큰 불확실성이 있다고 상상해 보자.
  - 전통적 유클리드 가우시안 $(x, y, \theta) \sim \mathcal{N}(\mu, \Sigma)$으로 표현하면 $(x, y)$ 위치 분포는 직선 타원(Ellipse)이 되어 물리적으로 불가능한 원호 바깥/안쪽 영역에 확률을 할당한다.
  - 반면 $SE(3)$ 집중 가우시안 $T = \exp(\xi^\wedge)\bar{T}$에서 $\xi = [\rho^\top, \phi^\top]^\top$의 $\phi$가 커지면 $T$의 위치 성분 $r = C(\phi)\bar{r} + \mathcal{J}(\phi)\rho$가 $\cos\phi, \sin\phi$에 의해 **원호 형태로 자연스럽게 휘어진다!** 접공간에서는 완벽한 타원형 가우시안이지만, 이를 직교좌표 $(x, y)$로 투영하면 그 유명한 **초승달/바나나 모양의 비선형 분포**를 단 1개의 평균 $\bar{T}$와 1개의 $6\times 6$ 공분산 $\Sigma$만으로 놀라울 정도로 정확하게 포착한다! (Long et al., 2012; Barfoot & Furgale, 2014).

#### 2) 두 불확실한 자세의 합성(Compounding Two Uncertain Poses, $T = T_1 T_2$) — 2차 및 4차 BCH 유도
두 독립적인 불확실한 자세 $T_1 = \exp(\xi_1^\wedge)\bar{T}_1$ ($\xi_1 \sim \mathcal{N}(0, \Sigma_1)$)와 $T_2 = \exp(\xi_2^\wedge)\bar{T}_2$ ($\xi_2 \sim \mathcal{N}(0, \Sigma_2)$)를 합성하자(예: 오도메트리 연쇄 적분).

$$T = T_1 T_2 = \exp(\xi_1^\wedge)\bar{T}_1 \exp(\xi_2^\wedge)\bar{T}_2$$

4.2절의 수반 스왑 항등식 $\bar{T}_1 \exp(\xi_2^\wedge) = \exp((\bar{\boldsymbol{\mathcal{T}}}_1\xi_2)^\wedge)\bar{T}_1$을 써서 $\bar{T}_1$을 오른쪽으로 넘기고 $\xi_2' \triangleq \bar{\boldsymbol{\mathcal{T}}}_1 \xi_2 \sim \mathcal{N}(0, \Sigma_2')$ (단, $\Sigma_2' = \bar{\boldsymbol{\mathcal{T}}}_1 \Sigma_2 \bar{\boldsymbol{\mathcal{T}}}_1^\top$)라 정의하면:

$$\exp(\xi^\wedge)\underbrace{\bar{T}_1 \bar{T}_2}_{\bar{T}} = \exp(\xi_1^\wedge)\exp(\xi_2'^\wedge)\bar{T}_1 \bar{T}_2 \implies \xi = \ln\!\big(\exp(\xi_1^\wedge)\exp(\xi_2'^\wedge)\big)^\vee$$

이제 BCH 공식을 4차항까지 정확히 전개하자!

$$\xi = \xi_1 + \xi_2' + \frac{1}{2}\xi_1^\curlywedge \xi_2' + \frac{1}{12}\xi_1^\curlywedge \xi_1^\curlywedge \xi_2' + \frac{1}{12}\xi_2'^\curlywedge \xi_2'^\curlywedge \xi_1 - \frac{1}{24}\xi_2'^\curlywedge \xi_1^\curlywedge \xi_1^\curlywedge \xi_2' + \cdots$$

**① 2차 근사(2nd-Order Approximation, 표준 선형 전파)**:
1차 항 $\xi \approx \xi_1 + \xi_2'$만 취하고 $\mathbb{E}[\xi_1 \xi_2'^\top] = 0$ (독립)을 이용하면:

$$\bar{T} = \bar{T}_1 \bar{T}_2, \qquad \Sigma_{\text{2nd}} = \mathbb{E}[\xi \xi^\top] \approx \Sigma_1 + \Sigma_2' = \Sigma_1 + \bar{\boldsymbol{\mathcal{T}}}_1 \Sigma_2 \bar{\boldsymbol{\mathcal{T}}}_1^\top$$

**② 4차 BCH 보정항(4th-Order Correction, Barfoot & Furgale 2014, Eq. 8.210–8.217)**:
$\mathbb{E}[\xi]$를 계산하면 홀수차 가우시안 모멘트는 모두 0이고 4차 항도 독립성에 의해 $\mathbb{E}[\xi_2'^\curlywedge \xi_1^\curlywedge \xi_1^\curlywedge \xi_2'] = 0$이 되어 **평균은 여전히 $\bar{T} = \bar{T}_1 \bar{T}_2$로 불편향(Unbiased)**이다!
이제 공분산 $\Sigma = \mathbb{E}[\xi \xi^\top]$에서 4차 모멘트 항(즉 $O(\Sigma^2)$)까지 모두 모으면, 홀수차 교차항은 사라지고 정확히 3종류의 비자명한 4차 항이 살아남는다!

$$\Sigma_{\text{4th}} \approx \Sigma_1 + \Sigma_2' + \underbrace{\frac{1}{12}\mathbb{E}\big[(\xi_1^\curlywedge)^2 \xi_2' \xi_2'^\top + \xi_2' \xi_2'^\top (\xi_1^{\curlywedge\top})^2\big]}_{\frac{1}{12}(\mathcal{A}_1 \Sigma_2' + \Sigma_2' \mathcal{A}_1^\top)} + \underbrace{\frac{1}{12}\mathbb{E}\big[(\xi_2'^\curlywedge)^2 \xi_1 \xi_1^\top + \xi_1 \xi_1^\top (\xi_2'^{\curlywedge\top})^2\big]}_{\frac{1}{12}(\mathcal{A}_2' \Sigma_1 + \Sigma_1 \mathcal{A}_2'^\top)} + \underbrace{\frac{1}{4}\mathbb{E}\big[\xi_1^\curlywedge \xi_2' \xi_2'^\top \xi_1^{\curlywedge\top}\big]}_{\frac{1}{4}\mathcal{B}}$$

독립성에 의해 $\mathbb{E}[\xi_1^\curlywedge \xi_2' \xi_2'^\top \xi_1^{\curlywedge\top}] = \mathbb{E}[\xi_1^\curlywedge \Sigma_2' \xi_1^{\curlywedge\top}]$이고, 임의의 $3\times 3$ 행렬 $A, B$에 대해 Barfoot의 이중 꺾쇠 연산자(Double-Bracket Operator)를 정의하면 모든 기댓값이 폐형식 행렬 식으로 환원된다!

$$\langle\langle A \rangle\rangle \triangleq -\mathrm{tr}(A)\mathbf{1} + A, \qquad \langle\langle A, B \rangle\rangle \triangleq \langle\langle A \rangle\rangle \langle\langle B \rangle\rangle + \langle\langle B A \rangle\rangle$$

($3\times 3$ 항등식 증명 핵심: $\mathbb{E}[u^\wedge M v^\wedge] = \cdots$에서 $(u^\wedge)^2 = u u^\top - (u^\top u)\mathbf{1} \implies \mathbb{E}[(u^\wedge)^2] = \Sigma_{uu} - \mathrm{tr}(\Sigma_{uu})\mathbf{1} = \langle\langle \Sigma_{uu} \rangle\rangle$!)
이를 $6\times 6$ 공분산 블록 $\Sigma_1 = \begin{bmatrix} \Sigma_{1,\rho\rho} & \Sigma_{1,\rho\phi} \\ \Sigma_{1,\rho\phi}^\top & \Sigma_{1,\phi\phi} \end{bmatrix}$에 적용하면 최종 **4차 자세 합성 공식**을 얻는다.

$$\Sigma_{\text{4th}} = \Sigma_1 + \Sigma_2' + \frac{1}{12}\big(\mathcal{A}_1 \Sigma_2' + \Sigma_2' \mathcal{A}_1^\top + \mathcal{A}_2' \Sigma_1 + \Sigma_1 \mathcal{A}_2'^\top\big) + \frac{1}{4}\mathcal{B}$$

여기서 각 보정 블록 행렬은 다음과 같다.

$$\mathcal{A}_1 = \begin{bmatrix} \langle\langle \Sigma_{1,\phi\phi} \rangle\rangle & \langle\langle \Sigma_{1,\rho\phi} + \Sigma_{1,\rho\phi}^\top \rangle\rangle \\ 0 & \langle\langle \Sigma_{1,\phi\phi} \rangle\rangle \end{bmatrix}, \qquad \mathcal{A}_2' = \begin{bmatrix} \langle\langle \Sigma_{2,\phi\phi}' \rangle\rangle & \langle\langle \Sigma_{2,\rho\phi}' + \Sigma_{2,\rho\phi}'^\top \rangle\rangle \\ 0 & \langle\langle \Sigma_{2,\phi\phi}' \rangle\rangle \end{bmatrix}$$

$$\mathcal{B} = \begin{bmatrix} \mathcal{B}_{\rho\rho} & \mathcal{B}_{\rho\phi} \\ \mathcal{B}_{\rho\phi}^\top & \mathcal{B}_{\phi\phi} \end{bmatrix}, \qquad \begin{aligned} \mathcal{B}_{\phi\phi} &= \langle\langle \Sigma_{1,\phi\phi}, \Sigma_{2,\phi\phi}' \rangle\rangle \\ \mathcal{B}_{\rho\phi} &= \langle\langle \Sigma_{1,\phi\phi}, \Sigma_{2,\rho\phi}'^\top \rangle\rangle + \langle\langle \Sigma_{1,\rho\phi}^\top, \Sigma_{2,\phi\phi}' \rangle\rangle \\ \mathcal{B}_{\rho\rho} &= \langle\langle \Sigma_{1,\phi\phi}, \Sigma_{2,\rho\rho}' \rangle\rangle + \langle\langle \Sigma_{1,\rho\phi}^\top, \Sigma_{2,\rho\phi}' \rangle\rangle + \langle\langle \Sigma_{1,\rho\phi}, \Sigma_{2,\rho\phi}'^\top \rangle\rangle + \langle\langle \Sigma_{1,\rho\rho}, \Sigma_{2,\phi\phi}' \rangle\rangle \end{aligned}$$

- **물리적 의미 및 극한 검증**: 만약 두 자세 모두 순수 평행이동 불확실성만 있다면($\Sigma_{1,\phi\phi} = \Sigma_{2,\phi\phi}' = 0$), $\mathcal{A}_1 = \mathcal{A}_2' = \mathcal{B} = 0$이 되어 4차 항이 **정확히 0**으로 소멸한다(유클리드 덧셈으로 환원). 반대로 회전 불확실성이 크면 2차 근사는 실제 공분산을 과소평가(과신, Overconfident)하지만, 4차 BCH 보정항($\frac{1}{4}\mathcal{B}$가 양의 팽창 기여!)이 회전-병진 비선형 결합으로 인한 공분산 부풀림을 정확히 복원해 낸다!

#### 3) 역자세(Inverse Pose) 및 상관된 자세(Correlated Poses) 연산 (2판 신설, Sec. 8.3.4–8.3.5)
- **역자세 $T^{-1}$의 분포**: $T = \exp(\xi^\wedge)\bar{T}$의 역행렬을 취하고 수반 스왑을 적용하면:

$$T^{-1} = \bar{T}^{-1}\exp(-\xi^\wedge) = \exp\!\big((-\bar{\boldsymbol{\mathcal{T}}}^{-1}\xi)^\wedge\big)\bar{T}^{-1}$$

따라서 역자세 역시 정확한 집중 가우시안이며 평균은 $\bar{T}^{-1}$, 공분산은 $\Sigma_{\text{inv}} = \bar{\boldsymbol{\mathcal{T}}}^{-1} \Sigma \bar{\boldsymbol{\mathcal{T}}}^{-\top}$이다.
- **상관된 두 자세의 합성($T = T_1 T_2$) 및 차분($T = T_1 T_2^{-1}$)**: 슬라이딩 윈도우나 SLAM에서는 두 자세의 오차가 교차 공분산 $\Sigma_{12} = \mathbb{E}[\xi_1 \xi_2^\top] \neq 0$으로 상관되어 있다. 2차 근사에서는 교차항이 그대로 살아난다.

$$\Sigma_{T_1 T_2} \approx \Sigma_1 + \bar{\boldsymbol{\mathcal{T}}}_1 \Sigma_2 \bar{\boldsymbol{\mathcal{T}}}_1^\top + \Sigma_{12}\bar{\boldsymbol{\mathcal{T}}}_1^\top + \bar{\boldsymbol{\mathcal{T}}}_1\Sigma_{12}^\top$$

차분 $T_1 T_2^{-1}$의 경우 $T_2^{-1}$의 섭동이 $-\bar{\boldsymbol{\mathcal{T}}}_2^{-1}\xi_2$이므로 $\bar{\boldsymbol{\mathcal{T}}}_{12} \triangleq \bar{\boldsymbol{\mathcal{T}}}_1\bar{\boldsymbol{\mathcal{T}}}_2^{-1}$에 대해 교차항에 **음수 부호**가 붙는다(공통 드리프트가 상쇄되어 상대 자세 공분산이 줄어드는 물리적 직관과 일치!). Barfoot 2판은 Isserlis 정리를 활용해 상관된 경우의 4차 평균 이동($\mathbb{E}[\frac{1}{2}\xi_1^\curlywedge\xi_2'] \neq 0$!)과 4차 공분산까지 닫힌 식으로 확장한다.

#### 4) 두(또는 $K$개) 불확실한 자세의 융합(Fusing Uncertain Poses, Sec. 8.3.6)
같은 로봇 자세에 대해 $K$개의 독립 추정치 $\{(\bar{T}_k, \Sigma_k)\}_{k=1}^K$가 주어졌을 때, 최대사후확률(MAP) 융합 추정치 $\hat{T}$는 음의 로그 우도 합을 최소화하는 $SE(3)$ 최적화 문제다.

$$J(T) = \frac{1}{2}\sum_{k=1}^K \ln(T\bar{T}_k^{-1})^{\vee\top} \Sigma_k^{-1} \ln(T\bar{T}_k^{-1})^\vee$$

현재 동작점 $T_{\text{op}}$에서 좌측 섭동 $T = \exp(\epsilon^\wedge)T_{\text{op}}$을 가하고 $\xi_{k,\text{op}} \triangleq \ln(T_{\text{op}}\bar{T}_k^{-1})^\vee$라 두면, 4.3절 좌측 BCH 1차 근사가 정확히 적용된다!

$$\ln(T\bar{T}_k^{-1})^\vee = \ln\!\big(\exp(\epsilon^\wedge)\exp(\xi_{k,\text{op}}^\wedge)\big)^\vee \approx \xi_{k,\text{op}} + \mathcal{J}(\xi_{k,\text{op}})^{-1}\epsilon$$

이를 $J(T)$에 대입해 $\epsilon$에 대해 최소화하는 가우스-뉴턴 방정식을 세우면:

$$\left(\sum_{k=1}^K \mathcal{J}(\xi_{k,\text{op}})^{-\top} \Sigma_k^{-1} \mathcal{J}(\xi_{k,\text{op}})^{-1}\right) \epsilon^* = -\sum_{k=1}^K \mathcal{J}(\xi_{k,\text{op}})^{-\top} \Sigma_k^{-1} \xi_{k,\text{op}}$$

업데이트 $T_{\text{op}} \leftarrow \exp(\epsilon^{*\wedge})T_{\text{op}}$를 반복해 수렴하면 최종 융합 평균 $\hat{T} = T_{\text{op}}$와 사후 공분산(라플라스 근사)을 얻는다.

$$\hat{\Sigma} = \left(\sum_{k=1}^K \mathcal{J}(\hat{\xi}_k)^{-\top} \Sigma_k^{-1} \mathcal{J}(\hat{\xi}_k)^{-1}\right)^{-1}$$

- **특수 경우 검증**: 만약 두 추정치의 평균이 아주 가까워 $\hat{\xi}_k \approx 0$이면 $\mathcal{J}(0)^{-1} = \mathbf{1}$이 되어 고전적 유클리드 정보 행렬 덧셈 $\hat{\Sigma}^{-1} = \sum_k \Sigma_k^{-1}$으로 완벽히 환원된다! 반면 두 평균이 크게 떨어져 있을수록 $\mathcal{J}(\hat{\xi}_k)^{-1}$이 매니폴드 곡률을 정확히 보정한다.

#### 5) 비선형 스테레오 카메라 모델을 통한 $SE(3)$ 불확실성 전파 (Sec. 8.3.7)
로봇 자세 $T = \exp(\xi^\wedge)\bar{T}$ ($\xi \sim \mathcal{N}(0, \Sigma)$)로 월드 랜드마크 $p$를 관측하는 비선형 스테레오 카메라 모델 $y = s(Tp)$의 출력 평균 $\mu_y$와 공분산 $\Sigma_{yy}$를 추정하는 2가지 대표 방법을 비교한다.
1. **1차 선형화 전파(Linearized / EKF 방식)**: $y \approx s(\bar{T}p) + S(\bar{T}p)(\bar{T}p)^\odot \xi$ (여기서 $S = \frac{\partial s}{\partial \rho} D^\top$는 Ch. 7.4.2 스테레오 야코비안).

$$\mu_y \approx s(\bar{T}p), \qquad \Sigma_{yy} \approx G \Sigma G^\top \quad \text{where } G = S(\bar{T}p)(\bar{T}p)^\odot$$

2. **$SE(3)$ 시그마포인트 변환(Sigmapoint / UKF on Lie Group)**: 접공간 $\mathbb{R}^6$에서 Cholesky 분해 $L L^\top = \Sigma$로 $2\times 6 + 1 = 13$개의 시그마포인트 $\{\xi_i\}$를 생성한 뒤, 이를 **지수 사상으로 $SE(3)$에 올려** 비선형 카메라 함수에 통과시킨다: $y_i = s(\exp(\xi_i^\wedge)\bar{T}p)$.
- **핵심 결론**: 회전 불확실성이 커져 랜드마크의 실제 픽셀 분포가 휘어질 때, 1차 선형화($G\Sigma G^\top$)는 평균 이동(Bias)과 비선형 굽힘을 놓쳐 일관성(Consistency)을 잃지만, **$SE(3)$ 시그마포인트 전파**는 몬테카를로 참값 분포의 평균과 공분산을 매우 정확하게 재현한다!

---

### 4.7 대칭성, 불변성, 등변성 및 불변 EKF (2판 신설, Sec. 8.4 & App. C.4)

Barfoot 2판의 가장 반가운 현대적 추가 내용 중 하나는 최근 10년간 로보틱스 상태추정 이론을 혁신한 **대칭성(Symmetry)**과 **불변 EKF(Invariant Extended Kalman Filter, IEKF; Barrau & Bonnabel 2017)**에 대한 엄밀한 연결이다.

#### 1) 군 작용(Group Action), 불변성(Invariance), 등변성(Equivariance)
리 군 $\mathcal{G}$의 원소 $g$가 상태 공간 $\mathcal{X}$에 작용하는 변환을 $g \cdot x$라 하자(예: 월드 좌표계의 원점과 방위각을 임의의 강체 변환 $X \in SE(3)$만큼 이동하는 대칭 변환).
- **불변성(Invariance)**: 입력이 대칭 변환을 받아도 함수 출력이 변하지 않음: $f(g \cdot x) = f(x)$.
  (예: 상대 거리 $\Vert r_1 - r_2 \Vert$, 또는 뒤에서 볼 좌/우불변 오차!)
- **등변성(Equivariance)**: 입력을 대칭 변환한 뒤 함수를 적용한 결과가, 함수를 먼저 적용하고 출력에 대칭 변환을 가한 것과 같음: $f(g \cdot x) = g \cdot f(x)$.
  (예: 관성계 기준을 바꿀 때 로봇 궤적 추정치도 똑같이 회전·이동해야 함 — 좌표계 선택에 무관한 물리 법칙!)

#### 2) 좌불변 오차(Left-Invariant Error) vs. 우불변 오차(Right-Invariant Error)
참 자세 $T \in SE(3)$와 추정 자세 $\bar{T} \in SE(3)$ 사이의 오차를 리 군 원소로 정의하는 두 가지 자연스러운 방법이 있다.

$$\eta_L \triangleq T^{-1}\bar{T} \quad (\text{또는 } \bar{T}^{-1}T, \; \text{좌불변 오차}), \qquad \eta_R \triangleq T\bar{T}^{-1} \quad (\text{우불변 오차})$$

- **왜 "좌불변 / 우불변"이라 부르는가?** 임의의 고정 변환 $X \in SE(3)$를 $T$와 $\bar{T}$에 곱해 보자.
  - 왼쪽에 $X$를 곱할 때: $(XT)^{-1}(X\bar{T}) = T^{-1}X^{-1}X\bar{T} = T^{-1}\bar{T} = \eta_L$ (**좌곱 불변**!).
  - 오른쪽에 $X$를 곱할 때: $(TX)(\bar{T}X)^{-1} = T X X^{-1}\bar{T}^{-1} = T\bar{T}^{-1} = \eta_R$ (**우곱 불변**!).
- **매우 중요한 혼동 방지 (Barfoot App. C.4.4 강조!)**:
  - **좌불변 오차 $\eta_L = \bar{T}^{-1}T = \exp(\xi_R^\wedge)$**는 **$T = \bar{T}\exp(\xi_R^\wedge)$ (우측 섭동!)**에 대응한다!
  - **우불변 오차 $\eta_R = T\bar{T}^{-1} = \exp(\xi_L^\wedge)$**는 **$T = \exp(\xi_L^\wedge)\bar{T}$ (좌측 섭동!)**에 대응한다!

#### 3) Group-Affine 기구학과 불변 EKF(IEKF)의 상태 무관 야코비안 증명
표준 EKF의 고질적 약점은 비선형 시스템의 선형화 야코비안 $F_k(\hat{x}_k), G_k(\hat{x}_k)$가 **현재 상태 추정치 $\hat{x}_k$에 의존**한다는 점이다. 초기 오차가 크면 잘못된 동작점에서 선형화되어 가짜 정보(Spurious Information)가 유입되고 필터가 발산하거나 불일치(Inconsistent)해진다.

그러나 Barrau & Bonnabel (2017)은 기구학 $\dot{T} = f_u(T)$가 **Group-Affine 조건**을 만족하면 놀라운 기적이 일어남을 증명했다.

$$f_u(T_1 T_2) = f_u(T_1) T_2 + T_1 f_u(T_2) - T_1 f_u(\mathbf{1}) T_2 \qquad \forall T_1, T_2 \in \mathcal{G}$$

실제로 우리의 자세 기구학 $\dot{T} = \varpi^\wedge T$는 $f_\varpi(T_1 T_2) = \varpi^\wedge T_1 T_2 = (\varpi^\wedge T_1)T_2 + T_1(\varpi^\wedge T_2) - T_1 \varpi^\wedge T_2$로 Group-Affine 조건을 **정확히 만족**한다! (관성 항법의 확장 자세군 $SE_2(3)$ 기구학 역시 마찬가지다!) 이때 오차 $\eta_L$ 또는 $\eta_R$의 미분방정식은 오직 오차 $\eta$와 입력 $\varpi$만의 함수가 되며, **참 상태 $T$나 추정 상태 $\bar{T}$가 완벽히 소거(State-Independent Error Dynamics / Log-Linear Property)**된다!

Barfoot Appendix C.4는 $SE(3)$ 점군 추적 EKF(운동 모델 $T_k = \Xi_k T_{k-1}$, 관측 모델 $y_k = T_k p + n_k$)를 대수적 치환만으로 **좌불변 EKF(Left-Invariant EKF)**로 변환하는 과정을 다음처럼 명쾌히 증명한다.

1. **예측 단계 변환**: 기존 좌측 섭동 EKF의 공분산 예측은 $\check{P}_k = F_{k-1}\hat{P}_{k-1}F_{k-1}^\top + Q_k$이며, 여기서 $F_{k-1} = \mathrm{Ad}(\Xi_k) = \check{\boldsymbol{\mathcal{T}}}_k \hat{\boldsymbol{\mathcal{T}}}_{k-1}^{-1}$이다. 양변의 좌우에 $\check{\boldsymbol{\mathcal{T}}}_k^{-1}$과 $\check{\boldsymbol{\mathcal{T}}}_k^{-\top}$을 곱하자(즉 공분산을 이동 프레임에서 정지 프레임 / 우측 섭동 좌표로 변환: $\check{P}'_k \triangleq \check{\boldsymbol{\mathcal{T}}}_k^{-1}\check{P}_k\check{\boldsymbol{\mathcal{T}}}_k^{-\top}$).

$$\check{P}'_k = \underbrace{\mathbf{1}}_{F'_{k-1}} \hat{P}'_{k-1} \underbrace{\mathbf{1}^\top}_{F'_{k-1}{}^\top} + \underbrace{\check{\boldsymbol{\mathcal{T}}}_k^{-1} Q_k \check{\boldsymbol{\mathcal{T}}}_k^{-\top}}_{Q'_k}$$

예측 야코비안이 정확히 **항등행렬 $F'_{k-1} = \mathbf{1}$ (상태 무관 상수!)**이 된다!

2. **보정 단계 변환**: 기존 관측 야코비안은 $G_k = (\check{T}_k p)^\odot$으로 상태 $\check{T}_k$에 의존했다. 그러나 4.4절에서 증명한 항등식 $(\check{T}_k p)^\odot = \check{T}_k p^\odot \check{\boldsymbol{\mathcal{T}}}_k^{-1}$을 칼만 이득 $K_k = \check{P}_k G_k^\top (G_k \check{P}_k G_k^\top + R_k)^{-1}$에 대입해 정리하면:

$$K_k = \check{\boldsymbol{\mathcal{T}}}_k \underbrace{\check{P}'_k p^{\odot\top}\!\left(p^\odot \check{P}'_k p^{\odot\top} + \check{T}_k^{-1} R_k \check{T}_k^{-\top}\right)^{-1}}_{K'_k} \check{T}_k^{-1}$$

이를 평균 업데이트 $\hat{T}_k = \exp\!\big((K_k(y_k - \check{y}_k))^\wedge\big)\check{T}_k$에 대입하고 수반 스왑 항등식 $\exp((\check{\boldsymbol{\mathcal{T}}}_k v)^\wedge)\check{T}_k = \check{T}_k\exp(v^\wedge)$를 적용하면:

$$\hat{T}_k = \check{T}_k \exp\!\Big(\big(K'_k \underbrace{\check{T}_k^{-1}(y_k - \check{y}_k)}_{\text{좌불변 혁신(Left-Invariant Innovation)}}\big)^\wedge\Big), \qquad \hat{P}'_k = \big(\mathbf{1} - K'_k \underbrace{p^\odot}_{G'_k}\big)\check{P}'_k$$

- **놀라운 결과**: 좌불변 혁신 $\check{T}_k^{-1}(y_k - \check{y}_k) = \check{T}_k^{-1} y_k - p$를 사용하면 예측 야코비안 **$F'_{k-1} = \mathbf{1}$**과 관측 야코비안 **$G'_k = p^\odot$**가 모두 **현재 상태 추정치 $\check{T}_k$에 전혀 의존하지 않는 상수 행렬**이 된다! 따라서 선형 칼만 필터와 동일한 국소 점근 안정성(Local Asymptotic Stability)과 올바른 관측성 부분공간(Observability Subspace — 예: SLAM에서 월드 Yaw가 가짜로 관측되지 않음!)이 이론적으로 보장된다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. [$SE(3)$ 지수 사상에서 왜 평행이동 블록이 $\rho$가 아니라 $\mathcal{J}(\phi)\rho$인가?]**
> - *생각해볼 점*: $\xi = [\rho^\top, \phi^\top]^\top \in \mathbb{R}^6$에 대해 $\exp(\xi^\wedge) = \begin{bmatrix} \exp(\phi^\wedge) & \mathcal{J}(\phi)\rho \\ 0^\top & 1 \end{bmatrix}$이다. 만약 $\rho = [1, 0, 0]^\top$이고 $\phi = [0, 0, \pi]^\top$ ($z$축 주위 $180^\circ$ 회전)이라면 $r = \mathcal{J}(\phi)\rho$의 정확한 값을 손으로 계산해 보고, 로봇이 어떤 궤적을 그렸기에 그 위치에 도달했는지 기하학적으로 설명해 보라.
> - *핵심 힌트 및 해설*: $a = [0, 0, 1]^\top, \phi = \pi$이므로 $\frac{\sin\pi}{\pi} = 0$, $\frac{1 - \cos\pi}{\pi} = \frac{2}{\pi}$이다. 따라서 $\mathcal{J}(\phi) = a a^\top + \frac{2}{\pi} a^\wedge = \begin{bmatrix} 0 & -2/\pi & 0 \\ 2/\pi & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$이 되고, $r = \mathcal{J}(\phi)\rho = [0, 2/\pi, 0]^\top$이다! 물리적으로 로봇이 $1$초 동안 일정한 전진 선속도 $v_x = 1\,\text{m/s}$와 일정한 회전 각속도 $\omega_z = \pi\,\text{rad/s}$로 달렸으므로, 로봇은 반지름 $R = v_x / \omega_z = 1/\pi$인 **반원(Semicircle)**을 그리며 주행했고, 반원의 지름 끝점인 $(0, 2R, 0) = (0, 2/\pi, 0)$에 정확히 도착한 것이다! 만약 $\phi = 2\pi$라면 한 바퀴 원을 돌아 원점 $r = [0, 0, 0]^\top$로 복귀한다($\mathcal{J}(2\pi)\rho = 0$!).

> **고민 2. [BCH 선형 근사에서 $\mathcal{J}(\xi)^{-1}$을 무시하고 $\mathbf{1}$로 근사하면 언제 망가지는가?]**
> - *생각해볼 점*: Pose-Graph SLAM이나 두 자세 융합(Sec. 8.3.6)에서 많은 입문 구현들이 $\ln(\exp(\epsilon^\wedge)\exp(\xi^\wedge))^\vee \approx \xi + \epsilon$으로 $\mathcal{J}(\xi)^{-1}$을 생략하곤 한다. 이 근사가 용인되는 경우와 치명적으로 수렴을 깨뜨리는 경우는 언제인가?
> - *핵심 힌트 및 해설*: $\mathcal{J}(\xi)^{-1} = \mathbf{1} - \frac{1}{2}\xi^\curlywedge + \frac{1}{12}(\xi^\curlywedge)^2 - \cdots$이므로 오차 $\xi$가 아주 작을 때(수렴 지점 근처, $\Vert\phi\Vert \ll 1\,\text{rad}$)는 $\mathcal{J}(\xi)^{-1} \approx \mathbf{1}$이 되어 생략해도 큰 문제가 없다. 그러나 **초기 추정치가 크게 틀어져 있거나(큰 루프 클로저 오차, $\Vert\phi\Vert \sim 60^\circ\text{--}150^\circ$)**, **공분산/헤시안 정밀도가 중요한 자세 융합**에서는 $\mathcal{J}(\xi)^{-1}$을 생략하면 야코비안 방향이 틀어져 가우스-뉴턴이 발산하거나 잘못된 사후 공분산을 뱉어낸다. 특히 $\phi \to \pi$에 가까워지면 $\frac{\phi}{2}\cot\frac{\phi}{2} \to 0$이 되어 항등행렬 $\mathbf{1}$과 완전히 다른 행렬이 된다.

> **고민 3. [Barfoot 표기 $\xi = [\rho^\top, \phi^\top]^\top$ vs. Lynch & Park 표기 $\mathcal{S} = [\omega^\top, v^\top]^\top$ 변환 검산]**
> - *생각해볼 점*: Barfoot의 $\mathrm{Ad}(T) = \begin{bmatrix} C & r^\wedge C \\ 0 & C \end{bmatrix}$는 블록 **상삼각** 행렬이고, Lynch & Park의 $[\mathrm{Ad}_T] = \begin{bmatrix} R & 0 \\ [p]R & R \end{bmatrix}$는 블록 **하삼각** 행렬이다. 치환 행렬(Permutation Matrix) $P = \begin{bmatrix} 0 & \mathbf{1} \\ \mathbf{1} & 0 \end{bmatrix}$을 이용해 두 수반 행렬이 완전히 동치임을 검증하라.
> - *핵심 힌트 및 해설*: $\mathcal{S} = P \xi$이고 $P^{-1} = P^\top = P$이므로, $\mathcal{S}$ 좌표계에서의 수반 행렬은 $P\,\mathrm{Ad}(T)\,P^\top = \begin{bmatrix} 0 & \mathbf{1} \\ \mathbf{1} & 0 \end{bmatrix}\begin{bmatrix} C & r^\wedge C \\ 0 & C \end{bmatrix}\begin{bmatrix} 0 & \mathbf{1} \\ \mathbf{1} & 0 \end{bmatrix} = \begin{bmatrix} C & 0 \\ r^\wedge C & C \end{bmatrix}$로 정확히 일치한다! 라이브러리를 섞어 쓸 때(예: Eigen/Sophus/Manif/GTSAM/Pinocchio) 6차원 벡터의 병진-회전 순서가 라이브러리마다 다르므로 공분산 $\Sigma$와 수반 행렬 $\mathrm{Ad}(T)$의 블록 배치를 반드시 최우선으로 확인해야 한다.

> **고민 4. [바나나 분포와 4차 BCH 자세 합성이 EKF의 과신(Overconfidence)을 어떻게 해결하는가?]**
> - *생각해볼 점*: 두 불확실한 자세 $T_1, T_2$를 합성할 때 2차 근사 $\Sigma_{\text{2nd}} = \Sigma_1 + \bar{\boldsymbol{\mathcal{T}}}_1\Sigma_2\bar{\boldsymbol{\mathcal{T}}}_1^\top$은 $\Sigma_1$과 $\Sigma_2$가 모두 회전 불확실성을 갖더라도 두 불확실성의 곱(4차 항)을 무시한다. $T_1$이 순수 회전 불확실성 $\Sigma_{1,\phi\phi} = \sigma_\phi^2\mathbf{1}$만 갖고, $T_2$가 순수 병진 불확실성 $\Sigma_{2,\rho\rho}' = \sigma_\rho^2\mathbf{1}$만 가질 때(평균 $\bar{T}_1 = \mathbf{1}$), 4차 보정 공식의 병진 블록 $\Delta\Sigma_{\rho\rho} = \frac{1}{12}(\mathcal{A}_1\Sigma_2' + \Sigma_2'\mathcal{A}_1^\top) + \frac{1}{4}\mathcal{B}_{\rho\rho}$가 **양정치(Positive Definite)**임을 직접 계산해 보라.
> - *핵심 힌트 및 해설*: $\langle\langle \sigma_\phi^2\mathbf{1} \rangle\rangle = -\mathrm{tr}(\sigma_\phi^2\mathbf{1})\mathbf{1} + \sigma_\phi^2\mathbf{1} = -2\sigma_\phi^2\mathbf{1}$이다.
>   - 첫 번째 항: $\frac{1}{12}(\mathcal{A}_1\Sigma_2' + \Sigma_2'\mathcal{A}_1^\top)_{\rho\rho} = \frac{1}{12}(-2\sigma_\phi^2\sigma_\rho^2\mathbf{1} - 2\sigma_\phi^2\sigma_\rho^2\mathbf{1}) = -\frac{1}{3}\sigma_\phi^2\sigma_\rho^2\mathbf{1}$.
>   - 두 번째 항: $\frac{1}{4}\mathcal{B}_{\rho\rho} = \frac{1}{4}\langle\langle \sigma_\phi^2\mathbf{1}, \sigma_\rho^2\mathbf{1} \rangle\rangle = \frac{1}{4}\big((-2\sigma_\phi^2\mathbf{1})(-2\sigma_\rho^2\mathbf{1}) + (-2\sigma_\phi^2\sigma_\rho^2\mathbf{1})\big) = \frac{1}{4}(4 - 2)\sigma_\phi^2\sigma_\rho^2\mathbf{1} = +\frac{1}{2}\sigma_\phi^2\sigma_\rho^2\mathbf{1}$.
>   - 합계: $\Delta\Sigma_{\rho\rho} = \left(-\frac{1}{3} + \frac{1}{2}\right)\sigma_\phi^2\sigma_\rho^2\mathbf{1} = +\frac{1}{6}\sigma_\phi^2\sigma_\rho^2\mathbf{1} \succ 0$! 즉 2차 근사만 쓰면 회전-병진 비선형 결합으로 인해 실제로 커진 위치 불확실성을 과소평가(과신)하게 되며, 4차 BCH 보정항이 정확히 이 누락된 양의 분산을 복구해 준다.

> **고민 5. [좌측 섭동 vs. 우측 섭동: 언제 어떤 섭동을 선택해야 하는가?]**
> - *생각해볼 점*: Barfoot은 책 대부분에서 좌측 섭동 $T = \exp(\xi_L^\wedge)\bar{T}$을 쓰지만, Appendix C.4의 좌불변 EKF에서는 우측 섭동 $T = \bar{T}\exp(\xi_R^\wedge)$이 더 직접적이라고 말한다. 두 섭동 사이의 정확한 변환 관계는 무엇이며, 관측 모델의 대칭성에 따라 왜 선택이 달라지는가?
> - *핵심 힌트 및 해설*: 수반 스왑 항등식에 의해 $\exp(\xi_L^\wedge)\bar{T} = \bar{T}\exp((\bar{\boldsymbol{\mathcal{T}}}^{-1}\xi_L)^\wedge)$이므로 정확히 **$\xi_R = \bar{\boldsymbol{\mathcal{T}}}^{-1}\xi_L$**, 즉 공분산은 $\Sigma_R = \bar{\boldsymbol{\mathcal{T}}}^{-1}\Sigma_L\bar{\boldsymbol{\mathcal{T}}}^{-\top}$ 관계로 1대1 변환된다(두 표현의 확률분포 자체는 완벽히 동일하다!). 그러나 **필터링에서 관측 모델의 대칭성과 오차 정의를 일치**시켜야 야코비안이 상태에 무관해진다. 예를 들어 $y = T p$ (좌불변 관측: $T$ 왼쪽에 작용하지 않고 랜드마크 $p$가 오른쪽에 곱해짐)에는 **좌불변 오차($\eta_L = \bar{T}^{-1}T$, 즉 우측 섭동)**를 매칭해야 $G'_k = p^\odot$가 상수가 된다. 반대로 GPS처럼 관성계 위치를 직접 재는 우불변 관측에는 **우불변 오차($\eta_R = T\bar{T}^{-1}$, 즉 좌측 섭동)**가 자연스럽다.

> **고민 6. [리 군 집중 가우시안 $T = \exp(\xi^\wedge)\bar{T}$의 한계 — 언제 가정이 깨지는가?]**
> - *생각해볼 점*: Barfoot의 집중 가우시안 모델은 $SO(3)/SE(3)$ 위에서 매우 강력하지만 만능은 아니다. 이 근사가 무너지는 대표적인 물리적 상황 2가지를 들고, 그때 어떤 대안(예: 다봉 분포, 구면 조화 함수, 파티클 필터, GVI)이 필요한지 생각해 보라.
> - *핵심 힌트 및 해설*:
>   1. **극단적으로 큰 회전 불확실성 ($\sigma_\phi \gtrsim 1\,\text{rad}$)**: 접공간의 가우시안 꼬리가 $\Vert\phi\Vert > \pi$ 영역으로 크게 넘어가면 지수 사상이 $SO(3)$ 매니폴드 뒤쪽에서 자기 자신과 **겹침(Wrap-Around / Folding)**을 일으켜 정규화 상수 $\eta$가 깨지고 분포가 구면 전체에 퍼진다(이 경우 비가우시안 Bingham/von Mises-Fisher 분포나 $SO(3)$ 조화해석, 파티클 필터가 필요하다).
>   2. **다봉(Multimodal) 분포 / 글로벌 위치추정(Global Localization)**: 로봇이 대칭적인 복도에서 두 곳 중 어디인지 모르는 상황에서는 단일 평균 $\bar{T}$ 주위의 집중 가우시안으로 두 모드를 표현할 수 없으므로, 가우시안 혼합(GMM on $SE(3)$)이나 파티클 필터가 필요하다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 9 자세 추정 및 관성 항법 (Pose Estimation & Inertial Navigation — 2판 대폭 확장)**:
  - 점군 정합(Wahba / SVD), 점군 추적 EKF 및 Batch MAP, Pose-Graph Relaxation이 모두 Ch. 8의 $(\cdot)^\odot$, $\mathcal{J}(\xi)^{-1}$, 가우스-뉴턴 업데이트로 구현된다.
  - 2판에 신설된 **Ch. 9.4 관성 항법(Inertial Navigation)**은 자세 $C$, 속도 $v$, 위치 $r$을 하나의 $5\times 5$ **확장 자세 행렬 리 군 $SE_2(3)$**로 묶어 IMU 사전적분(Pre-integration)과 IEKF를 Ch. 8의 도구만으로 일관되게 전개한다!
- **Ch. 10 Bundle Adjustment & SLAM**: 카메라 재투영 오차를 $SE(3)$ 좌측 섭동과 $(\cdot)^\odot$로 선형화하고, Schur 보완(Schur Complement)으로 희소(Sparse) 가우스-뉴턴 시스템을 풀어낸다.
- **Ch. 11 연속시간 추정 (STEAM — 2판 전면 개정)**: 4.5절의 선형화 섭동 기구학 $\dot{\delta\xi} = \bar{\varpi}^\curlywedge \delta\xi + \delta\varpi$과 White-Noise-on-Acceleration(WNOA) 확률미분방정식을 결합해, 스캐닝 LiDAR·롤링 셔터 카메라처럼 비동기 센서 데이터를 연속시간 $SE(3)$ 궤적 위에서 정확히 보간·추정한다.
- **최신 LIO/SLAM 및 제어 논문 (`paper-2022-xu-fast-lio2`)**:
  - FAST-LIO2의 **Iterated Kalman Filter on Manifolds (IKFoM)**는 본 장의 $\boxplus / \boxminus$ 매니폴드 연산($\exp, \ln$)과 $\mathcal{J}^{-1}$ 공분산 리셋(Covariance Reset)을 직접 구현한 대표 사례다.
  - 현대 사족보행/휴머노이드 상태추정기(Hartley et al. 2020 Contact-Aided Invariant EKF 등)는 Ch. 8.4와 App. C.4의 **$SE_2(3)$ 우불변 EKF**를 채택하여 다리 접촉 관측과 IMU를 일관성 있게 융합한다.

## 7. 핵심 정리 체크리스트
- [ ] $SO(3), SE(3)$의 군 공리와 리 대수 $\mathfrak{so}(3), \mathfrak{se}(3)$, 그리고 Barfoot의 $\xi = [\rho^\top, \phi^\top]^\top$ 순서와 Lynch & Park의 $[\omega^\top, v^\top]^\top$ 순서를 정확히 구분해 변환할 수 있다.
- [ ] $(a^\wedge)^3 = -a^\wedge$로부터 $SO(3)$ 지수 사상, 좌측 야코비안 $\mathcal{J}(\phi)$ 및 역행렬 $\mathcal{J}(\phi)^{-1}$, 그리고 $SE(3)$ 지수 사상 $T = \begin{bmatrix} C & \mathcal{J}(\phi)\rho \\ 0^\top & 1 \end{bmatrix}$을 단계별로 유도할 수 있다.
- [ ] $6\times 6$ 수반 행렬 $\boldsymbol{\mathcal{T}} = \mathrm{Ad}(T)$, $\xi^\curlywedge = \mathrm{ad}(\xi)$, 스왑 항등식 $T\exp(\xi^\wedge) = \exp((\boldsymbol{\mathcal{T}}\xi)^\wedge)T$를 유도하고 자유롭게 적용할 수 있다.
- [ ] BCH 공식으로부터 좌측/우측 선형 근사 $\ln(\exp(\delta\xi^\wedge)\exp(\xi^\wedge))^\vee \approx \xi + \mathcal{J}(\xi)^{-1}\delta\xi$를 도출하고, 왜 $\mathcal{J}(\xi)^{-1}$이 최적화·융합·기구학에 반복 등장하는지 설명할 수 있다.
- [ ] 동차점 연산자 $(\cdot)^\odot$로 $SE(3)$ 가우스-뉴턴 최적화를 정식화하고, 리만 다양체 최적화(리만 계량·그래디언트·리트랙션)와의 대응 관계를 설명할 수 있다.
- [ ] 선형화 섭동 기구학 $\dot{\delta\xi} = \bar{\varpi}^\curlywedge \delta\xi + \delta\varpi$과 그 해(상태 천이 행렬 $\boldsymbol{\mathcal{T}}(t, s)$)를 유도할 수 있다.
- [ ] $SE(3)$ 집중 가우시안이 바나나 분포를 만드는 이유와, 두 자세 합성의 2차 공식 및 4차 BCH 보정항($\mathcal{A}_1, \mathcal{A}_2', \mathcal{B}$), 역자세/상관자세/자세융합 공식을 전개할 수 있다.
- [ ] 좌불변 오차(우측 섭동)와 우불변 오차(좌측 섭동)의 차이를 구분하고, Group-Affine 기구학과 좌불변 혁신을 통해 IEKF의 야코비안이 상수($F'_{k-1} = \mathbf{1}, G'_k = p^\odot$)가 됨을 증명할 수 있다.
