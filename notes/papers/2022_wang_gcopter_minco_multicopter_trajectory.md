---
id: "paper-2022-wang-gcopter"
type: "paper"
title: "Geometrically Constrained Trajectory Optimization for Multicopters"
authors: ["Zhepei Wang", "Xin Zhou", "Chao Xu", "Fei Gao"]
year: 2022
venue: "IEEE T-RO"
venue_tier: "SCIE-Top"
doi: "10.1109/TRO.2022.3160022"
url: "https://arxiv.org/abs/2103.00190"
pdf_path: "library/papers/2022_wang_gcopter_minco_multicopter_trajectory.pdf"
method: ["planning", "control-optimal"]
platform: ["uav"]
system_scale: ["single-agent"]
task: ["locomotion", "navigation"]
keywords: ["MINCO", "GCOPTER", "SFC", "Differential Flatness", "PMP", "L-BFGS", "Diffeomorphism", "SE(3) Planning", "Banded PLU"]
summary: "멀티콥터의 미분 평탄성과 다단계 폰트랴긴 최대 원리(PMP)를 결합해 최소 제어 노력 다항식 궤적 클래스 MINCO를 도출하고, O(M) 밴드 PLU 분해·공간-시간 변형·기하학적 제약 소거(미분동형사상 및 매끄러운 전사)·시간 적분 페널티를 통해 복잡한 3D/SE(3) 궤적 최적화를 희소 무제약 NLP로 환원하여 실시간 고속 비행(343.57m 궤적 0.29s 생성, 12.0 m/s, 90도 틸트)을 달성한 기념비적 궤적 최적화 논문입니다."
relations:
  - target: "book-modern-robotics-ch09"
    type: "textbook_foundation"
    label: "다항식 궤적 생성 및 시간 스케일링 기반"
  - target: "book-modern-robotics-ch10"
    type: "textbook_foundation"
    label: "모션 플래닝·충돌 회피 공간 표현 기반"
  - target: "paper-2022-xu-fast-lio2"
    type: "applies"
    label: "실물 고속 비행(12 m/s) 온보드 LiDAR 로컬라이제이션으로 통합"
---

## 1. 한 줄 핵심 요약
> 기존 멀티콥터 궤적 최적화 기법은 **시간 할당(Time Allocation)과 공간 궤적(Spatial Profile)의 강결합**, 그리고 안전 비행 회랑(**SFC**, Safe Flight Corridor)과 비선형 동역학 한계로 인한 **무한 차원 연속시간 부등식 제약** 때문에, 고품질 해를 얻으려면 계산량이 폭발(MISOCP/MIQP/Collocation)하거나 실시간성을 위해 시간 할당을 휴리스틱으로 고정해야 했습니다. **GCOPTER**는 다단계 제어 노력 최소화 문제의 폰트랴긴 최대 원리(**PMP**)로부터 필요충분 최적성 조건을 유도해, 오직 중간 경유점 $\mathbf{q}$와 구간 시간 $\mathbf{T}$만으로 유일하게 결정되는 **MINCO($\mathfrak{T}_{\mathrm{MINCO}}$)** 궤적 클래스를 정의하고 $O(M)$ 밴드 PLU 분해로 궤적과 기울기를 동시에 전파합니다. 나아가 시간 영역 및 구·다포체 공간 제약을 **국소 최솟값을 보존하는 미분동형사상(Diffeomorphism)과 매끄러운 전사(Smooth Surjection)**로 완벽히 소거하고, 연속시간 제약은 구적법 기반 시간 적분 페널티로 통합함으로써 전체 문제를 **초경량 무제약 NLP(L-BFGS)**로 환원해 기존 대비 수 자릿수 빠른 연산과 343.57 m 지하 주차장 12.0 m/s 비행 및 $90^\circ$ $SE(3)$ 좁은 창문 통과를 실물 입증했습니다.

## 2. 대표 블록다이어그램 (MINCO Spatial–Temporal Deformation & Unconstrained NLP Loop)
<div class="diagram-card">
  <svg viewBox="0 0 880 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GCOPTER MINCO 공간-시간 변형 및 기하학적 제약 소거 기반 무제약 궤적 최적화 파이프라인">
    <defs>
      <marker id="arr-gcopter" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-gcopter-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-gcopter-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-gcopter-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
      <marker id="arr-gcopter-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706" />
      </marker>
    </defs>

    <!-- 1. Front-end SFC & Unconstrained Surrogate Variables -->
    <rect x="16" y="22" width="184" height="148" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="108" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">1. 무제약 대리 변수</text>
    <text x="108" y="64" text-anchor="middle" font-size="10.8" fill="#1d4ed8">L-BFGS 최적화 변수 (ξ, τ)</text>
    <rect x="28" y="76" width="160" height="38" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="108" y="93" text-anchor="middle" font-size="10.8" font-weight="700" fill="#1e40af">공간 제약 소거 q = q(ξ)</text>
    <text x="108" y="107" text-anchor="middle" font-size="9.6" fill="#475569">구 f_B / 다포체 V-표현 f_H</text>
    <rect x="28" y="120" width="160" height="38" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="108" y="137" text-anchor="middle" font-size="10.8" font-weight="700" fill="#1e40af">시간 제약 소거 T = T(τ)</text>
    <text x="108" y="151" text-anchor="middle" font-size="9.6" fill="#475569">Softmax(고정T_Σ) / exp(τ)</text>

    <!-- 2. MINCO Linear-Complexity Parameterization -->
    <rect x="234" y="22" width="210" height="148" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="339" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">2. MINCO 궤적 클래스</text>
    <text x="339" y="64" text-anchor="middle" font-size="10.8" fill="#6d28d9">T_MINCO: (2s-1)차 다항식 스플라인</text>
    <rect x="248" y="76" width="182" height="40" rx="7" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.5"/>
    <text x="339" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#5b21b6">M(T) c(q, T) = b(q)</text>
    <text x="339" y="109" text-anchor="middle" font-size="9.6" fill="#475569">Banded PLU 분해 → O(M) 해법</text>
    <rect x="248" y="122" width="182" height="36" rx="7" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.4"/>
    <text x="339" y="138" text-anchor="middle" font-size="10.3" font-weight="700" fill="#4c1d95">수반(Adjoint) 기울기 역전파</text>
    <text x="339" y="151" text-anchor="middle" font-size="9.5" fill="#5b21b6">M^T G = ∂K/∂c (L̄ŪP̄^T 재사용)</text>

    <!-- 3. Flatness Map & Continuous-Time Cost/Penalty -->
    <rect x="478" y="22" width="206" height="148" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="581" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e">3. 평탄 사상 &amp; 목적함수</text>
    <text x="581" y="64" text-anchor="middle" font-size="10.8" fill="#b45309">Flat Output p(t) → (x, u)</text>
    <rect x="490" y="76" width="182" height="38" rx="7" fill="#ffffff" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="581" y="93" text-anchor="middle" font-size="10.6" font-weight="700" fill="#92400e">미분 평탄 사상 Ψ_x, Ψ_u</text>
    <text x="581" y="107" text-anchor="middle" font-size="9.5" fill="#475569">속도·가속도·추력·각속도·SE(3) 타원체</text>
    <rect x="490" y="120" width="182" height="38" rx="7" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>
    <text x="581" y="137" text-anchor="middle" font-size="10.6" font-weight="700" fill="#92400e">목적함수 J(q, T) + I(c, T)</text>
    <text x="581" y="151" text-anchor="middle" font-size="9.5" fill="#78350f">제어 노력 + 시간 정규화 + 사다리꼴 구적</text>

    <!-- 4. Optimal Trajectory & Onboard Execution -->
    <rect x="716" y="22" width="148" height="148" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="790" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">4. 최적 비행 실행</text>
    <text x="790" y="66" text-anchor="middle" font-size="10.5" fill="#047857">c*(q*, T*) 수렴</text>
    <rect x="726" y="78" width="128" height="78" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="790" y="98" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">3D SFC / SE(3) 궤적</text>
    <text x="790" y="114" text-anchor="middle" font-size="9.8" fill="#475569">FAST-LIO2 로컬라이제이션</text>
    <text x="790" y="129" text-anchor="middle" font-size="9.8" fill="#475569">고속 추적 제어기</text>
    <text x="790" y="145" text-anchor="middle" font-size="9.5" font-weight="700" fill="#059669">12.0 m/s · 90° 틸트</text>

    <!-- Bottom Feedback Bar: Reverse-Mode Chain Rule & L-BFGS -->
    <rect x="86" y="222" width="600" height="82" rx="12" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
    <text x="386" y="246" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">5. O(M) 역전파 기울기 체인 &amp; L-BFGS 무제약 최적화 루프</text>
    <text x="386" y="267" text-anchor="middle" font-size="11" fill="#334155">∂(J+I)/∂(c, T)  →  [MINCO Adjoint: ∂W/∂q, ∂W/∂T]  →  [기하·시간 사상 Jacobian: ∂W/∂ξ, ∂W/∂τ]</text>
    <text x="386" y="288" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2563eb">국소 최솟값 보존(Prop. 2) · 초기 실행가능 해 불필요 · 단일 스레드 C++11 실시간 수렴</text>

    <!-- Forward Arrows -->
    <line x1="200" y1="96" x2="234" y2="96" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-gcopter-blue)"/>
    <text x="217" y="86" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">q, T</text>

    <line x1="444" y1="96" x2="478" y2="96" stroke="#7c3aed" stroke-width="2.2" marker-end="url(#arr-gcopter-purple)"/>
    <text x="461" y="86" text-anchor="middle" font-size="10" font-weight="700" fill="#7c3aed">c, T</text>

    <line x1="684" y1="96" x2="716" y2="96" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-gcopter-green)"/>
    <text x="700" y="86" text-anchor="middle" font-size="10" font-weight="700" fill="#059669">p*(t)</text>

    <!-- Gradient Backward Loop -->
    <path d="M 581 170 L 581 222" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arr-gcopter-amber)"/>
    <text x="625" y="201" text-anchor="middle" font-size="9.8" font-weight="700" fill="#b45309">∂K/∂c, ∂K/∂T</text>

    <path d="M 339 222 L 339 170" fill="none" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="4,2" marker-end="url(#arr-gcopter-purple)"/>
    <text x="380" y="201" text-anchor="middle" font-size="9.8" font-weight="700" fill="#6d28d9">G 재사용 O(M)</text>

    <path d="M 86 263 L 48 263 L 48 170" fill="none" stroke="#1e293b" stroke-width="2.2" marker-end="url(#arr-gcopter)"/>
    <text x="108" y="202" text-anchor="middle" font-size="9.8" font-weight="700" fill="#0f172a">L-BFGS 업데이트 (ξ, τ)</text>
  </svg>
  <p class="diagram-caption">그림 1. GCOPTER의 기하학적 제약 소거, MINCO O(M) 매개변수화, 미분 평탄 사상, 시간 적분 페널티 및 L-BFGS 무제약 최적화 루프</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 멀티콥터 궤적 최적화의 이론적·실무적 한계
