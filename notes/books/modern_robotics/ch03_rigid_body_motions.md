---
id: "book-modern-robotics-ch03"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 3"
title: "Ch. 3 강체 운동 (Rigid-Body Motions: SO(3) · SE(3) · Twist · Wrench)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "estimation"]
platform: ["general", "manipulator", "uav", "mobile"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["SO(3)", "SE(3)", "Rodrigues Formula", "Matrix Exponential", "Matrix Logarithm", "Twist", "Screw Axis", "Adjoint Map", "Wrench"]
summary: "3차원 강체의 자세·운동·속도·힘을 리 군 SO(3)·SE(3), 리 대수 so(3)·se(3), 로드리게스 행렬 지수/로그, 스크류 트위스트, 수반 사상(Adjoint Map), 렌치(Wrench)의 통일된 기하학적 체계로 완벽히 유도하는 교재의 핵심 기반 장."
relations:
  - target: "book-modern-robotics-ch02"
    type: "builds_on"
    label: "강체 형상공간 표현"
---

## 1. 챕터 핵심 요약
> Ch. 2에서 확인했듯 3차원 강체의 형상 공간은 휘어진 6차원 비유클리드 매니폴드이므로, 표현 특이점을 없애고 선형대수로 조작하기 위해 $3\times 3$ 회전행렬군 **$SO(3)$**와 $4\times 4$ 동차 변환 행렬군 **$SE(3)$**이라는 암시적 행렬 리 군(Matrix Lie Group) 표현을 도입한다. 본 장은 강체의 회전과 병진 속도를 하나의 6차원 **트위스트(Twist)** $\mathcal{V} \in \mathbb{R}^6$ (리 대수 $\mathfrak{se}(3)$)로 통합하고, Chasles–Mozzi 정리에 기반한 **행렬 지수($\exp$)**(Rodrigues 공식 확장)와 **행렬 로그($\log$)**를 유도하여 모든 유한 강체 변위를 단일 스크류 운동으로 통합 기술한다. 마지막으로 좌표계 간 속도 변환을 담당하는 **수반 사상(Adjoint Map)** $[\text{Ad}_T]$와 일률 불변성($\mathcal{V}^\top\mathcal{F}$ 보존)으로부터 6차원 **렌치(Wrench)** $\mathcal{F} = (m, f)$의 변환 법칙을 도출하며, 이는 Ch. 4~13 전 권의 수학적 언어 그 자체가 된다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 3 리 군 SO(3)/SE(3), 리 대수, 수반 사상, 렌치 쌍대성 구조도">
    <defs>
      <marker id="arrow-ch3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
    </defs>

    <!-- Left Column: Lie Algebra (Tangent Space) -->
    <rect x="20" y="20" width="250" height="125" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="145" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#1e40af">리 대수 (Lie Algebra · 접공간)</text>
    <text x="145" y="65" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1d4ed8">so(3) : [ω̂]θ  (3×3 반대칭)</text>
    <text x="145" y="85" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1d4ed8">se(3) : [S]θ = [[ω] v; 0 0]θ</text>
    <text x="145" y="106" text-anchor="middle" font-size="10.5" fill="#334155">벡터 공간 (선형 연산 · 속도/스크류)</text>
    <text x="145" y="124" text-anchor="middle" font-size="10" fill="#64748b">V = (ω, v) = Sθ̇ ∈ ℝ⁶</text>

    <!-- Middle Arrows: exp and log -->
    <path d="M 272 58 L 368 58" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arrow-blue)"/>
    <text x="320" y="48" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">exp (적분)</text>
    <text x="320" y="73" text-anchor="middle" font-size="9.5" fill="#475569">Rodrigues / G(θ)</text>

    <path d="M 368 106 L 272 106" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arrow-blue)"/>
    <text x="320" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">log (역사상)</text>
    <text x="320" y="122" text-anchor="middle" font-size="9.5" fill="#475569">tr(R), G⁻¹(θ)</text>

    <!-- Right Column: Lie Group (Manifold) -->
    <rect x="372" y="20" width="250" height="125" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="497" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">리 군 (Lie Group · 곡면 매니폴드)</text>
    <text x="497" y="65" text-anchor="middle" font-size="11.5" font-weight="600" fill="#047857">SO(3) : RᵀR = I, det R = +1</text>
    <text x="497" y="85" text-anchor="middle" font-size="11.5" font-weight="600" fill="#047857">SE(3) : T = [R p; 0 1]</text>
    <text x="497" y="106" text-anchor="middle" font-size="10.5" fill="#334155">무특이점 암시적 강체 형상 표현</text>
    <text x="497" y="124" text-anchor="middle" font-size="10" fill="#64748b">3용도: 표현 · 좌표변환 · 변위연산</text>

    <!-- Far Right: Differentiation Box -->
    <rect x="655" y="20" width="205" height="125" rx="10" fill="#faf5ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="757" y="44" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">시간 미분과 트위스트</text>
    <text x="757" y="68" text-anchor="middle" font-size="11" fill="#6d28d9">공간 (Space): Ṫ T⁻¹ = [V_s]</text>
    <text x="757" y="88" text-anchor="middle" font-size="11" fill="#6d28d9">물체 (Body): T⁻¹ Ṫ = [V_b]</text>
    <text x="757" y="110" text-anchor="middle" font-size="10" fill="#334155">v_s = ṗ − ω_s × p</text>
    <text x="757" y="128" text-anchor="middle" font-size="10" fill="#334155">v_b = Rᵀ ṗ</text>

    <line x1="622" y1="82" x2="651" y2="82" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch3)"/>

    <!-- Lower Section: Adjoint & Duality -->
    <line x1="20" y1="168" x2="860" y2="168" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,4"/>

    <!-- Twist Frame Change -->
    <rect x="20" y="190" width="270" height="125" rx="10" fill="#ecfeff" stroke="#0891b2" stroke-width="2"/>
    <text x="155" y="214" text-anchor="middle" font-size="12.5" font-weight="700" fill="#155e75">트위스트 좌표 변환 (Adjoint)</text>
    <text x="155" y="238" text-anchor="middle" font-size="11.5" font-weight="600" fill="#0e7490">V_s = [Ad_Tsb] V_b</text>
    <text x="155" y="260" text-anchor="middle" font-size="11" fill="#334155">[V_s] = T [V_b] T⁻¹</text>
    <text x="155" y="282" text-anchor="middle" font-size="10.5" fill="#475569">[Ad_T] = [ R    0 ; [p]R  R ] ∈ ℝ⁶ˣ⁶</text>
    <text x="155" y="300" text-anchor="middle" font-size="10" fill="#64748b">S_a = [Ad_Tab] S_b</text>

    <!-- Power Invariance Center Bridge -->
    <rect x="330" y="212" width="220" height="82" rx="10" fill="#fefce8" stroke="#ca8a04" stroke-width="2"/>
    <text x="440" y="236" text-anchor="middle" font-size="12" font-weight="700" fill="#854d0e">가상 일률 불변성 (Duality)</text>
    <text x="440" y="258" text-anchor="middle" font-size="12" font-weight="700" fill="#a16207">P = V_bᵀ F_b = V_aᵀ F_a</text>
    <text x="440" y="279" text-anchor="middle" font-size="10" fill="#713f12">좌표계 선택과 무관한 물리적 일률</text>

    <line x1="290" y1="253" x2="326" y2="253" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-amber)"/>
    <line x1="550" y1="253" x2="586" y2="253" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-amber)"/>

    <!-- Wrench Frame Change -->
    <rect x="590" y="190" width="270" height="125" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="725" y="214" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">렌치 좌표 변환 (Co-Adjoint)</text>
    <text x="725" y="238" text-anchor="middle" font-size="11.5" font-weight="600" fill="#c2410c">F_b = [Ad_Tab]ᵀ F_a</text>
    <text x="725" y="260" text-anchor="middle" font-size="11" fill="#334155">F = (m, f) ∈ ℝ⁶,  m = r × f</text>
    <text x="725" y="282" text-anchor="middle" font-size="10.5" fill="#475569">f_b = Rᵀ f_a</text>
    <text x="725" y="300" text-anchor="middle" font-size="10" fill="#64748b">m_b = Rᵀ(m_a − p × f_a)</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 3 강체 운동의 기하학적 아키텍처: 리 대수(속도) ↔ 리 군(형상)의 exp/log 사상, Adjoint 변환, 일률 불변성 기반 Wrench 쌍대성</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 교재의 결정적 규약: 자유 벡터와 "정지 관성 프레임"
