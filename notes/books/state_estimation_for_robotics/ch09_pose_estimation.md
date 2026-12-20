---
id: "book-state-estimation-ch09"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 9"
title: "Ch. 9 자세 추정 문제 (Pose Estimation: 포인트클라우드 정합 · 포즈 그래프 · SE_2(3) 관성항법 & IMU 사전적분)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Point-Cloud Alignment", "Wahba Problem", "SVD", "Unit Quaternion", "ICP", "SE(3) EKF", "Invariant EKF", "Pose-Graph Relaxation", "SE_2(3)", "Extended Pose", "Time Machines", "IMU Pre-Integration"]
summary: "기지 환경에서의 3D 자세 추정 핵심 문제 4가지—포인트클라우드 정합(단위 사원수·SVD 행렬식 부호 보정·SE(3) 가우스-뉴턴), 포인트클라우드 추적(SE(3) EKF 및 배치 MAP), 포즈 그래프 완화(희소 그래프 라플라시안과 좌측 자코비안), 그리고 2판 핵심 신설인 확장 포즈 군 SE_2(3) 기반 관성항법·타임머신·IMU 사전적분—을 단계별로 완전 유도"
relations:
  - target: "book-state-estimation-ch08"
    type: "builds_on"
    label: "리 군 응용: 자세 추정"
---

## 1. 챕터 핵심 요약
> Part I(선형·비선형 상태추정)과 Part II(3차원 기하학 및 $SO(3), SE(3)$ 리 군)를 완전히 결합하는 **Ch. 9는 환경 지도가 알려져 있거나 상대 포즈 측정치만 주어졌을 때 로봇의 3D 자세를 추정하는 4대 핵심 문제**를 다룬다. 첫째, ICP와 RANSAC의 핵심 엔진인 **포인트클라우드 정합(Point-Cloud Alignment / 확장 Wahba 문제)**을 단위 사원수 고유값 문제, 회전행렬 SVD(및 반사 방지를 위한 $\det U \det V$ 부호 보정과 전역·국소 극솟값 완전 증명), 그리고 $SE(3)$ 반복 가우스-뉴턴 해법으로 3중 전개한다. 둘째, 시간축으로 확장된 **포인트클라우드 추적**에서 평균은 $SE(3)$ 위에서, 공분산은 $\mathfrak{se}(3)$ 위에서 갱신하는 EKF(및 Invariant EKF와의 관계)와 배치 MAP을 유도한다. 셋째, 루프 폐쇄(Loop Closure)가 포함된 **포즈 그래프 완화(Pose-Graph Relaxation)**의 희소 가우스-뉴턴 해법을 전개한다. 넷째, **2판에서 전면 신설된 9.4절**에서는 회전·위치·속도를 $5\times 5$ 단일 행렬 리 군 **$SE_2(3)$**로 통합하여 관성항법(Inertial Navigation), **타임머신(Time Machines, $\Delta$)** 대수 구조, 그리고 현대 시각-관성 SLAM의 심장인 **IMU 사전적분(IMU Pre-Integration)**을 닫힌형으로 완벽히 유도한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 9 3D 자세 추정 4대 핵심 문제 통합 구조도">
    <defs>
      <marker id="arr09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Title Banner -->
    <rect x="18" y="12" width="844" height="34" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">Ch. 9 리 군(SO(3) · SE(3) · SE₂(3)) 기반 3D 자세 추정 4대 문제 통합 체계</text>

    <!-- Box 1: Point-Cloud Alignment -->
    <rect x="18" y="60" width="200" height="175" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="118" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">9.1 포인트클라우드 정합</text>
    <text x="118" y="99" text-anchor="middle" font-size="10" fill="#1d4ed8">(단일 시각 · Wahba / ICP)</text>
    <line x1="30" y1="108" x2="206" y2="108" stroke="#bfdbfe" stroke-width="1.2"/>
    <text x="118" y="127" text-anchor="middle" font-size="10.5" fill="#1e293b">무게중심 분리: r = p − Cᵀy</text>
    <text x="118" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1e3a8a">• SVD: C* = U S Vᵀ</text>
    <text x="118" y="163" text-anchor="middle" font-size="9.5" fill="#334155">S = diag(1, 1, det U det V)</text>
    <text x="118" y="183" text-anchor="middle" font-size="10.5" fill="#334155">• 사원수: Wq = λ_min q</text>
    <text x="118" y="203" text-anchor="middle" font-size="10.5" fill="#334155">• SE(3) GN: ε* = T M⁻¹ Tᵀ a</text>
    <text x="118" y="223" text-anchor="middle" font-size="9.5" font-weight="600" fill="#1d4ed8">비국소극솟값 증명 완료</text>

    <!-- Box 2: Point-Cloud Tracking -->
    <rect x="234" y="60" width="200" height="175" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="334" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">9.2 포인트클라우드 추적</text>
    <text x="334" y="99" text-anchor="middle" font-size="10" fill="#047857">(시계열 · SE(3) EKF &amp; MAP)</text>
    <line x1="246" y1="108" x2="422" y2="108" stroke="#a7f3d0" stroke-width="1.2"/>
    <text x="334" y="127" text-anchor="middle" font-size="10.5" fill="#1e293b">평균: SE(3) / 공분산: se(3)</text>
    <text x="334" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="#065f46">• EKF 예측: Ť_k = Ξ_k T̂_{k−1}</text>
    <text x="334" y="163" text-anchor="middle" font-size="9.5" fill="#334155">F_{k−1} = Ad(Ξ_k) (상태 무관!)</text>
    <text x="334" y="183" text-anchor="middle" font-size="10.5" fill="#334155">• EKF 보정: T̂_k = exp(ε∧)Ť_k</text>
    <text x="334" y="203" text-anchor="middle" font-size="10.5" fill="#334155">• 배치 MAP: 블록 삼중대각</text>
    <text x="334" y="223" text-anchor="middle" font-size="9.5" font-weight="600" fill="#047857">Invariant EKF 연계 (2판)</text>

    <!-- Box 3: Pose-Graph Relaxation -->
    <rect x="450" y="60" width="195" height="175" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="547" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">9.3 포즈 그래프 완화</text>
    <text x="547" y="99" text-anchor="middle" font-size="10" fill="#c2410c">(상대 포즈 · 루프 폐쇄)</text>
    <line x1="462" y1="108" x2="633" y2="108" stroke="#fed7aa" stroke-width="1.2"/>
    <text x="547" y="127" text-anchor="middle" font-size="10.5" fill="#1e293b">상대 오차 (간선 k → l):</text>
    <text x="547" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="#9a3412">e_kl = ln(T̃_kl T_l T_k⁻¹)∨</text>
    <text x="547" y="168" text-anchor="middle" font-size="10" fill="#334155">자코비안: J(e_kl)⁻¹ &amp; T_kl</text>
    <text x="547" y="188" text-anchor="middle" font-size="10.5" fill="#334155">• 희소 그래프 라플라시안 A</text>
    <text x="547" y="206" text-anchor="middle" font-size="10.5" fill="#334155">• 스패닝 트리 + 회전 초기화</text>
    <text x="547" y="223" text-anchor="middle" font-size="9.5" font-weight="600" fill="#c2410c">T₀ 고정(Anchor)으로 가역성 확보</text>

    <!-- Box 4: Inertial Navigation on SE_2(3) -->
    <rect x="661" y="60" width="201" height="175" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="761" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">9.4 SE₂(3) 관성항법 (2판)</text>
    <text x="761" y="99" text-anchor="middle" font-size="10" fill="#6d28d9">(확장 포즈 · IMU 사전적분)</text>
    <line x1="673" y1="108" x2="850" y2="108" stroke="#ddd6fe" stroke-width="1.2"/>
    <text x="761" y="127" text-anchor="middle" font-size="10.5" fill="#1e293b">T = [C, r, v; 0,1,0; 0,0,1]</text>
    <text x="761" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="#5b21b6">• 5×5 확장 포즈 군 SE₂(3)</text>
    <text x="761" y="166" text-anchor="middle" font-size="10" fill="#334155">• 타임머신 Δ(τ): r ← r + vτ</text>
    <text x="761" y="186" text-anchor="middle" font-size="10.5" fill="#334155">• 중력·IMU 분리 적분</text>
    <text x="761" y="205" text-anchor="middle" font-size="10.5" font-weight="600" fill="#6d28d9">• IMU Pre-Integration!</text>
    <text x="761" y="223" text-anchor="middle" font-size="9.5" fill="#475569">키프레임 재선형화 시 재적분 불필요</text>

    <!-- Connecting flow arrows -->
    <line x1="218" y1="148" x2="234" y2="148" stroke="#334155" stroke-width="1.8" marker-end="url(#arr09)"/>
    <line x1="434" y1="148" x2="450" y2="148" stroke="#334155" stroke-width="1.8" marker-end="url(#arr09)"/>
    <line x1="645" y1="148" x2="661" y2="148" stroke="#334155" stroke-width="1.8" marker-end="url(#arr09)"/>

    <!-- Bottom Unifying Principle Bar -->
    <rect x="18" y="252" width="844" height="88" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>
    <text x="440" y="275" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">관통하는 통합 원리: 제약 보존(Constraint-Sensitive) 매니폴드 최적화 &amp; 오차 전파</text>
    <text x="440" y="299" text-anchor="middle" font-size="11" fill="#334155">1) 전역 상태는 행렬 리 군 G ∈ {SO(3), SE(3), SE₂(3)} 위에서 유지 → 특이점(Gimbal Lock) 없음</text>
    <text x="440" y="322" text-anchor="middle" font-size="11" fill="#334155">2) 미소 섭동과 공분산은 리 대수 벡터공간 g ∈ {ℝ³, ℝ⁶, ℝ⁹}에서 무제약 선형/이차 최적화 후 exp(ε∧)로 매니폴드 복귀</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 9 자세 추정 4대 핵심 문제(포인트클라우드 정합 · 추적 · 포즈 그래프 완화 · SE₂(3) 관성항법 및 IMU 사전적분)의 이론적 전개 흐름</p>