멀티콥터는 미분 평탄(Differentially Flat) 시스템이므로, 3차원 위치와 요(Yaw) 각도로 이루어진 평탄 출력(Flat Output) 궤적 $\mathbf{z}(t)$의 고계 미분(저크 $s=3$ 또는 스냅 $s=4$) 제어 노력을 최소화하면 전 상태와 제어 입력을 대수적으로 복원할 수 있습니다. 그러나 안전 비행 회랑(**SFC**)과 기체 동역학 한계(최대 속도·가속도·추력·각속도·자세 기하)를 동시에 만족하는 시공간 최적 궤적을 구할 때 기존 연구는 다음 딜레마에 직면합니다.

1. **시간 할당과 공간 형상의 강결합 (Spatial–Temporal Coupling)**:
   - Mellinger & Kumar (2011)의 최소 스냅 QP나 Bry et al. (2015)의 폐형식 해법은 구간 시간 $\mathbf{T}$가 주어졌을 때만 볼록(Convex) QP가 됩니다. 시간을 휴리스틱(예: 사다리꼴 속도 프로파일)으로 고정하면 제어 노력이 과도하게 커지고 궤적이 비최적이 됩니다.
   - 반대로 $\mathbf{T}$를 함께 최적화하면(예: Sun et al.의 Bilevel 최적화) 하위 QP의 민감도 계산이나 유한 차분 때문에 계산 비용이 커지고, 구간 할당(Interval Allocation)을 정수 변수로 다루는 MISOCP(Deits & Tedrake)나 MIQP(Tordesillas et al.)는 회랑 개수 $M_P$가 늘어나면 **조합 폭발(Combinatorial Explosion)**로 실시간성을 잃습니다.
2. **연속시간 부등식 제약과 고차원 결정 변수**:
   - Gauss Pseudospectral Collocation(Patterson et al.) 같은 범용 최적제어 솔버는 고정밀 해를 주지만 대규모 NLP가 되어 오프라인에서만 가능합니다.
   - Bézier 곡선의 볼록 껍질(Convex Hull) 성질에 의존하는 방법(Gao et al., Tordesillas et al.)은 궤적을 지나치게 보수적으로 만들거나 제어점 개수가 증가하며, $SE(3)$ 전신 충돌 회피 같은 비선형 제약으로 확장하기 어렵습니다.
3. **고계 다항식 표현의 중복성과 수치 불안정성**:
   - $M$개 구간, $N = 2s-1$차 다항식은 $2Ms \cdot m$개의 계수를 가지지만, 실제 자유도는 경유점과 연속성 조건을 제외하면 훨씬 작습니다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 범위 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $m, s$ | $\mathbb{Z}_+$ ($m=3$, $s \in \{3, 4\}$) | 평탄 출력 차원 $m$ 및 적분기 사슬 차수 $s$ ($s=3$: 최소 저크, $s=4$: 최소 스냅) |
