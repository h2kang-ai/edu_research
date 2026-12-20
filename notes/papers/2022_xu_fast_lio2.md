---
id: "paper-2022-xu-fast-lio2"
type: "paper"
title: "FAST-LIO2: Fast Direct LiDAR-Inertial Odometry"
authors: ["Wei Xu", "Yixi Cai", "Dongjiao He", "Jiarong Lin", "Fu Zhang"]
year: 2022
venue: "IEEE T-RO"
venue_tier: "SCIE-Top"
doi: "10.1109/TRO.2022.3141876"
url: "https://arxiv.org/abs/2107.06829"
pdf_path: "library/papers/2022_xu_fast_lio2_direct_lidar_inertial_odometry.pdf"
method: ["estimation", "slam-perception"]
platform: ["uav", "mobile"]
system_scale: ["single-agent"]
task: ["navigation"]
keywords: ["LIO", "IESKF", "ikd-Tree", "Manifold", "SMW", "Direct Registration", "SLAM", "IMU", "FoV"]
summary: "특징점 추출 없이 원시 LiDAR 포인트를 맵에 직접 정합하는 고속 밀결합 LiDAR-관성 오도메트리(LIO)로, 매니폴드 위 반복 오차상태 칼만 필터(IESKF)의 SMW 기반 새 칼만 이득 공식과 증분형 k-d 트리(ikd-Tree)를 결합해 온보드 ARM 환경에서도 최대 100 Hz 실시간 정밀 추정을 달성한 IEEE T-RO 대표 논문입니다."
relations:
  - target: "book-state-estimation-ch04"
    type: "textbook_foundation"
    label: "IEKF · MAP 이론 기반"
  - target: "book-state-estimation-ch08"
    type: "textbook_foundation"
    label: "SO(3)/SE(3) 매니폴드 연산"
  - target: "book-state-estimation-ch09"
    type: "textbook_foundation"
    label: "관성 항법 · 포인트클라우드 정합"
  - target: "book-modern-robotics-ch03"
    type: "textbook_foundation"
    label: "강체 회전·변환 기초"
---

## 1. 한 줄 핵심 요약
> **FAST-LIO2**는 기존 LiDAR 오도메트리가 의존하던 **수작업 특징점 추출(Edge/Plane Feature Extraction)**과 **매 스텝 정적 k-d 트리 전면 재구축**이라는 두 병목을 동시에 제거한 **직접(Direct) 밀결합 LiDAR-관성 오도메트리(LIO)** 프레임워크입니다. 첫째, 매니폴드 $\mathcal{M} = SO(3) \times \mathbb{R}^{15} \times SO(3) \times \mathbb{R}^3$ 위의 **반복 오차상태 칼만 필터(IESKF)**에 **Sherman–Morrison–Woodbury(SMW)** 역행렬 보조정리를 적용해 칼만 이득 계산 복잡도를 측정점 수 $m$의 세제곱 $O(m^3)$에서 상태 차원 $n=24$에 의존하는 $O(mn^2 + n^3)$으로 축소함으로써 수천 개의 원시(Raw) 포인트를 맵에 직접 정합하고 LiDAR–IMU 외부 파라미터까지 온라인 보정합니다. 둘째, 박스 단위 다운샘플링·지연 삭제(Lazy Deletion)·비동기 2스레드 동적 리밸런싱을 지원하는 증분 자료구조 **`ikd-Tree`**를 제안해 맵 갱신과 $k$-NN 탐색을 $O(\log N)$ 수준으로 유지함으로써, 특징점이 희박한 환경이나 좁은 시야각(FoV)의 솔리드스테이트 LiDAR 및 초고속 UAV 비행(각속도 $>1000^\circ/\text{s}$, 100 Hz 출력)에서도 기존 SOTA(LIO-SAM, LILI-OM, LINS, FAST-LIO) 대비 높은 정확도와 압도적인 연산 속도를 입증합니다.

## 2. 대표 블록다이어그램 (Direct LIO: On-Manifold IESKF & `ikd-Tree` Loop)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="FAST-LIO2 Direct LIO 아키텍처 블록다이어그램">
    <defs>
      <marker id="arr-fl2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-fl2-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-fl2-emerald" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
    </defs>

    <!-- IMU Input -->
    <rect x="14" y="24" width="138" height="62" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>
    <text x="83" y="49" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">IMU 측정 (50~1000 Hz)</text>
    <text x="83" y="69" text-anchor="middle" font-size="11" fill="#475569">u = [ω_m, a_m]</text>

    <!-- LiDAR Raw Input -->
    <rect x="14" y="138" width="138" height="72" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>
    <text x="83" y="162" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">Raw LiDAR 스캔</text>
    <text x="83" y="180" text-anchor="middle" font-size="11" fill="#475569">특징점 추출 없음</text>
    <text x="83" y="197" text-anchor="middle" font-size="10.5" fill="#64748b">원시 포인트 L_p_j (t_j)</text>

    <!-- Forward / Backward Propagation -->
    <rect x="184" y="18" width="186" height="82" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="277" y="40" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">IMU 전파 (Propagation)</text>
    <text x="277" y="59" text-anchor="middle" font-size="10.8" fill="#1d4ed8">• Forward: 예측 상태 x̂_k, 공분산 P̂_k</text>
    <text x="277" y="77" text-anchor="middle" font-size="10.8" fill="#1d4ed8">• Backward: 모션 왜곡 보정 (Deskew)</text>
    <text x="277" y="92" text-anchor="middle" font-size="10" fill="#3b82f6">t_j → 스캔 종료 시각 t_k 투영</text>

    <!-- Point-to-Plane Residual -->
    <rect x="184" y="138" width="186" height="72" rx="10" fill="#fefce8" stroke="#ca8a04" stroke-width="2"/>
    <text x="277" y="161" text-anchor="middle" font-size="12.5" font-weight="700" fill="#854d0e">직접 점-평면 잔차 계산</text>
    <text x="277" y="180" text-anchor="middle" font-size="10.8" fill="#a16207">z_j^κ = u_j^T (G_p̂_j^κ − G_q_j)</text>
    <text x="277" y="198" text-anchor="middle" font-size="10.5" fill="#a16207">자코비안 H_j^κ (Pose + Extrinsic)</text>

    <!-- On-Manifold IESKF Core -->
    <rect x="406" y="24" width="248" height="186" rx="12" fill="#fef2f2" stroke="#dc2626" stroke-width="2.2"/>
    <text x="530" y="48" text-anchor="middle" font-size="13.5" font-weight="800" fill="#991b1b">On-Manifold IESKF (MAP 반복 갱신)</text>
    <text x="530" y="69" text-anchor="middle" font-size="11" font-weight="600" fill="#b91c1c">1. 접공간 투영: P = (J^κ)⁻¹ P̂_k (J^κ)⁻ᵀ</text>
    <text x="530" y="90" text-anchor="middle" font-size="11" font-weight="700" fill="#7f1d1d">2. SMW 새 칼만 이득 (24×24 역행렬)</text>
    <text x="530" y="109" text-anchor="middle" font-size="10.8" fill="#991b1b">K = (Hᵀ R⁻¹ H + P⁻¹)⁻¹ Hᵀ R⁻¹</text>
    <text x="530" y="128" text-anchor="middle" font-size="10.5" fill="#b91c1c">복잡도 O(m³) → O(m n² + n³), n = 24</text>
    <text x="530" y="149" text-anchor="middle" font-size="11" font-weight="600" fill="#7f1d1d">3. 상태 갱신: x̂^{κ+1} = x̂^κ ⊞ Δx</text>
    <text x="530" y="169" text-anchor="middle" font-size="10.8" fill="#991b1b">4. 수렴 판정: ‖Δx‖ &lt; ε → 반복 종료</text>
    <text x="530" y="191" text-anchor="middle" font-size="10.8" fill="#991b1b">5. 공분산 갱신: P̄_k = (I − K H) P</text>

    <!-- Odometry Output -->
    <rect x="690" y="56" width="174" height="86" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="777" y="81" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">최적 추정 상태 출력</text>
    <text x="777" y="101" text-anchor="middle" font-size="11" fill="#047857">Pose (R, p, v), Bias (b_ω, b_a)</text>
    <text x="777" y="118" text-anchor="middle" font-size="11" fill="#047857">Gravity g + Extrinsic (I_R_L, I_p_L)</text>
    <text x="777" y="133" text-anchor="middle" font-size="10" fill="#059669">실시간 최대 100 Hz Odometry</text>

    <!-- ikd-Tree Map Management (Bottom Span) -->
    <rect x="184" y="246" width="680" height="78" rx="12" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
    <text x="524" y="269" text-anchor="middle" font-size="13" font-weight="800" fill="#166534">ikd-Tree (Incremental k-d Tree) 동적 맵 관리</text>
    <text x="348" y="291" text-anchor="middle" font-size="10.8" fill="#15803d">[Thread 1: Main] 박스 다운샘플링 증분 삽입 O(log N)</text>
    <text x="348" y="309" text-anchor="middle" font-size="10.8" fill="#15803d">• 지연 삭제 (Lazy Box Delete) &amp; k-NN 평면 탐색</text>
    <line x1="534" y1="278" x2="534" y2="316" stroke="#86efac" stroke-width="1.5" stroke-dasharray="4,2"/>
    <text x="696" y="291" text-anchor="middle" font-size="10.8" fill="#15803d">[Thread 2: Async] Scapegoat 조건 (α_bal, α_del)</text>
    <text x="696" y="309" text-anchor="middle" font-size="10.8" fill="#15803d">• OperationLogger 기반 무중단 병렬 리빌드</text>

    <!-- Connecting Arrows -->
    <line x1="152" y1="55" x2="184" y2="55" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-fl2)"/>
    <line x1="152" y1="174" x2="184" y2="174" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-fl2)"/>
    <!-- Backward Prop to Deskew -->
    <line x1="277" y1="100" x2="277" y2="138" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-fl2-blue)"/>
    <text x="322" y="123" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">Deskew 변환</text>
    <!-- Forward Prop to IESKF -->
    <line x1="370" y1="58" x2="406" y2="58" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-fl2)"/>
    <!-- Residual to IESKF -->
    <line x1="370" y1="174" x2="406" y2="174" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-fl2)"/>
    <!-- IESKF Iteration Feedback to Residual -->
    <path d="M 455 210 L 455 228 L 277 228 L 277 210" fill="none" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arr-fl2)"/>
    <text x="366" y="224" text-anchor="middle" font-size="9.8" font-weight="600" fill="#b91c1c">반복 κ → κ+1 재탐색/재선형화</text>
    <!-- IESKF to Output -->
    <line x1="654" y1="99" x2="690" y2="99" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-fl2-emerald)"/>
    <!-- Output to ikd-Tree -->
    <path d="M 777 142 L 777 246" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#arr-fl2-emerald)"/>
    <text x="822" y="198" text-anchor="middle" font-size="10" font-weight="600" fill="#047857">신규 글로벌 점</text>
    <text x="822" y="212" text-anchor="middle" font-size="10" font-weight="600" fill="#047857">증분 등록</text>
    <!-- ikd-Tree to Residual (k-NN Query) -->
    <path d="M 220 246 L 220 210" fill="none" stroke="#16a34a" stroke-width="2" marker-end="url(#arr-fl2-emerald)"/>
    <text x="150" y="232" text-anchor="middle" font-size="10" font-weight="600" fill="#15803d">k-NN 평면 질의</text>
  </svg>
  <p class="diagram-caption">그림 1. FAST-LIO2의 밀결합 직접 LIO 파이프라인: IMU 전·후방 전파, 원시 포인트 직접 정합 IESKF(SMW 새 칼만 이득), 그리고 비동기 2스레드 ikd-Tree 동적 맵 관리 루프</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 LiDAR-관성 오도메트리(LIO)의 두 가지 구조적 한계
전통적인 LOAM 계열 및 특징점 기반 LIO(LINS, LIO-SAM, LILI-OM, 초기 FAST-LIO)는 실시간성을 확보하기 위해 두 가지 타협을 수용해 왔으나, 이는 현대 로보틱스 환경에서 치명적인 약점으로 작용합니다.