</div>

## 3. 개념적 동기 및 물리적 직관
Ch. 8에서 회전행렬 군 $SO(3)$와 변환행렬 군 $SE(3)$의 지수·로그 사상, 좌측 자코비안 $\mathcal{J}(\cdot)$, 수반 표현 $\mathrm{Ad}(\cdot)$, 연산자 $(\cdot)^\wedge, (\cdot)^\odot, (\cdot)^\curlywedge$를 모두 구축했다. Ch. 9는 이 도구들을 실제 로보틱스 3D 자세 추정 문제에 투입하는 **실전 응용의 첫 장**이다.

핵심 난제는 모든 자세 변수가 유클리드 공간이 아닌 **비선형 리 군 다양체($SO(3), SE(3), SE_2(3)$)** 위에 살고 있다는 점이다. 만약 회전행렬 $C$의 9개 원소에 그냥 유클리드 최소제곱을 적용하면 직교성($C C^\top = I$)과 오른손 좌표계 조건($\det C = +1$)이 깨져 반사(Reflection, $\det C = -1$)나 스케일 왜곡이 발생한다. Ch. 9는 문제의 구조에 따라 (1) **닫힌형 전역 해법(SVD / 고유값)**을 쓸 수 있는 경우와, (2) **매니폴드 섭동 기반 반복 최적화·필터링(EKF / Gauss-Newton)**이 필수인 경우를 명쾌히 구분하며, 나아가 IMU 가속도계와 자이로스코프를 다루기 위해 포즈 군 자체를 **$5\times 5$ 확장 포즈 군 $SE_2(3)$**로 격상시키는 현대 관성항법의 정수를 보여준다.

### 주요 기호 및 공간 정의 요약
| 기호 | 차원 / 공간 | 물리적 의미 |
|---|---|---|
| $p_j = r_i^{p_j i}, \; y_j = r_{v_k}^{p_j v_k}$ | $\mathbb{R}^3$ (또는 동차 $\mathbb{R}^4$) | 정지(관성) 좌표계 $\mathcal{F}_i$ 및 이동(차량) 좌표계 $\mathcal{F}_{v_k}$에서의 3D 점 좌표 |
| $C = C_{v_k i}, \; r = r_i^{v_k i}$ | $SO(3), \; \mathbb{R}^3$ | $\mathcal{F}_i \to \mathcal{F}_{v_k}$ 회전행렬 및 관성좌표계 기준 차량 위치 |
| $T_k = T_{v_k i}$ | $SE(3) \subset \mathbb{R}^{4\times 4}$ | $\begin{bmatrix} C_{v_k i} & -C_{v_k i} r_i^{v_k i} \\ 0^\top & 1 \end{bmatrix}$ (주의: Barfoot의 $\mathcal{F}_i \to \mathcal{F}_{v_k}$ 규약) |
| $W = \frac{1}{w}\sum w_j (y_j - y)(p_j - p)^\top$ | $\mathbb{R}^{3\times 3}$ | 두 포인트클라우드의 중심화 교차 공분산(관성 모멘트 유사) 행렬 |
| $\varpi_k = [\nu_{v_k}^{i v_k\top}, \; \omega_{v_k}^{i v_k\top}]^\top$ | $\mathbb{R}^6$ | 차량 좌표계에서 표현된 일반화 속도(트위스트), $\Xi_k = \exp(\Delta t_k \varpi_k^\wedge)$ |
| $\tilde{T}_{kl}, \; e_{kl}$ | $SE(3), \; \mathbb{R}^6$ | 포즈 $l$에서 $k$로의 상대 포즈 측정치 및 리 대수 오차 $\ln(\tilde{T}_{kl} T_l T_k^{-1})^\vee$ |
| $T = \begin{bmatrix} C & r & v \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix}$ | $SE_2(3) \subset \mathbb{R}^{5\times 5}$ | **확장 포즈(Extended Pose)**: 자세 $C = C_{iv}$, 위치 $r = r_i^{vi}$, 속도 $v = v_i^{vi}$ 통합 (Barfoot 9.4절 규약) |
| $\Delta(\tau) \in \mathcal{T}$ | $\mathbb{R}^{5\times 5}$ | **타임머신(Time Machine)** 행렬: 위치에 속도 적분항 $r \leftarrow r + v\tau$를 가산 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 포인트클라우드 정합 (Point-Cloud Alignment / 확장 Wahba 문제)

관성좌표계 $\mathcal{F}_i$에서 알려진 $M$개의 3D 점 $\{p_j\}_{j=1}^M$과 이동 차량 좌표계 $\mathcal{F}_{v_k}$에서 측정된 대응점 $\{y_j\}_{j=1}^M$, 그리고 양의 스칼라 가중치 $w_j > 0$가 주어졌을 때, 다음 최소제곱 목적함수를 전역 최소화하는 $(C, r) \in SO(3) \times \mathbb{R}^3$를 찾는다.

$$J(C, r) = \frac{1}{2} \sum_{j=1}^{M} w_j \Vert y_j - C(p_j - r) \Vert^2 = \frac{1}{2} \sum_{j=1}^{M} w_j \left( y_j - C(p_j - r) \right)^\top \left( y_j - C(p_j - r) \right)$$

*(주의: 가중치가 행렬이 아니라 **스칼라 $w_j$**일 때만 아래의 비반복 닫힌형 해법이 성립한다. 비등방성 행렬 가중치 $W_j$가 주어지면 4.1.4절의 $SE(3)$ 반복 가우스-뉴턴 해법을 써야 한다.)*

#### 4.1.1 무게중심 분리(Centroid Decoupling)와 행렬식 부호 보정 SVD 해법
먼저 두 포인트클라우드의 가중 무게중심(Centroids)을 정의한다.

$$w = \sum_{j=1}^{M} w_j, \qquad y = \frac{1}{w} \sum_{j=1}^{M} w_j y_j, \qquad p = \frac{1}{w} \sum_{j=1}^{M} w_j p_j$$

병진 변수 치환 **$d \triangleq r + C^\top y - p$** (즉 $r = p - C^\top y + d$)를 목적함수에 대입하고 전개하면, 교차항 $\sum_j w_j (y_j - y) = 0$ 및 $\sum_j w_j (p_j - p) = 0$ 덕분에 **회전 $C$와 병진 $d$가 완벽히 분리(Decouple)**된다!

$$J(C, d) = \underbrace{\frac{1}{2} \sum_{j=1}^{M} w_j \left\Vert (y_j - y) - C(p_j - p) \right\Vert^2}_{\text{오직 } C\text{에만 의존}} + \underbrace{\frac{w}{2} d^\top d}_{\text{오직 } d\text{에만 의존}}$$

두 번째 항은 $d = 0$일 때 자명하게 최솟값 $0$을 가지므로, 최적 병진 $r^*$는 임의의 $C$에 대해 다음과 같이 결정된다.

$$r^* = p - C^\top y \qquad (\text{관성좌표계에서 두 무게중심의 차이})$$

이제 첫 번째 항을 전개하면 $C^\top C = I$이므로 $(y_j - y)^\top(y_j - y)$와 $(p_j - p)^\top(p_j - p)$는 $C$와 무관한 상수가 되고, 오직 교차항만 남는다. 트레이스 순환 성질 $a^\top C b = \mathrm{tr}(C b a^\top)$를 적용하면:

$$\frac{1}{w} \sum_{j=1}^{M} w_j (y_j - y)^\top C (p_j - p) = \mathrm{tr}\!\left( C \left[ \frac{1}{w} \sum_{j=1}^{M} w_j (p_j - p)(y_j - y)^\top \right] \right) = \mathrm{tr}(C W^\top)$$

$$W \triangleq \frac{1}{w} \sum_{j=1}^{M} w_j (y_j - y)(p_j - p)^\top \in \mathbb{R}^{3\times 3}$$

따라서 문제는 다음의 제약 최적화로 환원된다.

$$\min_{C \in SO(3)} \; -\mathrm{tr}(C W^\top) \quad \text{s.t.} \quad C C^\top = I, \;\; \det C = 1$$

라그랑주 승수(대칭행렬 $\Lambda$와 스칼라 $\gamma$)를 도입해 $J(C, \Lambda, \gamma) = -\mathrm{tr}(C W^\top) + \mathrm{tr}(\Lambda(C C^\top - I)) + \gamma(\det C - 1)$을 $C$로 미분하면($\frac{\partial \det C}{\partial C} = (\det C) C^{-\top} = C$):

$$\frac{\partial J}{\partial C} = -W + 2\Lambda C + \gamma C = -W + L C = 0 \implies L C = W \qquad (L \triangleq 2\Lambda + \gamma I = L^\top)$$