| $M, M_P, K$ | $\mathbb{Z}_+$ ($M = M_P K$) | 궤적 구간(Piece) 수 $M$, SFC 볼록 원시체 수 $M_P$, 원시체당 구간 수 $K$ |
| $\mathbf{z}(t), \mathbf{p}(t)$ | $[t_0, t_M] \to \mathbb{R}^m$ | 평탄 출력 궤적 ($i$번째 구간은 $N=2s-1$차 다항식 $\mathbf{p}_i(t) = \mathbf{c}_i^\top \boldsymbol{\beta}(t - t_{i-1})$) |
| $\mathbf{z}^{[k]}(t)$ | $\mathbb{R}^{m(k+1)}$ | $0$계부터 $k$계 도함수까지 쌓은 상태 벡터 $(\mathbf{z}^\top, \dot{\mathbf{z}}^\top, \dots, (\mathbf{z}^{(k)})^\top)^\top$ |
| $\mathbf{c}, \mathbf{c}_i$ | $\mathbb{R}^{2Ms \times m}, \mathbb{R}^{2s \times m}$ | 전체 및 $i$번째 다항식 계수 행렬 ($\boldsymbol{\beta}(x) = (1, x, \dots, x^{2s-1})^\top$) |
| $\mathbf{q} = (\mathbf{q}_1, \dots, \mathbf{q}_{M-1})$ | $\mathbb{R}^{m \times (M-1)}$ | 중간 경유점(Intermediate Points, $t_i$에서의 $0$계 도함수 위치) |
| $\mathbf{T} = (T_1, \dots, T_M)^\top$ | $\mathbb{R}_{>0}^M$ | 각 궤적 구간의 소요 시간 벡터 (총 비행 시간 $T = \Vert \mathbf{T} \Vert_1$) |
| $d_i, \bar{d}_i$ | $1 \le d_i \le s$, $\bar{d}_i = 2s - d_i$ | $t_i$에서 지정된 도함수 제약 차수 $d_i$ 및 유도되는 연속성 차수 $\bar{d}_i$ |
| $\mathbf{M}(\mathbf{T}), \mathbf{b}(\mathbf{q})$ | $\mathbb{R}^{2Ms \times 2Ms}, \mathbb{R}^{2Ms \times m}$ | MINCO 최적 계수 선형 시스템 $\mathbf{M}(\mathbf{T})\mathbf{c} = \mathbf{b}(\mathbf{q})$의 밴드 행렬 및 우변 |
| $\mathbf{G}$ | $\mathbb{R}^{2Ms \times m}$ | 기울기 역전파를 위한 수반(Adjoint) 행렬 ($\mathbf{M}^\top \mathbf{G} = \partial \mathcal{K}/\partial \mathbf{c}$) |
| $\mathcal{P}_B, \mathcal{P}_H$ | $\subset \mathbb{R}^n$ | 닫힌 공(Ball) 원시체 $\{\mathbf{x} \mid \Vert \mathbf{x}-\mathbf{o} \Vert_2 \le r\}$ 및 볼록 다포체 $\{\mathbf{x} \mid \mathbf{A}\mathbf{x} \preceq \mathbf{b}\}$ |
| $\boldsymbol{\xi}, \boldsymbol{\tau}$ | 유클리드 무제약 공간 | 공간 제약 소거 대리 변수($\mathbf{q}(\boldsymbol{\xi})$) 및 시간 제약 소거 대리 변수($\mathbf{T}(\boldsymbol{\tau})$) |
| $\mathcal{G}, \mathcal{I}_{\mathcal{G}}[\mathbf{p}]$ | $\mathbb{R}^{n_g}, \mathbb{R}_{\ge 0}$ | 연속시간 부등식 제약 벡터($\mathcal{G} \preceq \mathbf{0}$) 및 시간 적분 페널티 범함수 |
| $\Psi_x, \Psi_u$ | 대수적 사상 | 멀티콥터 미분 평탄 사상 (평탄 출력 및 도함수 $\to$ 상태 $\mathbf{x}$ 및 입력 $\mathbf{u}$) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 다단계 최소 제어 노력 문제와 폰트랴긴 최대 원리(PMP) 유도

미분 평탄 출력 $\mathbf{z}(t) \in \mathbb{R}^m$에 대한 $s$차 적분기 사슬(Chain of $s$-Integrators)의 다단계(Multistage) 제어 노력 최소화 문제 (Eq. 18)는 다음과 같이 정식화됩니다. 양의 정부호 가중 행렬 $\mathbf{W} \in \mathbb{R}^{m \times m}$와 고정된 타임스탬프 $t_0 < t_1 < \dots < t_M$에 대해:

$$
\min_{\mathbf{u}(t)} \int_{t_0}^{t_M} \mathbf{u}(t)^\top \mathbf{W} \mathbf{u}(t)\, dt
$$

$$
\text{s.t.}\quad \mathbf{z}^{(s)}(t) = \mathbf{u}(t), \quad \mathbf{z}^{[s-1]}(t_0) = \bar{\mathbf{z}}_o, \quad \mathbf{z}^{[s-1]}(t_M) = \bar{\mathbf{z}}_f, \quad \mathbf{z}^{[d_i - 1]}(t_i) = \bar{\mathbf{z}}_i \;\; (1 \le i < M)
$$

이 문제를 $M$개의 구간 $\Delta_i = [t_{i-1}, t_i]$로 분할하고, 적분 비용을 보조 상태 $\dot{\tilde{y}}_{[i]} = \mathbf{v}_{[i]}^\top \mathbf{W} \mathbf{v}_{[i]}$ ($\tilde{y}_{[i]}(t_{i-1}) = 0$)로 증강(Augment)하면 각 구간 $i$의 증강 상태 $\mathbf{y}_{[i]} = (\mathbf{z}_{[i]}^{[s-1]\top}, \tilde{y}_{[i]})^\top \in \mathbb{R}^{ms+1}$와 수반 변수(Costate) $\boldsymbol{\psi}_{[i]} = (\boldsymbol{\lambda}_{[i]}^\top, \mu_{[i]})^\top \in \mathbb{R}^{ms+1}$에 대한 **폰트랴긴 함수(해밀토니안)** (Eq. 34)를 얻습니다.

$$
H_i(\boldsymbol{\psi}_{[i]}, \mathbf{y}_{[i]}, \mathbf{v}_{[i]}) = \boldsymbol{\lambda}_{[i]}^\top \bar{\mathbf{A}} \mathbf{z}_{[i]}^{[s-1]} + \boldsymbol{\lambda}_{[i]s}^\top \mathbf{v}_{[i]} + \mu_{[i]} \mathbf{v}_{[i]}^\top \mathbf{W} \mathbf{v}_{[i]}
$$

여기서 $\bar{\mathbf{A}}$는 $s$차 적분기 사슬의 상태 행렬이고, $\boldsymbol{\lambda}_{[i]} = (\boldsymbol{\lambda}_{[i]1}^\top, \dots, \boldsymbol{\lambda}_{[i]s}^\top)^\top$입니다. 이제 다단계 PMP(Theorem 1)의 네 조건을 순차적으로 적용합니다.

1. **수반 방정식 (Adjoint Equations, Eq. 36–37)**:
   - $\dot{\mu}_{[i]} = -\frac{\partial H_i}{\partial \tilde{y}_{[i]}} = 0 \implies \mu_{[i]}(t) = \bar{\mu}_i$ (구간 내 상수).
   - $\dot{\boldsymbol{\lambda}}_{[i]} = -\bar{\mathbf{A}}^\top \boldsymbol{\lambda}_{[i]}$, 즉 $\dot{\boldsymbol{\lambda}}_{[i]1} = \mathbf{0}$이고 $2 \le j \le s$에 대해 $\dot{\boldsymbol{\lambda}}_{[i]j} = -\boldsymbol{\lambda}_{[i]j-1}$입니다.
   - 이를 $s$번 적분하면 $\boldsymbol{\lambda}_{[i]s}(t)$는 반드시 **$(s-1)$차 다항식**이 됩니다.

2. **최대화 조건 (Maximality Condition, Eq. 38–39)**:
   - $\sup_{\mathbf{v}_{[i]}} H_i = 0$이 성립하려면 $\mathbf{W} \succ 0$이므로 $\bar{\mu}_i \le 0$이어야 합니다. 만약 $\bar{\mu}_i = 0$이면 $H_i$가 $\mathbf{v}_{[i]}$에 선형이 되어 $\boldsymbol{\lambda}_{[i]s}(t) \equiv \mathbf{0} \implies \boldsymbol{\psi}_{[i]}(t) \equiv \mathbf{0}$이 되어 비자명성 조건(Nontriviality)과 모순됩니다. 따라서 $\bar{\mu}_i < 0$입니다.
   - 정류 조건 $\frac{\partial H_i}{\partial \mathbf{v}_{[i]}} = \boldsymbol{\lambda}_{[i]s} + 2\bar{\mu}_i \mathbf{W} \mathbf{v}_{[i]}^* = \mathbf{0}$으로부터 최적 제어 입력은 다음과 같습니다.