1. **수작업 특징점 추출(Hand-Crafted Feature Extraction)의 취약성**: 곡률(Smoothness)을 계산해 소수의 Edge(모서리)·Plane(평면) 특징점만 추출하는 방식은 (i) 회전식 멀티빔 LiDAR의 스캔 패턴에 강하게 종속되어 비반복(Non-repetitive) 스캔 패턴과 좁은 시야각(FoV)을 갖는 솔리드스테이트 LiDAR(예: Livox Avia/Horizon)로 일반화하기 어렵고, (ii) 복도·개활지·수풀 등 특징점이 희박한 환경에서 기하학적 구속이 쉽게 퇴화(Degeneracy)하며, (iii) 원시 포인트클라우드에 담긴 풍부한 미소 평면 정보를 대거 버리게 됩니다.
2. **필터/최적화 연산량과 정적 k-d 트리 재구축 병목**: 특징점을 버리고 수천 개의 원시 포인트를 직접 정합하려 하면 두 개의 계산 벽에 부딪힙니다.
   - 표준 EKF/IEKF의 칼만 이득 공식은 측정 차원 $m \times m$ 행렬의 역행렬을 요구하므로 $O(m^3)$ 복잡도로 폭발합니다.
   - 기존 맵 관리(FLANN, PCL `kd-tree`)는 새 스캔이 들어올 때마다 전체 맵 포인트 $N$개에 대해 트리를 매번 새로 구축($O(N \log N)$)해야 하므로 맵이 커질수록 실시간성이 붕괴합니다.

FAST-LIO2는 이 두 병목을 **수학적 동치 변형(SMW 기반 새 칼만 이득)**과 **자료구조 혁신(`ikd-Tree`)**으로 정면 돌파합니다.

### 3.2 핵심 기호 체계 (Notation Table)
논문은 전역 좌표계 $G$(첫 번째 IMU 프레임과 정렬), IMU 바디 프레임 $I$, LiDAR 프레임 $L$을 사용하며, LiDAR와 IMU 사이의 6-DoF 외부 파라미터(Extrinsics)까지 상태 벡터에 포함해 **온라인 보정**합니다.

| 기호 | 수학적 공간 / 차원 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $\mathcal{M}$ | $SO(3) \times \mathbb{R}^{15} \times SO(3) \times \mathbb{R}^3$ ($\dim = 24$) | 상태가 정의되는 복합 매니폴드 (Manifold) |
| $\mathbf{x}$ | $\mathcal{M}$ (자유도 $n = 24$) | 전체 상태: $[{}^G\mathbf{R}_I^\top,\, {}^G\mathbf{p}_I^\top,\, {}^G\mathbf{v}_I^\top,\, \mathbf{b}_{\boldsymbol{\omega}}^\top,\, \mathbf{b}_{\mathbf{a}}^\top,\, {}^G\mathbf{g}^\top,\, {}^I\mathbf{R}_L^\top,\, {}^I\mathbf{p}_L^\top]^\top$ |
| ${}^G\mathbf{R}_I,\, {}^G\mathbf{p}_I,\, {}^G\mathbf{v}_I$ | $SO(3),\, \mathbb{R}^3,\, \mathbb{R}^3$ | 전역 좌표계 $G$ 기준 IMU의 자세, 위치, 속도 |
| $\mathbf{b}_{\boldsymbol{\omega}},\, \mathbf{b}_{\mathbf{a}}$ | $\mathbb{R}^3,\, \mathbb{R}^3$ | 자이로스코프 및 가속도계의 랜덤 워크 바이어스 |
| ${}^G\mathbf{g}$ | $\mathbb{R}^3$ | 전역 좌표계 $G$에서 표현된 중력 벡터 |
| ${}^I\mathbf{R}_L,\, {}^I\mathbf{p}_L$ | $SO(3),\, \mathbb{R}^3$ | LiDAR–IMU 간 6-DoF 외부 파라미터 (온라인 추정 대상) |
| $\hat{\mathbf{x}}_k,\, \hat{\mathbf{x}}_k^\kappa,\, \bar{\mathbf{x}}_k$ | $\mathcal{M}$ | 스캔 $k$의 IMU 예측(사전) 상태, $\kappa$번째 반복 추정치, 최종 사후 추정치 |
| $\tilde{\mathbf{x}},\, \tilde{\mathbf{x}}^\kappa$ | $\mathbb{R}^{24}$ | 접공간(Tangent Space) 오차 상태: $\tilde{\mathbf{x}} = \mathbf{x} \boxminus \hat{\mathbf{x}}$ |
| $\boxplus,\, \boxminus$ | $\mathcal{M} \times \mathbb{R}^{24} \to \mathcal{M}$, $\mathcal{M} \times \mathcal{M} \to \mathbb{R}^{24}$ | 매니폴드 위 캡슐화된 가산(Boxplus)·감산(Boxminus) 연산자 |
| $\mathbf{u}$ | $\mathbb{R}^6$ | IMU 원시 입력 벡터: $\mathbf{u} = [\boldsymbol{\omega}_m^\top,\, \mathbf{a}_m^\top]^\top$ |
| $\mathbf{w}$ | $\mathbb{R}^{12}$ | IMU 공정 잡음 벡터: $\mathbf{w} = [\mathbf{n}_{\boldsymbol{\omega}}^\top,\, \mathbf{n}_{\mathbf{a}}^\top,\, \mathbf{n}_{\mathbf{b}\boldsymbol{\omega}}^\top,\, \mathbf{n}_{\mathbf{b}\mathbf{a}}^\top]^\top$ |
| ${}^L\mathbf{p}_j,\, {}^L\mathbf{n}_j$ | $\mathbb{R}^3,\, \mathbb{R}^3$ | LiDAR 프레임의 $j$번째 측정점 좌표 및 거리·방위각 측정 잡음 |
| $\mathbf{u}_j,\, {}^G\mathbf{q}_j$ | $\mathbb{R}^3,\, \mathbb{R}^3$ | `ikd-Tree`에서 탐색한 국소 평면의 단위 법선벡터 및 평면 위의 대표점 |
| $\mathbf{P},\, \mathbf{Q},\, \mathbf{R}$ | $\mathbb{R}^{24 \times 24},\, \mathbb{R}^{12 \times 12},\, \mathbb{R}^{m \times m}$ | 오차 상태 공분산, IMU 잡음 공분산, LiDAR 측정 잡음 공분산 |
| $\mathbf{J}^\kappa$ | $\mathbb{R}^{24 \times 24}$ | 반복점 $\hat{\mathbf{x}}_k^\kappa$에서 사전 오차 $\tilde{\mathbf{x}}_k$의 접공간 투영 자코비안 |
| $L,\, R,\, \gamma$ | $\mathbb{R}_+$ | `ikd-Tree` 로컬 맵 큐브 한 변 길이, 탐지 반경 기준값, 이동 계수 ($r=\gamma R$) |
| $\alpha_{\text{bal}},\, \alpha_{\text{del}}$ | $(0.5, 1),\, (0, 1)$ | `ikd-Tree` Scapegoat 리밸런싱 기준 임계값 (기본 $0.6,\, 0.5$) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 매니폴드 연산자($\boxplus, \boxminus$)와 연속-이산 IMU 기구학 모델

#### (1) $SO(3)$ 및 복합 매니폴드 $\mathcal{M}$ 위의 연산자
회전 행렬군 $SO(3)$는 벡터 공간이 아니므로 덧셈 대신 지수 사상(Exponential Map)과 로그 사상(Logarithmic Map)으로 국소 접공간 $\mathbb{R}^3$과 연결합니다. 임의의 회전 벡터 $\mathbf{r} \in \mathbb{R}^3$와 반대칭 행렬 연산자 $\lfloor \mathbf{r} \rfloor_\times \in \mathfrak{so}(3)$에 대해 로드리게스(Rodrigues) 공식은 다음과 같습니다.

$$\text{Exp}(\mathbf{r}) = \mathbf{I} + \frac{\sin\Vert \mathbf{r} \Vert}{\Vert \mathbf{r} \Vert}\lfloor \mathbf{r} \rfloor_\times + \frac{1 - \cos\Vert \mathbf{r} \Vert}{\Vert \mathbf{r} \Vert^2}\lfloor \mathbf{r} \rfloor_\times^2, \qquad \text{Log}(\mathbf{R}) = \frac{\theta}{2\sin\theta}(\mathbf{R} - \mathbf{R}^\top)^\vee$$

여기서 $\theta = \arccos\left(\frac{\text{tr}(\mathbf{R}) - 1}{2}\right)$이며 $(\cdot)^\vee$는 반대칭 행렬을 $\mathbb{R}^3$ 벡터로 되돌리는 연산자입니다. 이를 바탕으로 $SO(3)$와 유클리드 공간 $\mathbb{R}^n$의 곱 매니폴드 $\mathcal{M} = SO(3) \times \mathbb{R}^{15} \times SO(3) \times \mathbb{R}^3$ 위의 연산자 $\boxplus, \boxminus$를 성분별로 정의합니다.

$$\mathbf{R}_1 \boxplus \mathbf{r} = \mathbf{R}_1 \text{Exp}(\mathbf{r}), \qquad \mathbf{R}_2 \boxminus \mathbf{R}_1 = \text{Log}(\mathbf{R}_1^\top \mathbf{R}_2)$$

$$\mathbf{a} \boxplus \mathbf{b} = \mathbf{a} + \mathbf{b}, \qquad \mathbf{a} \boxminus \mathbf{b} = \mathbf{a} - \mathbf{b} \qquad (\mathbf{a}, \mathbf{b} \in \mathbb{R}^n)$$

즉, $\mathbf{x} = \hat{\mathbf{x}} \boxplus \tilde{\mathbf{x}}$는 회전 성분에는 우측 곱셈 섭동(${}^G\mathbf{R}_I = {}^G\hat{\mathbf{R}}_I \text{Exp}(\delta\boldsymbol{\theta}_I)$, ${}^I\mathbf{R}_L = {}^I\hat{\mathbf{R}}_L \text{Exp}(\delta\boldsymbol{\theta}_L)$)을, 벡터 성분에는 일반 덧셈을 적용하는 연산입니다.

#### (2) 연속 시간 기구학 모델과 영차 홀드(ZOH) 이산화
IMU의 각속도 측정 $\boldsymbol{\omega}_m = \boldsymbol{\omega} + \mathbf{b}_{\boldsymbol{\omega}} + \mathbf{n}_{\boldsymbol{\omega}}$과 선가속도 측정 $\mathbf{a}_m = \mathbf{a} + \mathbf{b}_{\mathbf{a}} + \mathbf{n}_{\mathbf{a}}$를 사용하면 연속 시간 상태 미분방정식(논문 Eq. (2))은 다음과 같이 기술됩니다.

$${}^G\dot{\mathbf{R}}_I = {}^G\mathbf{R}_I \lfloor \boldsymbol{\omega}_m - \mathbf{b}_{\boldsymbol{\omega}} - \mathbf{n}_{\boldsymbol{\omega}} \rfloor_\times, \qquad {}^G\dot{\mathbf{p}}_I = {}^G\mathbf{v}_I$$

$${}^G\dot{\mathbf{v}}_I = {}^G\mathbf{R}_I (\mathbf{a}_m - \mathbf{b}_{\mathbf{a}} - \mathbf{n}_{\mathbf{a}}) + {}^G\mathbf{g}, \qquad \dot{\mathbf{b}}_{\boldsymbol{\omega}} = \mathbf{n}_{\mathbf{b}\boldsymbol{\omega}}, \qquad \dot{\mathbf{b}}_{\mathbf{a}} = \mathbf{n}_{\mathbf{b}\mathbf{a}}$$

$${}^G\dot{\mathbf{g}} = \mathbf{0}, \qquad {}^I\dot{\mathbf{R}}_L = \mathbf{0}, \qquad {}^I\dot{\mathbf{p}}_L = \mathbf{0}$$