수식 전개에 앞서 Lynch & Park이 특별히 강조하는 두 가지 규약을 정확히 짚어야 한다.
1. **자유 벡터(Free Vector) vs 좌표 표현(Coordinates)**: 물리 공간에 존재하는 화살표(속도, 힘 등) 자체는 좌표계와 무관한 기하 객체($\text{v}$)이며, 특정 오른손 기준 좌표계 `{a}`를 택해야 비로소 열벡터 $v_a \in \mathbb{R}^3$로 표현된다.
2. **모든 기준 프레임은 정지 관성 프레임(Stationary Inertial Frame)이다**: 고정 공간 프레임 `{s}`뿐만 아니라, **"물체 프레임(Body Frame) `{b}`" 역시 움직이는 비관성 좌표계가 아니라, 현재 시각 $t$에 강체와 순간적으로 일치해 있는 정지 관성 프레임**을 의미한다. 따라서 $\omega_b$는 회전하는 관찰자 기준 상대 각속도가 아니라, 강체의 절대 각속도를 현재 `{b}` 축 성분으로 분해해 쓴 값이다.

### 주요 기호 및 공간 정의 요약표

| 기호 | 의미 및 공간 | 차원 / 구속 | 비고 |
| :--- | :--- | :--- | :--- |
| $R \in SO(3)$ | 3차원 회전행렬 (특수직교군) | $\mathbb{R}^{3\times 3}$, $R^\top R=I$, $\det R = +1$ | 9변수 − 6구속 = 3 DoF |
| $[\omega] \in \mathfrak{so}(3)$ | $\omega \in \mathbb{R}^3$의 반대칭 행렬 | $\mathbb{R}^{3\times 3}$, $[\omega]^\top = -[\omega]$ | 외적 연산자: $[\omega]x = \omega \times x$ |
| $\hat{\omega}\theta \in \mathbb{R}^3$ | 회전의 지수 좌표 (Exponential Coordinates) | $\Vert\hat{\omega}\Vert = 1$, $\theta \in [0,\pi]$ | 축-각 표현의 곱, $\log R = [\hat{\omega}]\theta$ |
| $T \in SE(3)$ | 동차 변환 행렬 (특수유클리드군) | $\mathbb{R}^{4\times 4}$, $T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}$ | 16변수 − 10구속 = 6 DoF |
| $\mathcal{V} = (\omega, v) \in \mathbb{R}^6$ | 공간 속도 / 트위스트 (Twist) | $\omega \in \mathbb{R}^3$, $v \in \mathbb{R}^3$ | $[\mathcal{V}] = \begin{bmatrix} [\omega] & v \\ 0 & 0 \end{bmatrix} \in \mathfrak{se}(3)$ |
| $\mathcal{S} = (\omega, v) \in \mathbb{R}^6$ | 정규화 스크류 축 (Screw Axis) | $\Vert\omega\Vert=1$ 또는 ($\omega=0, \Vert v\Vert=1$) | $\mathcal{V} = \mathcal{S}\dot{\theta}$, 피치 $h = \text{선속도}/\text{각속도}$ |
| $[\text{Ad}_T]$ | 수반 표현 행렬 (Adjoint Representation) | $\mathbb{R}^{6\times 6}$ | $\mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b$ |
| $\mathcal{F} = (m, f) \in \mathbb{R}^6$ | 공간 힘 / 렌치 (Wrench) | 모멘트 $m \in \mathbb{R}^3$, 힘 $f \in \mathbb{R}^3$ | $\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a$ |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 특수직교군 $SO(3)$와 회전행렬의 3가지 용도

#### (1) 정의 및 6개 직교 구속과 $\det R = +1$
고정 프레임 `{s}`의 단위 축 $\{\hat{x}_s, \hat{y}_s, \hat{z}_s\}$로 물체 프레임 `{b}`의 세 단위 축 $\{\hat{x}_b, \hat{y}_b, \hat{z}_b\}$를 표현해 열로 쌓은 $3\times 3$ 행렬이 회전행렬 $R = R_{sb} = [\hat{x}_b\;\; \hat{y}_b\;\; \hat{z}_b]$이다.
1. **단위 길이 조건 (3개 구속)**: $\hat{x}_b^\top \hat{x}_b = \hat{y}_b^\top \hat{y}_b = \hat{z}_b^\top \hat{z}_b = 1$
2. **상호 직교 조건 (3개 구속)**: $\hat{x}_b^\top \hat{y}_b = \hat{y}_b^\top \hat{z}_b = \hat{z}_b^\top \hat{x}_b = 0$

이 6개의 독립 스칼라 구속은 대칭 행렬 방정식 하나로 압축된다.

$$R^\top R = I$$

여기에 오른손 좌표계($\hat{x}_b \times \hat{y}_b = \hat{z}_b$)를 강제하기 위해 $3\times 3$ 행렬식 공식 $\det([a\; b\; c]) = c^\top (a \times b)$를 대입하면 $\det R = \hat{z}_b^\top (\hat{x}_b \times \hat{y}_b) = \hat{z}_b^\top \hat{z}_b = +1$을 얻는다(왼손 거울 반사는 $\det R = -1$로 배제; 이산 조건이므로 연속 DoF는 여전히 $9 - 6 = 3$).

$$SO(3) = \{ R \in \mathbb{R}^{3\times 3} \mid R^\top R = I,\; \det R = +1 \}$$

#### (2) 군 공리(Group Axioms) 및 등거리 성질 증명 (Propositions 3.3–3.6)
- **항등원(Identity)**: $I \in SO(3)$는 자명하게 $I^\top I = I, \det I = 1$.
- **역원(Inverse)**: $R^\top R = I \implies R^{-1} = R^\top$, 또한 $\det(R^\top) = \det R = 1 \implies R^{-1} \in SO(3)$.
- **닫힘(Closure)**: $R_1, R_2 \in SO(3)$에 대해 $(R_1 R_2)^\top (R_1 R_2) = R_2^\top (R_1^\top R_1) R_2 = R_2^\top R_2 = I$이고 $\det(R_1 R_2) = \det R_1 \det R_2 = 1 \implies R_1 R_2 \in SO(3)$.
- **결합법칙(Associativity) 및 비가환성**: 행렬 곱이므로 $(R_1 R_2)R_3 = R_1(R_2 R_3)$이나 일반적으로 $R_1 R_2 \neq R_2 R_1$이다. *(특수 경우: 평면 회전군 $SO(2)$는 $\cos(\theta_1+\theta_2)$ 가법 정리로 가환군이다.)*
- **벡터 길이 보존**: 임의의 $x \in \mathbb{R}^3$에 대해 $\Vert Rx \Vert^2 = (Rx)^\top (Rx) = x^\top R^\top R x = x^\top x = \Vert x \Vert^2$.

#### (3) 회전행렬 $R$의 3가지 용도와 첨자 소거 규칙
1. **자세 표현 (Representing Orientation)**: $R_{ab}$는 `{a}`에서 바라본 `{b}`의 자세이며 $R_{ba} = R_{ab}^{-1} = R_{ab}^\top$.
2. **기준 좌표계 변환 (Changing Reference Frame — 첨자 소거 규칙)**: 인접 첨자가 같으면 소거된다!

$$R_{ac} = R_{ab} R_{bc}, \qquad p_a = R_{ab} p_b$$