$$
\mathbf{v}_{[i]}^*(t) = -\frac{1}{2\bar{\mu}_i} \mathbf{W}^{-1} \boldsymbol{\lambda}_{[i]s}(t), \qquad \forall t \in \Delta_i
$$

   - $\boldsymbol{\lambda}_{[i]s}(t)$가 $(s-1)$차 다항식이므로, $s$차 적분기 사슬을 거쳐 생성된 최적 궤적 $\mathbf{z}_{[i]}^*(t)$는 **$(2s-1)$차 다항식**입니다.

3. **횡단성 조건 (Transversality Conditions, Eq. 40–44)**:
   - 경계 조건, 구간 간 상태 연속성 $\mathbf{z}_{[i]}^{[s-1]}(t_i) = \mathbf{z}_{[i+1]}^{[s-1]}(t_i)$, 중간 제약 $\mathbf{z}_{[i]}^{[d_i-1]}(t_i) = \bar{\mathbf{z}}_i$에 대한 라그랑지안 $L(\mathbf{y}_\Sigma)$을 구성하고 미분하면 다음을 얻습니다.

$$
\boldsymbol{\lambda}_{[i]}(t_i) = -\begin{bmatrix} \boldsymbol{\zeta}_i + \boldsymbol{\theta}_i \\ \boldsymbol{\sigma}_i \end{bmatrix}, \qquad \boldsymbol{\lambda}_{[i+1]}(t_i) = -\begin{bmatrix} \boldsymbol{\zeta}_i \\ \boldsymbol{\sigma}_i \end{bmatrix}, \qquad \bar{\mu}_i = -\alpha \;\; (1 \le i \le M)
$$

   - 핵심 통찰: 중간 경유점 제약은 하위 $d_i$개 도함수에만 걸리므로, 승수 $\boldsymbol{\theta}_i \in \mathbb{R}^{md_i}$는 수반 변수의 상위 $d_i$개 블록에만 불연속(Jump)을 만들고, **나머지 하위 $(s - d_i)$개 블록 $\boldsymbol{\sigma}_i \in \mathbb{R}^{m(s-d_i)}$은 구간 경계 $t_i$에서 완전히 연속**입니다!
   - 수반 방정식 $\dot{\boldsymbol{\lambda}}_{[i]j} = -\boldsymbol{\lambda}_{[i]j-1}$에 의해 $\boldsymbol{\lambda}_{[i]s}$의 $0$계부터 $(s - d_i - 1)$계 도함수까지 연속이므로, 최적 제어 입력 $\mathbf{v}^*$가 $C^{s - d_i - 1}$ 연속이며, 결과적으로 최적 궤적 $\mathbf{z}^*(t)$는 $t_i$에서 **$\bar{d}_i - 1 = 2s - d_i - 1$번 연속 미분 가능**합니다.
   - 예: 최소 저크($s=3$)에서 위치만 경유점($d_i = 1$)으로 지정하면, 물리 상태 연속성(가속도 $C^2$)을 넘어 **저크($C^3$)와 스냅($C^4$)까지 자동으로 연속($\bar{d}_i - 1 = 4$)**이 됩니다!

### 4.2 비용 범함수 없는 $O(M)$ 선형 시스템과 MINCO 클래스

Theorem 2에 의해 최적성 조건을 만족하는 $(2s-1)$차 조각 다항식은 **유일**하므로, 비용 범함수 $\int \Vert \mathbf{z}^{(s)} \Vert^2 dt$를 아예 평가하거나 QP를 풀지 않고도 경계·중간·연속성 선형 방정식만으로 최적 계수 $\mathbf{c}$를 직접 구할 수 있습니다. 각 구간 $i$의 조건은 다음과 같은 블록 선형 방정식 (Eq. 48)으로 표현됩니다.

$$
\begin{bmatrix} \mathbf{E}_i & \mathbf{F}_i \end{bmatrix} \begin{bmatrix} \mathbf{c}_i \\ \mathbf{c}_{i+1} \end{bmatrix} = \begin{bmatrix} \mathbf{D}_i \\ \mathbf{0}_{\bar{d}_i \times m} \end{bmatrix}
$$

여기서 $\mathbf{E}_i = (\boldsymbol{\beta}(T_i), \dots, \boldsymbol{\beta}^{(d_i-1)}(T_i), \boldsymbol{\beta}(T_i), \dots, \boldsymbol{\beta}^{(\bar{d}_i-1)}(T_i))^\top \in \mathbb{R}^{2s \times 2s}$, $\mathbf{F}_i = (\mathbf{0}, -\boldsymbol{\beta}(0), \dots, -\boldsymbol{\beta}^{(\bar{d}_i-1)}(0))^\top \in \mathbb{R}^{2s \times 2s}$이며, 시작/끝 경계 블록 $\mathbf{F}_0, \mathbf{E}_M \in \mathbb{R}^{s \times 2s}$를 쌓으면 전체 선형 시스템 (Eq. 53–55)이 완성됩니다.

$$
\mathbf{M}(\mathbf{T}) \mathbf{c}(\mathbf{q}, \mathbf{T}) = \mathbf{b}(\mathbf{q})
$$

행렬 $\mathbf{M}(\mathbf{T}) \in \mathbb{R}^{2Ms \times 2Ms}$는 비특이(Nonsingular) **밴드 행렬(Banded Matrix)**이므로, 밴드 PLU 분해($\mathbf{M} = \mathbf{P}\mathbf{L}\mathbf{U}$)를 통해 **$O(M)$ 시간 및 공간 복잡도**로 $\mathbf{c}(\mathbf{q}, \mathbf{T})$를 계산합니다. 이렇게 오직 $(\mathbf{q}, \mathbf{T})$로 유일하게 매개변수화된 최소 제어 노력 궤적 집합을 **MINCO ($\mathfrak{T}_{\mathrm{MINCO}}$)** 라 정의합니다.

### 4.3 $O(M)$ 수반(Adjoint) 공간–시간 기울기 전파

임의의 $C^2$ 궤적 목적함수(또는 페널티) $\mathcal{K}(\mathbf{c}, \mathbf{T})$가 주어졌을 때, MINCO 공간에서의 합성 함수 $\mathcal{W}(\mathbf{q}, \mathbf{T}) = \mathcal{K}(\mathbf{c}(\mathbf{q}, \mathbf{T}), \mathbf{T})$의 기울기 $\frac{\partial \mathcal{W}}{\partial \mathbf{q}}, \frac{\partial \mathcal{W}}{\partial \mathbf{T}}$를 유도합니다.

1. **경유점 $\mathbf{q}$에 대한 기울기 (Eq. 58–64)**:
   - $\mathbf{M}\mathbf{c} = \mathbf{b}(\mathbf{q})$를 $q_{i,j}$로 미분하면 $\frac{\partial \mathbf{c}}{\partial q_{i,j}} = \mathbf{M}^{-1}\frac{\partial \mathbf{b}}{\partial q_{i,j}}$입니다.
   - 연쇄 법칙에 트레이스 순환 성질을 적용합니다.

