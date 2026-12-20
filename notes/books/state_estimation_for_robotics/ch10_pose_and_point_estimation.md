---
id: "book-state-estimation-ch10"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 10"
title: "Ch. 10 자세-랜드마크 동시 추정 (Pose-and-Point Estimation: 번들 조정 BA · 슈어 보완 희소성 · 배치 SLAM)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Bundle Adjustment", "BA", "SLAM", "Schur Complement", "Arrowhead Matrix", "Cholesky Decomposition", "Co-visibility Graph", "Gauge Freedom", "Batch MAP", "Factor Graph", "Pose Interpolation"]
summary: "로봇 궤적(SE(3) 포즈)과 3차원 랜드마크 지도를 동시 추정하는 번들 조정(BA)과 배치 SLAM을 $SE(3)$ 리 군 섭동과 2차 테일러 전개로 엄밀히 유도하고, 화살촉(Arrowhead) 헤시안 희소성을 슈어 보완(Schur Complement)과 촐레스키 분해로 $O(K^3 + K^2 M)$에 해결하는 핵심 구조를 심층 전개"
relations:
  - target: "book-state-estimation-ch09"
    type: "builds_on"
    label: "자세 추정 → 자세+지도 동시 추정"
---

## 1. 챕터 핵심 요약
> Ch. 9에서는 환경 지도가 이미 알려져 있거나(포인트클라우드 정합·추적) 포즈 간 상대 변환만 주어졌을 때(포즈 그래프 완화) 로봇의 자세 $T_k \in SE(3)$만을 추정했다. **Ch. 10은 미지의 3차원 환경 랜드마크 $p_j$와 로봇의 전체 궤적 $\{T_k\}$를 동시에 추정하는 문제**로 확장한다. 컴퓨터 비전에서는 모션 사전분포(Motion Prior) 없이 비선형 카메라 관측만으로 푸는 이 문제를 최대우도(ML) 기반 **번들 조정(Bundle Adjustment, BA)**이라 부르고, 로보틱스에서는 오도메트리·제어 입력 사전분포를 결합해 최대사후확률(MAP)로 푸는 **배치 SLAM(Batch SLAM / Graph SLAM)**이라 부른다. 이 챕터의 핵심 통찰은 매 가우스-뉴턴 반복마다 풀어야 하는 거대한 정규방정식 $A \delta x^* = b$가 포즈와 랜드마크 간 희소 관측 구조 때문에 **화살촉(Arrowhead) 행렬**을 이루며, 랜드마크 블록 $A_{22}$의 $3\times 3$ 블록 대각성을 **슈어 보완(Schur Complement)** 또는 **블록 촐레스키 분해(Cholesky Decomposition)**로 활용하면 계산량을 $O((K+M)^3)$에서 $O(K^3 + K^2 M)$으로 극적으로 축소할 수 있다는 점이다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 10 번들 조정 및 배치 SLAM의 화살촉 희소성과 슈어 보완 구조도">
    <defs>
      <marker id="arr10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Title Banner -->
    <rect x="18" y="12" width="844" height="34" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">자세-랜드마크 동시 추정(BA / Batch SLAM): 팩터 그래프 → 화살촉 헤시안 → 슈어 보완 축소 해법</text>

    <!-- Panel 1: Factor Graph -->
    <rect x="18" y="60" width="248" height="205" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="142" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">1. 팩터 그래프 (Factor Graph)</text>

    <!-- Prior anchor -->
    <rect x="34" y="108" width="12" height="12" fill="#0f172a"/>
    <line x1="46" y1="114" x2="64" y2="114" stroke="#475569" stroke-width="1.5"/>
    <text x="40" y="102" text-anchor="middle" font-size="9.5" fill="#475569">J_v,0</text>

    <!-- Pose nodes -->
    <circle cx="80" cy="114" r="15" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="80" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">T₀</text>
    <rect x="108" y="109" width="10" height="10" fill="#ea580c"/>
    <line x1="95" y1="114" x2="133" y2="114" stroke="#ea580c" stroke-width="1.8"/>
    <text x="113" y="102" text-anchor="middle" font-size="9.5" fill="#c2410c">J_v,1</text>

    <circle cx="148" cy="114" r="15" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="148" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">T₁</text>
    <rect x="176" y="109" width="10" height="10" fill="#ea580c"/>
    <line x1="163" y1="114" x2="201" y2="114" stroke="#ea580c" stroke-width="1.8"/>
    <text x="181" y="102" text-anchor="middle" font-size="9.5" fill="#c2410c">J_v,2</text>

    <circle cx="216" cy="114" r="15" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="216" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">T₂</text>

    <!-- Observation edges -->
    <line x1="80" y1="129" x2="72" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="148" y1="129" x2="72" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="148" y1="129" x2="148" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="216" y1="129" x2="148" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="80" y1="129" x2="220" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="216" y1="129" x2="220" y2="185" stroke="#059669" stroke-width="1.5" stroke-dasharray="3,2"/>

    <!-- Landmark nodes -->
    <polygon points="72,185 59,209 85,209" fill="#d1fae5" stroke="#059669" stroke-width="1.8"/>
    <text x="72" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">p₁</text>
    <polygon points="148,185 135,209 161,209" fill="#d1fae5" stroke="#059669" stroke-width="1.8"/>
    <text x="148" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">p₂</text>
    <polygon points="220,185 207,209 233,209" fill="#d1fae5" stroke="#059669" stroke-width="1.8"/>
    <text x="220" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">p₃</text>

    <text x="142" y="232" text-anchor="middle" font-size="10.5" fill="#1e40af">BA(ML): 관측 항 J_y,jk 만 포함</text>
    <text x="142" y="249" text-anchor="middle" font-size="10.5" font-weight="600" fill="#c2410c">SLAM(MAP): + 모션 사전분포 J_v,k</text>

    <!-- Arrow 1 -> 2 -->
    <line x1="266" y1="162" x2="296" y2="162" stroke="#334155" stroke-width="2" marker-end="url(#arr10)"/>
    <text x="281" y="152" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">선형화</text>

    <!-- Panel 2: Arrowhead Hessian -->
    <rect x="300" y="60" width="262" height="205" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="431" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">2. 화살촉 헤시안 (Arrowhead A)</text>

    <!-- Matrix visualization -->
    <rect x="330" y="96" width="136" height="136" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
    <!-- A11 (6K x 6K, block tridiagonal) -->
    <rect x="331" y="97" width="44" height="44" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
    <rect x="334" y="100" width="13" height="13" fill="#2563eb"/>
    <rect x="347" y="100" width="10" height="10" fill="#93c5fd"/>
    <rect x="334" y="113" width="10" height="10" fill="#93c5fd"/>
    <rect x="347" y="113" width="13" height="13" fill="#2563eb"/>
    <rect x="360" y="113" width="10" height="10" fill="#93c5fd"/>
    <rect x="347" y="126" width="10" height="10" fill="#93c5fd"/>
    <rect x="360" y="126" width="13" height="13" fill="#2563eb"/>
    <!-- A12 -->
    <rect x="375" y="97" width="90" height="44" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
    <text x="420" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">A₁₂ (관측 결합)</text>
    <!-- A12^T -->
    <rect x="331" y="141" width="44" height="90" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
    <text x="353" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">A₁₂ᵀ</text>
    <!-- A22 (3M x 3M block diagonal!) -->
    <rect x="375" y="141" width="90" height="90" fill="#ecfdf5" stroke="#059669" stroke-width="1"/>
    <rect x="380" y="146" width="14" height="14" fill="#059669"/>
    <rect x="396" y="162" width="14" height="14" fill="#059669"/>
    <rect x="412" y="178" width="14" height="14" fill="#059669"/>
    <rect x="428" y="194" width="14" height="14" fill="#059669"/>
    <rect x="444" y="210" width="14" height="14" fill="#059669"/>
    <text x="434" y="164" text-anchor="middle" font-size="10" font-weight="700" fill="#065f46">A₂₂</text>
    <text x="434" y="177" text-anchor="middle" font-size="9" fill="#047857">(3×3 블록대각)</text>

    <!-- Vector labels -->
    <text x="514" y="120" text-anchor="middle" font-size="11" font-weight="600" fill="#1e3a8a">δx₁ = ε (6K)</text>
    <text x="514" y="142" text-anchor="middle" font-size="10" fill="#475569">포즈 섭동</text>
    <text x="514" y="182" text-anchor="middle" font-size="11" font-weight="600" fill="#065f46">δx₂ = ζ (3M)</text>
    <text x="514" y="204" text-anchor="middle" font-size="10" fill="#475569">랜드마크 섭동</text>
    <text x="431" y="252" text-anchor="middle" font-size="10.5" font-weight="600" fill="#065f46">랜드마크 간 직접 결합 없음 → A₂₂⁻¹는 O(M)!</text>

    <!-- Arrow 2 -> 3 -->
    <line x1="562" y1="162" x2="592" y2="162" stroke="#334155" stroke-width="2" marker-end="url(#arr10)"/>
    <text x="577" y="152" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">소거</text>

    <!-- Panel 3: Schur Complement -->
    <rect x="596" y="60" width="266" height="205" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="729" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">3. 슈어 보완 (Schur Complement)</text>

    <rect x="610" y="96" width="238" height="58" rx="6" fill="#ffffff" stroke="#fb923c" stroke-width="1.5"/>
    <text x="729" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#9a3412">Step A: 축소 카메라 방정식 (포즈만 계산)</text>
    <text x="729" y="133" text-anchor="middle" font-size="10.5" fill="#1e293b">(A₁₁ − A₁₂A₂₂⁻¹A₁₂ᵀ) δx₁* = b₁ − A₁₂A₂₂⁻¹b₂</text>
    <text x="729" y="148" text-anchor="middle" font-size="9.5" fill="#c2410c">크기 6K × 6K (공시성 그래프 Fill-in 발생)</text>

    <rect x="610" y="164" width="238" height="48" rx="6" fill="#ffffff" stroke="#fb923c" stroke-width="1.5"/>
    <text x="729" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#065f46">Step B: 후진 대입 (랜드마크 복원)</text>
    <text x="729" y="201" text-anchor="middle" font-size="10.5" fill="#1e293b">δx₂* = A₂₂⁻¹ (b₂ − A₁₂ᵀ δx₁*)</text>

    <text x="729" y="233" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9a3412">계산량: O((K+M)³) → O(K³ + K²M)</text>
    <text x="729" y="250" text-anchor="middle" font-size="10" fill="#475569">공분산 A⁻¹ 필요 시: 블록 Cholesky (A = UUᵀ)</text>

    <!-- Bottom bar: Manifold update -->
    <rect x="18" y="280" width="844" height="56" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="440" y="302" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">반복 매니폴드 업데이트 (Gauss-Newton on SE(3) × ℝ³ᴹ)</text>
    <text x="440" y="324" text-anchor="middle" font-size="11.5" fill="#334155">T_op,k ← exp(ε_k*∧) T_op,k  (SE(3) 폐쇄성 유지)    |    p_op,j ← p_op,j + D ζ_j*  (동차좌표 4번째 성분=1 유지)</text>
  </svg>
  <p class="diagram-caption">그림 1. 번들 조정(BA)과 배치 SLAM의 팩터 그래프 구조, 화살촉(Arrowhead) 헤시안 행렬의 블록 희소성, 슈어 보완을 통한 축소 카메라 방정식 유도 및 매니폴드 업데이트 흐름</p>