외부 파라미터 $({}^I\mathbf{R}_L, {}^I\mathbf{p}_L)$과 중력 벡터 ${}^G\mathbf{g}$는 시간 불변(미분 0)으로 모델링하되, 상태 공분산과 LiDAR 관측 자코비안을 통해 매 스캔마다 점진적으로 정밀 추정됩니다. IMU 샘플링 간격 $\Delta t$ 동안 입력이 일정하다고 가정(Zero-Order Hold)하면 이산 시간 전이식(Eq. (3))은 매니폴드 $\boxplus$ 연산으로 깔끔하게 통합됩니다.

$$\mathbf{x}_{i+1} = \mathbf{x}_i \boxplus \left( \Delta t \, \mathbf{f}(\mathbf{x}_i, \mathbf{u}_i, \mathbf{w}_i) \right)$$

여기서 이산 증분 함수 $\mathbf{f}(\mathbf{x}_i, \mathbf{u}_i, \mathbf{w}_i) \in \mathbb{R}^{24}$는 다음과 같습니다.

$$\mathbf{f}(\mathbf{x}_i, \mathbf{u}_i, \mathbf{w}_i) = \begin{bmatrix} \boldsymbol{\omega}_{m_i} - \mathbf{b}_{\boldsymbol{\omega}_i} - \mathbf{n}_{\boldsymbol{\omega}_i} \\ {}^G\mathbf{v}_{I_i} + \frac{1}{2}({}^G\mathbf{R}_{I_i}(\mathbf{a}_{m_i} - \mathbf{b}_{\mathbf{a}_i} - \mathbf{n}_{\mathbf{a}_i}) + {}^G\mathbf{g}_i)\Delta t \\ {}^G\mathbf{R}_{I_i}(\mathbf{a}_{m_i} - \mathbf{b}_{\mathbf{a}_i} - \mathbf{n}_{\mathbf{a}_i}) + {}^G\mathbf{g}_i \\ \mathbf{n}_{\mathbf{b}\boldsymbol{\omega}_i} \\ \mathbf{n}_{\mathbf{b}\mathbf{a}_i} \\ \mathbf{0}_{3\times 1} \\ \mathbf{0}_{3\times 1} \\ \mathbf{0}_{3\times 1} \end{bmatrix}$$

#### (3) 전방 전파 (Forward Propagation): 상태와 공분산 예측
직전 스캔 $k-1$의 최적 사후 추정치 $(\bar{\mathbf{x}}_{k-1}, \bar{\mathbf{P}}_{k-1})$에서 출발하여, 새 스캔 종료 시각 $t_k$까지 들어오는 모든 IMU 샘플 $i$에 대해 공정 잡음 $\mathbf{w}_i = \mathbf{0}$으로 두고 명목 상태(Nominal State)를 재귀적으로 전파합니다(Eq. (4)).

$$\hat{\mathbf{x}}_{i+1} = \hat{\mathbf{x}}_i \boxplus \left( \Delta t \, \mathbf{f}(\hat{\mathbf{x}}_i, \mathbf{u}_i, \mathbf{0}) \right), \qquad \hat{\mathbf{x}}_0 = \bar{\mathbf{x}}_{k-1}$$

오차 상태 $\tilde{\mathbf{x}}_i = \mathbf{x}_i \boxminus \hat{\mathbf{x}}_i$의 전파를 선형화하면(Eq. (5)~(8)) 다음과 같습니다.

$$\tilde{\mathbf{x}}_{i+1} = \mathbf{x}_{i+1} \boxminus \hat{\mathbf{x}}_{i+1} \simeq \mathbf{F}_{\tilde{\mathbf{x}}_i} \tilde{\mathbf{x}}_i + \mathbf{F}_{\mathbf{w}_i} \mathbf{w}_i$$

$$\hat{\mathbf{P}}_{i+1} = \mathbf{F}_{\tilde{\mathbf{x}}_i} \hat{\mathbf{P}}_i \mathbf{F}_{\tilde{\mathbf{x}}_i}^\top + \mathbf{F}_{\mathbf{w}_i} \mathbf{Q}_i \mathbf{F}_{\mathbf{w}_i}^\top, \qquad \hat{\mathbf{P}}_0 = \bar{\mathbf{P}}_{k-1}$$

여기서 $\mathbf{F}_{\tilde{\mathbf{x}}_i} = \left.\frac{\partial (\mathbf{x}_{i+1} \boxminus \hat{\mathbf{x}}_{i+1})}{\partial \tilde{\mathbf{x}}_i}\right|_{\tilde{\mathbf{x}}_i=\mathbf{0}, \mathbf{w}_i=\mathbf{0}}$와 $\mathbf{F}_{\mathbf{w}_i} = \left.\frac{\partial (\mathbf{x}_{i+1} \boxminus \hat{\mathbf{x}}_{i+1})}{\partial \mathbf{w}_i}\right|_{\tilde{\mathbf{x}}_i=\mathbf{0}, \mathbf{w}_i=\mathbf{0}}$의 주요 비자명 블록은 다음과 같습니다.
- 자세 오차 전파: $\delta\boldsymbol{\theta}_{I_{i+1}} \simeq \text{Exp}(-\hat{\boldsymbol{\omega}}_i \Delta t)\,\delta\boldsymbol{\theta}_{I_i} - \mathbf{A}(\hat{\boldsymbol{\omega}}_i \Delta t)^\top \Delta t\, (\delta\mathbf{b}_{\boldsymbol{\omega}_i} + \mathbf{n}_{\boldsymbol{\omega}_i})$ (단, $\hat{\boldsymbol{\omega}}_i = \boldsymbol{\omega}_{m_i} - \hat{\mathbf{b}}_{\boldsymbol{\omega}_i}$, $\mathbf{A}(\cdot)^\top = \mathbf{J}_r(\cdot)$는 $SO(3)$ 우측 자코비안).
- 속도 오차 전파: $\delta\mathbf{v}_{I_{i+1}} \simeq \delta\mathbf{v}_{I_i} - {}^G\hat{\mathbf{R}}_{I_i} \lfloor \hat{\mathbf{a}}_i \rfloor_\times \Delta t\, \delta\boldsymbol{\theta}_{I_i} - {}^G\hat{\mathbf{R}}_{I_i}\Delta t\, (\delta\mathbf{b}_{\mathbf{a}_i} + \mathbf{n}_{\mathbf{a}_i}) + \Delta t\,\delta\mathbf{g}_i$ (단, $\hat{\mathbf{a}}_i = \mathbf{a}_{m_i} - \hat{\mathbf{b}}_{\mathbf{a}_i}$).
- 위치 오차 전파: $\delta\mathbf{p}_{I_{i+1}} \simeq \delta\mathbf{p}_{I_i} + \Delta t\,\delta\mathbf{v}_{I_i}$ (1차 근사, 또는 2차 항 포함).
- 외부 파라미터·중력 블록: $\mathbf{I}_3$로 항등 전파.

스캔 종료 시각 $t_k$에 도달하면 사전 추정치 $\hat{\mathbf{x}}_k$와 사전 공분산 $\hat{\mathbf{P}}_k$를 얻습니다.

#### (4) 후방 전파 (Backward Propagation): 모션 왜곡 보정 (Motion Distortion Compensation / Deskewing)
LiDAR는 한 스캔 구간 $(t_{k-1}, t_k]$ 동안 수만 개의 포인트를 서로 다른 시각 $\rho_j \in (t_{k-1}, t_k]$에 순차적으로 샘플링합니다. 고속 기동 중인 로봇에서는 각 포인트가 서로 다른 센서 포즈에서 관측되므로 **모션 왜곡(Motion Distortion)**이 발생합니다.

FAST-LIO2는 스캔 종료 시각 $t_k$를 기준 시각으로 삼아, 전방 전파 시 저장해 둔 IMU 측정치를 **시간 역방향($\rho_j$를 $t_k$에서 $t_{k-1}$로 거슬러 올라가며)**으로 적분해 상대 변환 ${}^{I_k}\check{\mathbf{T}}_{I_j} = ({}^{I_k}\check{\mathbf{R}}_{I_j}, {}^{I_k}\check{\mathbf{p}}_{I_j})$를 계산합니다(Eq. (9)):

$${}^{I_k}\check{\mathbf{R}}_{I_{j-1}} = {}^{I_k}\check{\mathbf{R}}_{I_j} \text{Exp}\left(-\check{\boldsymbol{\omega}}_i \Delta t_j\right)$$

$${}^{I_k}\check{\mathbf{v}}_{I_{j-1}} = {}^{I_k}\check{\mathbf{v}}_{I_j} - {}^{I_k}\check{\mathbf{R}}_{I_j} \check{\mathbf{a}}_i \Delta t_j - {}^G\hat{\mathbf{R}}_{I_k}^\top {}^G\hat{\mathbf{g}}_k \Delta t_j$$

$${}^{I_k}\check{\mathbf{p}}_{I_{j-1}} = {}^{I_k}\check{\mathbf{p}}_{I_j} - {}^{I_k}\check{\mathbf{v}}_{I_j} \Delta t_j + \frac{1}{2}{}^{I_k}\check{\mathbf{R}}_{I_j} \check{\mathbf{a}}_i \Delta t_j^2 + \frac{1}{2}{}^G\hat{\mathbf{R}}_{I_k}^\top {}^G\hat{\mathbf{g}}_k \Delta t_j^2$$

여기서 초기값은 스캔 종료 시점의 상대 상태 ${}^{I_k}\check{\mathbf{R}}_{I_k} = \mathbf{I}$, ${}^{I_k}\check{\mathbf{p}}_{I_k} = \mathbf{0}$, ${}^{I_k}\check{\mathbf{v}}_{I_k} = {}^G\hat{\mathbf{R}}_{I_k}^\top {}^G\hat{\mathbf{v}}_{I_k}$이며, $\Delta t_j = \rho_j - \rho_{j-1} > 0$, $\check{\boldsymbol{\omega}}_i = \boldsymbol{\omega}_{m_i} - \hat{\mathbf{b}}_{\boldsymbol{\omega}_k}$, $\check{\mathbf{a}}_i = \mathbf{a}_{m_i} - \hat{\mathbf{b}}_{\mathbf{a}_k}$입니다. 이렇게 구한 상대 포즈와 현재 외부 파라미터 추정치 $({}^I\hat{\mathbf{R}}_{L_k}, {}^I\hat{\mathbf{p}}_{L_k})$를 이용해 시각 $\rho_j$의 원시 포인트 ${}^{L_j}\mathbf{p}_j$를 **스캔 종료 시점의 LiDAR 프레임 $L_k$로 투영(Deskewing)**합니다(Eq. (10)):

$${}^{L_k}\mathbf{p}_j = {}^I\hat{\mathbf{R}}_{L_k}^\top \left( {}^{I_k}\check{\mathbf{R}}_{I_j} \left( {}^I\hat{\mathbf{R}}_{L_k} {}^{L_j}\mathbf{p}_j + {}^I\hat{\mathbf{p}}_{L_k} \right) + {}^{I_k}\check{\mathbf{p}}_{I_j} - {}^I\hat{\mathbf{p}}_{L_k} \right)$$

> **왜 굳이 "후방 전파"를 쓰는가?**
> 전방 전파만으로도 모든 시각의 전역 포즈를 저장할 수 있지만, 후방 전파를 쓰면 스캔 끝 시각 $t_k$에서의 최종 보정된 바이어스($\hat{\mathbf{b}}_{\boldsymbol{\omega}_k}, \hat{\mathbf{b}}_{\mathbf{a}_k}$)와 중력 방향(${}^G\hat{\mathbf{R}}_{I_k}^\top {}^G\hat{\mathbf{g}}_k$)을 기준으로 모든 포인트를 단일 기준 프레임 $L_k$에 정밀하게 모을 수 있어, 이후 IESKF 반복에서 모든 포인트를 **하나의 스캔 종료 상태 $\mathbf{x}_k$의 함수**로 통일해 다룰 수 있습니다.

---

### 4.2 직접 원시 점-평면 측정 모델과 매니폴드 선형화 (Measurement Jacobian 유도)