$$
\frac{\partial \mathcal{W}}{\partial q_{i,j}} = \mathrm{Tr}\!\left(\left(\frac{\partial \mathbf{c}}{\partial q_{i,j}}\right)^\top \frac{\partial \mathcal{K}}{\partial \mathbf{c}}\right) = \mathrm{Tr}\!\left(\left(\frac{\partial \mathbf{b}}{\partial q_{i,j}}\right)^\top \underbrace{\mathbf{M}^{-\top} \frac{\partial \mathcal{K}}{\partial \mathbf{c}}}_{=:\,\mathbf{G}}\right)
$$

   - 수반 행렬 $\mathbf{G} \in \mathbb{R}^{2Ms \times m}$를 정의하는 선형 방정식 $\mathbf{M}^\top \mathbf{G} = \frac{\partial \mathcal{K}}{\partial \mathbf{c}}$는 이미 구해 둔 PLU 분해를 재사용해 $\mathbf{M}^\top = \bar{\mathbf{L}}\bar{\mathbf{U}}\bar{\mathbf{P}}^\top$ (여기서 $\bar{\mathbf{L}} = \mathbf{U}^\top (\mathbf{U} \circ \mathbf{I})^{-1}$, $\bar{\mathbf{U}} = (\mathbf{I} \circ \mathbf{U})\mathbf{L}^\top$, Eq. 62)로 **$O(M)$ 만에 추가 분해 없이** 풉니다.
   - $\frac{\partial \mathbf{b}}{\partial q_{i,j}}$는 $((2i-1)s+1, j)$ 위치에만 $1$이 있으므로, $\mathbf{G} = (\mathbf{G}_0^\top, \mathbf{G}_1^\top, \dots, \mathbf{G}_M^\top)^\top$로 분할하면 경유점 기울기는 단순 인덱싱으로 추출됩니다.

$$
\frac{\partial \mathcal{W}}{\partial \mathbf{q}} = \begin{bmatrix} \mathbf{G}_1^\top \mathbf{e}_1, \dots, \mathbf{G}_{M-1}^\top \mathbf{e}_1 \end{bmatrix}
$$

2. **구간 시간 $\mathbf{T}$에 대한 기울기 (Eq. 65–68)**:
   - $\mathbf{M}(\mathbf{T})\mathbf{c} = \mathbf{b}(\mathbf{q})$를 $T_i$로 미분하면 $\frac{\partial \mathbf{M}}{\partial T_i}\mathbf{c} + \mathbf{M}\frac{\partial \mathbf{c}}{\partial T_i} = \mathbf{0} \implies \frac{\partial \mathbf{c}}{\partial T_i} = -\mathbf{M}^{-1}\frac{\partial \mathbf{M}}{\partial T_i}\mathbf{c}$입니다.
   - 이를 대입하고 $\mathbf{M}(\mathbf{T})$에서 $T_i$가 오직 블록 $\mathbf{E}_i$에만 등장하는 밴드 구조를 이용하면:

$$
\frac{\partial \mathcal{W}}{\partial T_i} = \frac{\partial \mathcal{K}}{\partial T_i} - \mathrm{Tr}\!\left(\mathbf{G}^\top \frac{\partial \mathbf{M}}{\partial T_i} \mathbf{c}\right) = \frac{\partial \mathcal{K}}{\partial T_i} - \mathrm{Tr}\!\left(\mathbf{G}_i^\top \frac{\partial \mathbf{E}_i}{\partial T_i} \mathbf{c}_i\right)
$$

   - 즉, 모든 경유점과 구간 시간에 대한 정확한 해석적 기울기가 **전방 계산과 동일한 $O(M)$ 복잡도**로 얻어집니다.

### 4.4 기하학적·시간적 제약 소거 (Constraint Elimination via Smooth Maps)

제약 최적화(ICP) 대신 유클리드 공간의 고속 무제약 최적화기(L-BFGS)를 쓰기 위해, 세 가지 직접 제약을 매끄러운 변수 변환으로 소거합니다.

1. **시간 제약 소거 (Temporal Diffeomorphism, Eq. 70–72)**:
   - 자유 총시간($\rho_s(T) = k_\rho T$, $\mathbf{T} \succ \mathbf{0}$): 지수 사상 $\mathbf{T} = e^{[\boldsymbol{\tau}]}$ ($\boldsymbol{\tau} \in \mathbb{R}^M$).
   - 고정 총시간($\rho_f$, $\Vert \mathbf{T} \Vert_1 = T_\Sigma, \mathbf{T} \succ \mathbf{0}$): $(M-1)$-심플렉스의 상대 내부와 $\mathbb{R}^{M-1}$ 사이의 $C^\infty$ 미분동형사상(Softmax 형태):

$$
T_i = \frac{e^{\tau_i}}{1 + \sum_{j=1}^{M-1} e^{\tau_j}} T_\Sigma \;\; (1 \le i < M), \qquad T_M = T_\Sigma - \sum_{j=1}^{M-1} T_j
$$

2. **구형 공간 제약 소거 (Spherical Smooth Surjection $f_B$, Eq. 73–80)**:
   - 경유점 $\mathbf{q} \in \mathcal{P}_B = \{\mathbf{x} \in \mathbb{R}^n \mid \Vert \mathbf{x} - \mathbf{o} \Vert_2 \le r\}$ 제약을 없애기 위해, $\mathbb{R}^n$을 북극이 빠진 단위구 $\mathcal{S}_-^n \subset \mathbb{R}^{n+1}$로 보내는 **역 입체 사영(Inverse Stereographic Projection)** $f_s(\mathbf{x}) = \frac{(2\mathbf{x}^\top, \mathbf{x}^\top \mathbf{x} - 1)^\top}{\mathbf{x}^\top \mathbf{x} + 1}$과 직교 사영(Orthographic Projection) $f_o$를 합성합니다.

$$
f_B(\boldsymbol{\xi}) = \mathbf{o} + \frac{2r\,\boldsymbol{\xi}}{\boldsymbol{\xi}^\top \boldsymbol{\xi} + 1} \in \mathcal{P}_B, \qquad \forall \boldsymbol{\xi} \in \mathbb{R}^n
$$

   - 역전파 기울기는 $\frac{\partial \mathcal{J}}{\partial \boldsymbol{\xi}_i} = \frac{2r_i \mathbf{g}_i}{\boldsymbol{\xi}_i^\top \boldsymbol{\xi}_i + 1} - \frac{4r_i (\boldsymbol{\xi}_i^\top \mathbf{g}_i)\boldsymbol{\xi}_i}{(\boldsymbol{\xi}_i^\top \boldsymbol{\xi}_i + 1)^2}$로 폐형식이며, 경계($\Vert \mathbf{q}-\mathbf{o} \Vert_2 = r$)에도 $\Vert \boldsymbol{\xi} \Vert_2 = 1$에서 정확히 도달합니다.