3. **벡터·프레임 회전 연산자 (Rotating a Vector or Frame)**: $R = \text{Rot}(\hat{\omega}, \theta)$가 단위축 $\hat{\omega}$ 주위 $\theta$ 회전 연산자일 때, **어느 쪽에 곱하느냐**에 따라 회전축이 속한 프레임이 완전히 달라진다!
   - **전치 곱 (Pre-multiplication — 고정 공간 `{s}` 축 회전)**: $R_{sb'} = R\, R_{sb}$ (회전축 $\hat{\omega}_s = \hat{\omega}$).
   - **후치 곱 (Post-multiplication — 물체 `{b}` 축 회전)**: $R_{sb''} = R_{sb}\, R$ (회전축 $\hat{\omega}_b = \hat{\omega}$).
   - 단일 벡터 회전: $v' = Rv$ (벡터 $v$와 축 $\hat{\omega}$가 동일 프레임 표현).

---

### 4.2 각속도와 반대칭 행렬 $[\omega] \in \mathfrak{so}(3)$ 유도

#### (1) $\dot{R}R^\top$가 반드시 반대칭(Skew-Symmetric) 행렬임의 대수적 증명
시간에 따라 변하는 회전행렬 $R(t) \in SO(3)$는 모든 $t$에서 $R(t)R(t)^\top = I$를 만족한다. 양변을 시간 $t$로 미분하면:

$$\frac{d}{dt}\left(R(t)R(t)^\top\right) = \dot{R}R^\top + R\dot{R}^\top = 0$$

여기서 $(R\dot{R}^\top) = (\dot{R}R^\top)^\top$이므로 다음을 얻는다.

$$\dot{R}R^\top = -\left(\dot{R}R^\top\right)^\top$$

즉 $\dot{R}R^\top$는 대각 성분이 0이고 $(i,j)$와 $(j,i)$의 부호가 반대인 **$3\times 3$ 실수 반대칭 행렬**이며, 이러한 행렬들의 벡터 공간을 $SO(3)$의 **리 대수(Lie Algebra)** $\mathfrak{so}(3)$라 부른다. 마찬가지로 $R^\top R = I$를 미분하면 $R^\top \dot{R} = -(R^\top \dot{R})^\top \in \mathfrak{so}(3)$도 성립한다.

#### (2) 기하학적 유도: $[\omega_s] = \dot{R}R^\top$와 $[\omega_b] = R^\top \dot{R}$
강체의 순간 각속도 자유 벡터를 $\text{w} = \hat{\text{w}}\dot{\theta}$라 하자. 물체 축 $\hat{x}_b, \hat{y}_b, \hat{z}_b$는 단위 길이가 일정하므로 시간 변화율은 순수 원운동 접선 속도 $\dot{\hat{x}}_b = \text{w} \times \hat{x}_b$이다. 이를 고정 프레임 `{s}` 좌표 $\omega_s \in \mathbb{R}^3$와 $R = [r_1\; r_2\; r_3]$로 쓰면 각 열에 대해 $\dot{r}_i = \omega_s \times r_i = [\omega_s] r_i$이다. 여기서 반대칭 행렬 연산자(Bracket Operator) $[\cdot]: \mathbb{R}^3 \to \mathfrak{so}(3)$는 다음과 같이 정의된다.

$$[\omega] = \begin{bmatrix} 0 & -\omega_3 & \omega_2 \\ \omega_3 & 0 & -\omega_1 \\ -\omega_2 & \omega_1 & 0 \end{bmatrix} \in \mathfrak{so}(3), \qquad [\omega]x = \omega \times x = -[x]\omega$$

세 열을 한꺼번에 모으면 행렬 미분방정식을 얻고, 양변 오른쪽에 $R^{-1} = R^\top$를 곱한다.

$$\dot{R} = [\omega_s] R \quad \Longrightarrow \quad [\omega_s] = \dot{R}R^{-1} = \dot{R}R^\top$$

이제 물체 프레임 각속도 $\omega_b$와의 관계를 유도하기 위해 **보조정리 (Proposition 3.8)**를 먼저 증명한다.

**Proposition 3.8**: 임의의 $\omega \in \mathbb{R}^3$와 $R \in SO(3)$에 대해 $R[\omega]R^\top = [R\omega]$가 성립한다.

*증명*: 임의의 벡터 $x \in \mathbb{R}^3$에 대해 회전은 오른손 외적을 보존하므로($R(a \times b) = (Ra) \times (Rb)$, $\det R = +1$이기 때문!) 다음이 성립한다.

$$\left(R[\omega]R^\top\right)x = R\left(\omega \times (R^\top x)\right) = (R\omega) \times (R R^\top x) = (R\omega) \times x = [R\omega]x$$

임의의 $x$에 대해 항등이므로 $R[\omega]R^\top = [R\omega]$이다. (교재 p.78에서는 $R$의 행벡터 $r_i^\top$와 $3\times 3$ 행렬식 삼중곱 항등식으로 성분별 증명도 병행한다.)

첨자 소거 규칙에 의해 $\omega_s = R_{sb}\omega_b \iff \omega_b = R^\top \omega_s$이므로, 양변에 $[\cdot]$을 취하고 Proposition 3.8을 적용한다.

$$[\omega_b] = [R^\top \omega_s] = R^\top [\omega_s] R = R^\top \left(\dot{R}R^\top\right) R = R^\top \dot{R} = R^{-1}\dot{R}$$

- **물리적 불변성**: $\omega_s = (\dot{R}_{sb}R_{sb}^\top)^\vee$는 물체 프레임 `{b}`의 선택과 무관하며(우측에 임의 상수 회전 $R_{bc}$를 곱해도 $R_{bc}R_{bc}^\top = I$로 상쇄), 반대로 $\omega_b = (R_{sb}^\top \dot{R}_{sb})^\vee$는 고정 프레임 `{s}`의 선택과 무관하다!

---

### 4.3 로드리게스 공식 (Rodrigues' Formula) & $SO(3)$ 행렬 로그 ($\log R$)

#### (1) 선형 ODE로부터 Rodrigues 공식 단계별 유도
고정 프레임 `{s}`에서 단위 회전축 $\hat{\omega}$ ($\Vert\hat{\omega}\Vert = 1$) 주위로 각속도 $1\text{ rad/s}$로 시각 $t = 0$부터 $t = \theta$까지 벡터 $p(0)$를 회전시키면, $p(t)$는 선형 시불변 ODE를 만족한다.

$$\dot{p}(t) = \hat{\omega} \times p(t) = [\hat{\omega}]p(t) \quad \Longrightarrow \quad p(\theta) = e^{[\hat{\omega}]\theta} p(0)$$

여기서 행렬 지수는 무한 테일러 급수 $e^{[\hat{\omega}]\theta} = \sum_{k=0}^\infty \frac{\theta^k}{k!}[\hat{\omega}]^k$로 정의된다. 이를 닫힌 형태로 접기 위해 **핵심 대수 항등식** $[\hat{\omega}]^2$과 $[\hat{\omega}]^3$을 직접 계산하자. 벡터 삼중곱 공식 $a \times (b \times c) = b(a^\top c) - c(a^\top b)$을 임의의 $x \in \mathbb{R}^3$에 적용하면:

$$[\hat{\omega}]^2 x = \hat{\omega} \times (\hat{\omega} \times x) = \hat{\omega}(\hat{\omega}^\top x) - x(\hat{\omega}^\top \hat{\omega}) = (\hat{\omega}\hat{\omega}^\top - I)x$$

따라서 $[\hat{\omega}]^2 = \hat{\omega}\hat{\omega}^\top - I$ (단위 벡터 $\hat{\omega}^\top\hat{\omega} = 1$ 사용)이고, 양변에 $[\hat{\omega}]$를 한 번 더 곱하면 $\hat{\omega}^\top [\hat{\omega}] = 0$ (즉 $\hat{\omega} \times \hat{\omega} = 0$)이므로:

$$[\hat{\omega}]^3 = (\hat{\omega}\hat{\omega}^\top - I)[\hat{\omega}] = -[\hat{\omega}]$$

귀납적으로 $[\hat{\omega}]^4 = -[\hat{\omega}]^2$, $[\hat{\omega}]^5 = [\hat{\omega}]$, $[\hat{\omega}]^6 = [\hat{\omega}]^2, \dots$가 주기 4로 순환한다! 이를 테일러 급수의 홀수차 항과 짝수차 항으로 분리해 묶는다.

$$e^{[\hat{\omega}]\theta} = I + \underbrace{\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \cdots\right)}_{\sin\theta}[\hat{\omega}] + \underbrace{\left(\frac{\theta^2}{2!} - \frac{\theta^4}{4!} + \frac{\theta^6}{6!} - \cdots\right)}_{1 - \cos\theta}[\hat{\omega}]^2$$