</div>

## 3. 개념적 동기 및 물리적 직관
Ch. 9의 포인트클라우드 추적(Point-Cloud Tracking)과 포즈 그래프 완화(Pose-Graph Relaxation)에서 우리는 두 가지 극단을 다루었다. 전자는 랜드마크의 3차원 좌표를 미리 정확히 안다고 가정했고, 후자는 랜드마크를 아예 상태 변수에서 배제한 채 포즈 간 상대 변환 측정치만 다루었다. 그러나 실제 미지의 환경을 주행하는 드론·모바일 로봇이나 항공 사진 모자이크(Photogrammetry)에서는 **로봇이 어디에 있었는지($T_k$)도 모르고, 관측된 특징점들이 공간상 어디에 있는지($p_j$)도 모른다.**

이 두 미지수를 동시에 추정하는 문제가 **자세-랜드마크 동시 추정(Pose-and-Point Estimation)**이며, 두 분야에서 독립적으로 발전했으나 수학적으로는 본질적으로 동일한 최적화 문제로 귀결된다.

- **번들 조정(Bundle Adjustment, BA)**: 항공사진 측량(Brown, 1958)과 컴퓨터 비전(Triggs et al., 2000)에서 유래한 용어로, 각 3차원 점과 카메라 광학 중심을 잇는 **광선 다발(Bundle of Rays)**이 이미지 평면의 관측 픽셀과 가장 잘 일치하도록 카메라 포즈와 3차원 점 좌표를 동시에 조정한다. 모션 모델(사전분포)을 쓰지 않는 **최대우도(Maximum Likelihood, ML)** 문제다.
- **배치 SLAM(Batch Simultaneous Localization and Mapping)**: 로보틱스(Lu & Milios, 1997; Thrun & Montemerlo, 2005)에서 발전한 프레임워크로, BA 목적함수에 로봇의 **모션 모델(오도메트리·속도 입력)과 초기 자세 사전분포**를 추가한 **최대사후확률(Maximum a Posteriori, MAP)** 문제다.

### 주요 기호 및 공간 정의 요약
| 기호 | 차원 / 공간 | 물리적 의미 |
|---|---|---|
| $T_k = T_{v_k i}$ | $SE(3) \subset \mathbb{R}^{4\times 4}$ | 시각 $k$에서 관성좌표계 $\mathcal{F}_i$로부터 로봇(차량) 좌표계 $\mathcal{F}_{v_k}$로의 변환행렬 |
| $p_j = [r_i^{p_j i\top},\; 1]^\top$ | $\mathbb{R}^4$ (동차좌표) | 관성좌표계 $\mathcal{F}_i$에서 표현된 $j$번째 3D 포인트 랜드마크 위치 ($j=1,\dots,M$) |
| $z(x_{jk}) = T_k p_j$ | $\mathbb{R}^4$ (동차좌표) | 랜드마크 $j$를 시각 $k$의 로봇 좌표계 $\mathcal{F}_{v_k}$로 변환한 좌표 |
| $s(\cdot)$ | $\mathbb{R}^4 \to \mathbb{R}^{n_y}$ | 비선형 카메라/센서 관측 모델 (예: 스테레오 카메라 $n_y=4$, 거리-방위-고도 $n_y=3$) |
| $y_{jk}, \; R_{jk}$ | $\mathbb{R}^{n_y}, \; \mathbb{R}^{n_y \times n_y}$ | 포즈 $k$에서 랜드마크 $j$를 관측한 측정 벡터와 가우시안 노이즈 공분산 |
| $\epsilon_k \in \mathbb{R}^6$ | $\mathbb{R}^6$ | 포즈 $T_k$에 대한 좌측 리 대수 섭동 ($T_k = \exp(\epsilon_k^\wedge) T_{\mathrm{op},k}$) |
| $\zeta_j \in \mathbb{R}^3$ | $\mathbb{R}^3$ | 랜드마크 $p_j$의 3차원 유클리드 위치 섭동 ($p_j = p_{\mathrm{op},j} + D\zeta_j$) |
| $D$ | $\mathbb{R}^{4\times 3}$ | 팽창 행렬(Dilation Matrix): $[I_3,\; 0_{3\times 1}]^\top$. 동차좌표의 4번째 성분 $1$을 보존 |
| $G_{1,jk}, \; G_{2,jk}$ | $\mathbb{R}^{n_y \times 6}, \; \mathbb{R}^{n_y \times 3}$ | 관측 모델 $g(x_{jk})$의 포즈 자코비안 및 랜드마크 자코비안 |
| $A_{11}, A_{12}, A_{22}$ | $6K\times 6K, \; 6K\times 3M, \; 3M\times 3M$ | 가우스-뉴턴 헤시안 행렬 $A$의 포즈-포즈, 포즈-랜드마크, 랜드마크-랜드마크 블록 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 번들 조정(Bundle Adjustment)의 정식화와 2차 섭동 전개