*(참고: 라그랑주 승수 없이 $SO(3)$ 섭동 $C' = \exp(\phi^\wedge) C$로 직접 미분해도 $\mathrm{tr}(\mathbf{1}_i^\wedge C W^\top) = 0 \;\forall i \implies L = C W^\top$ 대칭 $\implies L C = W$가 동일하게 도출된다!)*

이제 **$W$의 특이값 분해(SVD)** $W = U D V^\top$ ($U, V \in O(3)$, $D = \mathrm{diag}(d_1, d_2, d_3)$, $d_1 \ge d_2 \ge d_3 \ge 0$)를 대입한다.

$$L^2 = L L^\top = L C C^\top L^\top = W W^\top = U D V^\top V D^\top U^\top = U D^2 U^\top$$

따라서 대칭 행렬 제곱근 $L = U M U^\top$ ($M^2 = D^2$)는 일반적 형태 $M = Y D S Y^\top$ ($Y \in O(3)$, $Y D Y^\top = D$, $S = \mathrm{diag}(s_1, s_2, s_3)$, $s_i \in \{+1, -1\}$)를 가진다(de Ruiter & Forbes, 2013). 이를 목적함수에 대입하면 놀라운 공식이 나온다!

$$J = -\mathrm{tr}(C W^\top) = -\mathrm{tr}(L) = -\mathrm{tr}(U Y D S Y^\top U^\top) = -\mathrm{tr}(D S) = -(d_1 s_1 + d_2 s_2 + d_3 s_3)$$

##### 왜 행렬식 부호 보정 $\det U \det V$가 반사(Reflection)를 막는가?
만약 단순하게 $s_1 = s_2 = s_3 = +1$을 택하면 $C = U V^\top$가 된다. 그러나 **$\det(U V^\top) = \det U \det V \in \{+1, -1\}$**이다! 노이즈가 크거나 평면에 가까운 점들(예: RANSAC의 3점 정합, 혹은 Barfoot Example 9.1의 대칭 직육면체 반대면 대응)에서는 **$\det W < 0$**이 되어 $\det U \det V = -1$이 발생할 수 있다. 이때 $C = U V^\top$는 회전이 아니라 **거울 반사(Improper Rotation / Reflection, $\det C = -1 \notin SO(3)$)**다!

엄밀히 $\det C = +1$을 강제하면 $L C = W$의 양변 행렬식으로부터 다음 제약이 도출된다.

$$\det W = \det L \det C = \det L = (\det D)(\det S) \implies \det S = \mathrm{sgn}(\det W) = \det U \det V$$

- **$\det W > 0$ ($\det U \det V = +1$)**: $s_1 = s_2 = s_3 = +1$이 $-(d_1 s_1 + d_2 s_2 + d_3 s_3)$의 유일한 최솟값 $\implies S = \mathrm{diag}(1, 1, 1)$.
- **$\det W < 0$ ($\det U \det V = -1$)**: 반드시 $s_i$ 중 홀수 개가 $-1$이어야 한다. 비용 $-(d_1 s_1 + d_2 s_2 + d_3 s_3)$를 최소화하려면 **가장 작은 특이값 $d_3$의 부호만 $-1$로 뒤집는 것**이 최적이다($s_1 = 1, s_2 = 1, s_3 = -1$, 비용 증가 최소화)!
- **$\mathrm{rank}(W) = 2$ ($d_1 \ge d_2 > d_3 = 0$, 즉 평면 점군)**: $s_3$는 비용에 영향이 없지만 $\det C = +1$을 맞추기 위해 $s_3 = \det U \det V$로 유일하게 고정된다!

따라서 **유일한 전역 해가 존재하는 모든 경우** ($\det W > 0$, 또는 $\det W < 0 \land d_2 > d_3 > 0$, 또는 $\mathrm{rank}(W) = 2$)에 대해, 최적 회전행렬은 단 하나의 통합 공식(**Umeyama / Arun-Kabsch-Horn 정리**)으로 주어진다.

$$C^* = U \, \mathrm{diag}\!\left(1, \; 1, \; \det U \det V\right) V^\top, \qquad r^* = p - C^{*\top} y$$

##### 국소 극솟값(Local Minima) 부재 증명 (2차 섭동 분석)
임계점 $C$ 근방에서 $C' = \exp(\phi^\wedge) C \approx (I + \phi^\wedge + \frac{1}{2}\phi^\wedge \phi^\wedge) C$로 2차 섭동하고 $\varphi = Y^\top U^\top \phi$로 치환하면 목적함수 변화량은 다음과 같이 대각화된다(Barfoot Eq. 9.76).

$$\delta J = \frac{1}{2} \left( \varphi_1^2 (d_2 s_2 + d_3 s_3) + \varphi_2^2 (d_1 s_1 + d_3 s_3) + \varphi_3^2 (d_1 s_1 + d_2 s_2) \right)$$

전역 최솟값($s_1=s_2=1, s_3 = \pm 1$)에서는 세 괄호가 모두 양수($d_2 + d_3 > 0$ 또는 $d_2 - d_3 > 0$)이므로 엄격한 극솟값이다. 반면 나머지 부호 조합($\det S$ 조건을 만족하는 3개의 다른 임계점)을 대입해 보면 1개는 전역 극댓값($\delta J < 0$), 2개는 안장점(Saddle Point)이 된다. **즉 유일한 전역 최솟값이 존재할 때, 가짜 국소 극솟값(Spurious Local Minima)은 단 하나도 존재하지 않는다!** 이것이 아래 반복 최적화(Gauss-Newton)가 사실상 전역적으로 수렴하는 이론적 근거다.

#### 4.1.2 Horn의 단위 사원수(Unit-Quaternion) 고유값 해법 (Davenport 1965 / Horn 1987)
4차원 동차 점 $y_j = [r_{v_k}^{p_j v_k\top}, 1]^\top$, $p_j = [r_i^{p_j i\top}, 1]^\top$, 병진 $r = [r_i^{v_k i\top}, 0]^\top$, 단위 사원수 $q \in \mathbb{R}^4$ ($q^\top q = 1$)를 쓰면 회전 관계는 $y_j = q^{-1+} (p_j - r)^+ q$이다. 오차 $e_j = y_j - q^{-1+}(p_j - r)^+ q$의 왼쪽에 직교행렬 $q^+$를 곱해도 노름이 보존된다($e_j'^\top e_j' = e_j^\top q^{+T} q^+ e_j = e_j^\top e_j$). 그런데 $e_j'$는 놀랍게도 **$q$에 대해 완벽히 선형**이 된다!

$$e_j' = q^+ e_j = \left( y_j^\oplus - (p_j - r)^+ \right) q$$

라그랑주 승수 $\lambda$로 단위 길이 제약 $q^\top q = 1$을 포함한 목적함수

$$J(q, r, \lambda) = \frac{1}{2} \sum_{j=1}^{M} w_j q^\top \left( y_j^\oplus - (p_j - r)^+ \right)^\top \left( y_j^\oplus - (p_j - r)^+ \right) q - \frac{1}{2} \lambda (q^\top q - 1)$$

을 $r, q, \lambda$로 미분해 $0$으로 놓으면, 무게중심 분리 $r = p - q^+ y^+ q^{-1}$가 나오고, 이를 $q$ 방정식에 대입하면 **$4\times 4$ 대칭 양반정치 고유값 문제(Eigenproblem)**를 얻는다!

$$W_q \, q = \lambda q, \qquad W_q = \frac{1}{w} \sum_{j=1}^{M} w_j \left( (y_j - y)^\oplus - (p_j - p)^+ \right)^\top \left( (y_j - y)^\oplus - (p_j - p)^+ \right)$$

이 식을 목적함수에 대입하면 $J(q, r, \lambda) = \frac{1}{2} q^\top W_q q = \frac{1}{2} \lambda$이므로, **$W_q$의 최소 고유값 $\lambda_{\min}$에 대응하는 단위 고유벡터 $q^*$**가 곧 최적 회전 사원수다! (사원수는 단위 길이 제약 1개만으로 자동으로 $\det C = +1$을 보장하므로 반사 부호 보정이 원천 불필요하다.)

#### 4.1.3 $SE(3)$ 반복 가우스-뉴턴(Gauss-Newton) 해법
동차좌표 $y_j = [y_j^\top, 1]^\top$, $p_j = [p_j^\top, 1]^\top$와 $T = T_{v_k i} \in SE(3)$를 쓰면 목적함수는

$$J(T) = \frac{1}{2} \sum_{j=1}^{M} w_j (y_j - T p_j)^\top (y_j - T p_j)$$

이다. 좌측 섭동 $T = \exp(\epsilon^\wedge) T_{\mathrm{op}} \approx (I + \epsilon^\wedge) T_{\mathrm{op}}$를 넣고 $z_j = T_{\mathrm{op}} p_j$와 항등식 $\epsilon^\wedge z_j = z_j^\odot \epsilon$을 적용하면 $\epsilon \in \mathbb{R}^6$에 대한 무제약 이차 최소화 문제가 된다.

$$\left( \frac{1}{w} \sum_{j=1}^{M} w_j z_j^{\odot\top} z_j^\odot \right) \epsilon^* = \frac{1}{w} \sum_{j=1}^{M} w_j z_j^{\odot\top} (y_j - z_j)$$

Barfoot(Eqs. 9.102–9.107)은 수반 행렬 $\mathcal{T}_{\mathrm{op}} = \mathrm{Ad}(T_{\mathrm{op}})$를 이용해 매 반복마다 전체 점군을 다시 순회하지 않아도 되도록 좌·우변을 사전 계산량($\mathcal{M}, W, p, y$)으로 정리한다!

$$\epsilon^* = \mathcal{T}_{\mathrm{op}} \mathcal{M}^{-1} \mathcal{T}_{\mathrm{op}}^\top a, \qquad T_{\mathrm{op}} \leftarrow \exp(\epsilon^{*\wedge}) T_{\mathrm{op}}$$

여기서 $\mathcal{M} = \begin{bmatrix} I & 0 \\ p^\wedge & I \end{bmatrix} \begin{bmatrix} I & 0 \\ 0 & \mathcal{I} \end{bmatrix} \begin{bmatrix} I & -p^\wedge \\ 0 & I \end{bmatrix}$는 일반화 질량 행렬(Generalized Mass Matrix), $\mathcal{I} = -\frac{1}{w}\sum w_j (p_j - p)^\wedge (p_j - p)^\wedge$는 관성 텐서 행렬이다. $\det \mathcal{M} = \det \mathcal{I}$이고, 임의의 $x \neq 0$에 대해 $x^\top \mathcal{I} x = \frac{1}{w}\sum w_j \Vert (p_j - p)^\wedge x \Vert^2 > 0$가 성립하려면 **최소 3개의 비공선(Noncollinear) 점**이 필요하다는 기하학적 가관측성 조건이 즉시 증명된다!

---

### 4.2 포인트클라우드 추적 (Point-Cloud Tracking: $SE(3)$ EKF vs 배치 MAP)

이제 단일 시각이 아닌 시계열 궤적 $x = \{T_0, T_1, \dots, T_K\}$를 체간 일반화 속도 입력 $v = \{\check{T}_0, \varpi_1, \dots, \varpi_K\}$와 기지 랜드마크 관측 $y_{jk} = D^\top T_k p_j + n_{jk}$ ($n_{jk} \sim \mathcal{N}(0, R_{jk})$)로 추정한다.

#### 1) $SE(3)$ 모션 모델과 관측 모델의 섭동 선형화
연속시간 기구학 $\dot{T} = \varpi^\wedge T$에 좌측 섭동 $T = \exp(\delta\xi^\wedge) \bar{T}$, $\varpi = \bar{\varpi} + \delta\varpi$를 대입해 Ch. 8.2.2의 명목/섭동 기구학으로 분리하고 구간 상수 입력으로 이산화하면($\Xi_k \triangleq \exp(\Delta t_k \bar{\varpi}_k^\wedge)$):

$$\text{명목(Nominal): } \bar{T}_k = \Xi_k \bar{T}_{k-1}, \qquad \text{섭동(Perturbation): } \delta\xi_k = \underbrace{\exp(\Delta t_k \bar{\varpi}_k^\curlywedge)}_{F_{k-1} = \mathrm{Ad}(\Xi_k)} \delta\xi_{k-1} + w_k, \quad w_k \sim \mathcal{N}(0, Q_k)$$

놀라운 점은 모션 자코비안 **$F_{k-1} = \mathrm{Ad}(\Xi_k)$가 현재 상태 추정치 $\hat{T}_{k-1}$에 전혀 의존하지 않고 오직 입력 $\varpi_k$에만 의존한다**는 것이다!

관측 모델 $y_{jk} = D^\top T_k p_j + n_{jk}$ ($D^\top = [I_3, 0_{3\times 1}]$) 역시 $T_k = \exp(\delta\xi_k^\wedge)\bar{T}_k$로 선형화하면:

$$\delta y_{jk} \approx \underbrace{D^\top (\bar{T}_k p_j)^\odot}_{G_{jk} \in \mathbb{R}^{3\times 6}} \delta\xi_k + n_{jk}$$

#### 2) $SE(3)$ 확장 칼만 필터(EKF)의 5대 정규 방정식
평균은 리 군 $SE(3)$ 위에서, 공분산 $\check{P}_k = E[\delta\check{\xi}_k \delta\check{\xi}_k^\top]$와 $\hat{P}_k = E[\delta\hat{\xi}_k \delta\hat{\xi}_k^\top]$는 리 대수 $\mathfrak{se}(3)$ 위에서 계산하는 $SE(3)$ EKF는 다음과 같다(Barfoot Eq. 9.141).

$$\text{예측(Predictor): } \quad \check{P}_k = F_{k-1} \hat{P}_{k-1} F_{k-1}^\top + Q_k, \qquad \check{T}_k = \Xi_k \hat{T}_{k-1}$$

$$\text{칼만 이득(Kalman Gain): } \quad K_k = \check{P}_k G_k^\top \left( G_k \check{P}_k G_k^\top + R_k \right)^{-1}$$

$$\text{보정(Corrector): } \quad \hat{P}_k = (I - K_k G_k) \check{P}_k, \qquad \hat{T}_k = \exp\!\left( \left( K_k (y_k - \check{y}_k) \right)^\wedge \right) \check{T}_k$$

- **Invariant EKF(Barrau & Bonnabel, 2017)와의 관계 (2판 신설)**: 위 좌측 섭동 EKF에서는 $F_{k-1}$은 상태 무관하지만 관측 자코비안 $G_{jk} = D^\top(\check{T}_k p_j)^\odot$는 여전히 예측 상태 $\check{T}_k$에 의존한다. 만약 이 특정 관측 모델에 대해 처음부터 **우측 섭동(Right Perturbation)**을 채택하면 $F_{k-1}$과 $G_{jk}$ 모두 상태 추정치에 독립적이 되어 오차 동역학이 완벽한 선형 시불변 시스템처럼 거동하며(Log-Linear Error Dynamics), 국소 지수 안정성(Local Exponential Stability)이 증명되는 **Invariant EKF**가 된다!

#### 3) 배치 MAP (Batch MAP on $SE(3)$)와의 대비
같은 문제를 전체 궤적 $x = \{T_0, \dots, T_K\}$에 대해 일괄 최적화하는 배치 MAP은 모션 오차와 관측 오차를 정의한다.

$$e_{v,k}(x) = \begin{cases} \ln(\check{T}_0 T_0^{-1})^\vee & k = 0 \\ \ln(\Xi_k T_{k-1} T_k^{-1})^\vee & k = 1, \dots, K \end{cases}, \qquad e_{y,jk}(x) = y_{jk} - D^\top T_k p_j$$

전체 목적함수 $J(x) = \frac{1}{2} \sum_{k=0}^K e_{v,k}^\top Q_k^{-1} e_{v,k} + \frac{1}{2} \sum_{k,j} e_{y,jk}^\top R_{jk}^{-1} e_{y,jk}$를 좌측 섭동 $T_k = \exp(\epsilon_k^\wedge) T_{\mathrm{op},k}$로 선형화하면, 모션 자코비안 $E_k = \mathcal{J}(-e_{v,k})^{-1}$, $F_{k-1} = \mathcal{J}(-e_{v,k})^{-1} \mathrm{Ad}(T_{\mathrm{op},k} T_{\mathrm{op},k-1}^{-1})$가 블록 이중대각 행렬 $F^{-1}$을 이루고, 최종 가우스-뉴턴 헤시안 $A = F^{-\top} Q^{-1} F^{-1} + G^\top R^{-1} G$는 **정확히 블록 삼중대각(Block-Tridiagonal)** 행렬이 되어 Ch. 3의 $O(K)$ 블록 촐레스키 해법으로 매 반복마다 고속으로 풀 수 있다! EKF와 달리 배치 MAP은 과거의 모든 선형화 지점을 반복 재선형화하므로 비선형성이 큰 구간에서도 훨씬 높은 정확도와 일관성을 보인다.

---

### 4.3 포즈 그래프 완화 (Pose-Graph Relaxation)

랜드마크 관측 없이 오직 노드(포즈) 쌍 $(k, \ell)$ 사이의 **상대 포즈 측정치(Pseudomeasurements)** $(\bar{T}_{k\ell}, \Sigma_{k\ell})$만 주어졌을 때, 기준 포즈 $T_0$에 대한 전체 포즈 집합 $x = \{T_1, \dots, T_K\}$를 전역적으로 정합하는 문제다. 오도메트리 체인에 **루프 폐쇄(Loop Closure)** 간선이 추가되면 고리를 따라 상대 변환을 곱했을 때 항등행렬이 되지 않으므로, 불일치를 그래프 전체에 확률적으로 분산("완화")시켜야 한다.

#### 1) 상대 포즈 오차 정의와 리 대수 선형화
측정 모델 $T_{k\ell} = \exp(\xi_{k\ell}^\wedge) \bar{T}_{k\ell}$ ($\xi_{k\ell} \sim \mathcal{N}(0, \Sigma_{k\ell})$)으로부터 각 간선 $(k, \ell)$의 리 대수 오차를 다음과 같이 정의한다(Barfoot Eq. 9.171; 문헌에 따라 측정치 $\bar{T}_{k\ell}$를 $\tilde{T}_{k\ell}$로 표기하기도 한다).

$$e_{k\ell}(x) = \ln\!\left( \bar{T}_{k\ell} (T_k T_\ell^{-1})^{-1} \right)^\vee = \ln\!\left( \bar{T}_{k\ell} T_\ell T_k^{-1} \right)^\vee \in \mathbb{R}^6$$

좌측 섭동 $T_k = \exp(\epsilon_k^\wedge) T_{\mathrm{op},k}$, $T_\ell = \exp(\epsilon_\ell^\wedge) T_{\mathrm{op},\ell}$를 대입하고, 수반 행렬 $\mathcal{T}_{\mathrm{op},k} = \mathrm{Ad}(T_{\mathrm{op},k})$를 이용해 $\epsilon_\ell$을 오른쪽으로 옮긴다(정확한 대수 변형).

$$e_{k\ell}(x) = \ln\!\left( \bar{T}_{k\ell} \exp(\epsilon_\ell^\wedge) T_{\mathrm{op},\ell} T_{\mathrm{op},k}^{-1} \exp(-\epsilon_k^\wedge) \right)^\vee$$

$$= \ln\!\left( \underbrace{\bar{T}_{k\ell} T_{\mathrm{op},\ell} T_{\mathrm{op},k}^{-1}}_{\exp(e_{k\ell}(x_{\mathrm{op}})^\wedge)} \exp\!\left( (\mathcal{T}_{\mathrm{op},k} \mathcal{T}_{\mathrm{op},\ell}^{-1} \epsilon_\ell)^\wedge \right) \exp(-\epsilon_k^\wedge) \right)^\vee$$

$\epsilon_\ell, \epsilon_k$가 미소하므로 두 지수항을 하나로 합친 뒤 Ch. 8의 BCH 1차 근사 $\ln(\exp(a^\wedge)\exp(b^\wedge))^\vee \approx a + \mathcal{J}(-a)^{-1} b$를 적용한다!

$$e_{k\ell}(x) \approx e_{k\ell}(x_{\mathrm{op}}) + \mathcal{J}\!\left(-e_{k\ell}(x_{\mathrm{op}})\right)^{-1} \left( \mathcal{T}_{\mathrm{op},k} \mathcal{T}_{\mathrm{op},\ell}^{-1} \epsilon_\ell - \epsilon_k \right) = e_{k\ell}(x_{\mathrm{op}}) - G_{k\ell} \delta x_{k\ell}$$

여기서 간선 자코비안 $G_{k\ell} \in \mathbb{R}^{6\times 12}$와 부분 섭동 $\delta x_{k\ell} \in \mathbb{R}^{12}$는 다음과 같다.

$$G_{k\ell} = \begin{bmatrix} -\mathcal{J}\!\left(-e_{k\ell}(x_{\mathrm{op}})\right)^{-1} \mathcal{T}_{\mathrm{op},k} \mathcal{T}_{\mathrm{op},\ell}^{-1} & \mathcal{J}\!\left(-e_{k\ell}(x_{\mathrm{op}})\right)^{-1} \end{bmatrix}, \qquad \delta x_{k\ell} = \begin{bmatrix} \epsilon_\ell \\ \epsilon_k \end{bmatrix}$$

*(참고: $\mathcal{J}(-e_{k\ell})^{-1}$는 우측 자코비안 역행렬 $\mathcal{J}_r(e_{k\ell})^{-1}$과 같다. 수렴 후에도 루프 모순 때문에 잔차 $e_{k\ell}(x_{\mathrm{op}}) \neq 0$가 남으므로, 단순 근사 $\mathcal{J} \approx I$ 대신 정확한 $\mathcal{J}(-e_{k\ell})^{-1}$을 유지하는 것이 정확한 극솟값 수렴에 유리하다.)*

#### 2) 희소 그래프 라플라시안(Graph Laplacian) 구조와 초기화
최대우도 목적함수 $J(x) = \frac{1}{2} \sum_{(k,\ell) \in \mathcal{E}} e_{k\ell}(x)^\top \Sigma_{k\ell}^{-1} e_{k\ell}(x)$를 최소화하는 가우스-뉴턴 정규방정식은 다음과 같다.

$$A \delta x^* = b, \qquad A = \sum_{(k,\ell)\in\mathcal{E}} P_{k\ell}^\top G_{k\ell}^\top \Sigma_{k\ell}^{-1} G_{k\ell} P_{k\ell}, \qquad b = \sum_{(k,\ell)\in\mathcal{E}} P_{k\ell}^\top G_{k\ell}^\top \Sigma_{k\ell}^{-1} e_{k\ell}(x_{\mathrm{op}})$$

변환된 정보 행렬 $\Sigma_{k\ell}^{\prime -1} \triangleq \mathcal{J}_{k\ell}^{-\top} \Sigma_{k\ell}^{-1} \mathcal{J}_{k\ell}^{-1}$과 $\mathcal{T}_{k\ell} \triangleq \mathcal{T}_{\mathrm{op},k}\mathcal{T}_{\mathrm{op},\ell}^{-1}$를 쓰면, 각 간선 $(k,\ell)$은 $A$의 대각 블록 $(k,k)$에 $\Sigma_{k\ell}^{\prime -1}$을, $(\ell,\ell)$에 $\mathcal{T}_{k\ell}^\top \Sigma_{k\ell}^{\prime -1} \mathcal{T}_{k\ell}$을 더하고, 비대각 블록 $(k,\ell)$과 $(\ell,k)$에 각각 $-\Sigma_{k\ell}^{\prime -1}\mathcal{T}_{k\ell}$과 $-\mathcal{T}_{k\ell}^\top \Sigma_{k\ell}^{\prime -1}$을 기입한다! 즉 **$A$는 정확히 포즈 그래프의 가중 그래프 라플라시안(Weighted Block Graph Laplacian)** 구조를 가진다.

- **가역성과 앵커(Anchor)**: $T_0$를 추정 변수에서 제외해 고정(Anchor)해야 영공간(6-DoF 전역 강체 이동)이 제거되어 $A \succ 0$가 된다.
- **초기화(Initialization)**: 비선형 회전 최적화는 나쁜 초기값에서 국소 극솟값에 빠질 수 있다. 대표적 초기화 기법은 기준 노드 $0$에서 출발해 그래프의 **얕은 신장 트리(Shallow Spanning Tree)**를 뽑아 상대 변환을 순차 합성(Compounding)하는 것이다(깊이가 얕을수록 오차 누적이 적다).
- **희소성 활용**: (1) 차수 1인 외팔보(Cantilevered) 체인은 루프에 기여하지 않으므로 최적화에서 제외 후 마지막에 $O(L)$ 합성으로 복원하고, (2) 차수 2인 구속 체인(Constrained Chain)은 양 끝 교차점(Junction) 노드 사이의 단일 복합 상대 측정치로 압축해 축소 그래프만 먼저 푼 뒤, 내부 체인을 블록 삼중대각 촐레스키 분해로 $O(L)$에 복원한다(또는 전체 희소 행렬 $A$에 직접 희소 촐레스키/CHOLMOD를 적용한다).

---

### 4.4 $SE_2(3)$ 확장 포즈 군 기반 관성항법과 IMU 사전적분 (2판 핵심 신설)

아폴로 달착륙선 유도컴퓨터(Draper, MIT)에서 시작해 현대 드론·자율주행 VIO/LIO의 심장이 된 **관성항법(Inertial Navigation)**은 IMU의 고주파($200\text{--}1000\,\mathrm{Hz}$) 선가속도 $\tilde{a}$와 각속도 $\tilde{\omega}$를 상태추정에 통합한다.

#### 1) IMU 측정 모델과 $5\times 5$ 확장 포즈 군 $SE_2(3)$
IMU 좌표계와 차량 좌표계가 일치할 때, 천천히 변하는 바이어스(Bias) $b = [b_a^\top, b_\omega^\top]^\top$와 백색잡음 $w = [w_a^\top, w_\omega^\top]^\top$를 포함한 IMU 모델은 다음과 같다.

$$\begin{bmatrix} \tilde{a} \\ \tilde{\omega} \end{bmatrix} = \begin{bmatrix} C_{iv}^\top (a_i^{vi} - g_i) \\ \omega_v^{vi} \end{bmatrix} + \begin{bmatrix} b_a \\ b_\omega \end{bmatrix} + \begin{bmatrix} w_a \\ w_\omega \end{bmatrix}$$

가속도를 적분하려면 상태에 회전 $C_{iv}$, 위치 $r_i^{vi}$뿐만 아니라 **선속도 $v_i^{vi}$**도 반드시 포함되어야 한다. Barrau & Bonnabel (2018)과 Brossard et al. (2021)이 정립하고 Barfoot 2판이 전면 채택한 해법은 이 세 변수를 **$5\times 5$ 단일 행렬 리 군 $SE_2(3)$ (Extended Pose Group)**로 통합하는 것이다!

$$T = T_{iv} = \begin{bmatrix} C & r & v \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix} \in SE_2(3) \subset \mathbb{R}^{5\times 5}$$