따라서 **로드리게스 공식(Rodrigues' Formula, Proposition 3.11)**이 완성된다.

$$\text{Rot}(\hat{\omega}, \theta) = e^{[\hat{\omega}]\theta} = I + \sin\theta\,[\hat{\omega}] + (1 - \cos\theta)[\hat{\omega}]^2 \in SO(3)$$

- **극한 검증**: $\theta = 0 \implies e^0 = I$. 미소 각도 $\theta \ll 1 \implies R \approx I + \theta[\hat{\omega}]$ (1차 선형화). $\hat{\omega} = [0,0,1]^\top$ 대입 시 표준 $z$축 회전행렬 $\text{Rot}(\hat{z},\theta)$로 정확히 환원된다.

#### (2) $SO(3)$ 행렬 로그 ($\log: SO(3) \to \mathfrak{so}(3)$) 유도 및 특이 경우 처리
주어진 $R \in SO(3)$에 대해 $e^{[\hat{\omega}]\theta} = R$이 되는 $\theta \in [0, \pi]$와 단위축 $\hat{\omega}$를 역산하자.
1. **각도 $\theta$ 추출 (대각합 Trace)**: $[\hat{\omega}]$의 대각합은 $0$, $[\hat{\omega}]^2 = \hat{\omega}\hat{\omega}^\top - I$의 대각합은 $\Vert\hat{\omega}\Vert^2 - 3 = -2$이다. 따라서 Rodrigues 공식 양변에 $\text{tr}(\cdot)$을 취하면:

$$\text{tr}(R) = \text{tr}(I) + \sin\theta\cdot 0 + (1-\cos\theta)(-2) = 3 - 2 + 2\cos\theta = 1 + 2\cos\theta$$

$$\Longrightarrow \quad \theta = \cos^{-1}\!\left(\frac{\text{tr}(R) - 1}{2}\right) \in [0, \pi]$$

2. **축 $[\hat{\omega}]$ 추출 (반대칭 성분 분리)**: $I$와 $[\hat{\omega}]^2$은 대칭행렬이고 $[\hat{\omega}]$는 반대칭행렬이므로 $R - R^\top$을 취하면 대칭 항이 모두 소거된다.

$$R - R^\top = 2\sin\theta\,[\hat{\omega}] \quad \Longrightarrow \quad [\hat{\omega}] = \frac{1}{2\sin\theta}\left(R - R^\top\right) \quad (\sin\theta \neq 0)$$

3. **수치적 특이(Edge) 경우 완벽 알고리즘 (Section 3.2.3.3)**:
   - **Case (a) $\theta = 0$ ($R = I$)**: 회전이 없으므로 $\theta = 0$, $\hat{\omega}$는 미정의(로그 행렬은 영행렬 $0_{3\times 3}$).
   - **Case (b) $\theta = \pi$ ($\text{tr}\,R = -1$)**: $\sin\pi = 0$이므로 $\frac{1}{2\sin\theta}$ 공식이 $0/0$으로 붕괴한다! 이때 $R = e^{[\hat{\omega}]\pi} = I + 2[\hat{\omega}]^2 = 2\hat{\omega}\hat{\omega}^\top - I$는 대칭행렬이며, $R + I = 2\hat{\omega}\hat{\omega}^\top$의 각 열이 $2\hat{\omega}_k \hat{\omega}$와 같다! 따라서 대각 원소 $1 + r_{kk} > 0$인 열(최소 하나는 $\ge \frac{2}{3} > 0$임이 보장됨, 왜냐하면 $\text{tr}(R+I) = 2$)을 선택해 정규화하면 안정적인 해를 얻는다.

$$\hat{\omega} = \frac{1}{\sqrt{2(1 + r_{33})}}\begin{bmatrix} r_{13} \\ r_{23} \\ 1 + r_{33} \end{bmatrix} \;\;\text{or}\;\; \frac{1}{\sqrt{2(1 + r_{22})}}\begin{bmatrix} r_{12} \\ 1 + r_{22} \\ r_{32} \end{bmatrix} \;\;\text{or}\;\; \frac{1}{\sqrt{2(1 + r_{11})}}\begin{bmatrix} 1 + r_{11} \\ r_{21} \\ r_{31} \end{bmatrix}$$

     *(참고: $\theta = \pi$에서는 $\hat{\omega}$와 $-\hat{\omega}$ 모두 동일한 회전 $R$을 만든다. 이는 $SO(3)$를 반지름 $\pi$의 3D 솔리드 볼(Solid Ball)로 그렸을 때 경계 구면 위의 대척점 $\pi\hat{\omega}$와 $-\pi\hat{\omega}$가 동일시되는 $\mathbb{R}P^3$ 위상을 정확히 보여준다!)*
   - **Case (c) 일반 경우 ($\theta \in (0, \pi)$)**: $\theta = \cos^{-1}\!\left(\frac{\text{tr}\,R - 1}{2}\right)$ 및 $[\hat{\omega}] = \frac{1}{2\sin\theta}(R - R^\top)$.

---

### 4.4 특수유클리드군 $SE(3)$ 동차 변환 행렬

회전 $R \in SO(3)$와 원점 위치 $p \in \mathbb{R}^3$를 하나의 $4\times 4$ 블록 행렬로 묶어 **특수유클리드군(Special Euclidean Group)** $SE(3)$을 정의한다.

$$T = \begin{bmatrix} R & p \\ 0_{1\times 3} & 1 \end{bmatrix} \in SE(3), \qquad R \in SO(3),\; p \in \mathbb{R}^3$$

- **역행렬 $T^{-1}$ 유도 (Proposition 3.15)**: $T^{-1} = \begin{bmatrix} A & b \\ 0 & 1 \end{bmatrix}$라 두고 $T T^{-1} = I$를 풀면 $RA = I \implies A = R^\top$, $Rb + p = 0 \implies b = -R^\top p$.

$$T^{-1} = \begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix} \in SE(3)$$