#### 1) 상태 정의와 가관측성(Gauge Freedom) 처리
관성좌표계 $\mathcal{F}_i$에 고정된 $M$개의 정적 랜드마크와 $K$개의 자유로운 이동 포즈를 추정하는 전체 상태를 다음과 같이 정의한다.

$$x = \{ T_1, \dots, T_K, \; p_1, \dots, p_M \}$$

여기서 **$T_0$는 추정 상태에서 명시적으로 제외하고 고정(anchor)**한다는 점이 매우 중요하다. 모든 관측은 로봇과 랜드마크 사이의 상대 기하학 $T_k p_j$에만 의존하므로, 임의의 강체 변환 $T_{\mathrm{gauge}} \in SE(3)$에 대해 모든 포즈를 $T_k' = T_k T_{\mathrm{gauge}}^{-1}$로, 모든 랜드마크를 $p_j' = T_{\mathrm{gauge}} p_j$로 동시에 이동시켜도 관측값 $T_k' p_j' = T_k p_j$는 전혀 변하지 않는다. 이를 **게이지 자유도(Gauge Freedom)**라 하며, 고정 기준 포즈 $T_0$를 설정하지 않으면 시스템은 비가관측(Unobservable) 상태가 되어 헤시안 행렬 $A$가 특이(Singular)해진다.

#### 2) 합성 관측 모델과 매니폴드 섭동
포즈 $k$에서 랜드마크 $j$를 관측할 때의 비선형 관측 모델은 두 함수의 합성(Composition) $g = s \circ z$로 분해된다.

$$y_{jk} = g(x_{jk}) + n_{jk}, \qquad n_{jk} \sim \mathcal{N}(0, R_{jk})$$

$$z(x_{jk}) = T_k p_j, \qquad g(x_{jk}) = s(z(x_{jk}))$$

여기서 $x_{jk} = \{T_k, p_j\}$이다. 이제 동작점(Operating Point) $x_{\mathrm{op}} = \{T_{\mathrm{op},1}, \dots, T_{\mathrm{op},K}, p_{\mathrm{op},1}, \dots, p_{\mathrm{op},M}\}$ 근방에서 다음과 같이 **제약 조건을 보존하는 섭동(Perturbation)**을 도입한다.

$$T_k = \exp(\epsilon_k^\wedge) T_{\mathrm{op},k} \approx \left( I + \epsilon_k^\wedge + \frac{1}{2}\epsilon_k^\wedge \epsilon_k^\wedge \right) T_{\mathrm{op},k}$$

$$p_j = p_{\mathrm{op},j} + D \zeta_j, \qquad D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix} \in \mathbb{R}^{4\times 3}$$

전체 섭동 벡터는 포즈 섭동 $\epsilon$을 위쪽, 랜드마크 섭동 $\zeta$를 아래쪽에 쌓아 구성한다.

$$\delta x = \begin{bmatrix} \delta x_1 \\ \delta x_2 \end{bmatrix} = \begin{bmatrix} \epsilon_1^\top & \cdots & \epsilon_K^\top & \zeta_1^\top & \cdots & \zeta_M^\top \end{bmatrix}^\top \in \mathbb{R}^{6K + 3M}, \qquad \delta x_{jk} = \begin{bmatrix} \epsilon_k \\ \zeta_j \end{bmatrix} \in \mathbb{R}^9$$

#### 3) 1차 및 2차 섭동 전개 (자코비안 유도)
$z(x_{jk}) = T_k p_j$에 위의 2차 근사식을 대입하고 3차 이상 고차항($O(\Vert \delta x \Vert^3)$)을 버리면 다음과 같이 전개된다.

$$z(x_{jk}) \approx \left( I + \epsilon_k^\wedge + \frac{1}{2}\epsilon_k^\wedge \epsilon_k^\wedge \right) T_{\mathrm{op},k} (p_{\mathrm{op},j} + D \zeta_j)$$

$$z(x_{jk}) \approx T_{\mathrm{op},k} p_{\mathrm{op},j} + \epsilon_k^\wedge T_{\mathrm{op},k} p_{\mathrm{op},j} + T_{\mathrm{op},k} D \zeta_j + \frac{1}{2}\epsilon_k^\wedge \epsilon_k^\wedge T_{\mathrm{op},k} p_{\mathrm{op},j} + \epsilon_k^\wedge T_{\mathrm{op},k} D \zeta_j$$

이제 Ch. 8에서 배운 핵심 리 대수 연산자 항등식 **$\epsilon^\wedge p \equiv p^\odot \epsilon$** (임의의 동차벡터 $p = [r^\top, \eta]^\top \in \mathbb{R}^4$에 대해 $p^\odot = \begin{bmatrix} \eta I_3 & -r^\wedge \\ 0^\top & 0^\top \end{bmatrix} \in \mathbb{R}^{4\times 6}$)를 적용하면 $\epsilon_k$가 오른쪽으로 빠져나온다! 2차항까지 행렬 형식으로 정리하면 다음과 같다.

$$z(x_{jk}) \approx z(x_{\mathrm{op},jk}) + Z_{jk} \delta x_{jk} + \frac{1}{2} \sum_{i=1}^{4} \mathbf{1}_i \left( \delta x_{jk}^\top Z_{ijk} \delta x_{jk} \right)$$

여기서 $\mathbf{1}_i$는 항등행렬의 $i$번째 열벡터이며, 1차 자코비안 $Z_{jk} \in \mathbb{R}^{4\times 9}$와 2차 헤시안 블록 $Z_{ijk} \in \mathbb{R}^{9\times 9}$는 다음과 같다.