*(표기 주의: Barfoot은 열 순서를 $[C,\; r,\; v]$로 두는 반면, Barrau/Bonnabel 일부 논문은 $[C,\; v,\; r]$ 순서를 쓴다. 4번째와 5번째 열·행을 서로 맞바꾼 동형 군(Isomorphic Group)이므로 본질적 대수 성질은 완전히 동일하다.)*

$SE_2(3)$의 리 대수 $\mathfrak{se}_2(3)$는 9차원 벡터 $\xi = [\rho^\top, \; \nu^\top, \; \phi^\top]^\top \in \mathbb{R}^9$로 매개변수화되며, 지수 사상·역원·$9\times 9$ 수반 행렬·좌측 자코비안이 $SE(3)$와 완벽히 대칭적인 닫힌형으로 존재한다!

$$\xi^\wedge = \begin{bmatrix} \phi^\wedge & \rho & \nu \\ 0^\top & 0 & 0 \\ 0^\top & 0 & 0 \end{bmatrix}, \qquad \exp(\xi^\wedge) = \begin{bmatrix} \exp(\phi^\wedge) & J(\phi)\rho & J(\phi)\nu \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix} = \begin{bmatrix} C & r & v \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix}$$

$$T^{-1} = \begin{bmatrix} C^\top & -C^\top r & -C^\top v \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix}, \qquad \mathcal{T} = \mathrm{Ad}(T) = \begin{bmatrix} C & 0 & r^\wedge C \\ 0 & C & v^\wedge C \\ 0 & 0 & C \end{bmatrix} \in \mathbb{R}^{9\times 9}$$