- **동차 좌표와 등거리성 (Proposition 3.18)**: 점 $x \in \mathbb{R}^3$에 `1`을 붙인 $\tilde{x} = [x^\top, 1]^\top$을 곱하면 $T\tilde{x} = [(Rx+p)^\top, 1]^\top$로 아핀 변환이 단일 행렬 곱이 된다. 또한 $\Vert Tx - Ty \Vert = \Vert R(x-y) \Vert = \Vert x - y \Vert$ 및 내적 보존(각도 보존)을 만족하는 등거리 변환(Isometry)이다.
- **전치 곱 vs 후치 곱 변위 해석 (Eqs. 3.66–3.67)**: $T = (R, p) = \text{Trans}(p)\text{Rot}(\hat{\omega}, \theta)$로 프레임 $T_{sb}$를 이동시킬 때:
  - **고정 프레임 `{s}` 기준 변위 (전치 곱)**: $T_{sb'} = T\,T_{sb} = \begin{bmatrix} R R_{sb} & R p_{sb} + p \\ 0 & 1 \end{bmatrix}$ → 먼저 `{s}` 원점 기준 $\hat{\omega}_s$로 회전(이때 `{b}` 원점도 $R p_{sb}$로 공전!)한 뒤 `{s}` 기준으로 $p$ 병진.
  - **물체 프레임 `{b}` 기준 변위 (후치 곱)**: $T_{sb''} = T_{sb}\,T = \begin{bmatrix} R_{sb} R & R_{sb} p + p_{sb} \\ 0 & 1 \end{bmatrix}$ → 먼저 현재 `{b}` 축 방향으로 $p$ 병진한 뒤, 새 `{b}` 원점을 고정한 채 $\hat{\omega}_b$로 회전.

---

### 4.5 트위스트(Twists) $\mathcal{V} \in \mathbb{R}^6$와 수반 사상(Adjoint Map) $[\text{Ad}_T]$ 유도

#### (1) $T^{-1}\dot{T} = [\mathcal{V}_b]$와 $\dot{T}T^{-1} = [\mathcal{V}_s]$ 유도
시간에 따라 변하는 $T(t) = T_{sb}(t) = \begin{bmatrix} R(t) & p(t) \\ 0 & 1 \end{bmatrix}$의 미분은 $\dot{T} = \begin{bmatrix} \dot{R} & \dot{p} \\ 0 & 0 \end{bmatrix}$이다.

1. **물체 트위스트 (Body Twist) $\mathcal{V}_b = (\omega_b, v_b)$**: 왼쪽에 $T^{-1}$를 곱한다.

$$T^{-1}\dot{T} = \begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix}\begin{bmatrix} \dot{R} & \dot{p} \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} R^\top \dot{R} & R^\top \dot{p} \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} [\omega_b] & v_b \\ 0 & 0 \end{bmatrix} = [\mathcal{V}_b] \in \mathfrak{se}(3)$$

   여기서 $v_b = R^\top \dot{p}$는 `{b}` 원점의 선속도 $\dot{p}$를 현재 정지 프레임 `{b}` 좌표로 표현한 것이다.

2. **공간 트위스트 (Spatial Twist) $\mathcal{V}_s = (\omega_s, v_s)$**: 오른쪽에 $T^{-1}$를 곱한다.

$$\dot{T}T^{-1} = \begin{bmatrix} \dot{R} & \dot{p} \\ 0 & 0 \end{bmatrix}\begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} \dot{R}R^\top & \dot{p} - \dot{R}R^\top p \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} [\omega_s] & v_s \\ 0 & 0 \end{bmatrix} = [\mathcal{V}_s] \in \mathfrak{se}(3)$$

   여기서 $v_s$를 주목하자! $v_s$는 `{b}` 원점 속도 $\dot{p}$가 **아니라** 다음과 같다.

$$v_s = \dot{p} - [\omega_s]p = \dot{p} - \omega_s \times p = \dot{p} + \omega_s \times (-p)$$

   - **물리적 직관 (무한히 큰 강체 해석, Figure 3.17)**: 강체가 온 우주를 덮을 만큼 무한히 확장되어 있다고 상상할 때, 강체 위 점 $r$의 속도는 $\dot{p} + \omega_s \times (r - p)$이다. 여기에 **$r = 0$ (고정 프레임 `{s}`의 원점)**을 대입하면 정확히 $\dot{p} + \omega_s \times (-p) = v_s$가 된다! 즉, $v_s$는 **현재 순간 고정 프레임 `{s}`의 원점을 스쳐 지나가는 강체 상의 가상 점의 선속도**를 `{s}` 좌표로 표현한 것이다. 이로써 $\mathcal{V}_s$와 $\mathcal{V}_b$는 완벽한 대칭성을 갖는다.

#### (2) 수반 사상(Adjoint Map) $[\text{Ad}_T] \in \mathbb{R}^{6\times 6}$ 단계별 유도
$[\mathcal{V}_s] = \dot{T}T^{-1}$이고 $\dot{T} = T[\mathcal{V}_b]$이므로, 두 리 대수 행렬은 유사 변환(Conjugation) 관계에 있다.

$$[\mathcal{V}_s] = T\,[\mathcal{V}_b]\,T^{-1}$$

이를 $4\times 4$ 블록 행렬 곱으로 직접 전개해 보자.

$$T\,[\mathcal{V}_b]\,T^{-1} = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix}\begin{bmatrix} [\omega_b] & v_b \\ 0 & 0 \end{bmatrix}\begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R[\omega_b] & R v_b \\ 0 & 0 \end{bmatrix}\begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix}$$

$$= \begin{bmatrix} R[\omega_b]R^\top & -R[\omega_b]R^\top p + R v_b \\ 0 & 0 \end{bmatrix}$$

이제 상단 좌·우 블록에 각각 Proposition 3.8과 외적 반대칭성($-[a]b = [b]a$)을 적용한다.
- 상단 좌측: $R[\omega_b]R^\top = [R\omega_b] \implies \omega_s = R\omega_b$
- 상단 우측: $-R[\omega_b]R^\top p + R v_b = -[R\omega_b]p + R v_b = [p]R\omega_b + R v_b \implies v_s = [p]R\omega_b + R v_b$

이를 $6\times 6$ 행렬-벡터 곱으로 정리하면 **수반 표현 행렬(Adjoint Representation, Definition 3.20)**이 유도된다.

$$\mathcal{V}_s = \begin{bmatrix} \omega_s \\ v_s \end{bmatrix} = \underbrace{\begin{bmatrix} R & 0 \\ [p]R & R \end{bmatrix}}_{[\text{Ad}_{T_{sb}}]} \begin{bmatrix} \omega_b \\ v_b \end{bmatrix} = [\text{Ad}_{T_{sb}}]\mathcal{V}_b$$

- **Adjoint 핵심 성질 (Proposition 3.21)**:
  1. 군 준동형(Group Homomorphism): $[\text{Ad}_{T_1}][\text{Ad}_{T_2}] = [\text{Ad}_{T_1 T_2}]$ (직접 블록 곱으로 $[p_1]R_1 R_2 + R_1[p_2]R_2 = ([p_1] + [R_1 p_2])R_1 R_2 = [p_1 + R_1 p_2]R_1 R_2$ 확인 가능!).
  2. 역행렬 공식: $[\text{Ad}_T]^{-1} = [\text{Ad}_{T^{-1}}] = \begin{bmatrix} R^\top & 0 \\ [-R^\top p]R^\top & R^\top \end{bmatrix} = \begin{bmatrix} R^\top & 0 \\ -R^\top [p] & R^\top \end{bmatrix}$ (여기서 $[-R^\top p]R^\top = -R^\top[p]R R^\top = -R^\top[p]$!).
  3. 일반 두 프레임 간 첨자 소거: $\mathcal{V}_c = [\text{Ad}_{T_{cd}}]\mathcal{V}_d$, $\mathcal{S}_c = [\text{Ad}_{T_{cd}}]\mathcal{S}_d$.

---

### 4.6 Chasles–Mozzi 스크류 운동과 $SE(3)$ 행렬 지수/로그

#### (1) 스크류 축 (Screw Axis) $\mathcal{S} = (\omega, v) \in \mathbb{R}^6$
임의의 트위스트 $\mathcal{V} = (\omega, v)$는 축 위 한 점 $q$, 축 단위 방향 $\hat{s}$, 피치 $h = \text{선속도}/\text{각속도}$를 갖는 스크류 운동의 속도 $\dot{\theta}$ 배로 표현된다: $\mathcal{V} = \mathcal{S}\dot{\theta}$.
- **유한 피치 ($\omega \neq 0$)**: $\dot{\theta} = \Vert\omega\Vert$로 정규화하여 $\mathcal{S} = (\hat{\omega}, v)$ where $\Vert\hat{\omega}\Vert = 1$이고

$$v = -\hat{\omega} \times q + h\hat{\omega}$$

  *(기하 직관: $-\hat{\omega}\times q = q \times \hat{\omega}$는 축 회전이 원점에 유도하는 접선 속도, $h\hat{\omega}$는 축 방향 병진 속도. 두 항은 서로 직교하므로 $h = \hat{\omega}^\top v$로 즉시 복원 가능!)*
- **무한 피치 / 순수 병진 ($\omega = 0$)**: $\dot{\theta} = \Vert v \Vert$로 정규화하여 $\mathcal{S} = (0, \hat{v})$ where $\Vert\hat{v}\Vert = 1$.