$$Z_{jk} = \begin{bmatrix} (T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot & T_{\mathrm{op},k} D \end{bmatrix}, \qquad Z_{ijk} = \begin{bmatrix} \mathbf{1}_i^\circledcirc (T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot & \mathbf{1}_i^\circledcirc T_{\mathrm{op},k} D \\ (\mathbf{1}_i^\circledcirc T_{\mathrm{op},k} D)^\top & 0 \end{bmatrix}$$

여기에 비선형 카메라 모델 $s(\cdot)$에 대한 다변수 연쇄법칙(Chain Rule)을 2차 미분까지 적용한다. 카메라 자코비안과 헤시안을 각각

$$S_{jk} = \left.\frac{\partial s}{\partial z}\right|_{z(x_{\mathrm{op},jk})} \in \mathbb{R}^{n_y \times 4}, \qquad S_{ijk} = \left.\frac{\partial^2 s_i}{\partial z \, \partial z^\top}\right|_{z(x_{\mathrm{op},jk})} \in \mathbb{R}^{4\times 4}$$

로 두면, 전체 관측 모델의 2차 전개는 다음과 같다.

$$g(x_{jk}) \approx g(x_{\mathrm{op},jk}) + G_{jk} \delta x_{jk} + \frac{1}{2} \sum_{i=1}^{n_y} \mathbf{1}_i \left( \delta x_{jk}^\top G_{ijk} \delta x_{jk} \right)$$

여기서 1차 자코비안 $G_{jk} \in \mathbb{R}^{n_y \times 9}$와 2차 계수행렬 $G_{ijk} \in \mathbb{R}^{9\times 9}$는 다음과 같이 결정된다.

$$G_{jk} = S_{jk} Z_{jk} = \begin{bmatrix} G_{1,jk} & G_{2,jk} \end{bmatrix}$$

$$G_{1,jk} = S_{jk} (T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot \in \mathbb{R}^{n_y \times 6} \quad (\text{포즈 자코비안, } F_{jk}\text{로도 표기})$$

$$G_{2,jk} = S_{jk} T_{\mathrm{op},k} D \in \mathbb{R}^{n_y \times 3} \quad (\text{랜드마크 자코비안})$$

$$G_{ijk} = Z_{jk}^\top S_{ijk} Z_{jk} + \sum_{m=1}^{4} (\mathbf{1}_i^\top S_{jk} \mathbf{1}_m) Z_{mjk}$$

- **기하학적 직관**: $G_{1,jk} = S_{jk}(T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot$는 로봇이 미소 트위스트 $\epsilon_k$만큼 움직였을 때 로봇 좌표계 속 점 $T_{\mathrm{op},k} p_{\mathrm{op},j}$가 상대적으로 어떻게 이동하고, 그것이 카메라 픽셀(또는 스테레오 시차)을 얼마나 변화시키는지를 나타낸다. 반대로 $G_{2,jk} = S_{jk} T_{\mathrm{op},k} D$는 관성좌표계의 랜드마크가 $\zeta_j$만큼 움직일 때 $T_{\mathrm{op},k}$의 회전부 $C_{\mathrm{op},k}$에 의해 로봇 좌표계로 회전 변환된 뒤 카메라 픽셀에 미치는 영향을 나타낸다($T_{\mathrm{op},k} D = \begin{bmatrix} C_{\mathrm{op},k} \\ 0^\top \end{bmatrix}$).

---

### 4.2 최대우도(ML) 최적화: 풀 뉴턴(Full Newton) vs 가우스-뉴턴(Gauss-Newton)

재투영 오차(Reprojection Error)를 $e_{y,jk}(x) = y_{jk} - g(x_{jk})$로 정의하면, BA의 최대우도 목적함수는 마할라노비스 노름의 합으로 주어진다.

$$J(x) = \frac{1}{2} \sum_{j,k} e_{y,jk}(x)^\top R_{jk}^{-1} e_{y,jk}(x)$$

(랜드마크 $j$가 포즈 $k$에서 관측되지 않았다면 해당 $(j,k)$ 항은 합에서 제외한다.) 앞서 유도한 2차 근사를 $e_{y,jk}(x)$에 대입하고 투영 행렬 $\delta x_{jk} = P_{jk} \delta x$를 사용해 $J(x)$를 $\delta x$에 대해 2차까지 전개하면 다음의 이차 근사 모델을 얻는다.

$$J(x) \approx J(x_{\mathrm{op}}) - b^\top \delta x + \frac{1}{2} \delta x^\top A \delta x$$

여기서 기울기 항 $b$와 정확한 풀 뉴턴(Full Newton) 헤시안 $A$는 다음과 같다.

$$b = \sum_{j,k} P_{jk}^\top G_{jk}^\top R_{jk}^{-1} e_{y,jk}(x_{\mathrm{op}})$$

$$A = \sum_{j,k} P_{jk}^\top \left( G_{jk}^\top R_{jk}^{-1} G_{jk} - \underbrace{\sum_{i=1}^{n_y} \left( \mathbf{1}_i^\top R_{jk}^{-1} e_{y,jk}(x_{\mathrm{op}}) \right) G_{ijk}}_{\text{Gauss-Newton이 생략하는 2차 잔차 항}} \right) P_{jk}$$

#### 가우스-뉴턴(Gauss-Newton) 근사와 정규방정식
실제 BA에서는 위의 2차 잔차 항을 생략하는 **가우스-뉴턴 근사**를 사용한다. 그 이유는 세 가지다.
1. **계산 비용 절감**: 카메라 2차 편미분 $S_{ijk}$와 3차원 텐서 성격의 $G_{ijk}$를 계산할 필요가 없다.
2. **양반정치(PSD) 보장**: $G_{jk}^\top R_{jk}^{-1} G_{jk} \succeq 0$이므로 (가관측성만 만족하면) $A \succ 0$가 보장되어 탐색 방향이 항상 하강 방향(Descent Direction)이 된다. 반면 2차 잔차 항을 포함하면 오차가 큰 초기 구간에서 헤시안이 부정치(Indefinite)가 되어 수치적으로 발산할 위험이 있다.
3. **최적점 근방 일치성**: 최적해 근방에서는 잔차 $e_{y,jk}(x_{\mathrm{op}})$가 작거나 평균 0인 노이즈에 가까워져 2차 항이 상쇄된다.

따라서 매 반복마다 푸는 가우스-뉴턴 정규방정식은 다음과 같다.

$$\underbrace{G^\top R^{-1} G}_{A} \, \delta x^* = \underbrace{G^\top R^{-1} e_y(x_{\mathrm{op}})}_{b}$$

여기서 전체 자코비안 $G = \begin{bmatrix} G_1 & G_2 \end{bmatrix}$를 포즈 블록 $G_1$과 랜드마크 블록 $G_2$로 분할하면, 헤시안 $A$는 다음과 같은 $2\times 2$ 블록 행렬이 된다.

$$A = \begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} = \begin{bmatrix} G_1^\top R^{-1} G_1 & G_1^\top R^{-1} G_2 \\ G_2^\top R^{-1} G_1 & G_2^\top R^{-1} G_2 \end{bmatrix}$$

> **일반 SLAM 문헌과의 기호 대응**: Barfoot은 블록을 $(A_{11}, A_{12}, A_{22})$와 $(\delta x_1^*, \delta x_2^*)$, $(b_1, b_2)$로 표기한다. 이는 컴퓨터 비전·SLAM 문헌에서 자주 쓰는 표기 $\begin{bmatrix} A & B \\ B^\top & D \end{bmatrix} \begin{bmatrix} \delta x_p^* \\ \delta x_m^* \end{bmatrix} = \begin{bmatrix} a \\ b \end{bmatrix}$와 정확히 1:1 대응된다 ($A \leftrightarrow A_{11}$, $B \leftrightarrow A_{12}$, $D \leftrightarrow A_{22}$, $\delta x_p^* \leftrightarrow \delta x_1^*$, $\delta x_m^* \leftrightarrow \delta x_2^*$).

각 블록의 원소를 직접 곱해 전개하면 놀라운 희소 구조가 드러난다.

$$A_{11} = \mathrm{diag}(A_{11,1}, \dots, A_{11,K}), \qquad A_{11,k} = \sum_{j=1}^{M} G_{1,jk}^\top R_{jk}^{-1} G_{1,jk} \in \mathbb{R}^{6\times 6}$$

$$A_{12} = \begin{bmatrix} A_{12,11} & \cdots & A_{12,M1} \\ \vdots & \ddots & \vdots \\ A_{12,1K} & \cdots & A_{12,MK} \end{bmatrix}, \qquad A_{12,jk} = G_{1,jk}^\top R_{jk}^{-1} G_{2,jk} \in \mathbb{R}^{6\times 3}$$

$$A_{22} = \mathrm{diag}(A_{22,1}, \dots, A_{22,M}), \qquad A_{22,j} = \sum_{k=0}^{K} G_{2,jk}^\top R_{jk}^{-1} G_{2,jk} \in \mathbb{R}^{3\times 3}$$

해 $\delta x^* = [\epsilon_1^{*\top}, \dots, \epsilon_K^{*\top}, \zeta_1^{*\top}, \dots, \zeta_M^{*\top}]^\top$를 구한 뒤에는 매니폴드 업데이트를 수행하고 수렴할 때까지 반복한다.

$$T_{\mathrm{op},k} \leftarrow \exp(\epsilon_k^{*\wedge}) T_{\mathrm{op},k}, \qquad p_{\mathrm{op},j} \leftarrow p_{\mathrm{op},j} + D \zeta_j^*$$

---

### 4.3 화살촉(Arrowhead) 희소성과 슈어 보완(Schur Complement) 트릭

#### 1) 왜 $A_{22}$는 항상 $3\times 3$ 블록 대각 행렬인가?
모든 관측 $y_{jk}$는 **오직 하나의 포즈 $T_k$와 오직 하나의 랜드마크 $p_j$** 사이의 관계만을 제약한다. 랜드마크 $j_1$과 랜드마크 $j_2$($j_1 \neq j_2$)를 동시에 포함하는 관측 항이 전혀 없기 때문에, $G_2$의 각 행에는 단 하나의 랜드마크 열 블록만 0이 아니다. 따라서 $A_{22} = G_2^\top R^{-1} G_2$의 비대각 블록은 항등적으로 0이며, **각 랜드마크당 독립적인 $3\times 3$ 대칭 양정치 행렬 $A_{22,j}$만 대각선에 배치되는 완벽한 블록 대각 행렬**이 된다.

전형적인 시각 BA/SLAM 문제에서는 포즈 수 $K$보다 랜드마크 수 $M$이 압도적으로 크다($M \gg K$, 예: $K = 100$ 키프레임, $M = 10{,}000$ 특징점). 따라서 $A$의 희소 패턴을 그려보면 왼쪽 위가 작고 오른쪽 아래로 긴 대각 꼬리가 뻗어 있는 **화살촉(Arrowhead) 형태**가 된다.

#### 2) 슈어 보완 유도 (Reduced Camera System)
정규방정식

$$\begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} \begin{bmatrix} \delta x_1^* \\ \delta x_2^* \end{bmatrix} = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}$$

의 양변 왼쪽에 블록 가우스 소거 행렬 $\begin{bmatrix} I & -A_{12} A_{22}^{-1} \\ 0 & I \end{bmatrix}$를 곱한다. 이 행렬은 행렬식이 $1$인 가역행렬이므로 방정식의 해집합을 전혀 바꾸지 않는다.

$$\begin{bmatrix} I & -A_{12} A_{22}^{-1} \\ 0 & I \end{bmatrix} \begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} \begin{bmatrix} \delta x_1^* \\ \delta x_2^* \end{bmatrix} = \begin{bmatrix} I & -A_{12} A_{22}^{-1} \\ 0 & I \end{bmatrix} \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}$$