3. **다포체 공간 제약 소거 (Polyhedral Smooth Surjection $f_H$, Eq. 81–86)**:
   - 닫힌 볼록 다포체 $\mathcal{P}_H = \{\mathbf{x} \in \mathbb{R}^n \mid \mathbf{A}\mathbf{x} \preceq \mathbf{b}\}$의 H-표현을 이중 볼록 껍질(Dual Convex Hull)로 꼭짓점 V-표현 $(\mathbf{v}_0, \dots, \mathbf{v}_{\hat{n}})$으로 변환합니다. $\hat{\mathbf{v}}_i = \mathbf{v}_i - \mathbf{v}_0$, $\hat{\mathbf{V}} = (\hat{\mathbf{v}}_1, \dots, \hat{\mathbf{v}}_{\hat{n}})$라 두면, 무게중심 좌표(Barycentric Coordinate) $\mathbf{w} \in \{\mathbf{w} \succeq \mathbf{0}, \Vert \mathbf{w} \Vert_1 \le 1\}$에 대해 $\mathbf{q} = \mathbf{v}_0 + \hat{\mathbf{V}}\mathbf{w}$입니다.
   - 여기서 원소별 제곱 사상 $\mathbf{w} = [\mathbf{x}]^2$를 적용하면 $\mathbf{w} \succeq \mathbf{0}$이 자동 만족되고 $\Vert \mathbf{w} \Vert_1 \le 1$은 닫힌 단위구 $\Vert \mathbf{x} \Vert_2 \le 1$로 변환됩니다! 여기에 다시 $f_B$를 합성하면 $\mathbb{R}^{\hat{n}}$에서 $\mathcal{P}_H$로의 매끄러운 전사 $f_H$가 완성됩니다.

$$
f_H(\boldsymbol{\xi}) = \mathbf{v}_0 + \frac{4\hat{\mathbf{V}}[\boldsymbol{\xi}]^2}{(\boldsymbol{\xi}^\top \boldsymbol{\xi} + 1)^2} \in \mathcal{P}_H, \qquad \forall \boldsymbol{\xi} \in \mathbb{R}^{\hat{n}}
$$

### 4.5 시간 적분 페널티와 최종 무제약 NLP 정식화

연속시간 제약 $\mathcal{G}(\mathbf{p}(t), \dots, \mathbf{p}^{(s)}(t)) \preceq \mathbf{0}$ (회랑 내부 유지, 속도/가속도/추력/각속도 한계, $SE(3)$ Löwner–John 타원체 안전성)은 무한 개의 부등식입니다. 결정 변수의 희소성을 유지하기 위해 제약 위반의 시간 적분 범함수(Eq. 87–90)를 도입합니다.

$$
\mathcal{I}_{\mathcal{G}}[\mathbf{p}] = \boldsymbol{\chi}^\top \int_0^T \max\!\left[\mathcal{G}(\mathbf{p}(t), \dots, \mathbf{p}^{(s)}(t)),\, \mathbf{0}\right]^k dt
$$

실제 구현에서는 $C^2$ 연속이면서 볼록한 페널티를 위해 $k=3$을 사용하고, 각 구간 $i$를 $\kappa_i$개 샘플로 나누어 사다리꼴 구적법(Trapezoidal Rule, 가중치 $\bar{\omega}_0 = \bar{\omega}_{\kappa_i} = 1/2$, 내부 $1$)으로 근사합니다.

$$
\mathcal{I}(\mathbf{c}, \mathbf{T}) = \sum_{i=1}^M \frac{T_i}{\kappa_i} \sum_{j=0}^{\kappa_i} \bar{\omega}_j \boldsymbol{\chi}^\top \max\!\left[\mathcal{G}_\tau\!\left(\mathbf{c}_i, T_i, \frac{j}{\kappa_i}\right),\, \mathbf{0}\right]^3
$$

최종적으로 전체 기하학적 제약 멀티콥터 궤적 최적화 문제는 다음과 같은 **희소 무제약 NLP** (Eq. 91)로 귀결되며, 역전파 자동미분(또는 해석적 평탄 사상 역전파)과 **L-BFGS**로 초고속으로 해결됩니다.

$$
\min_{\boldsymbol{\xi},\, \boldsymbol{\tau}} \; \mathcal{J}\!\left(\mathbf{q}(\boldsymbol{\xi}), \mathbf{T}(\boldsymbol{\tau})\right) + \mathcal{I}\!\left(\mathbf{c}(\mathbf{q}(\boldsymbol{\xi}), \mathbf{T}(\boldsymbol{\tau})), \mathbf{T}(\boldsymbol{\tau})\right)
$$

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

| 정리 / 명제 | 핵심 주장 | 증명 논리 구조 |
| :--- | :--- | :--- |
| **Theorem 1** (Multistage PMP) | 다단계 최적제어 문제의 1차 필요조건 (비자명성·수반 방정식·횡단성·최대화) | Clarke & Vinter (1989)의 일반 다단계 PMP를 시불변 시스템·고정 구간·등식 경계 제약 특수 경우에 적용 |
| **Theorem 2** (MINCO Optimality) | 4가지 조건(차수 $2s-1$, 경계·중간 조건, $C^{2s-d_i-1}$ 연속성)이 (18)의 **필요충분조건**이며 해가 **유일**함 | **필요성**: Theorem 1 $\to$ (33)–(44). **충분성(Appendix A)**: $2s-1$차 다항식과 $C^{\bar{d}_i-1}$ 연속성이 차원 $2s+\sum d_i$의 선형 스플라인 공간을 형성함을 보이고, 우변이 $0$인 동차 시스템에 대해 롤의 정리(Rolle's Theorem)와 귀납법을 적용해 영해(Zero Solution)만 존재함을 증명 $\implies$ $\mathbf{M}(\mathbf{T})$ 비특이 $\implies$ 존재성·유일성 $\implies$ 충분성 |
| **Proposition 1** (Temporal Map) | $\mathcal{T}_f = \{\mathbf{T} \succ \mathbf{0} \mid \Vert \mathbf{T} \Vert_1 = T_\Sigma\}$는 $\mathbb{R}^{M-1}$과 $C^\infty$ 미분동형 | 명시적 정사상(Softmax)과 역변환 $\tau_i = \ln(T_i / T_M)$이 모두 $C^\infty$ 전단사임을 보임 |
| **Proposition 2** (Local Minima Preservation, Appendix B) | $C^2$ 미분동형사상 $\mathbf{x} = G(\mathbf{y})$에 대해 $H(\mathbf{y}) = F(G(\mathbf{y}))$는 1차 정류점과 2차 헤시안 (반)정부호성을 **정확히 보존**함 | $\nabla H = J_G^\top \nabla F$에서 야코비안 $J_G$가 비특이므로 $\nabla H = \mathbf{0} \iff \nabla F = \mathbf{0}$. 정류점에서 $\nabla^2 H(\mathbf{y}) = J_G^\top \nabla^2 F(\mathbf{x}) J_G + \sum_k \frac{\partial F}{\partial x_k}\nabla^2 G_k = J_G^\top \nabla^2 F(\mathbf{x}) J_G$ (합동 변환, Sylvester 관성 법칙으로 고유치 부호 보존) |
| **Surjection $f_B, f_H$ 정당성** | $f_B$와 $f_H$가 가짜 국소 최솟값(Spurious Local Minima)을 생성하거나 기존 해를 소실시키지 않음 | $f_B = f_o \circ f_s$: $f_s$는 미분동형(Prop. 2), 직교 사영 $f_o$는 구면-공 사이의 1차 최적성 보존. $f_H$의 $[\cdot]^2$ 변환은 Bertsekas (Sec. 4.3)의 부등식-등식 변환 $-\mathbf{w}+[\mathbf{x}]^2=\mathbf{0}$과 동치로 1·2차 최적성 조건 보존 |
| **복잡도 분석** | 궤적 평가 및 기울기 전파 모두 **$O(M)$** | $\mathbf{M}(\mathbf{T})$가 대역폭 $O(s)$인 밴드 행렬이므로 밴드 PLU 분해와 전치 해법 $\bar{\mathbf{L}}\bar{\mathbf{U}}\bar{\mathbf{P}}^\top$ 모두 구간 수 $M$에 선형 비례. 평탄 사상 역전파 역시 Baur–Strassen 정리에 의해 전방 평가와 동일 복잡도 |

> **가정이 위배될 때 깨지는 지점**:
> 1. $\mathbf{T}$ 중 어느 한 구간이라도 $T_i \to 0$이 되면 $\mathbf{M}(\mathbf{T})$의 조건수(Condition Number)가 발산하고 제어 에너지 $\mathcal{J}_q \to \infty$가 됩니다(시간 미분동형사상이 $T_i > 0$을 구조적으로 보장하여 이를 방지).
> 2. 연속시간 페널티 $\mathcal{I}(\mathbf{c}, \mathbf{T})$는 $\kappa_i$개 샘플의 사다리꼴 구적법이므로, $\kappa_i$가 너무 작으면 샘플 사이(Inter-sample)에서 미세한 제약 위반이 발생할 수 있습니다.
> 3. $SE(3)$ 계획에서 인접 다포체 교집합 $\mathcal{P}_i^H \cap \mathcal{P}_{i+1}^H$가 기체 외접 타원체 $\mathcal{E}(t)$를 최소 하나 포함하지 못하면 실행가능 해가 존재하지 않습니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)