#### (2) $SE(3)$ 행렬 지수 $e^{[\mathcal{S}]\theta}$ 단계별 유도 (Proposition 3.25)
Chasles–Mozzi 정리는 3차원 공간의 모든 강체 변위가 고정된 스크류 축 $\mathcal{S}$를 따라 거리(또는 각도) $\theta$만큼 이동한 결과 $T = e^{[\mathcal{S}]\theta}$로 표현됨을 보장한다. $[\mathcal{S}] = \begin{bmatrix} [\omega] & v \\ 0 & 0 \end{bmatrix}$의 거듭제곱을 계산하면:

$$[\mathcal{S}]^2 = \begin{bmatrix} [\omega]^2 & [\omega]v \\ 0 & 0 \end{bmatrix}, \qquad [\mathcal{S}]^k = \begin{bmatrix} [\omega]^k & [\omega]^{k-1}v \\ 0 & 0 \end{bmatrix} \quad (k \ge 1)$$

따라서 무한 급수 $e^{[\mathcal{S}]\theta} = I + \sum_{k=1}^\infty \frac{\theta^k}{k!}[\mathcal{S}]^k$는 블록별로 깔끔히 분리된다.

$$e^{[\mathcal{S}]\theta} = \begin{bmatrix} I + \sum_{k=1}^\infty \frac{\theta^k}{k!}[\omega]^k & \left(I\theta + \frac{\theta^2}{2!}[\omega] + \frac{\theta^3}{3!}[\omega]^2 + \cdots\right)v \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} e^{[\omega]\theta} & G(\theta)v \\ 0 & 1 \end{bmatrix}$$

이제 Case (i) $\Vert\omega\Vert = 1$일 때 $[\omega]^3 = -[\omega]$를 $G(\theta)$ 급수에 대입하여 홀수/짝수 항으로 묶는다!

$$G(\theta) = I\theta + \underbrace{\left(\frac{\theta^2}{2!} - \frac{\theta^4}{4!} + \frac{\theta^6}{6!} - \cdots\right)}_{1 - \cos\theta}[\omega] + \underbrace{\left(\frac{\theta^3}{3!} - \frac{\theta^5}{5!} + \frac{\theta^7}{7!} - \cdots\right)}_{\theta - \sin\theta}[\omega]^2$$

따라서 최종 닫힌 공식은 다음과 같다.

$$e^{[\mathcal{S}]\theta} = \begin{bmatrix} e^{[\omega]\theta} & \left(I\theta + (1 - \cos\theta)[\omega] + (\theta - \sin\theta)[\omega]^2\right)v \\ 0 & 1 \end{bmatrix} \quad (\Vert\omega\Vert = 1)$$

그리고 Case (ii) 순수 병진($\omega = 0, \Vert v\Vert = 1$)이면 $[\omega] = 0 \implies e^0 = I, G(\theta) = I\theta$이므로:

$$e^{[\mathcal{S}]\theta} = \begin{bmatrix} I & v\theta \\ 0 & 1 \end{bmatrix} \quad (\omega = 0,\; \Vert v \Vert = 1)$$

#### (3) $SE(3)$ 행렬 로그 ($\log: SE(3) \to \mathfrak{se}(3)$)
주어진 $T = (R, p) \in SE(3)$로부터 $[\mathcal{S}]\theta \in \mathfrak{se}(3)$을 역산하는 알고리즘(Section 3.3.3.2):
- **Case (a) $R = I$ (순수 병진)**: $\omega = 0$, $v = p / \Vert p \Vert$, $\theta = \Vert p \Vert$ (단 $p=0$이면 $[\mathcal{S}]\theta = 0$).
- **Case (b) $R \neq I$**: 먼저 $SO(3)$ 행렬 로그로 $\omega$ ($\Vert\omega\Vert=1$)와 $\theta \in (0, \pi]$를 구한 뒤, $G(\theta)v = p$의 역행렬로 $v = G^{-1}(\theta)p$를 계산한다.

$$G^{-1}(\theta) = \frac{1}{\theta}I - \frac{1}{2}[\omega] + \left(\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2}\right)[\omega]^2$$

*(참고: Barfoot의 상태추정 교재에서는 이를 $\theta$로 나눈 좌측 자코비안 $\mathcal{J}_\ell(\phi) = \frac{1}{\theta}G(\theta)$와 $\mathcal{J}_\ell^{-1}(\phi) = \theta G^{-1}(\theta)$로 표기하며 수학적으로 완전히 동일한 객체이다!)*

---

### 4.7 렌치(Wrenches) $\mathcal{F} = (m, f)$와 일률 불변성 유도

점 $r_a \in \mathbb{R}^3$에 작용하는 선형 힘 $f_a \in \mathbb{R}^3$은 `{a}` 원점에 대해 모멘트 $m_a = r_a \times f_a$를 발생시킨다. 모멘트와 힘을 묶은 6차원 벡터를 **렌치(Wrench / Spatial Force)**라 정의한다.

$$\mathcal{F}_a = \begin{bmatrix} m_a \\ f_a \end{bmatrix} \in \mathbb{R}^6$$

*(동일 프레임에 표현된 여러 렌치의 합력은 단순 벡터 합이다.)*

#### 가상 일률 불변성(Virtual Power Invariance)을 이용한 렌치 변환 법칙 유도
좌표계를 바꾼다고 해서 물리적 일률(Power, $\text{Watt} = \text{N}\cdot\text{m/s}$)이 새로 생기거나 사라질 수 없다! 따라서 임의의 허용 트위스트 $\mathcal{V}$와 렌치 $\mathcal{F}$의 내적은 좌표계에 무관(Coordinate-Independent)해야 한다.

$$P = \mathcal{V}_b^\top \mathcal{F}_b = \mathcal{V}_a^\top \mathcal{F}_a$$

여기에 앞서 유도한 트위스트 변환 공식 $\mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b$를 대입한다.