블록 행렬 곱셈을 전개하면 우상단 블록이 $A_{12} - A_{12} A_{22}^{-1} A_{22} = 0$으로 깔끔히 소거된다!

$$\begin{bmatrix} A_{11} - A_{12} A_{22}^{-1} A_{12}^\top & 0 \\ A_{12}^\top & A_{22} \end{bmatrix} \begin{bmatrix} \delta x_1^* \\ \delta x_2^* \end{bmatrix} = \begin{bmatrix} b_1 - A_{12} A_{22}^{-1} b_2 \\ b_2 \end{bmatrix}$$

이제 방정식은 두 단계로 완벽하게 분리된다.

- **Step 1 — 축소 카메라 방정식(Reduced Camera System) 풀이**:
  $$\underbrace{\left( A_{11} - A_{12} A_{22}^{-1} A_{12}^\top \right)}_{S \in \mathbb{R}^{6K \times 6K}} \delta x_1^* = b_1 - A_{12} A_{22}^{-1} b_2$$
  여기서 $S = A_{11} - A_{12} A_{22}^{-1} A_{12}^\top$를 $A$에서 $A_{22}$에 대한 **슈어 보완(Schur Complement)**이라 부른다.
- **Step 2 — 후진 대입(Back-Substitution)으로 랜드마크 복원**:
  $$\delta x_2^* = A_{22}^{-1} \left( b_2 - A_{12}^\top \delta x_1^* \right)$$

#### 3) 계산 복잡도 극적 비교
$A_{22} = \mathrm{diag}(A_{22,1}, \dots, A_{22,M})$이므로 역행렬 $A_{22}^{-1} = \mathrm{diag}(A_{22,1}^{-1}, \dots, A_{22,M}^{-1})$은 $3\times 3$ 행렬 $M$개를 독립적으로 역변환하는 것뿐이어서 **$O(M)$** 시간에 끝난다! 각 단계별 계산량을 비교하면 다음과 같다.

| 해법 단계 | 연산 내용 | 시간 복잡도 | 예시 ($K=100, M=10{,}000$) |
|---|---|---|---|
| 밀집(Dense) 직접 해법 | $(6K+3M) \times (6K+3M)$ 선형계 풀이 | $O((6K+3M)^3) = O((K+M)^3)$ | $\approx (30{,}600)^3 \approx 2.9 \times 10^{13}$ |
| 슈어 보완: $A_{22}^{-1}$ | $3\times 3$ 블록 $M$개 역행렬 | $O(M)$ | $\approx 2.7 \times 10^5$ |
| 슈어 보완: $S = A_{11} - A_{12} A_{22}^{-1} A_{12}^\top$ | $6K \times 3M$과 $3M \times 6K$ 곱 | $O(K^2 M)$ (최악; 실제는 관측 희소성으로 더 작음) | $\approx 10^8$ (상수배 포함) |
| 슈어 보완: $S \delta x_1^* = \tilde{b}_1$ | $6K \times 6K$ 축소 선형계 풀이 | $O(K^3)$ | $\approx (600)^3 \approx 2.2 \times 10^8$ |
| 슈어 보완: 후진 대입 $\delta x_2^*$ | $A_{22}^{-1}(b_2 - A_{12}^\top \delta x_1^*)$ | $O(KM)$ | $\approx 10^6$ |
| **슈어 보완 총합** | **Sparse Bundle Adjustment** | **$O(K^3 + K^2 M)$** | **약 $10^5$배 이상 가속!** |

#### 4) 공시성 그래프(Co-visibility Graph)와 Fill-in의 기하학적 해석
$A_{12} A_{22}^{-1} A_{12}^\top$의 $(k_1, k_2)$ 번째 $6\times 6$ 블록을 전개해 보자.

$$\left( A_{12} A_{22}^{-1} A_{12}^\top \right)_{k_1, k_2} = \sum_{j=1}^{M} A_{12, j k_1} A_{22, j}^{-1} A_{12, j k_2}^\top$$

이 항은 **포즈 $k_1$과 포즈 $k_2$가 적어도 하나의 공통 랜드마크 $j$를 함께 관측(Co-observe)했을 때만 0이 아니다!** 즉, 랜드마크 $p_j$를 확률적으로 주변화(Marginalize)해 소거하는 대가로, $p_j$를 함께 바라본 모든 카메라 포즈들 사이에 직접적인 정보 결합(Edge, 즉 **Fill-in**)이 생성된다. 이것이 시각 SLAM에서 말하는 **공시성 그래프(Co-visibility Graph)**의 정확한 대수적 정의다.

---

### 4.4 블록 촐레스키 분해(Block Cholesky Decomposition)와 사후 공분산 $A^{-1}$

슈어 보완은 $\delta x^*$를 구하는 데 매우 빠르지만, **사후 공분산 행렬 $A^{-1}$**(로봇 포즈와 랜드마크 추정치의 불확실성)을 직접 주지는 않는다. Barfoot은 대칭 양정치 행렬 $A$를 상삼각 행렬 $U$로 분해하는 **역순 블록 촐레스키 분해** $A = U U^\top$를 대안으로 제시한다.

$$\begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} = \begin{bmatrix} U_{11} & U_{12} \\ 0 & U_{22} \end{bmatrix} \begin{bmatrix} U_{11}^\top & 0 \\ U_{12}^\top & U_{22}^\top \end{bmatrix} = \begin{bmatrix} U_{11} U_{11}^\top + U_{12} U_{12}^\top & U_{12} U_{22}^\top \\ U_{22} U_{12}^\top & U_{22} U_{22}^\top \end{bmatrix}$$

블록별로 아래에서 위로 비교하면 다음 3단계를 얻는다.