$$\mathcal{J}(\xi) = \begin{bmatrix} J(\phi) & 0 & Q(\phi, \rho) \\ 0 & J(\phi) & Q(\phi, \nu) \\ 0 & 0 & J(\phi) \end{bmatrix} \in \mathbb{R}^{9\times 9}$$

#### 2) 연속시간 IMU 기구학, 우측 섭동, 명목/섭동 분리
연속시간 운동방정식과 랜덤 워크 바이어스 모델은 다음과 같다.

$$\dot{C} = C (\tilde{\omega} - b_\omega - w_\omega)^\wedge, \qquad \dot{r} = v, \qquad \dot{v} = C(\tilde{a} - b_a - w_a) + g, \qquad \dot{b}_\omega = w_{b,\omega}, \qquad \dot{b}_a = w_{b,a}$$

여기서 Barfoot은 책 전체에서 **유일하게 우측 섭동(Right-Hand Perturbation)**을 사용한다! 이유는 이 절에서 $T_{vi}$ 대신 $T_{iv}$를 쓰므로 **섭동을 항상 로봇(차량) 좌표계 측에 두기 위함**이다($(T_{\mathrm{op},iv}\exp(\epsilon_r^\wedge))^{-1} = \exp(-\epsilon_r^\wedge)T_{\mathrm{op},vi}$이므로 $\epsilon_r = -\epsilon_\ell$).