$$\mathcal{V}_b^\top \mathcal{F}_b = \left([\text{Ad}_{T_{ab}}]\mathcal{V}_b\right)^\top \mathcal{F}_a = \mathcal{V}_b^\top [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a$$

이 등식이 **모든 임의의 트위스트 $\mathcal{V}_b \in \mathbb{R}^6$**에 대해 항등적으로 성립해야 하므로, 양변의 계수 벡터가 일치해야 한다(Proposition 3.27).

$$\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a, \qquad \mathcal{F}_a = [\text{Ad}_{T_{ba}}]^\top \mathcal{F}_b$$

#### 물리적 성분 검증 (고전 정역학 공식으로의 환원)
$T_{ab} = (R_{ab}, p_{ab})$에 대해 $[\text{Ad}_{T_{ab}}]^\top$를 블록으로 전개해 보자($[p_{ab}]^\top = -[p_{ab}]$ 이용):

$$\begin{bmatrix} m_b \\ f_b \end{bmatrix} = \begin{bmatrix} R_{ab}^\top & R_{ab}^\top [p_{ab}]^\top \\ 0 & R_{ab}^\top \end{bmatrix} \begin{bmatrix} m_a \\ f_a \end{bmatrix} = \begin{bmatrix} R_{ab}^\top (m_a - p_{ab} \times f_a) \\ R_{ab}^\top f_a \end{bmatrix}$$

- **힘 성분**: $f_b = R_{ab}^\top f_a = R_{ba} f_a$ — 자유 벡터인 힘은 단순 회전 변환만 받는다!
- **모멘트 성분**: $m_a = r_a \times f_a$이고 $r_a = p_{ab} + R_{ab} r_b$이므로 $m_a - p_{ab} \times f_a = (R_{ab} r_b) \times f_a = R_{ab}(r_b \times R_{ab}^\top f_a) = R_{ab}(r_b \times f_b) \implies m_b = r_b \times f_b$! 고전 역학의 지렛대 팔 평행이동 공식이 단 한 줄의 수반 전치 행렬 곱으로 완벽하게 자동 유도되었다.

---

### 4.8 $SO(3)$ vs $SE(3)$ 대칭 구조 요약표 (Section 3.5 핵심 대조)

| 항목 | 3차원 회전 ($SO(3)$) | 3차원 강체 운동 ($SE(3)$) |
| :--- | :--- | :--- |
| **군 원소 & 역원** | $R \in \mathbb{R}^{3\times 3},\; R^{-1} = R^\top$ | $T = \begin{bmatrix} R & p \\ 0 & 1 \end{bmatrix},\; T^{-1} = \begin{bmatrix} R^\top & -R^\top p \\ 0 & 1 \end{bmatrix}$ |
| **정규화 축 & 속도** | 단위축 $\hat{\omega}$ ($\Vert\hat{\omega}\Vert=1$), 각속도 $\omega = \hat{\omega}\dot{\theta}$ | 스크류 축 $\mathcal{S}=(\omega, v)$, 트위스트 $\mathcal{V} = \mathcal{S}\dot{\theta}$ |
| **리 대수 행렬** | $[\omega] \in \mathfrak{so}(3)$ ($3\times 3$ 반대칭) | $[\mathcal{V}] = \begin{bmatrix} [\omega] & v \\ 0 & 0 \end{bmatrix} \in \mathfrak{se}(3)$ |
| **공간 / 물체 미분** | $[\omega_s] = \dot{R}R^{-1},\; [\omega_b] = R^{-1}\dot{R}$ | $[\mathcal{V}_s] = \dot{T}T^{-1},\; [\mathcal{V}_b] = T^{-1}\dot{T}$ |
| **프레임 변환** | $\omega_a = R_{ab}\omega_b$ | $\mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b$, $\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a$ |
| **행렬 지수 ($\exp$)** | $e^{[\hat{\omega}]\theta} = I + \sin\theta[\hat{\omega}] + (1-\cos\theta)[\hat{\omega}]^2$ | $e^{[\mathcal{S}]\theta} = \begin{bmatrix} e^{[\omega]\theta} & G(\theta)v \\ 0 & 1 \end{bmatrix}$ |

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 공간 트위스트의 선속도 성분 $v_s$는 물체 원점의 속도 $\dot{p}$가 아니라 $\dot{p} - \omega_s \times p$로 정의되어야만 하는가?**
> - *생각해볼 점*: 만약 누군가 $\tilde{\mathcal{V}} = (\omega_s, \dot{p})$처럼 단순히 물체 원점 속도 $\dot{p}$를 쓰면, 동일한 강체에 물체 프레임 `{b}` 대신 강체 위 다른 점 `{b'}`를 붙였을 때 $\tilde{\mathcal{V}}$는 유지되는가? 반대로 $[\mathcal{V}_s] = \dot{T}_{sb}T_{sb}^{-1}$은 어떤가?
> - *핵심 힌트 및 해설*: 강체에 고정된 다른 물체 프레임 `{b'}`는 상수 변환 $T_{bb'}$로 연결되므로 $T_{sb'}(t) = T_{sb}(t) T_{bb'}$이고 $\dot{T}_{sb'} = \dot{T}_{sb} T_{bb'}$이다. 이를 $\dot{T}_{sb'} T_{sb'}^{-1}$에 대입하면 $\dot{T}_{sb} T_{bb'} T_{bb'}^{-1} T_{sb}^{-1} = \dot{T}_{sb} T_{sb}^{-1} = [\mathcal{V}_s]$로 **$T_{bb'}$가 완벽히 소거**된다! 즉 $v_s = \dot{p} - \omega_s \times p$는 강체에 어느 위치의 물체 프레임을 붙이든 변하지 않는 고유량(Invariant)인 반면, $\dot{p}$는 `{b}` 원점 위치에 따라 제각각 달라져 버린다. 이 불변성 덕분에 Ch. 4–5에서 모든 로봇 관절의 스크류 축 $\mathcal{S}_i$를 공통 고정 프레임 `{s}` 하나로 일관되게 기술할 수 있다.

> **고민 2. 회전 연산자 $R = \text{Rot}(\hat{\omega}, \theta)$를 왼쪽에 곱하면($R R_{sb}$) 고정축 회전, 오른쪽에 곱하면($R_{sb} R$) 물체축 회전이 되는 이유를 대수적으로 증명해보라.**
> - *생각해볼 점*: 물체 프레임 `{b}`의 축 $\hat{\omega}_b = \hat{\omega}$를 고정 프레임 `{s}` 좌표로 변환하면 $\hat{\omega}_s = R_{sb}\hat{\omega}$이다. 이 고정축 $\hat{\omega}_s$ 주위로 $\theta$만큼 회전시키는 연산자 $R' = e^{[\hat{\omega}_s]\theta}$를 $R_{sb}$의 왼쪽에 곱해보라!
> - *핵심 힌트 및 해설*: Proposition 3.8에 의해 $[\hat{\omega}_s] = [R_{sb}\hat{\omega}] = R_{sb}[\hat{\omega}]R_{sb}^\top$이다. 행렬 지수의 유사 변환 성질(Proposition 3.10(b), $e^{PAP^{-1}} = Pe^A P^{-1}$)을 적용하면 $R' = e^{[R_{sb}\hat{\omega}]\theta} = e^{R_{sb}[\hat{\omega}]\theta R_{sb}^\top} = R_{sb}\, e^{[\hat{\omega}]\theta}\, R_{sb}^\top = R_{sb}\, R\, R_{sb}^\top$가 된다. 따라서 고정축 $\hat{\omega}_s$로 $R_{sb}$를 회전시킨 결과는 $R' R_{sb} = (R_{sb} R R_{sb}^\top) R_{sb} = R_{sb} R$이다! 즉 **오른쪽 곱 $R_{sb} R$은 정확히 물체 축 $R_{sb}\hat{\omega}$ 주위로 $\theta$만큼 회전시킨 결과와 수학적으로 항등**이다.

> **고민 3. $G(\theta) G^{-1}(\theta) = I$를 직접 손으로 전개해 검증하고, $\theta \to 0$ 극한에서 $G^{-1}(\theta)$가 특이해지지 않고 수렴하는지 확인하라.**
> - *생각해볼 점*: $G(\theta) = \theta I + (1-\cos\theta)[\omega] + (\theta - \sin\theta)[\omega]^2$와 $G^{-1}(\theta) = \frac{1}{\theta}I - \frac{1}{2}[\omega] + \left(\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2}\right)[\omega]^2$를 곱할 때 $[\omega]^3 = -[\omega]$와 $[\omega]^4 = -[\omega]^2$만 쓰면 $I, [\omega], [\omega]^2$ 세 기저의 계수로 정리된다!
> - *핵심 힌트 및 해설*:
>   1. $I$ 계수: $\theta \cdot \frac{1}{\theta} = 1$.
>   2. $[\omega]$ 계수: $-\frac{\theta}{2} + \frac{1-\cos\theta}{\theta} - (1-\cos\theta)\left(\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2}\right) - (\theta - \sin\theta)\left(-\frac{1}{2}\right)$를 반각 공식 $1-\cos\theta = 2\sin^2\frac{\theta}{2}$와 $\cot\frac{\theta}{2} = \frac{\cos(\theta/2)}{\sin(\theta/2)}$로 정리하면 $(1-\cos\theta)\frac{1}{2}\cot\frac{\theta}{2} = \sin\frac{\theta}{2}\cos\frac{\theta}{2} = \frac{1}{2}\sin\theta$가 되어 $-\frac{\theta}{2} + \frac{1}{2}\sin\theta + \frac{\theta}{2} - \frac{1}{2}\sin\theta = 0$!
>   3. $[\omega]^2$ 계수 역시 동일하게 $0$으로 소거된다.
>   4. 극한 $\theta \to 0$: $\cot\frac{\theta}{2} = \frac{2}{\theta} - \frac{\theta}{6} - O(\theta^3)$이므로 $\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2} \approx \frac{\theta}{12} \to 0$이다! 단, 컴퓨터 부동소수점 구현에서는 $\theta \approx 0$일 때 $\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2}$가 $\infty - \infty$ 치명적 상쇄(Catastrophic Cancellation)를 일으키므로 작은 $\theta$에서는 테일러 근사 $\frac{\theta}{12} + \frac{\theta^3}{720}$로 분기해야 안전하다.