#### (1) 점-평면(Point-to-Plane) 측정 방정식
왜곡 보정된 원시 포인트 ${}^L\mathbf{p}_j \equiv {}^{L_k}\mathbf{p}_j$의 실제(잡음 없는) 위치는 ${}^L\mathbf{p}_j^{\text{gt}} = {}^L\mathbf{p}_j + {}^L\mathbf{n}_j$입니다. 현재 $\kappa$번째 반복 상태 $\hat{\mathbf{x}}_k^\kappa$로 이 점을 전역 좌표계로 변환한 예측 위치 ${}^G\hat{\mathbf{p}}_j^\kappa = {}^G\hat{\mathbf{T}}_{I_k}^\kappa {}^I\hat{\mathbf{T}}_{L_k}^\kappa {}^L\mathbf{p}_j$ 주변에서 `ikd-Tree`로 가장 가까운 맵 포인트 5개를 탐색하고, 이들이 이루는 국소 평면의 단위 법선벡터 $\mathbf{u}_j \in \mathbb{R}^3$과 평면 위 대표점 ${}^G\mathbf{q}_j \in \mathbb{R}^3$을 적합합니다.

참 상태 $\mathbf{x}_k$와 참 포인트 위치는 반드시 해당 국소 평면 위에 놓여야 하므로, 다음과 같은 **암시적(Implicit) 측정 모델**(Eq. (12))을 얻습니다.

$$0 = h_j(\mathbf{x}_k, {}^L\mathbf{n}_j) = \mathbf{u}_j^\top \left( {}^G\mathbf{T}_{I_k} {}^I\mathbf{T}_{L_k} \left( {}^L\mathbf{p}_j + {}^L\mathbf{n}_j \right) - {}^G\mathbf{q}_j \right)$$

여기서 변환을 명시적으로 풀면 다음과 같습니다.

$${}^G\mathbf{T}_{I_k} {}^I\mathbf{T}_{L_k} \left( {}^L\mathbf{p}_j + {}^L\mathbf{n}_j \right) = {}^G\mathbf{R}_{I_k} \left( {}^I\mathbf{R}_{L_k} ({}^L\mathbf{p}_j + {}^L\mathbf{n}_j) + {}^I\mathbf{p}_{L_k} \right) + {}^G\mathbf{p}_{I_k}$$

#### (2) 매니폴드 위 1차 테일러 선형화 및 자코비안 $\mathbf{H}_j^\kappa$ 명시적 유도
참 상태 $\mathbf{x}_k$를 현재 반복점 $\hat{\mathbf{x}}_k^\kappa$ 주변의 접공간 오차 $\tilde{\mathbf{x}}_k^\kappa = \mathbf{x}_k \boxminus \hat{\mathbf{x}}_k^\kappa$로 섭동 전개합니다. 회전·위치·외부 파라미터의 오차 성분을 각각 $\delta\boldsymbol{\theta}_I, \delta\mathbf{p}_I, \delta\boldsymbol{\theta}_L, \delta\mathbf{p}_L \in \mathbb{R}^3$라 하면, 1차 근사 $\text{Exp}(\delta\boldsymbol{\theta}) \simeq \mathbf{I} + \lfloor \delta\boldsymbol{\theta} \rfloor_\times$에 의해:

$${}^G\mathbf{R}_{I_k} = {}^G\hat{\mathbf{R}}_{I_k}^\kappa \text{Exp}(\delta\boldsymbol{\theta}_I) \simeq {}^G\hat{\mathbf{R}}_{I_k}^\kappa \left( \mathbf{I} + \lfloor \delta\boldsymbol{\theta}_I \rfloor_\times \right)$$

$${}^I\mathbf{R}_{L_k} = {}^I\hat{\mathbf{R}}_{L_k}^\kappa \text{Exp}(\delta\boldsymbol{\theta}_L) \simeq {}^I\hat{\mathbf{R}}_{L_k}^\kappa \left( \mathbf{I} + \lfloor \delta\boldsymbol{\theta}_L \rfloor_\times \right)$$

$${}^G\mathbf{p}_{I_k} = {}^G\hat{\mathbf{p}}_{I_k}^\kappa + \delta\mathbf{p}_I, \qquad {}^I\mathbf{p}_{L_k} = {}^I\hat{\mathbf{p}}_{L_k}^\kappa + \delta\mathbf{p}_L$$

먼저 IMU 프레임에서 본 포인트 위치 ${}^I\hat{\mathbf{p}}_j^\kappa \triangleq {}^I\hat{\mathbf{R}}_{L_k}^\kappa {}^L\mathbf{p}_j + {}^I\hat{\mathbf{p}}_{L_k}^\kappa$를 정의하고, 이를 ${}^G\mathbf{T}_{I_k} {}^I\mathbf{T}_{L_k}({}^L\mathbf{p}_j + {}^L\mathbf{n}_j)$에 대입한 뒤 2차 이상 미소항($\delta \cdot \delta$, $\delta \cdot {}^L\mathbf{n}_j$)을 제거합니다.

1. **IMU 프레임 내부 섭동**:

$${}^I\mathbf{p}_j^{\text{gt}} \simeq {}^I\hat{\mathbf{R}}_{L_k}^\kappa \left( \mathbf{I} + \lfloor \delta\boldsymbol{\theta}_L \rfloor_\times \right) {}^L\mathbf{p}_j + {}^I\hat{\mathbf{R}}_{L_k}^\kappa {}^L\mathbf{n}_j + {}^I\hat{\mathbf{p}}_{L_k}^\kappa + \delta\mathbf{p}_L$$

반대칭 행렬의 교환 성질 $\lfloor \mathbf{a} \rfloor_\times \mathbf{b} = -\lfloor \mathbf{b} \rfloor_\times \mathbf{a}$를 적용하면:

$${}^I\mathbf{p}_j^{\text{gt}} \simeq {}^I\hat{\mathbf{p}}_j^\kappa - {}^I\hat{\mathbf{R}}_{L_k}^\kappa \lfloor {}^L\mathbf{p}_j \rfloor_\times \delta\boldsymbol{\theta}_L + \delta\mathbf{p}_L + {}^I\hat{\mathbf{R}}_{L_k}^\kappa {}^L\mathbf{n}_j$$

2. **전역 프레임 $G$로의 변환 섭동**:

$${}^G\mathbf{p}_j^{\text{gt}} \simeq {}^G\hat{\mathbf{R}}_{I_k}^\kappa (\mathbf{I} + \lfloor \delta\boldsymbol{\theta}_I \rfloor_\times) {}^I\mathbf{p}_j^{\text{gt}} + {}^G\hat{\mathbf{p}}_{I_k}^\kappa + \delta\mathbf{p}_I$$

1차 항만 남기고 다시 $\lfloor \delta\boldsymbol{\theta}_I \rfloor_\times {}^I\hat{\mathbf{p}}_j^\kappa = -\lfloor {}^I\hat{\mathbf{p}}_j^\kappa \rfloor_\times \delta\boldsymbol{\theta}_I$를 적용하면:

$${}^G\mathbf{p}_j^{\text{gt}} \simeq {}^G\hat{\mathbf{p}}_j^\kappa - {}^G\hat{\mathbf{R}}_{I_k}^\kappa \lfloor {}^I\hat{\mathbf{p}}_j^\kappa \rfloor_\times \delta\boldsymbol{\theta}_I + \delta\mathbf{p}_I - {}^G\hat{\mathbf{R}}_{I_k}^\kappa {}^I\hat{\mathbf{R}}_{L_k}^\kappa \lfloor {}^L\mathbf{p}_j \rfloor_\times \delta\boldsymbol{\theta}_L + {}^G\hat{\mathbf{R}}_{I_k}^\kappa \delta\mathbf{p}_L + {}^G\hat{\mathbf{R}}_{I_k}^\kappa {}^I\hat{\mathbf{R}}_{L_k}^\kappa {}^L\mathbf{n}_j$$

3. **법선벡터 $\mathbf{u}_j^\top$와의 내적**: 측정 방정식(Eq. (13))은 다음과 같이 선형화됩니다.

$$0 = h_j(\mathbf{x}_k, {}^L\mathbf{n}_j) \simeq z_j^\kappa + \mathbf{H}_j^\kappa \tilde{\mathbf{x}}_k^\kappa + v_j$$

여기서 각 항의 명시적 식은 다음과 같습니다.
- **잔차 (Residual)**: $z_j^\kappa = h_j(\hat{\mathbf{x}}_k^\kappa, \mathbf{0}) = \mathbf{u}_j^\top ({}^G\hat{\mathbf{p}}_j^\kappa - {}^G\mathbf{q}_j) \in \mathbb{R}$
- **측정 자코비안 $\mathbf{H}_j^\kappa \in \mathbb{R}^{1 \times 24}$**: 상태 순서 $[\delta\boldsymbol{\theta}_I,\, \delta\mathbf{p}_I,\, \delta\mathbf{v}_I,\, \delta\mathbf{b}_{\boldsymbol{\omega}},\, \delta\mathbf{b}_{\mathbf{a}},\, \delta\mathbf{g},\, \delta\boldsymbol{\theta}_L,\, \delta\mathbf{p}_L]$에 대해

$$\mathbf{H}_j^\kappa = \begin{bmatrix} -\mathbf{u}_j^\top {}^G\hat{\mathbf{R}}_{I_k}^\kappa \lfloor {}^I\hat{\mathbf{p}}_j^\kappa \rfloor_\times & \mathbf{u}_j^\top & \mathbf{0}_{1\times 12} & -\mathbf{u}_j^\top {}^G\hat{\mathbf{R}}_{I_k}^\kappa {}^I\hat{\mathbf{R}}_{L_k}^\kappa \lfloor {}^L\mathbf{p}_j \rfloor_\times & \mathbf{u}_j^\top {}^G\hat{\mathbf{R}}_{I_k}^\kappa \end{bmatrix}$$

- **등가 스칼라 측정 잡음 $v_j$ 및 분산 $R_j$**: $v_j = \mathbf{u}_j^\top {}^G\hat{\mathbf{R}}_{I_k}^\kappa {}^I\hat{\mathbf{R}}_{L_k}^\kappa {}^L\mathbf{n}_j \sim \mathcal{N}(0, R_j)$이며, ${}^L\mathbf{n}_j \sim \mathcal{N}(\mathbf{0}, \boldsymbol{\Sigma}_{n_j})$일 때

$$R_j = \mathbf{u}_j^\top {}^G\hat{\mathbf{R}}_{I_k}^\kappa {}^I\hat{\mathbf{R}}_{L_k}^\kappa \boldsymbol{\Sigma}_{n_j} ({}^I\hat{\mathbf{R}}_{L_k}^\kappa)^\top ({}^G\hat{\mathbf{R}}_{I_k}^\kappa)^\top \mathbf{u}_j$$

(실무에서는 센서 등방성 가정을 두어 $R_j$를 상수 스칼라 $\sigma_L^2$, 예컨대 $0.001\,\text{m}^2$ 수준으로 단순화하면 $\mathbf{R} = \sigma_L^2 \mathbf{I}_m$가 대각 행렬이 되어 뒤의 $\mathbf{R}^{-1}$ 연산이 단순 스칼라 나눗셈으로 축소됩니다.)

---

### 4.3 매니폴드 위 IESKF의 MAP 최적화 정식화와 접공간 투영 ($\mathbf{J}^\kappa$)

IMU 전방 전파로 얻은 사전 분포는 예측점 $\hat{\mathbf{x}}_k$의 접공간에서 정의됩니다:

$$\mathbf{x}_k \boxminus \hat{\mathbf{x}}_k = \tilde{\mathbf{x}}_k \sim \mathcal{N}(\mathbf{0}, \hat{\mathbf{P}}_k)$$