1. $U_{22} U_{22}^\top = A_{22}$: $A_{22}$가 $3\times 3$ 블록 대각이므로 $U_{22}$ 역시 $3\times 3$ 상삼각 블록 대각 행렬로 $O(M)$에 구한다.
2. $U_{12} U_{22}^\top = A_{12} \implies U_{12} = A_{12} U_{22}^{-\top}$: $U_{22}$가 블록 대각이므로 매우 저렴하다.
3. $U_{11} U_{11}^\top = A_{11} - U_{12} U_{12}^\top$: 여기서 대입해 보면 놀랍게도
   $$U_{12} U_{12}^\top = A_{12} U_{22}^{-\top} U_{22}^{-1} A_{12}^\top = A_{12} (U_{22} U_{22}^\top)^{-1} A_{12}^\top = A_{12} A_{22}^{-1} A_{12}^\top$$
   이므로 **$U_{11} U_{11}^\top = A_{11} - A_{12} A_{22}^{-1} A_{12}^\top$는 슈어 보완의 촐레스키 분해와 수학적으로 완전히 동일**하다!

분해 후에는 삼각행렬 역행렬 공식

$$U^{-1} = \begin{bmatrix} U_{11}^{-1} & -U_{11}^{-1} U_{12} U_{22}^{-1} \\ 0 & U_{22}^{-1} \end{bmatrix}$$

을 이용해 $U c = b$ (후진 대입) → $U^\top \delta x^* = c$ (전진 대입)로 $\delta x^*$를 풀 수 있을 뿐만 아니라, **정확한 사후 공분산 행렬 $A^{-1} = U^{-\top} U^{-1}$**까지 닫힌 형태로 얻는다.

$$A^{-1} = \begin{bmatrix} U_{11}^{-\top} U_{11}^{-1} & -U_{11}^{-\top} U_{11}^{-1} U_{12} U_{22}^{-1} \\ -U_{22}^{-\top} U_{12}^\top U_{11}^{-\top} U_{11}^{-1} & U_{22}^{-\top} \left( U_{12}^\top U_{11}^{-\top} U_{11}^{-1} U_{12} + I \right) U_{22}^{-1} \end{bmatrix}$$

- **공분산의 물리적 의미**: 좌상단 블록 $U_{11}^{-\top} U_{11}^{-1} = S^{-1}$은 모든 랜드마크를 주변화한 뒤의 **포즈 주변 공분산(Marginal Pose Covariance)**이며, 우하단 블록을 보면 랜드마크 공분산은 순수 관측 불확실성 $U_{22}^{-\top} U_{22}^{-1} = A_{22}^{-1}$에 **로봇 포즈 불확실성이 전파된 항** $U_{22}^{-\top} U_{12}^\top S^{-1} U_{12} U_{22}^{-1} \succeq 0$이 더해져 커짐을 정확히 보여준다!

---

### 4.5 미결정 BA에서의 포즈 보간(Pose Interpolation) 예제

롤링 셔터 카메라(Rolling-Shutter Camera)나 회전식 LiDAR처럼 **센서가 움직이면서 점을 순차적으로 스캔**하면, 매 관측 시각마다 독립된 6-DoF 포즈 변수를 둘 경우 랜드마크 수가 부족해 $A$가 비가역(Singular)이 된다. Barfoot(Section 10.1.5)은 3개의 비공선 랜드마크와 2개의 자유 포즈($T_1, T_2$, 고정 $T_0$) 예제로 두 가지 해결책을 대비한다.

1. **사전분포 페널티(MAP / SLAM 접근)**: 궤적의 매끄러움에 확률적 모션 사전분포를 추가한다 (4.6절 및 Ch. 11로 발전).
2. **하드 구속 보간(ML + Interpolation 접근)**: 구간 $[t_0, t_2]$에서 등속 운동을 가정해 중간 포즈 $T_1$을 $T_2$의 함수로 제약한다.

보간 비율 $\alpha = \frac{t_1 - t_0}{t_2 - t_0} \in [0, 1]$에 대해 $T_1 = T_2^\alpha = \exp(\alpha \ln(T_2))$로 두고, $T_2 = \exp(\epsilon^\wedge) T_{\mathrm{op}}$의 섭동을 전파하면 Ch. 8의 보간 자코비안 $\mathcal{A}(\alpha, \xi_{\mathrm{op}})$ ($\xi_{\mathrm{op}} = \ln(T_{\mathrm{op}})^\vee$)을 통해 다음 관계가 성립한다.

$$T_1 = (\exp(\epsilon^\wedge) T_{\mathrm{op}})^\alpha \approx \left( I + (\mathcal{A}(\alpha, \xi_{\mathrm{op}})\epsilon)^\wedge \right) T_{\mathrm{op}}^\alpha \implies \epsilon_1 = \mathcal{A}(\alpha, \xi_{\mathrm{op}}) \epsilon$$

따라서 원래 섭동 $\delta x = [\epsilon_1^\top, \epsilon_2^\top, \zeta_1^\top, \zeta_2^\top, \zeta_3^\top]^\top$는 축소 섭동 $\delta x' = [\epsilon^\top, \zeta_1^\top, \zeta_2^\top, \zeta_3^\top]^\top$와 **보간 행렬(Interpolation Matrix)** $\mathcal{I}$로 연결된다.

$$\delta x = \mathcal{I} \, \delta x', \qquad \mathcal{I} = \begin{bmatrix} \mathcal{A}(\alpha, \xi_{\mathrm{op}}) & 0 & 0 & 0 \\ I & 0 & 0 & 0 \\ 0 & I & 0 & 0 \\ 0 & 0 & I & 0 \\ 0 & 0 & 0 & I \end{bmatrix}$$

이를 이차 목적함수에 대입하면 축소 정규방정식은 다음과 같다.

$$A' \delta x'^* = b', \qquad A' = \mathcal{I}^\top A \mathcal{I}, \qquad b' = \mathcal{I}^\top b$$

핵심은 **보간 행렬 $\mathcal{I}$를 좌우에 곱해도 우하단 랜드마크 블록 $A_{22}$의 블록 대각성이 전혀 훼손되지 않아 $A'$가 여전히 화살촉 행렬을 유지한다**는 점이다! 이 아이디어는 Ch. 11 연속시간 상태추정(STEAM)에서 가우시안 프로세스(GP) 보간으로 일반화된다.

---

### 4.6 배치 MAP SLAM (Batch SLAM: 모션 사전분포의 결합)

이제 BA(ML)에 로봇의 모션 입력과 초기 포즈 사전분포를 결합해 **배치 SLAM(MAP)**으로 확장한다.

#### 1) 상태·입력 정의와 게이지 처리
초기 포즈에 대한 사전분포 $(\check{T}_0, \check{P}_0)$와 연속 시각 간 체간 일반화 속도 입력 $\varpi_k \in \mathbb{R}^6$ ($k=1,\dots,K$)이 주어지면, 이제 **$T_0$도 추정 상태에 포함**시킬 수 있다(하드 고정 대신 소프트 사전분포로 게이지 자유도 해소).

$$x = \{ T_0, T_1, \dots, T_K, \; p_1, \dots, p_M \}, \qquad v = \{ \check{T}_0, \; \varpi_1, \dots, \varpi_K \}$$

#### 2) 통합 배치 MAP 시스템 유도
모션 오차 $e_v(x_{\mathrm{op}})$와 관측 오차 $e_y(x_{\mathrm{op}})$를 하나의 거대한 잔차 벡터로 쌓아 올린다.

$$\delta x = \begin{bmatrix} \delta x_1 \\ \delta x_2 \end{bmatrix}, \qquad H = \begin{bmatrix} F^{-1} & 0 \\ G_1 & G_2 \end{bmatrix}, \qquad W = \begin{bmatrix} Q & 0 \\ 0 & R \end{bmatrix}, \qquad e(x_{\mathrm{op}}) = \begin{bmatrix} e_v(x_{\mathrm{op}}) \\ e_y(x_{\mathrm{op}}) \end{bmatrix}$$

여기서 공분산 블록은 $Q = \mathrm{diag}(\check{P}_0, Q_1, \dots, Q_K)$와 $R = \mathrm{diag}(R_{10}, \dots, R_{MK})$이며, 모션 오차와 리프티드 역전달 행렬 $F^{-1}$ (Ch. 9.2.5 유도 결과)는 다음과 같다.