> **고민 4. 트위스트 변환은 $\mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b$인데, 렌치 변환은 왜 첨자가 뒤집히고 전치가 붙은 $\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a$인가?**
> - *생각해볼 점*: 만약 렌치를 $\mathcal{F}_a = [\text{Ad}_{T_{ab}}]\mathcal{F}_b$처럼 트위스트와 똑같이 변환하면 어떤 물리 법칙이 깨지는가? (힌트: 단위와 선형대수 내적 보존 조건)
> - *핵심 힌트 및 해설*: $[\text{Ad}_{T_{ab}}]$는 직교 행렬이 아니다! ($[\text{Ad}_T]^\top [\text{Ad}_T] \neq I$, 블록 $[p]R$ 때문). 만약 두 벡터 모두 $A = [\text{Ad}_{T_{ab}}]$로 변환하면 일률 내적이 $\mathcal{V}_a^\top \mathcal{F}_a = \mathcal{V}_b^\top (A^\top A) \mathcal{F}_b \neq \mathcal{V}_b^\top \mathcal{F}_b$가 되어 좌표계 원점을 옮기기만 해도 일률이 변하는 물리적 모순이 생긴다! 미분기하 관점에서 트위스트 $\mathcal{V}$는 접공간 $\mathfrak{se}(3)$의 **반변 벡터(Contravariant Vector)**이고, 렌치 $\mathcal{F}$는 접공간 벡터를 스칼라(일률)로 사상하는 쌍대 공간 $\mathfrak{se}^*(3)$의 **공변 벡터(Covector / Linear Functional)**이기 때문에 반드시 역변환의 전치 $(A^{-1})^\top$ — 즉 $[\text{Ad}_{T_{ba}}]^\top$ — 로 변환되어야 한다.

> **고민 5. 반지름 $\pi$ 솔리드 볼 표현에서 $\theta = \pi$ 경계면의 대척점 $\pi\hat{\omega}$와 $-\pi\hat{\omega}$는 왜 같은 회전을 나타내며, 이것이 궤적 보간과 제어에 어떤 영향을 주는가?**
> - *생각해볼 점*: $\hat{z}$축으로 $+179^\circ$ 회전한 상태와 $-179^\circ$ 회전한 상태의 유클리드 거리 $\Vert \omega_1\theta_1 - \omega_2\theta_2 \Vert$는 거의 $2\pi$로 매우 멀지만, 실제 물리적 각도 차이는 고작 $2^\circ$이다!
> - *핵심 힌트 및 해설*: $SO(3)$ 위에서 $R_1$에서 $R_2$로 가는 최단 경로(측지선, Geodesic)는 지수 좌표를 유클리드 선형 보간 $(1-s)(\hat{\omega}_1\theta_1) + s(\hat{\omega}_2\theta_2)$하는 것이 **아니라**, 상대 회전의 로그를 이용한 **리 군 측지 보간** $R(s) = R_1 \exp\!\left(s\,\log(R_1^\top R_2)\right)$ ($s \in [0, 1]$)로 계산해야 한다! 이렇게 하면 $+179^\circ$에서 $-179^\circ$로 갈 때도 반대편으로 $358^\circ$ 돌아가지 않고 솔리드 볼 경계를 통과해 최단 $2^\circ$ 경로로 매끄럽게 이동한다(Ch. 9 궤적 생성의 핵심).

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **후속 챕터 연결**:
  - **Ch. 4 순기구학 (PoE)**: 본 장의 $SE(3)$ 행렬 지수를 관절별로 곱하기만 하면 지수곱 공식 $T(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_n]\theta_n} M$이 즉시 탄생한다.
  - **Ch. 5 속도 기구학 & 정역학**: 공간 자코비안 $J_s(\theta)$의 $i$번째 열이 바로 현재 자세로 수반 변환된 $i$번 관절의 스크류 축 $[\text{Ad}_{T_i}]\mathcal{S}_i$이며, 정역학 공식 $\tau = J^\top(\theta)\mathcal{F}$는 본 장의 일률 불변성 $\tau^\top \dot{\theta} = \mathcal{F}^\top \mathcal{V}$에서 한 줄로 유도된다.
  - **Ch. 8 동역학 (RNEA)**: 강체 뉴턴–오일러 방정식과 공간 관성 행렬 $\mathcal{G}_b$, 리 괄호 $[\text{ad}_\mathcal{V}]$가 본 장의 Twist/Wrench/Adjoint 체계 위에서 6차원 행렬 방정식으로 통합된다.
- **최신 로보틱스·상태추정 연구와의 접점**:
  - **Barfoot *State Estimation for Robotics* (Ch. 7–8) 및 [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/xu_2022_fast_lio2.md)**: 3D LiDAR-Inertial Odometry(LIO)와 VIO에서 자세 불확실성 전파와 반복 오차 상태 칼만 필터(IEKF)의 매니폴드 업데이트($R \boxplus \delta\phi = R\exp([\delta\phi])$)가 정확히 본 장의 $SO(3)/SE(3)$ 행렬 지수·로그 및 좌측 자코비안 $G(\theta)/\theta$에 기반한다.
  - **UAV 기하학적 제어(Geometric Control on $SO(3)/SE(3)$)**: 쿼드로터의 뒤집힘(Flip) 같은 고기동 비행에서 오일러 각 짐벌 락 없이 전역에 가까운 자세 추종을 달성하기 위해 회전 오차 $e_R = \frac{1}{2}(R_d^\top R - R^\top R_d)^\vee$를 직접 사용한다(본 장 $\log R$의 1차 반대칭 추출식과 직결!).

## 7. 핵심 정리 체크리스트
- [ ] $SO(3)$의 정의($R^\top R = I, \det R = +1$), 4대 군 공리, 그리고 회전행렬의 3가지 용도(표현 · 첨자 소거 변환 · 전치/후치 회전 연산)를 구분해 적용할 수 있다.
- [ ] $\frac{d}{dt}(RR^\top)=0$로부터 $\dot{R}R^\top \in \mathfrak{so}(3)$임을 보이고, $R[\omega]R^\top = [R\omega]$를 이용해 $[\omega_s] = \dot{R}R^\top$와 $[\omega_b] = R^\top\dot{R}$을 유도할 수 있다.
- [ ] $\dot{p} = [\hat{\omega}]p$와 $[\hat{\omega}]^3 = -[\hat{\omega}]$로부터 Rodrigues 공식 $e^{[\hat{\omega}]\theta}$를 유도하고, $\theta = 0$과 $\theta = \pi$ 특이 경우를 포함한 $\log R$ 알고리즘을 작성할 수 있다.
- [ ] $\dot{T}T^{-1} = [\mathcal{V}_s]$, $T^{-1}\dot{T} = [\mathcal{V}_b]$를 전개하고, $[\mathcal{V}_s] = T[\mathcal{V}_b]T^{-1}$로부터 $6\times 6$ 수반 행렬 $[\text{Ad}_T] = \begin{bmatrix} R & 0 \\ [p]R & R \end{bmatrix}$을 직접 유도할 수 있다.
- [ ] $SE(3)$ 행렬 지수 $e^{[\mathcal{S}]\theta}$의 $G(\theta)$와 행렬 로그의 $G^{-1}(\theta)$를 유도하고 유한 피치 vs 순수 병진 경우를 구분할 수 있다.
- [ ] 가상 일률 불변성 $\mathcal{V}_b^\top \mathcal{F}_b = \mathcal{V}_a^\top \mathcal{F}_a$로부터 렌치 변환 법칙 $\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^\top \mathcal{F}_a$를 유도하고 모멘트 이동 공식과 일치함을 검증할 수 있다.