$$T = \bar{T} \exp(\delta\xi^\wedge), \qquad b_\omega = \bar{b}_\omega + \delta b_\omega, \qquad b_a = \bar{b}_a + \delta b_a$$

이를 대입해 0차 명목항과 1차 섭동항으로 분리하면 놀라울 정도로 깔끔한 두 행렬 ODE를 얻는다($\bar{\omega} = \tilde{\omega} - \bar{b}_\omega$, $\bar{a} = \tilde{a} - \bar{b}_a$).

- **명목 동역학 (Nominal Extended-Pose Dynamics)**:
  $$\dot{\bar{T}} = \bar{T} \underbrace{\begin{bmatrix} \bar{\omega}^\wedge & 0 & \bar{a} \\ 0^\top & 0 & 0 \\ 0^\top & 1 & 0 \end{bmatrix}}_{\Omega} + \underbrace{\begin{bmatrix} 0 & 0 & g \\ 0^\top & 0 & 0 \\ 0^\top & -1 & 0 \end{bmatrix}}_{\Gamma}, \qquad \dot{\bar{b}}_\omega = 0, \quad \dot{\bar{b}}_a = 0$$
  *(검증: 우변을 직접 곱하면 $(1,2)$ 블록이 $\bar{v}\cdot 1 = \bar{v} = \dot{\bar{r}}$, $(3,2)$ 블록이 $1 - 1 = 0$, $(1,3)$ 블록이 $\bar{C}\bar{a} + g = \dot{\bar{v}}$로 정확히 일치한다!)*

- **15차원 선형 시변(LTV) 섭동 동역학** ($\delta x = [\delta\rho^\top, \delta\nu^\top, \delta\phi^\top, \delta b_\omega^\top, \delta b_a^\top]^\top \in \mathbb{R}^{15}$):
  $$\delta\dot{x} = \underbrace{\begin{bmatrix} -\bar{\omega}^\wedge & I & 0 & 0 & 0 \\ 0 & -\bar{\omega}^\wedge & -\bar{a}^\wedge & 0 & -I \\ 0 & 0 & -\bar{\omega}^\wedge & -I & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}}_{A \in \mathbb{R}^{15\times 15}} \delta x + \underbrace{\begin{bmatrix} 0 & 0 & 0 & 0 \\ 0 & -I & 0 & 0 \\ -I & 0 & 0 & 0 \\ 0 & 0 & I & 0 \\ 0 & 0 & 0 & I \end{bmatrix}}_{L \in \mathbb{R}^{15\times 12}} \underbrace{\begin{bmatrix} w_\omega \\ w_a \\ w_{b,\omega} \\ w_{b,a} \end{bmatrix}}_{w}$$

**핵심 기적**: $A$ 행렬 어디에도 로봇의 전역 자세 $\bar{C}$, 위치 $\bar{r}$, 속도 $\bar{v}$가 전혀 나타나지 않는다! 오직 IMU 측정치와 바이어스($\bar{\omega}, \bar{a}$)에만 의존한다!

#### 3) 정확한 이산 평균 전파와 공분산 전파 (필터링)
미소 구간 $(\tau_{j-1}, \tau_j)$ ($\Delta\tau_j = \tau_j - \tau_{j-1}$) 동안 IMU 측정치와 바이어스가 일정(Piecewise Constant)하다고 가정하면 명목 ODE가 **LTI 시스템**이 되어 닫힌형 해가 존재한다!

$$\bar{T}(\tau_j) = \bar{T}(\tau_{j-1}) \underbrace{\exp\!\left(\Omega(\tau_j)\Delta\tau_j\right)}_{\bar{\Phi}(\tau_{j-1}, \tau_j)} + \underbrace{\int_{\tau_{j-1}}^{\tau_j} \Gamma \bar{\Phi}(t, \tau_j) \, dt}_{\Lambda(\Delta\tau_j)}$$

여기서 지수행렬을 급수 전개하면 $SO(3)$ 좌측 자코비안 $J(\cdot)$과 새로운 2차 적분 행렬 함수 $N(\cdot)$이 자연스럽게 등장한다(Barfoot Eqs. 9.210–9.214).

$$N(\phi a) \triangleq 2 \int_0^1 \alpha J(\alpha \phi a)\, d\alpha = 2 \sum_{n=0}^{\infty} \frac{1}{(n+2)!}(\phi a^\wedge)^n = 2\frac{1 - \cos\phi}{\phi^2} I + \left(1 - 2\frac{1 - \cos\phi}{\phi^2}\right) a a^\top + 2\frac{\phi - \sin\phi}{\phi^2} a^\wedge$$

$$\bar{C}(\tau_j) = \bar{C}(\tau_{j-1}) \exp(\Delta\tau_j \bar{\omega}_j^\wedge)$$

$$\bar{r}(\tau_j) = \bar{r}(\tau_{j-1}) + \Delta\tau_j \bar{v}(\tau_{j-1}) + \frac{1}{2}\Delta\tau_j^2 \left( \bar{C}(\tau_{j-1}) N(\Delta\tau_j \bar{\omega}_j) \bar{a}_j + g \right)$$

$$\bar{v}(\tau_j) = \bar{v}(\tau_{j-1}) + \Delta\tau_j \left( \bar{C}(\tau_{j-1}) J(\Delta\tau_j \bar{\omega}_j) \bar{a}_j + g \right)$$

*(극한 확인: 각속도 $\bar{\omega}_j \to 0$일 때 $J(0) = I$, $N(0) = I$이므로 고등학교 등가속도 공식 $r + v\Delta\tau + \frac{1}{2}(Ca+g)\Delta\tau^2$로 정확히 환원된다! 고속 회전 중에도 $J, N$이 회전하면서 작용하는 가속도 적분을 정확히 보정한다.)*

공분산 전파는 $\Phi(\tau_j, \tau_{j-1}) = \exp(A_j \Delta\tau_j)$와 3차 $O(\Delta\tau_j^3)$ 수치적분 $Q(\tau_j, \tau_{j-1})$ (양정치성 유지에 필수)를 사용해 수행한다.

$$\check{P}(\tau_j, \tau_j) = \Phi(\tau_j, \tau_{j-1}) \check{P}(\tau_{j-1}, \tau_{j-1}) \Phi(\tau_j, \tau_{j-1})^\top + Q(\tau_j, \tau_{j-1})$$

필터링(15-DoF $SE_2(3)$ EKF)에서는 센서 측정(예: 카메라·LiDAR·GNSS)이 들어올 때까지 고주파 IMU로 예측 단계를 $J$번 반복한 뒤, 측정이 도착하면 칼만 보정 $[\epsilon_k^\top, \beta_k^\top]^\top = K_k(y_k - \check{y}_k)$을 계산해 $\hat{T}_k = \check{T}_k \exp(\epsilon_k^\wedge)$, $\hat{b}_k = \hat{b}_{k-1} + \beta_k$로 갱신한다(바이어스는 확장 포즈와의 교차 공분산을 통해 간접적으로 추정된다).

#### 4) 타임머신(Time Machines, $\Delta \in \mathcal{T}$)과 중력 항 통합
배치 최적화로 넘어가기 위해 Brossard et al. (2021)이 도입한 **$5\times 5$ 타임머신 행렬 군 $\mathcal{T}$**와 그 $9\times 9$ 표현 $D(\Delta)$를 정의한다(문헌에 따라 $S(\Delta t)$로 표기하기도 한다).

$$\Delta(\tau) = \begin{bmatrix} I & 0 & 0 \\ 0^\top & 1 & 0 \\ 0^\top & \tau & 1 \end{bmatrix} \in \mathcal{T}, \qquad \Delta(\tau)^{-1} = \Delta(-\tau), \qquad \Delta(\tau_1)\Delta(\tau_2) = \Delta(\tau_1 + \tau_2)$$

$$D(\Delta) = \begin{bmatrix} I & \tau I & 0 \\ 0 & I & 0 \\ 0 & 0 & I \end{bmatrix} \in \mathbb{R}^{9\times 9}, \qquad \exp\!\left( (D(\Delta)\xi)^\wedge \right) = \Delta^{-1} \exp(\xi^\wedge) \Delta$$

왜 이름이 **타임머신(Time Machine)**인가? 임의의 확장 포즈 $T \in SE_2(3)$에 $\Delta^{-1} T \Delta$를 걸어 보면 그 마법이 바로 보인다!

$$\Delta(\tau)^{-1} T \Delta(\tau) = \begin{bmatrix} C & r + \tau v & v \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix} \in SE_2(3)$$

현재 속도 $v$로 시간 $\tau$만큼 위치를 등속 전진($r \leftarrow r + \tau v$)시키는 연산이 **순수 행렬 켤레 변환**이 된다! 덕분에 앞서 덧셈 형태($\bar{T}\bar{\Phi} + \Lambda$)였던 이산 평균 전파 식이 **세 개의 $SE_2(3)$ 원소 곱셈**으로 완전히 통합된다(Barfoot Eq. 9.230)!