$$e_{v,k}(x_{\mathrm{op}}) = \begin{cases} \ln\!\left(\check{T}_0 T_{\mathrm{op},0}^{-1}\right)^\vee & k = 0 \\[6pt] \ln\!\left(\exp\!\left((t_k - t_{k-1})\varpi_k^\wedge\right) T_{\mathrm{op},k-1} T_{\mathrm{op},k}^{-1}\right)^\vee & k = 1, \dots, K \end{cases}$$

$$F^{-1} = \begin{bmatrix} E_0 & & & \\ -F_0 & E_1 & & \\ & \ddots & \ddots & \\ & & -F_{K-1} & E_K \end{bmatrix}$$

$$E_k = \mathcal{J}(-e_{v,k}(x_{\mathrm{op}}))^{-1}, \qquad F_{k-1} = \mathcal{J}(-e_{v,k}(x_{\mathrm{op}}))^{-1} \mathrm{Ad}\!\left(T_{\mathrm{op},k} T_{\mathrm{op},k-1}^{-1}\right)$$

통합 가우스-뉴턴 정규방정식 $A \delta x^* = b$에서 $A = H^\top W^{-1} H$와 $b = H^\top W^{-1} e(x_{\mathrm{op}})$를 블록 곱셈으로 전개하면 BA와 SLAM의 구조적 차이가 한눈에 드러난다.

$$A = \begin{bmatrix} A_{11} & A_{12} \\ A_{12}^\top & A_{22} \end{bmatrix} = \begin{bmatrix} F^{-\top} Q^{-1} F^{-1} + G_1^\top R^{-1} G_1 & G_1^\top R^{-1} G_2 \\ G_2^\top R^{-1} G_1 & G_2^\top R^{-1} G_2 \end{bmatrix}$$

#### 3) BA vs Batch SLAM 구조적 비교
| 비교 항목 | 번들 조정 (Bundle Adjustment, BA) | 배치 SLAM (Batch MAP SLAM) |
|---|---|---|
| 추정 프레임워크 | 최대우도 (ML): $J = \sum J_{y,jk}$ | 최대사후확률 (MAP): $J = \sum J_{v,k} + \sum J_{y,jk}$ |
| 게이지 자유도 처리 | $T_0$ 고정 (상태에서 제외) | 초기 사전분포 $(\check{T}_0, \check{P}_0)$ 추가 (또는 $T_0$ 고정) |
| 포즈 블록 $A_{11}$ | **블록 대각 (Block-Diagonal)** | **블록 삼중대각 (Block-Tridiagonal)** ($F^{-\top} Q^{-1} F^{-1}$ 기여) |
| 결합 블록 $A_{12}$ 및 랜드마크 블록 $A_{22}$ | 화살촉 구조 ($A_{22}$는 $3\times 3$ 블록 대각) | **BA와 완전히 동일!** (화살촉 희소성 그대로 유지) |
| 무관측(Sensor Blackout) 시 안정성 | 관측 없는 포즈에서 $A$ 특이(해 불가) | 모션 사전분포 덕분에 $A$가 항상 양정치(Well-Conditioned) |
| 팩터 그래프 해석 | 이분 그래프 (포즈–랜드마크 간선만 존재) | 포즈 체인 간선($J_{v,k}$) + 이분 관측 간선($J_{y,jk}$) |

- **주목할 점 ($K \gg M$인 경우)**: 만약 랜드마크보다 포즈 수가 훨씬 많다면($K \gg M$), $A_{22}$ 대신 $A_{11}$의 희소성을 활용하고 싶을 수 있다. 그런데 SLAM에서 $A_{11}$은 블록 삼중대각이므로 **역행렬 $A_{11}^{-1}$은 완전히 밀집(Dense) 행렬**이 된다! 따라서 $A_{11}$ 쪽을 활용하려면 슈어 보완($A_{11}^{-1}$ 계산 필요) 대신 **블록 촐레스키 분해**를 적용해야 희소성(Banded Triangular Factor)을 유지할 수 있다. 대규모 온라인 SLAM에서는 변수 소거 순서를 동적으로 최적화하는 증분 방식(iSAM / iSAM2, Kaess et al., 2008, 2012)이 이를 더욱 일반화한다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 게이지 자유도(Gauge Freedom): 스테레오/RGB-D BA와 단안(Monocular) BA의 비가관측 차원은 왜 다른가?**
> - *생각해볼 점*: 4.1절에서 $T_0$를 고정하면 6개 자유도(회전 3 + 병진 3)가 제거되어 $A$가 가역이 된다고 했다. 만약 센서가 스테레오 카메라가 아니라 **단안 카메라(Monocular Camera, 픽셀 좌표 $(u, v)$만 측정)**라면 $T_0$만 고정해도 $A$가 가역이 될까?
> - *핵심 힌트 및 해설*: 단안 투영 모델 $u = f_u x/z + c_u$, $v = f_v y/z + c_v$는 **스케일 불변(Scale-Invariant)**이다. 모든 랜드마크 좌표 $p_j$의 3차원 위치와 모든 카메라 병진 벡터 $r_k$를 임의의 양수 $\lambda > 0$배 늘려도 투영 픽셀 $(u,v)$는 완전히 동일하다! 즉 단안 BA는 $SE(3)$의 6-DoF에 더해 **전역 스케일 1-DoF까지 총 7-DoF의 게이지 자유도($Sim(3)$)**를 가지므로, $T_0$를 고정하더라도 $A$의 영공간(Nullspace) 차원이 1 남아 여전히 특이하다. 따라서 단안 BA에서는 두 번째 포즈 $T_1$까지의 기저선 거리 $\Vert r_1 - r_0 \Vert = 1$을 추가로 고정하거나, 오도메트리/IMU 같은 메트릭 스케일 사전분포를 결합해야 한다.

> **고민 2. 슈어 보완 Fill-in의 대가: 슬라이딩 윈도우(Sliding-Window) VIO/SLAM에서 오래된 포즈와 랜드마크를 주변화하면 왜 희소성이 망가지는가?**
> - *생각해볼 점*: 4.3절에서 $A_{11} - A_{12} A_{22}^{-1} A_{12}^\top$는 랜드마크를 소거할 때 공시성 그래프(Co-visibility Graph)에 해당하는 포즈 쌍 사이에 비대각 블록을 채워 넣는다. 온라인 실시간 SLAM에서 계산량을 제한하려고 가장 오래된 포즈와 그것이 보던 랜드마크들을 슈어 보완으로 영구 주변화(Marginalization)해 버리면 남은 활성 윈도우의 헤시안은 어떻게 변할까?
> - *핵심 힌트 및 해설*: 소거된 오래된 포즈 및 랜드마크와 연결되어 있던 **활성 윈도우 내 모든 포즈들 사이에 밀집(Dense) 사전분포 블록(Marginalization Prior)**이 생성된다! 게다가 이후 반복에서 남은 포즈들의 선형화 지점 $T_{\mathrm{op},k}$가 바뀌면, 고정된 주변화 사전분포의 선형화 지점과 새로운 관측 항의 선형화 지점이 불일치하여 비가관측 방향(예: 전역 Yaw, 위치)에 가짜 정보가 유입되는 **불일치성(Inconsistency)** 문제가 생긴다. 이를 막기 위해 현대 VIO(OKVIS, VINS-Mono 등)는 First-Estimate Jacobian(FEJ)을 쓰거나, 아예 공시성 간선을 희소 근사(Sparsification)한다.