- **핵심 가정 (Assumptions)**:
  1. 멀티콥터 동역학이 미분 평탄하며(Eq. 93: 점질량 + 추력 벡터 + 각속도 입력), 공기역학적 항력이나 프로펠러 와류 같은 비평탄 외란은 하위 추적 제어기 또는 평탄 모델 확장으로 처리 가능합니다.
  2. 프론트엔드에서 생성된 안전 비행 회랑(SFC)이 순차적으로 겹치는 볼록 원시체(구 또는 다포체)들의 합집합으로 주어지며, 각 원시체에 할당되는 궤적 구간 수 $K$가 최적화 전에 고정됩니다(정수 변수 배제).
  3. $SE(3)$ 비행 시 기체 형상을 대칭 외접 Löwner–John 타원체 $\mathcal{E}(t) = \{\mathbf{R}(t)\mathbf{Q}\mathbf{x} + \mathbf{p}(t) \mid \Vert \mathbf{x} \Vert_2 \le 1\}$로 보수적 근사합니다.
- **한계 및 후속 연구 여지 (Limitations)**:
  1. **비볼록 무제약 NLP의 국소 최적성**: 시간·공간 변환과 페널티가 비볼록이므로 전역 최적이 아닌 국소 최적해로 수렴할 수 있으며, 호모토피 클래스(어느 장애물 쪽으로 돌아갈지)는 프론트엔드 SFC에 종속됩니다.
  2. **소프트 페널티 기반 연속시간 제약**: 제약 위반이 $\mathcal{I}_{\mathcal{G}} = 0$이 되도록 큰 가중치 $\boldsymbol{\chi}$를 주지만, 엄밀한 경성(Hard) 제약이 아니므로 미세한 수치 허용 오차(Tolerance)가 남고 가중치 $\boldsymbol{\chi}$가 과도하면 L-BFGS 헤시안 조건수가 나빠질 수 있습니다(후속 연구에서는 Augmented Lagrangian으로 보완).
  3. **동적 장애물 및 다중 기체 확장**: 본 논문은 정적 환경의 단일 기체에 초점을 맞추었으며, 동적 장애물이나 스웜(Swarm) 충돌 회피는 후속 EGO-Swarm2 / MINCO 확장 연구에서 다루어집니다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 대규모 무제약 제어 노력 최소화 벤치마크 (Section VI-A, Fig. 6)
- **환경**: Intel Core i7-8700 CPU, C++11 단일 스레드, 저크($s=3$) 및 스냅($s=4$) 최소화.
- **비교 대상**: Mellinger (OSQP), Bry (Dense/Sparse Closed-Form), Burke ($O(M)$ 선형 복잡도).
- **결과**: 모든 구간 수 $M \in [10^1, 10^6]$에서 MINCO가 기존 기법 대비 **수 자릿수(Orders of Magnitude) 빠른 연산 속도**를 보이며, $M = 10^6$ 규모의 초거대 문제에서도 선형 복잡도 $O(M)$과 수치 안정성을 유지했습니다.

### 7.2 3D 다포체 SFC 궤적 최적화 벤치마크 (Section VI-B, Fig. 9–12)
- **설정**: 랜덤 환경, 회랑 수 $M_P \in [2, 64]$ (각 다포체 면 수 $8 \sim 30$), $K=1$, $k_\rho = 1024.0$, $v_{\max} = 5.0\text{ m/s}$, $a_{\max} = 7.0\text{ m/s}^2$, $\kappa_i = 16$, 상대 허용 오차 $10^{-4}$. Ground Truth로 Gauss Pseudospectral Collocation(Patterson*) 사용.
- **핵심 비교 결과**:
  - **계산 효율**: 시간 할당을 최적화하면서도(Proposed*) 타 시간 최적화 기법(Patterson*, Gao*, Sun*, Deits*, Tordesillas*) 대비 **1자릿수 이상(10x+) 빠름**. Deits*(MISOCP)와 Tordesillas*(MIQP)는 $M_P$ 증가 시 정수 변수로 인한 지수적 폭발과 낮은 성공률을 보임.
  - **궤적 품질**: Ground Truth(Patterson*)에 가장 가까운 기하학적 경로와 비행 시간을 달성하며, 사다리꼴 속도 휴리스틱을 쓰는 Deits/Mellinger 대비 제어 노력을 대폭 절감. 큰 $k_\rho$에서 속도·가속도 프로파일이 지속적으로 상한($v_{\max}, a_{\max}$)에 밀착하는 **방-방(Bang-Bang)에 근접한 시간 최적성**을 실현.

### 7.3 실물 고속 비행 및 $SE(3)$ 좁은 창문 통과 실험 (Section VI-B & VI-C, Table I)
- **하드웨어**: 온보드 Intel Core i7-8550U 컴퓨터 + LiDAR, 로컬라이제이션으로 **FAST-LIO2** 사용.
- **지하 주차장 장거리 고속 비행**: **343.57 m** 전역 궤적을 온보드 CPU에서 단 **0.29 s** 만에 생성하고, 최고 속도 **12.0 m/s**로 장애물 사이를 안전 비행.
- **$SE(3)$ 좁은 창문 통과 (Table I, 반복 12회 성공)**: $v_{\max} = 5.0\text{ m/s}$, $f_{\min}=1.0\text{ m/s}^2$, $f_{\max}=20.0\text{ m/s}^2$, $\omega_{\max}=6.0\text{ rad/s}$, 기체 반경 $r_e = 0.25\text{ m}$, 높이 $h_e = 0.1\text{ m}$ 조건에서:

| 시나리오 (Table I) | 궤적 구간 수 $M$ | 창문 틸트 각도 | 계산 시간 $t_{\mathrm{comp}}$ | 최고 속도 | 최대 틸트 각도 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **단일 좁은 창문 (Narrow Window)** | $4$ | $50^\circ \sim 90^\circ$ | $7.82 \sim 14.18\text{ ms}$ | $4.18 \sim 4.65\text{ m/s}$ | 최대 $90.0^\circ$ |
| **연속 3개 좁은 창문 (Consecutive)** | $10$ | $30^\circ, 60^\circ, 90^\circ$ | $36.91\text{ ms}$ | $4.97\text{ m/s}$ | $90.0^\circ$ |