$$T_j = T_{g,j} \, \Delta_j^{-1} T_{j-1} \Delta_j \, \Xi_j$$

여기서 각 인자는 다음과 같다($N_j = N(\Delta\tau_j\bar{\omega}_j)$, $J_j = J(\Delta\tau_j\bar{\omega}_j)$).

$$T_{g,j} = \begin{bmatrix} I & \frac{1}{2}\Delta\tau_j^2 g & \Delta\tau_j g \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix}, \qquad \Xi_j = \begin{bmatrix} \exp(\Delta\tau_j\bar{\omega}_j^\wedge) & \frac{1}{2}\Delta\tau_j^2 N_j \bar{a}_j & \Delta\tau_j J_j \bar{a}_j \\ 0^\top & 1 & 0 \\ 0^\top & 0 & 1 \end{bmatrix} = \exp\!\left( \begin{bmatrix} \frac{1}{2}\Delta\tau_j^2 J_j^{-1} N_j \bar{a}_j \\ \Delta\tau_j \bar{a}_j \\ \Delta\tau_j \bar{\omega}_j \end{bmatrix}^\wedge \right)$$

이제 이 식을 $J$개 스텝 ($\tau_0 \to \tau_J$)에 걸쳐 연쇄 합성하면, **왼쪽의 모든 중력+타임머신 항**이 단 하나의 $T_{g,J:0}\Delta_{J:0}^{-1}$로 합쳐지고, **오른쪽의 모든 IMU 적분 항**은 시작 상태 $T_0$와 완벽히 분리된다!

$$T_J = \underbrace{T_{g,J:0} \Delta_{J:0}^{-1}}_{\text{순수 중력+시간 (상수)}} T_0 \underbrace{\prod_{j=1}^{J} \Delta_j \Xi_j}_{\text{순수 IMU 사전적분!}}$$

여기서 $T_{g,J:0} = \exp\!\left([\frac{1}{2}(\tau_J-\tau_0)^2 g^\top, \; (\tau_J-\tau_0) g^\top, \; 0^\top]^\top{}^\wedge\right)$, $\Delta_{J:0} = \Delta(\tau_J - \tau_0)$이다.

#### 5) 배치 추정을 위한 IMU 사전적분 (IMU Pre-Integration)
배치 팩터 그래프(VIO/LIO)에서 $200\,\mathrm{Hz}$ IMU 샘플마다 상태 노드를 만들면 상태 차원이 폭발한다. 대신 저주파 키프레임 시각 $\tau_0 (= t_{k-1})$와 $\tau_J (= t_k)$ 사이에만 상태 노드 $(T_0, b_0)$와 $(T_J, b_J)$를 두고, 그 사이의 수많은 IMU 데이터를 **단 하나의 사전적분 팩터(Pre-Integrated Factor)**로 압축한다(Lupton & Sukkarieh 2012; Forster et al. 2015; Brossard et al. 2021).

위 통합식으로부터 확장 포즈 오차 $e_T \in \mathbb{R}^9$와 바이어스 오차 $e_b \in \mathbb{R}^6$를 정의한다(Barfoot Eq. 9.240).

$$e_T = \ln\!\left( T_J^{-1} T_{g,J:0} \Delta_{J:0}^{-1} T_0 \prod_{j=1}^{J} \Delta_j \Xi_j \right)^\vee, \qquad e_b = \begin{bmatrix} b_{\omega,0} - b_{\omega,J} \\ b_{a,0} - b_{a,J} \end{bmatrix}$$

**왜 이것이 혁명적인가?**
사전적분량 $\prod_{j=1}^{J} \Delta_j \Xi_j$ 안에는 키프레임 포즈·속도 $(T_0, T_J)$가 **단 한 번도 등장하지 않는다!** 따라서 가우스-뉴턴 반복 도중 키프레임의 선형화 포즈 $T_{\mathrm{op},0}, T_{\mathrm{op},J}$가 아무리 바뀌더라도 수백 개의 IMU 샘플을 다시 적분할 필요가 전혀 없다!

이제 포즈 섭동 $T_j = T_{\mathrm{op},j}\exp(\epsilon_j^\wedge)$과 바이어스 섭동 $b_0 = b_{\mathrm{op},0} + \beta_0$에 대해 선형화한다.
1. **포즈 섭동 이동**: 항등식 (9.200)과 (9.235)를 써서 $\epsilon_0$을 왼쪽으로 꺼내면:
   $$V_0 \triangleq \mathcal{T}_{\mathrm{op},J}^{-1} \mathcal{T}_{g,J:0} D(\Delta_{J:0}) \mathcal{T}_{\mathrm{op},0} \in \mathbb{R}^{9\times 9}$$
2. **바이어스 섭동 1차 보정 (재적분 회피!)**: $\Xi_j = \exp(\xi_j^\wedge)$에서 $J(\phi)^{-1}N(\phi) = I - \frac{1}{6}\phi^\wedge + \frac{1}{360}(\phi^\wedge)^3 - \cdots$를 전개해 $\xi_j \approx \xi_{\mathrm{op},j} + B_j \beta_0$를 구한 뒤, 모든 스텝의 바이어스 민감도를 누적 자코비안 $B_0 \in \mathbb{R}^{9\times 6}$로 합친다:
   $$\prod_{j=1}^{J} \Delta_j \Xi_j \approx \exp\!\left((B_0 \beta_0)^\wedge\right) \prod_{j=1}^{J} \Delta_j \Xi_{\mathrm{op},j}, \qquad B_0 = \sum_{j=1}^{J} \left( \prod_{\ell=1}^{j} D_\ell^{-1} \mathrm{Ad}(\Xi_{\mathrm{op},\ell}) \right) \mathcal{J}(-\xi_{\mathrm{op},j}) B_j$$
   즉 바이어스 추정치가 소폭 변할 때도 $B_0 \beta_0$라는 1차 테일러 보정만으로 수백 개의 IMU 재적분을 피할 수 있다!

두 섭동을 합쳐 $SE_2(3)$ 역 좌측 자코비안 $\mathcal{J}(e_{\mathrm{op},T})^{-1}$을 적용하면 최종 15차원 선형화 IMU 사전적분 오차를 얻는다(Barfoot Eq. 9.257).

$$\begin{bmatrix} e_T \\ e_b \end{bmatrix} \approx \begin{bmatrix} e_{\mathrm{op},T} \\ e_{\mathrm{op},b} \end{bmatrix} + \underbrace{\begin{bmatrix} \mathcal{J}(e_{\mathrm{op},T})^{-1} V_0 & \mathcal{J}(e_{\mathrm{op},T})^{-1} V_0 B_0 \\ 0 & I \end{bmatrix}}_{F_{k-1} \in \mathbb{R}^{15\times 15}} \begin{bmatrix} \epsilon_{k-1} \\ \beta_{k-1} \end{bmatrix} - \underbrace{\begin{bmatrix} \mathcal{J}(e_{\mathrm{op},T})^{-1} & 0 \\ 0 & I \end{bmatrix}}_{E_k \in \mathbb{R}^{15\times 15}} \begin{bmatrix} \epsilon_k \\ \beta_k \end{bmatrix}$$

이 식은 Ch. 9.2.5 및 Ch. 10.2의 일반 모션 사전분포 오차 $e_{v,k}(x) \approx e_{v,k}(x_{\mathrm{op}}) + F_{k-1}\varepsilon_{k-1} - E_k \varepsilon_k$와 **수학적으로 100% 동일한 형식**이므로, 배치 SLAM / 시각-관성 오도메트리(VIO) 팩터 그래프의 블록 이중대각 행렬 $F^{-1}$에 그대로 꽂아 넣을 수 있다!

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 포인트클라우드 SVD 정합에서 $\det U \det V$ 부호 보정을 빼먹으면 구체적으로 어떤 상황에서 치명적 오류가 나는가?**
> - *생각해볼 점*: 4.1.1절에서 $C^* = U\,\mathrm{diag}(1, 1, \det U \det V) V^\top$를 유도했다. 노이즈가 없는 3D 강체 운동이라면 $W = C_{\mathrm{true}} \left(\frac{1}{w}\sum w_j (p_j-p)(p_j-p)^\top\right)$이므로 항상 $\det W \ge 0$일 텐데, 도대체 언제 $\det U \det V = -1$이 발생하는가?
> - *핵심 힌트 및 해설*: 두 가지 실전 상황에서 빈번히 발생한다. 첫째, **모든 점이 한 평면 위에 놓여 있거나(예: 3점 RANSAC, 바닥·벽면 스캔) 평면에 가까운 경우** $d_3 = 0$이므로 SVD 알고리즘이 임의로 $\det U \det V = -1$인 직교행렬 쌍 $(U, V)$를 반환할 수 있다(실제로 $d_3 = 0$이면 $U$의 3번째 열 부호를 뒤집어도 $U D V^\top$은 완전히 같다!). 둘째, **측정 노이즈가 크거나 잘못된 점 대응(Outlier)이 섞였을 때** $\det W < 0$이 되어 순수 회전보다 거울 반사가 점군 오차를 더 작게 만든다. 부호 보정이 없으면 $\det C = -1$인 거울 반사 행렬이 튀어나와 로봇 좌표계가 왼손 좌표계로 뒤집혀 버린다.