그런데 반복 칼만 필터의 $\kappa$번째 스텝에서는 측정 모델이 $\hat{\mathbf{x}}_k$가 아니라 **현재 반복점 $\hat{\mathbf{x}}_k^\kappa$의 접공간** 오차 $\tilde{\mathbf{x}}_k^\kappa = \mathbf{x}_k \boxminus \hat{\mathbf{x}}_k^\kappa$에 대해 선형화되어 있습니다. 두 접공간은 회전 매니폴드 $SO(3)$의 곡률 때문에 동일하지 않으므로, $\mathbf{x}_k = \hat{\mathbf{x}}_k^\kappa \boxplus \tilde{\mathbf{x}}_k^\kappa$를 사전 오차식에 대입해 1차 전개해야 합니다(Eq. (14)):

$$\mathbf{x}_k \boxminus \hat{\mathbf{x}}_k = \left( \hat{\mathbf{x}}_k^\kappa \boxplus \tilde{\mathbf{x}}_k^\kappa \right) \boxminus \hat{\mathbf{x}}_k \simeq \left( \hat{\mathbf{x}}_k^\kappa \boxminus \hat{\mathbf{x}}_k \right) + \mathbf{J}^\kappa \tilde{\mathbf{x}}_k^\kappa$$

여기서 $\mathbf{J}^\kappa \in \mathbb{R}^{24 \times 24}$는 $\tilde{\mathbf{x}}_k^\kappa$에 대한 편미분 자코비안이며, $SO(3)$의 BCH(Baker–Campbell–Hausdorff) 공식에 의해 블록 대각 형태(Eq. (16))를 가집니다.

$$\mathbf{J}^\kappa = \text{diag}\left( \mathbf{A}(\delta{}^G\boldsymbol{\theta}_{I_k}^\kappa)^{-\top},\; \mathbf{I}_{15},\; \mathbf{A}(\delta{}^I\boldsymbol{\theta}_{L_k}^\kappa)^{-\top},\; \mathbf{I}_3 \right)$$

여기서 $\delta{}^G\boldsymbol{\theta}_{I_k}^\kappa = {}^G\hat{\mathbf{R}}_{I_k}^\kappa \boxminus {}^G\hat{\mathbf{R}}_{I_k}$, $\delta{}^I\boldsymbol{\theta}_{L_k}^\kappa = {}^I\hat{\mathbf{R}}_{L_k}^\kappa \boxminus {}^I\hat{\mathbf{R}}_{L_k}$이며, $SO(3)$의 좌측 자코비안 역행렬의 전치(즉 우측 자코비안의 역행렬 $\mathbf{J}_r(\boldsymbol{\phi})^{-1} = \mathbf{A}(\boldsymbol{\phi})^{-\top}$)는 다음과 같습니다.

$$\mathbf{A}(\boldsymbol{\phi})^{-\top} = \mathbf{I} + \frac{1}{2}\lfloor \boldsymbol{\phi} \rfloor_\times + \left( \frac{1}{\Vert \boldsymbol{\phi} \Vert^2} - \frac{1 + \cos\Vert \boldsymbol{\phi} \Vert}{2\Vert \boldsymbol{\phi} \Vert \sin\Vert \boldsymbol{\phi} \Vert} \right)\lfloor \boldsymbol{\phi} \rfloor_\times^2$$

이를 이용해 사전 분포를 $\tilde{\mathbf{x}}_k^\kappa$의 접공간으로 옮기면, 변형된 사전 공분산(Eq. (15))은 다음과 같이 정의됩니다.

$$\mathbf{P} \triangleq \left( \mathbf{J}^\kappa \right)^{-1} \hat{\mathbf{P}}_k \left( \mathbf{J}^\kappa \right)^{-\top}$$

이제 사전 분포와 $m$개의 LiDAR 점-평면 관측 우도를 결합하면, $\kappa$번째 반복에서의 **최대 사후 확률(MAP: Maximum A Posteriori) 추정 문제**(Eq. (17))는 가중 비선형 최소제곱 문제로 정식화됩니다.

$$\min_{\tilde{\mathbf{x}}_k^\kappa} \; \left( \left\Vert \mathbf{x}_k \boxminus \hat{\mathbf{x}}_k \right\Vert_{\hat{\mathbf{P}}_k^{-1}}^2 + \sum_{j=1}^m \left\Vert z_j^\kappa + \mathbf{H}_j^\kappa \tilde{\mathbf{x}}_k^\kappa \right\Vert_{R_j^{-1}}^2 \right)$$

선형화 식 $\mathbf{x}_k \boxminus \hat{\mathbf{x}}_k \simeq \mathbf{d}^\kappa + \mathbf{J}^\kappa \tilde{\mathbf{x}}_k^\kappa$ (여기서 $\mathbf{d}^\kappa \triangleq \hat{\mathbf{x}}_k^\kappa \boxminus \hat{\mathbf{x}}_k$)와 $\mathbf{P}^{-1} = (\mathbf{J}^\kappa)^\top \hat{\mathbf{P}}_k^{-1} \mathbf{J}^\kappa$를 대입하면, 목적함수 $J(\tilde{\mathbf{x}}_k^\kappa)$는 다음과 같이 정리됩니다.

$$J(\tilde{\mathbf{x}}_k^\kappa) = \left\Vert (\mathbf{J}^\kappa)^{-1}\mathbf{d}^\kappa + \tilde{\mathbf{x}}_k^\kappa \right\Vert_{\mathbf{P}^{-1}}^2 + \left\Vert \mathbf{z}_k^\kappa + \mathbf{H} \tilde{\mathbf{x}}_k^\kappa \right\Vert_{\mathbf{R}^{-1}}^2$$

여기서 $\mathbf{z}_k^\kappa = [z_1^\kappa, \dots, z_m^\kappa]^\top \in \mathbb{R}^m$, $\mathbf{H} = [(\mathbf{H}_1^\kappa)^\top, \dots, (\mathbf{H}_m^\kappa)^\top]^\top \in \mathbb{R}^{m \times 24}$, $\mathbf{R} = \text{diag}(R_1, \dots, R_m) \in \mathbb{R}^{m \times m}$입니다.

---

### 4.4 Sherman–Morrison–Woodbury(SMW) 기반 새 칼만 이득 공식 유도

위 이차 목적함수 $J(\tilde{\mathbf{x}}_k^\kappa)$의 최적해(즉 **Gauss–Newton 스텝**)를 구하기 위해 $\tilde{\mathbf{x}}_k^\kappa$에 대해 미분하여 $0$으로 놓습니다.

$$\frac{1}{2}\frac{\partial J}{\partial \tilde{\mathbf{x}}_k^\kappa} = \mathbf{P}^{-1}\left( (\mathbf{J}^\kappa)^{-1}\mathbf{d}^\kappa + \tilde{\mathbf{x}}_k^\kappa \right) + \mathbf{H}^\top \mathbf{R}^{-1}\left( \mathbf{z}_k^\kappa + \mathbf{H}\tilde{\mathbf{x}}_k^\kappa \right) = \mathbf{0}$$

$\tilde{\mathbf{x}}_k^\kappa$에 대해 항을 모으면 다음과 같은 **정규 방정식(Normal Equation)**을 얻습니다.

$$\left( \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1} \right) \tilde{\mathbf{x}}_k^\kappa = -\mathbf{H}^\top \mathbf{R}^{-1}\mathbf{z}_k^\kappa - \mathbf{P}^{-1}(\mathbf{J}^\kappa)^{-1}\mathbf{d}^\kappa$$

양변에 $\left(\mathbf{H}^\top \mathbf{R}^{-1}\mathbf{H} + \mathbf{P}^{-1}\right)^{-1}$을 곱하고 우변의 $\mathbf{P}^{-1}$을 $(\mathbf{H}^\top \mathbf{R}^{-1}\mathbf{H} + \mathbf{P}^{-1}) - \mathbf{H}^\top \mathbf{R}^{-1}\mathbf{H}$로 분해하면:

$$\tilde{\mathbf{x}}_k^\kappa = -\underbrace{\left( \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1} \right)^{-1} \mathbf{H}^\top \mathbf{R}^{-1}}_{\triangleq\, \mathbf{K}} \mathbf{z}_k^\kappa - \left( \mathbf{I} - \underbrace{\left( \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1} \right)^{-1} \mathbf{H}^\top \mathbf{R}^{-1}}_{\mathbf{K}} \mathbf{H} \right) (\mathbf{J}^\kappa)^{-1}\mathbf{d}^\kappa$$

#### 표준 칼만 이득과의 대수적 동치성 증명 (SMW 역행렬 보조정리)
표준 칼만 필터의 이득 행렬 $\mathbf{K}_{\text{std}} = \mathbf{P}\mathbf{H}^\top (\mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R})^{-1}$과 위에서 등장한 행렬 $\mathbf{K}_{\text{new}} = (\mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1})^{-1} \mathbf{H}^\top \mathbf{R}^{-1}$이 정확히 일치함을 두 가지 경로로 엄밀히 보일 수 있습니다.

**경로 A (Sherman–Morrison–Woodbury Matrix Inversion Lemma 직접 적용)**
일반 SMW 항등식 $(\mathbf{A} + \mathbf{U}\mathbf{C}\mathbf{V})^{-1} = \mathbf{A}^{-1} - \mathbf{A}^{-1}\mathbf{U}(\mathbf{C}^{-1} + \mathbf{V}\mathbf{A}^{-1}\mathbf{U})^{-1}\mathbf{V}\mathbf{A}^{-1}$에서 $\mathbf{A} = \mathbf{P}^{-1}$, $\mathbf{U} = \mathbf{H}^\top$, $\mathbf{C} = \mathbf{R}^{-1}$, $\mathbf{V} = \mathbf{H}$로 치환하면 사후 공분산 행렬은:

$$\left( \mathbf{P}^{-1} + \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} \right)^{-1} = \mathbf{P} - \mathbf{P}\mathbf{H}^\top \left( \mathbf{R} + \mathbf{H}\mathbf{P}\mathbf{H}^\top \right)^{-1} \mathbf{H}\mathbf{P}$$

이제 양변의 오른쪽에 $\mathbf{H}^\top \mathbf{R}^{-1}$을 곱합니다.

$$\begin{aligned}
\left( \mathbf{P}^{-1} + \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} \right)^{-1} \mathbf{H}^\top \mathbf{R}^{-1}
&= \mathbf{P}\mathbf{H}^\top \mathbf{R}^{-1} - \mathbf{P}\mathbf{H}^\top (\mathbf{R} + \mathbf{H}\mathbf{P}\mathbf{H}^\top)^{-1} \mathbf{H}\mathbf{P}\mathbf{H}^\top \mathbf{R}^{-1} \\
&= \mathbf{P}\mathbf{H}^\top (\mathbf{R} + \mathbf{H}\mathbf{P}\mathbf{H}^\top)^{-1} \left[ (\mathbf{R} + \mathbf{H}\mathbf{P}\mathbf{H}^\top) - \mathbf{H}\mathbf{P}\mathbf{H}^\top \right] \mathbf{R}^{-1} \\
&= \mathbf{P}\mathbf{H}^\top (\mathbf{R} + \mathbf{H}\mathbf{P}\mathbf{H}^\top)^{-1} \mathbf{R} \mathbf{R}^{-1} \\
&= \mathbf{P}\mathbf{H}^\top \left( \mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R} \right)^{-1}
\end{aligned}$$

**경로 B (Push-Through 항등식 1줄 검증)**
다음 행렬 곱을 전개하면 좌·우변이 동일함을 즉시 확인할 수 있습니다.

$$\left( \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1} \right) \mathbf{P}\mathbf{H}^\top = \mathbf{H}^\top \mathbf{R}^{-1}\mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{H}^\top = \mathbf{H}^\top \mathbf{R}^{-1}\left( \mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R} \right)$$

양변의 왼쪽에 $(\mathbf{H}^\top \mathbf{R}^{-1}\mathbf{H} + \mathbf{P}^{-1})^{-1}$, 오른쪽에 $(\mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R})^{-1}$을 곱하면 즉시 **FAST-LIO / FAST-LIO2의 새 칼만 이득 공식**(Eq. (20))을 얻습니다.

$$\mathbf{K} = \left( \mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} + \mathbf{P}^{-1} \right)^{-1} \mathbf{H}^\top \mathbf{R}^{-1}$$