- **실무 구현 포인트**:
  1. **L-BFGS 선탐색(Line Search)**: 비볼록 페널티와 지수 시간 변환($e^\tau$)이 결합되어 있으므로 Lewis–Overton 또는 Strong Wolfe 조건을 만족하는 안정적 선탐색과 $\tau$의 수치 오버플로 방지(예: $C^2$ 부드러운 양수 사상 $\frac{1}{2}\tau^2 + \tau + 1$ for $\tau \ge 0$, $\frac{1}{\frac{1}{2}\tau^2 - \tau + 1}$ for $\tau < 0$ — 실제 오픈소스 GCOPTER 코드에서 자주 활용)가 핵심입니다.
  2. **$\kappa_i$와 $\boldsymbol{\chi}$ 튜닝**: 일반적으로 구간당 샘플 수 $\kappa_i = 8 \sim 16$, 페널티 차수 $k=3$이 속도와 정밀도의 최적 균형점입니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 최소 저크($s=3$) 문제에서 중간 경유점 $t_i$에 위치($d_i = 1$)만 고정했는데, 왜 최적 궤적은 가속도($C^2$)뿐 아니라 저크($C^3$)와 스냅($C^4$)까지 자동으로 연속이 되는가? 만약 $t_i$에서 위치와 속도($d_i = 2$)를 함께 고정하면 연속성은 몇 계까지 떨어지는가?
> - *해설*: 횡단성 조건 (Eq. 41)에서 중간 제약 승수 $\boldsymbol{\theta}_i \in \mathbb{R}^{md_i}$는 수반 벡터 $\boldsymbol{\lambda}_{[i]}$의 상위 $d_i$개 성분만 점프시키고, 하위 $s - d_i$개 성분은 연속으로 유지합니다. 따라서 제어 입력 $\mathbf{v}^* \propto \boldsymbol{\lambda}_{[i]s}$는 $C^{s-d_i-1}$ 연속이고, 궤적 $\mathbf{z}^*$는 $C^{2s-d_i-1}$ 연속이 됩니다. 위치와 속도($d_i=2$)를 고정하면 $2(3)-2-1 = 3$, 즉 저크($C^3$)까지만 연속이고 스냅($C^4$)에는 불연속 점프가 발생합니다.

> **고민 2.** 다포체 제약 소거 사상 $f_H(\boldsymbol{\xi}) = \mathbf{v}_0 + \frac{4\hat{\mathbf{V}}[\boldsymbol{\xi}]^2}{(\boldsymbol{\xi}^\top \boldsymbol{\xi} + 1)^2}$에서 왜 굳이 원소별 제곱 $[\cdot]^2$과 역 입체 사영 $f_B$를 결합했는가? 그냥 Softmax로 무게중심 좌표 $\mathbf{w}$를 매개변수화하면 어떤 문제가 생기는가?
> - *해설*: Softmax $w_i = e^{\xi_i} / (1 + \sum e^{\xi_j})$는 심플렉스의 **열린 내부(Relative Interior)** 로만 사상되므로, 경유점이 다포체 경계(꼭짓점이나 면, 즉 $w_i = 0$)에 닿아야 최적일 때 $\xi_i \to -\infty$로 발산하며 기울기가 소실(Vanishing Gradient)됩니다. 반면 $[\boldsymbol{\xi}]^2$와 $f_B$의 합성은 **유한한 $\boldsymbol{\xi}$ 값($\xi_j = 0$ 또는 $\Vert \boldsymbol{\xi} \Vert_2 = 1$)에서 다포체의 모든 경계와 꼭짓점에 정확히 도달**할 수 있습니다.

> **고민 3.** 시간 적분 페널티 $\mathcal{I}_{\mathcal{G}}[\mathbf{p}]$에서 $k=1$ 대신 $k=3$을 선택한 수치적 이유는 무엇이며, 반대로 $k=3$을 썼을 때 발생하는 트레이드오프는 무엇인가?
> - *해설*: $k=1$ ($\max[g, 0]$)은 정확한(Exact) 페널티이지만 $g=0$에서 미분 불가능하여 L-BFGS 같은 준뉴턴법의 수렴을 망가뜨립니다. $k=3$ ($\max[g, 0]^3$)은 $g=0$에서 1차·2차 도함수가 모두 $0$인 $C^2$ 함수이므로 L-BFGS가 매우 매끄럽게 수렴합니다. 대신 $g \to 0^+$ 근처에서 기울기 $3g^2$이 매우 작아져 아주 미세한 제약 위반을 완전히 $0$으로 밀어내기 어렵다는 트레이드오프가 있으며, 이를 큰 가중치 $\boldsymbol{\chi}$와 약간의 안전 마진(Safety Margin)으로 보완합니다.

> **고민 4.** 기울기 역전파에서 $\mathbf{M}^\top \mathbf{G} = \frac{\partial \mathcal{K}}{\partial \mathbf{c}}$를 풀지 않고 직접 야코비안 $\frac{\partial \mathbf{c}}{\partial \mathbf{q}}$와 $\frac{\partial \mathbf{c}}{\partial \mathbf{T}}$를 구해 곱하면 계산 복잡도가 어떻게 달라지는가?
> - *해설*: $\mathbf{q}$와 $\mathbf{T}$는 $O(M)$개의 스칼라 변수를 가지므로, 각 변수마다 전방 모드(Forward-Mode)로 선형 시스템을 풀면 $O(M)$번의 $O(M)$ 해법이 필요해 총 **$O(M^2)$** 복잡도가 됩니다. 반면 스칼라 목적함수 $\mathcal{K}$에 대해 수반 행렬 $\mathbf{G}$를 **단 1회**만 구하는 역방 모드(Adjoint / Reverse-Mode)를 쓰면 모든 경유점과 시간 기울기를 총 **$O(M)$** 만에 얻을 수 있습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론 기반 교재 및 선행 연구**:
  - [Modern Robotics Ch. 9 — 궤적 생성](book-modern-robotics-ch09): 다항식 궤적 보간과 시간 스케일링의 기초 개념을 $s$차 적분기 사슬 다단계 최적제어로 일반화했습니다.
  - [Modern Robotics Ch. 10 — 모션 플래닝](book-modern-robotics-ch10): 구성 공간의 충돌 회피 문제를 볼록 안전 비행 회랑(SFC)과 $SE(3)$ 몫공간(Quotient Space) 분해로 정식화했습니다.
  - Mellinger & Kumar (ICRA 2011, Minimum Snap) $\to$ Bry et al. (IJRR 2015, Closed-Form QP) $\to$ Burke et al. (2020, $O(M)$ Solver)의 계보를 잇되, 비용 범함수 평가 없는 **MINCO 매개변수화와 공간-시간 동시 변형**으로 패러다임을 전환했습니다.
  - 실물 고속 비행 검증에서 [FAST-LIO2 (Xu et al., T-RO 2022)](paper-2022-xu-fast-lio2)를 온보드 LiDAR-관성 상태추정기로 결합해 12.0 m/s 자율 비행을 완성했습니다.
- **후속 파생 흐름**:
  - **EGO-Planner-v2 / EGO-Swarm2 (Zhou et al., Science Robotics 2022)**: MINCO를 초소형 군집 드론(Micro-Drone Swarm)의 분산 실시간 재계획 백엔드로 채택해 대나무 숲 군집 비행을 실현했습니다.
  - **표적 추적·공중 촬영·매달린 하중·고속 드론 레이싱**: MINCO의 일반 목적함수 $\mathcal{K}(\mathbf{c}, \mathbf{T})$ 확장성 덕분에 가시성(Visibility), 페로몬/적극적 SLAM, 케이블 매달린 페이로드, 공력 항력 모델 포함 최소 시간 비행 등 현대 UAV 플래닝의 사실상 표준(De Facto Standard) 백엔드로 자리 잡았습니다.