> **고민 2. 스칼라 가중치 $w_j$ 대신 3×3 비등방성 공분산 행렬 $R_j^{-1}$을 쓰면 왜 SVD/사원수 닫힌형 해법이 깨지는가?**
> - *생각해볼 점*: 실제 스테레오 카메라나 LiDAR의 3D 점 측정 오차는 깊이(Depth) 방향 분산이 가로·세로 방향보다 훨씬 큰 **비등방성(Anisotropic) 공분산 $R_j$**를 가진다. 목적함수 $\frac{1}{2}\sum (y_j - C(p_j - r))^\top R_j^{-1} (y_j - C(p_j - r))$에서는 왜 4.1.1절의 SVD 해법을 쓸 수 없는가?
> - *핵심 힌트 및 해설*: $R_j$가 방향성 행렬이면 $(C(p_j-p))^\top R_j^{-1} (C(p_j-p))$ 항에서 **$C^\top R_j^{-1} C \neq R_j^{-1}$**이므로 $C$가 상쇄되지 않고 $C$에 대한 **2차 항**이 살아남는다! 또한 무게중심 분리를 시도해도 $\sum R_j^{-1}$과 $C$가 교환하지 않아 병진과 회전이 분리되지 않는다. 따라서 비등방성 가중치가 있을 때는 SVD로 구한 해를 초기값으로 삼고 4.1.3절의 **$SE(3)$ 가우스-뉴턴(또는 IRLS)**을 몇 회 반복해 정밀 해를 구하는 것이 실무 정석이다.

> **고민 3. 포즈 그래프 완화(9.3절)에서 상대 오차의 선형화 자코비안 $\mathcal{J}(-e_{k\ell})^{-1}$을 항등행렬 $I$로 근사하면 어떤 일이 벌어지는가?**
> - *생각해볼 점*: 많은 경량 SLAM 구현에서는 계산 단순화를 위해 $\mathcal{J}(-e_{k\ell})^{-1} \approx I$로 근사한다. 루프 폐쇄 오차가 아주 작을 때와, 큰 드리프트 후 거대한 루프 폐쇄(Large Loop Closure)가 발생했을 때 이 근사의 정확도는 어떻게 달라지는가?
> - *핵심 힌트 및 해설*: $e_{k\ell} = 0$일 때 $\mathcal{J}(0)^{-1} = I$이지만, 수렴한 뒤에도 루프 모순 때문에 **잔차 $e_{k\ell}(x_{\mathrm{op}}) \neq 0$**이 남는다! $\mathcal{J}(-e_{k\ell})^{-1} \approx I + \frac{1}{2} e_{k\ell}^\curlywedge$에서 $e_{k\ell}$이 크면 자코비안의 왜곡이 상당해져, $\mathcal{J} \approx I$ 근사는 목적함수 $J(x)$의 진짜 기울기($\partial J / \partial \delta x = 0$)가 아닌 **약간 어긋난 지점**으로 수렴하거나 수렴 속도가 느려진다. 특히 초기 오차가 큰 대형 루프 폐쇄에서는 정확한 $\mathcal{J}(-e_{k\ell})^{-1}$을 써야 가우스-뉴턴이 이차 수렴성을 유지한다.

> **고민 4. $SE_2(3)$ 섭동 동역학 행렬 $A$(Eq. 9.208)에 왜 전역 자세 $\bar{C}$, 위치 $\bar{r}$, 속도 $\bar{v}$가 전혀 등장하지 않는가?**
> - *생각해볼 점*: 일반적인 유클리드 상태 벡터 $x = [r^\top, v^\top, \phi^\top]^\top$로 IMU EKF를 유도하면 자코비안 행렬 $A$ 안에 회전행렬 $\bar{C}$와 중력항 등이 들어가 선형화 오차가 자세 추정 오차에 의존한다. 그런데 4.4절의 $SE_2(3)$ 우측 섭동에서는 $A$가 오직 $\bar{\omega}, \bar{a}$에만 의존한다. 이 대수적 기적의 근원은 무엇인가?
> - *핵심 힌트 및 해설*: 관성항법 방정식이 **군 아핀(Group-Affine) 성질**을 만족하기 때문이다(Barrau & Bonnabel, 2017)! $T_{iv} = \bar{T}_{iv} \exp(\delta\xi^\wedge)$라는 우측 섭동은 위치 오차 $\delta\rho$와 속도 오차 $\delta\nu$를 관성좌표계가 아니라 **차량 몸체 좌표계로 회전시켜 정의**($\delta r_i \approx \bar{C}\delta\rho$, $\delta v_i \approx \bar{C}\delta\nu$)한다. 이 좌표계에서는 IMU가 측정하는 $\bar{\omega}, \bar{a}$가 이미 몸체 좌표계 값이므로 $\bar{C}$가 완전히 약분되고, 중력 벡터 $g$는 상수이므로 참값과 명목값의 차이에서 소거된다! 그 결과 오차 전파가 전역 자세 추정 오차로부터 분리되어 필터 일관성(Consistency)이 극적으로 향상된다.

> **고민 5. IMU 사전적분에서 바이어스 1차 보정($B_0 \beta_0$)은 언제까지 유효하며, 언제 재적분(Re-Integration)을 강제해야 하는가?**
> - *생각해볼 점*: 4.4절 5)에서 $\prod \Delta_j \Xi_j \approx \exp((B_0 \beta_0)^\wedge)\prod \Delta_j \Xi_{\mathrm{op},j}$ 덕분에 키프레임 포즈가 바뀔 때뿐만 아니라 바이어스 $b_0$가 바뀔 때도 IMU를 재적분하지 않을 수 있다고 했다. 만약 초기화 단계에서 자이로 바이어스 추정치가 크게 수정된다면(예: $\Vert \beta_{\omega,0} \Vert$가 큼) 이 1차 근사를 계속 믿어도 될까?
> - *핵심 힌트 및 해설*: $B_0$는 $b_{\mathrm{op},0}$ 근방의 1차 테일러 선형화이며, 누적 공분산 $Q_k$ 역시 $b_{\mathrm{op},0}$에서 평가된 $A_j$로 적분되었다. 자이로 바이어스 변화 $\beta_{\omega,0}$는 구간 길이 $\Delta T = \tau_J - \tau_0$에 걸쳐 비선형 회전 $C$와 가속도 적분에 누적되므로, $\Vert \beta_0 \Vert$가 특정 임계치(예: VINS-Mono / GTSAM의 바이어스 변화 임계값)를 초과하면 선형화 오차가 커져 **반드시 새로운 $b_{\mathrm{op},0}$ 기준으로 $\prod \Delta_j \Xi_{\mathrm{op},j}$, $B_0$, $Q_k$를 재적분**해야 한다. 반면 포즈 $(T_0, T_J)$의 변화에 대해서는 수식이 **정확하므로(Exact)** 포즈가 아무리 크게 변해도 절대 재적분할 필요가 없다!

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **후속 챕터 (Ch. 10 번들 조정 & 배치 SLAM)**: 9.2.5절(배치 MAP 추적)과 9.4.8절(IMU 사전적분)에서 도출한 블록 이중대각 모션 사전분포 $e_v(x_{\mathrm{op}}) - F^{-1}\delta x$는 Ch. 10에서 미지 랜드마크 관측과 결합되어 완전한 시각-관성 배치 SLAM으로 확장된다.
- **현대 LiDAR-Inertial & Visual-Inertial SLAM 논문**:
  - [FAST-LIO2](file:///home/robot/projects/edu_ws/notes/papers/paper_2022_xu_fast_lio2.md)는 9.4절의 IMU 기구학·바이어스 모델과 오차상태 매니폴드 필터링(IESKF)을 대규모 LiDAR 포인트클라우드 정합(9.1절 ICP의 면-점 확장)과 결합한 대표 사례다.
  - Forster et al. (2017, *On-Manifold Preintegration for Real-Time Visual-Inertial Odometry*)과 Brossard et al. (2021, *Associating Uncertainty to Extended Poses for on Lie Group IMU Preintegration*)은 9.4.8절 $SE_2(3)$ IMU 사전적분의 원천 논문으로, VINS-Mono, ORB-SLAM3, GTSAM의 IMU 팩터 구현과 직결된다.

## 7. 핵심 정리 체크리스트
- [ ] 포인트클라우드 정합에서 치환 $d = r + C^\top y - p$로 병진과 회전을 분리하고, $W = U D V^\top$로부터 $C^* = U\,\mathrm{diag}(1, 1, \det U \det V) V^\top$를 유도하며 $\det U \det V$의 기하학적 역할을 설명할 수 있다.
- [ ] 단위 사원수 고유값 해법($W_q q = \lambda_{\min} q$)과 $SE(3)$ 가우스-뉴턴 해법($\epsilon^* = \mathcal{T}_{\mathrm{op}}\mathcal{M}^{-1}\mathcal{T}_{\mathrm{op}}^\top a$)의 장단점 및 가관측성 조건(비공선 3점)을 비교할 수 있다.
- [ ] $SE(3)$ EKF의 5대 방정식에서 모션 자코비안 $F_{k-1} = \mathrm{Ad}(\Xi_k)$가 상태에 무관함을 확인하고, 배치 MAP의 블록 삼중대각 구조 및 Invariant EKF와의 연결점을 설명할 수 있다.
- [ ] 포즈 그래프 완화의 상대 오차 $e_{k\ell} = \ln(\bar{T}_{k\ell} T_\ell T_k^{-1})^\vee$를 선형화해 자코비안 $G_{k\ell}$과 가중 블록 그래프 라플라시안 $A$를 구성할 수 있다.
- [ ] $5\times 5$ 확장 포즈 군 $SE_2(3)$, 타임머신 행렬 $\Delta(\tau)$, 그리고 중력·포즈와 IMU 적분을 분리하는 $SE_2(3)$ IMU 사전적분 오차 $e_T$와 바이어스 1차 보정($B_0 \beta_0$)을 단계별로 전개할 수 있다.