#### 계산 복잡도 극적 절감: $O(m^3) \to O(mn^2 + n^3)$
- **표준 칼만 이득**: 혁신 공분산 $\mathbf{S} = \mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R} \in \mathbb{R}^{m \times m}$의 역행렬을 구해야 합니다. 직접 정합에서는 유효 포인트 수 $m \approx 1000 \sim 5000$이므로 $O(m^3) \approx 10^9 \sim 10^{11}$ FLOPs로 실시간 처리가 절대 불가능합니다.
- **새 칼만 이득**: $\mathbf{R}$은 대각 행렬($m$개 스칼라 나눗셈, $O(m)$)이고, $\mathbf{H}^\top \mathbf{R}^{-1} \mathbf{H} \in \mathbb{R}^{24 \times 24}$의 누적 합산은 $O(mn^2)$이며, 역행렬은 오직 **상태 차원 $n \times n = 24 \times 24$ 행렬**에 대해서만 수행합니다($O(n^3)$). 게다가 $\mathbf{H}_j^\kappa$의 24열 중 12열(속도·바이어스·중력)이 항상 $0$이므로 실제 곱셈은 $12 \times 12$ 부분블록에서만 일어나 연산량이 더욱 줄어듭니다! 즉, **포인트 수 $m$에 대해 완전히 선형(Linear) 시간 복잡도**를 달성합니다.

#### 최종 IESKF 상태 갱신, 수렴 판정 및 공분산 리셋 (Algorithm 1)
구한 칼만 이득 $\mathbf{K}$로 $\kappa$번째 상태 갱신(Eq. (18))을 수행합니다.

$$\Delta\mathbf{x}^\kappa = -\mathbf{K}\mathbf{z}_k^\kappa - (\mathbf{I} - \mathbf{K}\mathbf{H})(\mathbf{J}^\kappa)^{-1}\left( \hat{\mathbf{x}}_k^\kappa \boxminus \hat{\mathbf{x}}_k \right)$$

$$\hat{\mathbf{x}}_k^{\kappa+1} = \hat{\mathbf{x}}_k^\kappa \boxplus \Delta\mathbf{x}^\kappa$$

수렴 조건 $\Vert \hat{\mathbf{x}}_k^{\kappa+1} \boxminus \hat{\mathbf{x}}_k^\kappa \Vert < \epsilon$ (또는 최대 반복 횟수 도달)을 만족할 때까지 `ikd-Tree` 재탐색 → 잔차·자코비안 재선형화 → 상태 갱신을 반복합니다. 수렴 시점의 최종 추정치 $\bar{\mathbf{x}}_k = \hat{\mathbf{x}}_k^{\kappa+1}$과 함께 사후 공분산(Eq. (19))을 갱신합니다.

$$\bar{\mathbf{P}}_k = (\mathbf{I} - \mathbf{K}\mathbf{H})\mathbf{P} = (\mathbf{I} - \mathbf{K}\mathbf{H}) (\mathbf{J}^\kappa)^{-1} \hat{\mathbf{P}}_k (\mathbf{J}^\kappa)^{-\top}$$

> **접공간 리셋(Jacobian Reset)의 물리적 의미**:
> 선형 필터에서는 공분산이 위치 불변이지만, $SO(3)$ 위에서는 추정 평균이 $\hat{\mathbf{x}}_k$에서 $\bar{\mathbf{x}}_k$로 이동하면 오차 공분산이 정의되는 접공간 자체가 회전합니다. $\mathbf{P} = (\mathbf{J}^\kappa)^{-1}\hat{\mathbf{P}}_k(\mathbf{J}^\kappa)^{-\top}$를 거친 뒤 $(\mathbf{I} - \mathbf{K}\mathbf{H})\mathbf{P}$를 적용함으로써, 사후 공분산 $\bar{\mathbf{P}}_k$가 **정확히 최종 수렴점 $\bar{\mathbf{x}}_k$의 접공간에 정렬(Reset)**되어 다음 스텝 IMU 전파의 일관성(Consistency)을 유지합니다.

---

## 5. 알고리즘 및 자료구조 검증 (`ikd-Tree` & 이론 분석)

### 5.1 `ikd-Tree` (Incremental k-d Tree) 자료구조 설계
FAST-LIO2의 또 다른 핵심 축은 동적 맵 관리를 위해 새로 설계된 증분형 이진 탐색 트리 **`ikd-Tree`**입니다. 각 트리 노드 $T$는 다음 속성을 저장합니다.
- 기본 필드: `point` (3D 좌표), `axis` (분할 축 $x/y/z$), `leftchild`, `rightchild`.
- 동적 관리·가지치기(Pruning)용 증강 속성:
  - `treesize` ($S(T)$): 해당 서브트리의 전체 노드 수
  - `invalidnum` ($I(T)$): 지연 삭제 표시된 무효 노드 수
  - `range` ($\mathbf{C}_T$): 서브트리가 포함하는 모든 점의 3D 축정렬 바운딩 박스(AABB)
  - `deleted`, `treedeleted`, `pushdown`: 단일 노드 및 서브트리 전체의 **지연 삭제(Lazy Deletion)** 플래그

#### (1) 박스 단위 다운샘플링이 결합된 증분 삽입 (Point Insertion with On-Tree Downsampling)
새 스캔이 수렴하면 모든 포인트를 전역 좌표계로 변환해 `ikd-Tree`에 추가합니다. 맵 밀도를 일정하게 유지하기 위해 공간을 한 변이 $l$인 복셀(Voxel) 격자 $\mathbf{C}_D$로 나누고:
1. 새 점 $\mathbf{p}$가 속한 복셀 $\mathbf{C}_D$ 내부의 기존 점들을 `ikd-Tree`에서 박스 탐색합니다.
2. 복셀 내 기존 점들과 새 점 $\mathbf{p}$ 중 **복셀 중심에 가장 가까운 단 하나의 점**만 남기고 나머지는 지연 삭제합니다.
- **왜 평균점(Centroid)이 아니라 중심 최단점(Closest-to-Center)을 남기는가?** 평균점을 계산해 새 좌표를 합성하면 오도메트리 드리프트나 측정 잡음이 누적되면서 평면이 미세하게 흐려지거나 왜곡될 수 있는 반면, 실제 측정된 원시 포인트 중 복셀 중심에 가장 가까운 점을 유지하면 원래 기하학적 정밀도를 보존하면서 트리 갱신 비용도 줄어듭니다.

#### (2) 지연 삭제(Lazy Deletion)와 슬라이딩 맵 이동(Map Move / Box Deletion)
로봇이 장거리를 주행할 때 무한히 커지는 맵 메모리를 제한하기 위해, 로봇 주변의 한 변 길이 $L$인 로컬 맵 큐브를 유지합니다.
- 로봇 위치 $\mathbf{p}$가 맵 큐브 경계에서 탐지 거리 $r = \gamma R$ ($R$은 LiDAR 탐지 범위, $\gamma > 1$) 이내로 접근하면, 큐브를 로봇 방향으로 $d = (\gamma - 1)R$만큼 이동시킵니다.
- 이동으로 인해 큐브 밖으로 밀려난 최대 3개의 직육면체 영역 $\mathbf{C}_O$에 대해 **박스 단위 지연 삭제(Algorithm 3)**를 수행합니다.
  - 노드 바운딩 박스 $\mathbf{C}_T$가 $\mathbf{C}_O$와 겹치지 않으면 즉시 가지치기(Prune).
  - $\mathbf{C}_T \subseteq \mathbf{C}_O$이면 서브트리 아래로 내려가지 않고 루트 노드에 `treedeleted = true`, `pushdown = true` 플래그만 $O(1)$에 표시합니다! 실제 플래그 전파는 나중에 해당 노드를 방문할 때만 지연 수행(Lazy Push-down)됩니다.

#### (3) Scapegoat-Tree 기준 동적 리밸런싱과 비동기 2스레드 재구축 (Algorithm 4)
증분 삽입과 지연 삭제를 반복하면 트리가 한쪽으로 치우치거나 무효 노드가 쌓여 탐색 효율이 떨어집니다. 이를 감지하기 위해 매 갱신마다 모든 조상 노드에서 다음 **두 가지 균형 기준**을 검사합니다.

1. **$\alpha$-균형 기준 ($\alpha$-Balanced Criterion)**:

$$\max\left( S(T.\text{leftchild}),\; S(T.\text{rightchild}) \right) < \alpha_{\text{bal}} \cdot S(T), \qquad \alpha_{\text{bal}} \in (0.5, 1)$$

2. **$\alpha$-삭제 기준 ($\alpha$-Deleted Criterion)**:

$$I(T) < \alpha_{\text{del}} \cdot S(T), \qquad \alpha_{\text{del}} \in (0, 1)$$

(논문 기본값: $\alpha_{\text{bal}} = 0.6$, $\alpha_{\text{del}} = 0.5$.) 두 조건 중 하나라도 깨지면 해당 서브트리 중 가장 상위 노드를 재구축 대상으로 지정합니다.
- 서브트리 크기가 $N_{\max}$ 미만이면 메인 스레드에서 즉시 재구축합니다.
- 서브트리 크기가 크면(`treesize` $\ge N_{\max}$) **두 번째 스레드(`ParRebuild`)**에서 비동기로 재구축해 메인 오도메트리 스레드의 실시간성을 보호합니다.
  1. `LockUpdates(T)`: 메인 스레드의 **갱신(삽입/삭제)만 잠그고 $k$-NN 질의(Query)는 허용**한 채, 서브트리의 유효 점만 배열 $V$로 평탄화(`Flatten`)합니다.
  2. `Unlock(T)`: 잠금을 풀면 메인 스레드는 기존 트리로 오도메트리와 증분 갱신을 계속 진행하며, 이때 들어오는 모든 갱신 명령은 큐(`OperationLogger`)에 기록됩니다.
  3. 2번 스레드는 $V$로 완벽히 균형 잡힌 새 서브트리 $T'$를 구축(`Build(V)`)한 뒤, `OperationLogger`에 쌓인 갱신 연산을 $T'$에 그대로 재실행(`IncrementalUpdates`)합니다.
  4. `LockAll(T)`로 극히 짧은 순간($O(1)$ 포인터 교체)만 전체 잠금을 걸어 $T \leftarrow T'$로 교체하고 기존 메모리 `Free(T_temp)`를 해제합니다.

### 5.2 시간 복잡도 증명 및 정적 트리 대비 이론적 우위 (Section V-F)
논문은 `ikd-Tree`의 핵심 연산 복잡도를 Flajolet–Puech 해석과 Scapegoat 트리 높이 상계를 이용해 엄밀히 증명합니다(트리 크기 $n$).

- **트리 높이 상계**: $\alpha_{\text{bal}}$ 균형 조건에 의해 트리의 최대 높이는 정적 k-d 트리의 $\log_2 n$에 상수 배만 곱해진 다음 상계로 엄격히 제한됩니다.

$$h_{\max}(n) \le \log_{1/\alpha_{\text{bal}}}(n) = O(\log n)$$

- **보조정리 1 (Lemma 1 — 박스 단위 탐색·삭제 복잡도)**: 3차원 공간 $S_x \times S_y \times S_z$ 위의 `ikd-Tree`에서 직육면체 $\mathbf{C}_O = L_x \times L_y \times L_z$에 대한 박스 탐색·지연 삭제의 점근적 복잡도는 $a = \log_n\frac{S_x}{L_x}$, $b = \log_n\frac{S_y}{L_y}$, $c = \log_n\frac{S_z}{L_z}$ 및 이들의 최소·중앙·최댓값 $\Delta_{\min}, \Delta_{\text{med}}, \Delta_{\max}$에 대해 $O(H(n))$으로 주어집니다(Eq. (23)).

$$O(H(n)) = \begin{cases}
O(\log n) & \text{if } \Delta_{\min} \ge \alpha(\frac{2}{3}) \quad (*) \\
O(n^{1 - a - b - c}) & \text{if } \Delta_{\max} \le 1 - \alpha(\frac{1}{3}) \quad (**) \\
O(n^{\alpha(\frac{1}{3}) - \Delta_{\min} - \Delta_{\text{med}}}) & \text{if } (*) \text{ and } (**) \text{ fail and } \Delta_{\text{med}} < \alpha(\frac{1}{3}) - \alpha(\frac{2}{3}) \\
O(n^{\alpha(\frac{2}{3}) - \Delta_{\min}}) & \text{otherwise}
\end{cases}$$