> **고민 3. 풀 뉴턴(Full Newton)의 2차 잔차 항을 버리는 가우스-뉴턴 근사가 오히려 실무에서 더 안정적인 이유는 무엇인가?**
> - *생각해볼 점*: 4.2절의 풀 뉴턴 헤시안 $A_{\mathrm{Newton}} = \sum P_{jk}^\top (G_{jk}^\top R_{jk}^{-1} G_{jk} - \sum_i (\mathbf{1}_i^\top R_{jk}^{-1} e_{y,jk}) G_{ijk}) P_{jk}$은 테일러 전개 관점에서 가우스-뉴턴보다 더 정확하다. 그런데 Barfoot의 각주 3은 "이 항을 추가하면 오히려 수치 안정성이 나빠질 수 있다"고 경고한다. 수학적으로 왜 그럴까?
> - *핵심 힌트 및 해설*: $G_{jk}^\top R_{jk}^{-1} G_{jk}$는 항상 양반정치($\succeq 0$)이므로, 모든 고유값이 0 이상이다. 반면 $G_{ijk}$는 카메라 투영 함수의 2차 도함수로 양의 고유값과 음의 고유값을 모두 가질 수 있고, 잔차 $e_{y,jk}$의 부호에 따라 빼기 항 전체가 음의 고유값을 만들어 $A_{\mathrm{Newton}}$이 **부정치(Indefinite)**가 될 수 있다. 헤시안이 부정치이면 선형방정식 $A \delta x^* = b$의 해가 극솟값이 아니라 안장점(Saddle Point)이나 극댓값 방향으로 튈 수 있다. 특히 초기 추정치가 나쁘거나 아웃라이어(Outlier) 때문에 $\Vert e_{y,jk} \Vert$가 클 때 이 현상이 극심하다. 그래서 실무에서는 가우스-뉴턴에 감쇠 항 $\lambda I$를 더한 **레벤버그-마쿼트(Levenberg-Marquardt, LM)**가 표준으로 쓰인다.

> **고민 4. $K \gg M$ 상황에서의 알고리즘 선택: 왜 SLAM에서는 $A_{11}$에 대해 슈어 보완을 쓰면 안 되고 촐레스키 분해를 써야 하는가?**
> - *생각해볼 점*: 4.3절에서는 $M \gg K$이므로 $A_{22}^{-1}$을 이용한 슈어 보완을 했다. 만약 반대로 로봇이 매우 긴 궤적($K = 10{,}000$)을 주행하면서 아주 적은 수의 비콘(Beacon, $M = 20$)만 관측하는 배치 SLAM 문제라면, $A_{11}$을 소거하는 반대 방향 슈어 보완 $A_{22} - A_{12}^\top A_{11}^{-1} A_{12}$를 쓰는 것은 왜 나쁜 선택일까?
> - *핵심 힌트 및 해설*: 순수 BA에서는 $A_{11}$이 블록 대각이므로 $A_{11}^{-1}$도 블록 대각($O(K)$)이지만, **SLAM에서는 모션 사전분포 $F^{-\top} Q^{-1} F^{-1}$ 때문에 $A_{11}$이 블록 삼중대각(Block-Tridiagonal)**이다. 삼중대각 행렬의 **역행렬 $A_{11}^{-1}$은 모든 원소가 0이 아닌 밀집 행렬($O(K^2)$ 저장공간, $O(K^3)$ 계산량)**이 되어 희소성이 완전히 파괴된다! 반면 블록 촐레스키 분해 $A_{11} = L_{11} L_{11}^\top$를 수행하면 하삼각 인자 $L_{11}$은 원래의 대역폭(Bandwidth)을 그대로 유지하는 **블록 이중대각(Block-Bidiagonal)** 행렬이 되어 $O(K)$ 메모리와 $O(K)$ 연산만으로 선형계를 풀 수 있다.

> **고민 5. 사후 공분산 공식 검증: 랜드마크 불확실성은 포즈가 완벽히 알려졌을 때 어떻게 환원되는가?**
> - *생각해볼 점*: 4.4절에서 유도한 $A^{-1}$의 우하단 랜드마크 공분산 블록 $P_{22} = U_{22}^{-\top} (U_{12}^\top U_{11}^{-\top} U_{11}^{-1} U_{12} + I) U_{22}^{-1}$에서, 만약 모든 포즈에 무한히 강한 사전분포($\check{P}_k \to 0$, 즉 $A_{11} \to \infty$)가 주어져 로봇 궤적을 완벽히 안다고 가정하면 $P_{22}$는 어떤 행렬로 수렴하는가?
> - *핵심 힌트 및 해설*: $A_{11} \to \infty$이면 슈어 보완 $S = U_{11} U_{11}^\top \to \infty$이므로 포즈 공분산 $S^{-1} = U_{11}^{-\top} U_{11}^{-1} \to 0$이 된다. 이를 $P_{22}$에 대입하면 교차 전파 항이 사라지고 $P_{22} \to U_{22}^{-\top} I U_{22}^{-1} = (U_{22} U_{22}^\top)^{-1} = A_{22}^{-1} = \mathrm{diag}(A_{22,1}^{-1}, \dots, A_{22,M}^{-1})$로 정확히 환원된다! 이는 포즈가 완벽히 고정되면 모든 랜드마크 추정치 사이의 상관관계가 사라지고 각 랜드마크가 독립적인 삼각측량(Triangulation) 공분산 $A_{22,j}^{-1}$만 갖게 된다는 물리적 직관과 완벽히 일치한다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **후속 챕터 (Ch. 11 연속시간 상태추정 & STEAM)**: 4.5절의 "포즈 보간 + 화살촉 희소성 보존" 아이디어는 Ch. 11에서 가우시안 프로세스(GP) 기반 연속시간 궤적 추정(STEAM)으로 직결된다. 스캔 중 움직이는 회전식 LiDAR나 롤링 셔터 카메라의 모든 비동기 관측을 $O(1)$ 보간으로 연결하면서도 슈어 보완의 $O(K^3 + K^2 M)$ 효율을 그대로 유지할 수 있다.
- **현대 시각·라이다 SLAM 시스템**: ORB-SLAM3, GTSAM, g2o, Ceres Solver 등 현대 최적화 백엔드의 핵심 엔진이 바로 이 챕터의 슈어 보완(Sparse Bundle Adjustment)과 $SE(3)$ 팩터 그래프다. 또한 [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/paper_2022_xu_fast_lio2.md)처럼 대규모 포인트클라우드를 실시간 처리하는 필터링 방식(IEKF + ikd-Tree)과 배치 최적화 방식(Batch SLAM + Schur Complement)의 계산량·정확도 트레이드오프를 이해하는 기준점이 된다.

## 7. 핵심 정리 체크리스트
- [ ] 합성 관측 모델 $g(x_{jk}) = s(T_k p_j)$에 대해 $SE(3)$ 좌측 섭동과 팽창 행렬 $D$를 사용해 포즈 자코비안 $G_{1,jk} = S_{jk}(T_{\mathrm{op},k} p_{\mathrm{op},j})^\odot$과 랜드마크 자코비안 $G_{2,jk} = S_{jk} T_{\mathrm{op},k} D$를 직접 유도할 수 있다.
- [ ] 풀 뉴턴 헤시안과 가우스-뉴턴 헤시안의 차이를 쓰고, 가우스-뉴턴 근사가 양반정치성과 계산 효율 면에서 갖는 이점을 설명할 수 있다.
- [ ] 화살촉(Arrowhead) 행렬 $A$에서 블록 소거 행렬을 곱해 슈어 보완 축소 방정식 $(A_{11} - A_{12} A_{22}^{-1} A_{12}^\top)\delta x_1^* = b_1 - A_{12} A_{22}^{-1} b_2$을 유도하고, 복잡도가 $O((K+M)^3)$에서 $O(K^3 + K^2 M)$으로 줄어드는 이유를 설명할 수 있다.
- [ ] 랜드마크 소거 시 발생하는 Fill-in 항 $A_{12} A_{22}^{-1} A_{12}^\top$이 공시성 그래프(Co-visibility Graph)를 형성함을 대수적으로 보일 수 있다.
- [ ] BA(ML)에서 배치 SLAM(MAP)으로 확장할 때 $A_{11}$은 블록 대각에서 블록 삼중대각으로 바뀌지만 $A_{12}, A_{22}$와 화살촉 구조는 그대로 보존됨을 증명하고, 게이지 자유도 처리 방식의 차이를 설명할 수 있다.