여기서 $\alpha(u)$는 Flajolet–Puech 함수로 $\alpha(\frac{1}{3}) = 0.7162$, $\alpha(\frac{2}{3}) = 0.3949$입니다.

- **보조정리 2 (Lemma 2 — 다운샘플링 포함 증분 삽입 복잡도)**: 복셀 $\mathbf{C}_D$는 전체 맵 공간 대비 극히 작으므로 $\Delta_{\min}$이 충분히 커서 Lemma 1의 첫 번째 조건 $(*)$을 만족합니다. 따라서 복셀 박스 탐색·삭제는 $O(\log n)$이며, 최대 높이 $\log_{1/\alpha_{\text{bal}}}(n)$ 트리에서의 점 삽입 역시 $O(\log n)$이므로, **온-트리 다운샘플링 포함 증분 삽입 전체가 $O(\log n)$**으로 증명됩니다.

- **연산별 복잡도 요약 비교**:

| 연산 항목 | 정적 k-d 트리 (매 스캔 재구축) | `ikd-Tree` (단일 스레드) | `ikd-Tree` (병렬 2스레드, 메인 스레드 기준) |
| :--- | :--- | :--- | :--- |
| 포인트 1개 증분 삽입 (다운샘플링 포함) | 전체 재구축 필요 ($O(N \log N)$) | $O(\log N)$ | $O(\log N)$ |
| 박스 단위 삭제 (`Map Move`) | 전체 재구축 필요 ($O(N \log N)$) | $O(H(N))$ | $O(H(N))$ |
| 트리 재구축 (서브트리 크기 $n$) | $O(N \log N)$ | $O(n \log n)$ | **$O(n)$** (`Flatten` + $O(1)$ 포인터 스왑) |
| $k$-최근접 이웃 탐색 ($k$-NN) | $O(\log N)$ | $O(\log N)$ | $O(\log N)$ (Bounds-Overlap-Ball 가지치기) |

### 5.3 IESKF와 매니폴드 Gauss–Newton MAP 최적화의 동치성 및 직접 정합의 본질적 우위
- **Gauss–Newton과의 동치성**: Section 4.4에서 도출한 바와 같이, FAST-LIO2의 IESKF 1회 반복은 사전 공분산 가중치 $\hat{\mathbf{P}}_k^{-1}$와 관측 가중치 $\mathbf{R}^{-1}$을 갖는 **매니폴드 위 MAP 목적함수의 정확히 1회 Gauss–Newton 스텝**과 대수적으로 동치입니다. 표준 Gauss–Newton(예: 팩터 그래프 최적화)과 달리 매 반복에서 이전 스텝들의 과거 상태 전체를 재최적화(Sliding Window)하지 않고 마르코프 사전 분포 $(\hat{\mathbf{x}}_k, \hat{\mathbf{P}}_k)$로 요약하되, **현재 스캔의 비선형성과 데이터 연관($k$-NN 평면 대응쌍)을 수렴할 때까지 반복 갱신**하므로 계산 비용은 필터 수준을 유지하면서 정확도는 비선형 최적화 수준에 근접합니다.
- **직접 정합이 특징점 기반을 압도하는 이유**:
  1. **특징 희박 환경·비구조화 환경 강인성**: 매끄러운 벽면, 좁은 복도, 야외 초원·수풀, 원통형 구조물처럼 뚜렷한 코너·에지가 없는 환경에서도 국소 미소 평면(Local Micro-Planes)이 수백~수천 개 존재하므로 6-DoF 구속이 붕괴하지 않습니다.
  2. **좁은 FoV 솔리드스테이트 LiDAR 대응**: Livox Avia($70.4^\circ \times 77.2^\circ$)나 Horizon($81.7^\circ \times 25.1^\circ$)처럼 시야가 좁고 비반복 로제트(Rosette) 패턴을 그리는 센서에서는 기존 링(Ring) 기반 곡률 특징 추출이 잘 동작하지 않으며 추출되는 특징점 수도 턱없이 부족합니다. 직접 정합은 스캔 패턴에 무관하게 모든 유효 포인트를 활용합니다.
  3. **고속 기동 안정성**: 연산 시간이 극단적으로 짧아져 100 Hz 고속 스캔 분할(Sub-frame Odometry)이 가능해지면, 프레임 간 모션 변위가 작아져 선형화 오차와 $k$-NN 오매칭 확률이 동시에 급감하는 선순환이 일어납니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)

- **핵심 가정 (Assumptions)**:
  1. **정적 환경(Static World) 및 국소 평면 가정**: 관측된 포인트 주변의 5개 최근접 맵 포인트가 국소 평면을 잘 형성한다고 가정합니다(적합 잔차가 일정 임계값을 넘으면 이상치로 기각).
  2. **시간 동기화 및 IMU 영차 홀드**: LiDAR 포인트 타임스탬프 $\rho_j$와 IMU 시각이 동기화되어 있으며, IMU 주기 $\Delta t$ 내에서 각속도·가속도가 일정하다고 가정합니다.
  3. **외부 파라미터 가관측성(Observability)**: 온라인 외부 파라미터 $({}^I\mathbf{R}_L, {}^I\mathbf{p}_L)$이 참값으로 수렴하려면 로봇이 충분한 3축 회전 및 병진 운동을 경험해야 합니다(평면 직진 주행만 하면 일부 축이 비가관측 상태로 남음).
- **한계점 (Limitations)**:
  1. **루프 클로저(Loop Closure) 부재**: FAST-LIO2는 순수 오도메트리(Odometry) 모듈로 설계되어 글로벌 포즈 그래프 최적화나 루프 검출을 포함하지 않습니다. 따라서 수 km 초장거리 주행 시 미세한 누적 드리프트(특히 고도 $z$ 축)를 사후 보정하려면 별도의 백엔드(예: SC-PGO 등)와 결합해야 합니다.
  2. **극심한 기하학적 퇴화(Degeneracy) 환경**: 완전히 평탄한 긴 터널이나 100% 개활지처럼 특정 축의 평면 법선 성분이 전무한 환경에서는 점-평면 자코비안 $\mathbf{H}$가 랭크 결손(Rank-Deficient)이 되어 IMU 적분에만 의존하게 됩니다.
  3. **동적 물체 밀집 환경**: 맵에 동적 장애물(차량, 보행자)의 점이 `ikd-Tree`에 잔존할 경우 잔차 오염을 일으킬 수 있습니다(단, 논문 실험 `ulhk`에서는 다수의 원시 정적 점들 덕분에 동적 차량이 있는 도심에서도 강인함을 보임).

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 벤치마크 데이터셋 및 하드웨어 환경
논문은 총 **5개 오픈 데이터셋(총 37개 시퀀스; 자료구조 벤치마크 18개 + 정확도/속도 벤치마크 19개)**과 **자체 수집 실물 실험(Livox Avia 장착 UAV 고속 비행, 좁은 복도, 항공 매핑, 핸드헬드 극한 회전)**에서 검증을 수행했습니다.
- **벤치마크 데이터셋 구성 (Table II)**:
  - `lili` (솔리드스테이트 Livox Horizon 10 Hz, FoV $81.7^\circ \times 25.1^\circ$ + Xsens MTi-670 IMU 200 Hz, 캠퍼스·도심)
  - `liosam` (회전식 Velodyne VLP-16 10 Hz + MicroStrain 3DM-GX5-25 IMU 1000 Hz, MIT 캠퍼스·숲)
  - `utbm` (Velodyne HDL-32E 10 Hz + Xsens MTi-28A53G25 IMU 100 Hz, 도심 주행 로봇카 최대 50 km/h)
  - `ulhk` (Velodyne HDL-32E 10 Hz + Xsens MTi-10 IMU 100 Hz, 동적 차량 다수 포함 홍콩 도심)
  - `nclt` (Velodyne HDL-32E 10 Hz + MicroStrain MS25 IMU 50 Hz, 대규모 장기 주행·개활지 주차장 포함)
- **연산 플랫폼**: 데스크톱(Intel i7-10700K @ 3.8 GHz, 16 GB RAM) 및 **온보드 ARM 임베디드 컴퓨터(Khadas VIM3, ARM Cortex-A73/A53)**에서 실시간성 검증.

### 7.2 자료구조 성능 비교 (`ikd-Tree` vs 정적 k-d 트리 / Octree / R*-Tree)
18개 시퀀스(맵 포인트 수 최대 수십만 점)에서 `ikd-Tree`를 `FLANN k-d tree`, `nanoflann`, `Octree`, `R*-tree`와 비교한 결과(Section VI-B, Fig. 6~8):
- **증분 맵 갱신 속도**: 정적 k-d 트리(`FLANN`, `nanoflann`)는 맵 크기가 커질수록 매 스캔 재구축 시간이 선형-로그($O(N \log N)$)로 폭증(수십~수백 ms)하는 반면, `ikd-Tree`는 트리 크기 10만~20만 노드에서도 증분 갱신 시간을 **수 ms 이내(정적 k-d 트리 대비 약 10배 이상 빠름, 평균 약 1~4 ms)**로 일정하게 유지했습니다.
- **$k$-NN 탐색 속도**: `ikd-Tree`는 동적 트리임에도 `Octree` 및 `R*-tree`보다 탐색이 훨씬 빠르며, 정적 k-d 트리와 대등하거나(일부 구간에서 bounds-overlap-ball 가지치기 및 캐시 효율 덕분에) 유사한 탐색 시간을 기록해 **전체 처리 시간(갱신 + 탐색)에서 압도적 1위**를 달성했습니다.

### 7.3 오도메트리 정확도(RMSE) 및 연산 시간 벤치마크 (Tables III ~ VII)
19개 시퀀스에서 루프 클로저를 끈 순수 오도메트리 성능으로 **FAST-LIO2**를 **LIO-SAM**, **LILI-OM**, **LINS**, **FAST-LIO(특징점 기반)**와 비교했습니다.

#### (1) 절대 궤적 오차 RMSE (m) 대표 결과 (Table III)
| 시퀀스 (데이터셋) | FAST-LIO2 (직접) | LIO-SAM | LILI-OM | LINS | 비고 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `utbm_1` (HDL-32E) | **15.80** | $\times$ (실패) | 192.42 | 120.72 | 고속 도심 주행 (5.0 km) |
| `utbm_4` (HDL-32E) | **20.38** | $\times$ (실패) | 30.89 | 31.14 | 대규모 도심 루프 |
| `ulhk_1` (HDL-32E) | 1.37 | 1.37 | **1.16** | 1.66 | 동적 차량 다수 |
| `ulhk_2` (HDL-32E) | **2.22** | 2.66 | 17.50 | 4.66 | 동적 도심 환경 |
| `nclt_1` (HDL-32E) | **1.89** | $\times$ (실패) | 7.99 | 2.02 | 장기 대규모 주행 |
| `nclt_2` (HDL-32E) | **2.29** | 11.49 | 12.16 | $\times$ (실패) | 50 Hz 저주파 IMU |
| `nclt_3` (HDL-32E) | **2.78** | 4.42 | 18.89 | 5.21 | 개활지 주차장 포함 |
| `lili_1` (Horizon) | **0.09** | — (미지원) | 0.27 | — (미지원) | 솔리드스테이트 LiDAR |
| `lili_2` (Horizon) | **0.11** | — (미지원) | 0.14 | — (미지원) | 비반복 스캔 패턴 |

*(※ `liosam_1`~`liosam_4`처럼 시작-종료 지점이 일치하는 시퀀스의 End-to-End 드리프트(Table IV)에서도 FAST-LIO2는 `0.02 m ~ 0.18 m` 수준으로 LIO-SAM·LILI-OM·LINS와 대등하거나 더 낮은 오차를 달성했습니다.)*

#### (2) FAST-LIO(특징점 기반) vs FAST-LIO2(직접 정합) Ablation (Table V)
동일한 IESKF 프레임워크 위에서 **특징점 추출 유무와 `ikd-Tree` 도입 효과**를 직접 비교했습니다.
- **정확도**: 거의 모든 `utbm`, `ulhk`, `nclt`, `lili` 시퀀스에서 특징점 없이 원시 포인트를 직접 정합한 **FAST-LIO2가 FAST-LIO보다 일관되게 낮은 RMSE**를 기록했습니다(예: `utbm_2` $44.62\text{ m} \to 19.65\text{ m}$, `nclt_2` $3.26\text{ m} \to 2.29\text{ m}$, `lili_1` $0.28\text{ m} \to 0.09\text{ m}$).
- **속도**: 원시 포인트 수가 훨씬 많음에도 특징점 추출 오버헤드 제거와 `ikd-Tree` 덕분에 스캔당 처리 시간은 유사하거나 오히려 단축되었습니다.

#### (3) 스캔당 평균 연산 시간 (ms) 비교 (Table VI & Table VII)
| 플랫폼 / 데이터셋 | FAST-LIO2 | LIO-SAM | LILI-OM | LINS | 스캔 주기 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| PC (`ulhk` HDL-32E) | **14.37 ms** | 64.91 ms | 112.90 ms | 35.10 ms | 100 ms (10 Hz) |
| PC (`nclt` HDL-32E) | **19.29 ms** | 83.24 ms | 102.93 ms | 35.12 ms | 100 ms (10 Hz) |
| PC (`lili` Horizon) | **9.16 ms** | — | 52.89 ms | — | 100 ms (10 Hz) |
| **ARM Khadas VIM3** (`lili` / Avia) | **~20–30 ms** | 실시간 불가 | 실시간 불가 | 실시간 불가 | 100 ms (10 Hz) |

- 특히 FAST-LIO2는 데스크톱에서 **스캔당 약 9~19 ms**(스캔 주기 100 ms의 10~20% 수준)만 소비하므로, LiDAR 포인트를 10 ms 단위로 잘라 **100 Hz 실시간 오도메트리**로 구동하는 것이 가능합니다.

### 7.4 실물 플랫폼 극한 검증 (Real-World Aggressive Flight & Narrow FoV)
1. **초고속 UAV 비행 및 100 Hz 온보드 제어**: Livox Avia 솔리드스테이트 LiDAR(FoV $70.4^\circ \times 77.2^\circ$)와 DJI/PX4 제어기를 탑재한 쿼드로터에서 FAST-LIO2를 **100 Hz**로 구동해, **최대 속도 $> 7\,\text{m/s}$**, **최대 각속도 $> 1000^\circ/\text{s}$**의 공격적 기동 및 장애물 회피 비행을 외부 모션캡처 없이 온보드 단독으로 완수했습니다.
2. **온라인 외부 파라미터 보정 검증**: 초기 외부 파라미터에 의도적으로 큰 오차(회전 $5^\circ \sim 10^\circ$, 병진 $0.1\,\text{m}$ 이상)를 주입해도, 주행 시작 후 수 초 내에 참값 근처로 안정적으로 수렴함을 확인했습니다.
3. **실무 구현·튜닝 포인트**:
   - **다운샘플링 해상도 $l$**: 실내·소규모 환경은 $0.2 \sim 0.3\,\text{m}$, 야외·대규모 주행은 $0.5\,\text{m}$가 정확도와 `ikd-Tree` 크기 간의 최적 균형점입니다.
   - **스캔 필터링(Point Stride)**: 원시 포인트가 지나치게 많을 때(예: 64/128채널 LiDAR) `point_filter_num`으로 3~4점 중 1점만 균일 샘플링해 넣어도 정확도 손실 없이 연산 시간을 크게 줄일 수 있습니다.
   - **로컬 맵 큐브 크기 $L$**: 기본 $L = 1000\,\text{m}$ 또는 LiDAR 최대 탐지 범위의 2배 이상으로 설정해 `Map Move`가 지나치게 잦지 않도록 유지합니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 표준 칼만 이득 $\mathbf{K} = \mathbf{P}\mathbf{H}^\top(\mathbf{H}\mathbf{P}\mathbf{H}^\top + \mathbf{R})^{-1}$ 대신 SMW 기반 새 칼만 이득 $\mathbf{K} = (\mathbf{H}^\top\mathbf{R}^{-1}\mathbf{H} + \mathbf{P}^{-1})^{-1}\mathbf{H}^\top\mathbf{R}^{-1}$을 쓰면 항상 유리한가? 만약 측정 차원 $m$이 상태 차원 $n$보다 훨씬 작거나($m \ll n$), 사전 공분산 $\mathbf{P}$가 특이(Singular)에 가깝다면 어떤 문제가 생기는가?
> - *해설*: 새 칼만 이득은 $n \times n$ 행렬의 역행렬과 $\mathbf{P}^{-1}$ 계산을 요구하므로, **$m \gg n$인 LiDAR 직접 정합($m \sim 10^3, n = 24$)**에서는 $O(m^3) \to O(mn^2 + n^3)$으로 압도적 이득을 얻지만, 반대로 GPS 위치 3축 측정($m = 3 \ll n = 24$)처럼 측정이 희소한 경우에는 표준 공식이 더 빠릅니다. 또한 새 공식은 $\mathbf{P}^{-1}$과 $\mathbf{R}^{-1}$의 존재를 전제로 하므로, 초기 공분산 $\mathbf{P}_0$나 측정 잡음 공분산 $\mathbf{R}$이 반드시 엄격한 양의 정부호(SPD)가 되도록 수치 안정성(예: 최소 분산 하한 설정)을 보장해야 합니다.

> **고민 2.** 매니폴드 IESKF 업데이트식 $\Delta\mathbf{x}^\kappa = -\mathbf{K}\mathbf{z}_k^\kappa - (\mathbf{I} - \mathbf{K}\mathbf{H})(\mathbf{J}^\kappa)^{-1}(\hat{\mathbf{x}}_k^\kappa \boxminus \hat{\mathbf{x}}_k)$에서 두 번째 항 $-(\mathbf{I} - \mathbf{K}\mathbf{H})(\mathbf{J}^\kappa)^{-1}(\hat{\mathbf{x}}_k^\kappa \boxminus \hat{\mathbf{x}}_k)$이 빠지면 어떤 현상이 일어나는가?
> - *해설*: 첫 번째 반복($\kappa = 0$)에서는 $\hat{\mathbf{x}}_k^0 = \hat{\mathbf{x}}_k$이므로 $\hat{\mathbf{x}}_k^0 \boxminus \hat{\mathbf{x}}_k = \mathbf{0}$이 되어 두 번째 항이 사라집니다. 그러나 $\kappa \ge 1$에서 두 번째 항을 생략하면, 매 반복마다 사전 분포의 중심이 원래 IMU 예측값 $\hat{\mathbf{x}}_k$가 아닌 직전 반복점 $\hat{\mathbf{x}}_k^\kappa$으로 덮어씌워지는 꼴이 되어 **IMU 사전 정보(Prior)가 반복할수록 희석·소멸**하고 LiDAR 관측에 과적합(발산 또는 퇴화 방향 드리프트)됩니다. 또한 $(\mathbf{J}^\kappa)^{-1}$은 $SO(3)$의 곡률 때문에 달라진 두 접공간을 정합해 주는 필수 보정 계수입니다.

> **고민 3.** `ikd-Tree`에서 `ParRebuild`가 2번 스레드에서 서브트리 $T'$를 재구축하는 동안 메인 스레드가 새로운 점을 삽입하거나 삭제하면 데이터 불일치가 발생하지 않는가? 왜 `LockAll(T)`를 전체 재구축 기간 동안 걸지 않았는가?
> - *해설*: 전체 재구축 기간($O(n \log n)$) 동안 `LockAll(T)`를 걸면 메인 스레드의 $k$-NN 질의가 수십 ms 이상 멈춰 실시간 오도메트리가 끊깁니다. 대신 FAST-LIO2는 (1) 평탄화(`Flatten`) 순간에만 갱신 잠금 `LockUpdates`를 걸어 $k$-NN 질의는 전혀 막지 않고, (2) 잠금 해제 후 재구축 도중 메인 스레드에 들어오는 모든 삽입/삭제를 `OperationLogger` 큐에 기록한 뒤, (3) 새 균형 트리 $T'$가 완성되면 기록된 연산을 그대로 재생(Replay)해 기존 트리와 **집합적으로 100% 동일한 점 집합**을 만든 다음, (4) 마지막 포인터 교체 1줄에서만 `LockAll`을 거는 설계로 실시간성과 무손실 일관성을 동시에 달성합니다.

> **고민 4.** 왜 FAST-LIO2는 스캔의 모션 왜곡을 보정할 때 **스캔 시작 시각 $t_{k-1}$**이 아니라 **스캔 종료 시각 $t_k$**로 포인트를 투영하며 후방 전파(Backward Propagation)를 사용하는가?
> - *해설*: 실시간 로봇 제어(특히 100 Hz UAV 피드백 제어)에서는 **가장 최신 시각 $t_k$의 상태**를 지연(Latency) 없이 출력해야 합니다. 만약 $t_{k-1}$을 기준으로 정합하면 스캔 지속 시간(10~100 ms)만큼의 지연이 필연적으로 발생합니다. 반대로 $t_k$를 기준으로 삼고 후방 전파로 모든 포인트를 $L_k$에 모으면, IESKF가 수렴하자마자 **즉시 최신 시각 $t_k$의 최적 포즈와 속도**를 제어기로 넘길 수 있습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론적 교재 기반**:
  - [[book-state-estimation-ch04]]: 비선형 상태추정에서 Iterated EKF(IEKF)가 Gauss–Newton MAP 최적화와 수학적으로 동치임을 보이는 핵심 이론의 직접적 확장입니다.
  - [[book-state-estimation-ch08]]: $SO(3)/SE(3)$ 리 군·리 대수, 지수/로그 사상, BCH 공식, 좌·우측 자코비안 $\mathbf{J}_l, \mathbf{J}_r$ 연산이 매니폴드 $\boxplus, \boxminus$와 접공간 투영 $\mathbf{J}^\kappa$의 토대가 됩니다.
  - [[book-state-estimation-ch09]]: IMU 관성 항법 기구학, 바이어스 랜덤 워크 모델링, 3D 포인트클라우드 정합(ICP/점-평면 오차)의 실전 통합 사례입니다.
  - [[book-modern-robotics-ch03]]: 강체 회전 행렬 $SO(3)$, 반대칭 행렬 $\lfloor \cdot \rfloor_\times$, 동차 변환 행렬 $SE(3)$의 기초를 제공합니다.
- **선행·후속 연구 계보**:
  - **선행**: LOAM(2014) → LINS(2020) / LIO-SAM(2020) / LILI-OM(2021) → **FAST-LIO(2021, RA-L)**(SMW 기반 새 칼만 이득 최초 도입, 특징점 기반 + 정적 k-d 트리).
  - **본 논문 (FAST-LIO2, 2022, T-RO)**: 특징점 추출 완전 제거(직접 정합) + 온라인 외부 파라미터 보정 + `ikd-Tree` 도입으로 LIO의 새로운 사실상 표준(De Facto Standard) 확립.
  - **후속 파생 흐름**:
    - **Faster-LIO (RA-L 2022)**: `ikd-Tree` 대신 병렬 희소 복셀(Incremental Voxel, `iVox`)을 도입해 $k$-NN 탐색을 추가 가속.
    - **Point-LIO (Adv. Intell. Syst. 2023)**: 스캔 묶음이 아닌 **단일 포인트 단위(Point-by-Point)**로 IESKF를 갱신해 IMU 포화(Saturation)가 일어나는 초극한 진동·고속 회전(75 rad/s)까지 돌파.
    - **FAST-LIVO / FAST-LIVO2 (T-RO 2024)**: FAST-LIO2의 직접 LiDAR-관성 파이프라인에 카메라 직접 광도(Photometric) 잔차를 밀결합해 시각-라이다-관성 통합 오도메트리로 확장.
