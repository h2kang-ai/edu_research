---
id: "book-mpc-ch06"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 6"
title: "Ch. 6 분산 모델 예측 제어 (Distributed MPC: Noncooperative vs Cooperative Game · Nonlinear DMPC)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "multi-agent-theory"]
platform: ["general"]
system_scale: ["multi-homogeneous", "multi-heterogeneous"]
task: ["coordination", "foundation"]
keywords: ["DMPC", "Cooperative MPC", "Noncooperative Game", "Nash Equilibrium", "Suboptimal MPC", "Banded Least Squares", "Schur Decomposition", "Coupled Constraints", "Distributed Gradient Projection"]
summary: "대규모 결합 시스템을 중앙집중(Centralized), 탈중앙(Decentralized), 비협력(Noncooperative), 협력(Cooperative) 게임 관점에서 비교하고, 유한 반복(Suboptimal) 협력 분산 MPC의 지수 안정성·추정 오차 강인성·무정상편차 추종 및 비볼록 비선형 분산 MPC 알고리즘을 수식으로 정립한다."
relations:
  - target: "book-mpc-ch02"
    type: "extends"
    label: "단일 MPC → 다중 에이전트 분산 MPC"
---

## 1. 챕터 핵심 요약
> 대규모 다변수 시스템이나 멀티에이전트(Multi-Agent) 네트워크에서는 조직적·통신적·계산적 제약으로 인해 단일 중앙집중(Centralized) MPC를 구축하기 어렵다. Chapter 6은 이를 해결하는 네 가지 아키텍처(**Centralized, Decentralized, Noncooperative, Cooperative DMPC**)를 동일한 2-플레이어 및 $M$-플레이어 게임 프레임워크 위에서 엄밀히 비교한다. 비협력(Noncooperative) DMPC는 이웃의 입력 계획을 통신하더라도 동적/정상상태 결합에 따라 **내시 균형(Nash Equilibrium) 자체가 불안정하거나 폐루프가 불안정**해질 수 있음을 고유값 분석으로 입증한다. 반면 모든 에이전트가 플랜트 전체 목적함수 $V = \sum_i \rho_i V_i$를 공유하는 **협력(Cooperative) DMPC**는 가우스-야코비(Gauss-Jacobi) 볼록 조합 반복을 통해 **단 $p \ge 1$회의 유한 반복만으로도(Suboptimal MPC)** 전역 비용 감소와 폐루프 지수 안정성을 보장하며, 나아가 비볼록 비선형 DMPC에서는 분산 기울기 투영(Distributed Gradient Projection)과 가지치기(Step Pruning)를 통해 코디네이터 없이도 점근 안정성을 달성한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="분산 모델 예측 제어 아키텍처 및 협력 반복 구조">
    <defs>
      <marker id="ch06-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="ch06-arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="ch06-arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="ch06-arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
    </defs>

    <!-- Communication Bus -->
    <rect x="24" y="16" width="832" height="58" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,3"/>
    <text x="440" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Inter-Agent Communication Network (Iterates p = 0, 1, ..., p_max)</text>
    <text x="440" y="58" text-anchor="middle" font-size="11" fill="#047857">Cooperative DMPC: Broadcast (u_i^p, x&#x0302;_i(0))  |  Convex Step: u_i^{p+1} = w_i u_i^0 + (1 - w_i) u_i^p  (&#x2211; w_i = 1)</text>

    <!-- Agent 1 -->
    <rect x="24" y="106" width="248" height="120" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="148" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Agent 1 Local Optimizer</text>
    <text x="148" y="148" text-anchor="middle" font-size="10.5" fill="#1e40af">min_{u_1 &#x2208; U_1}  &#x03C1;_1 V_1 + &#x03C1;_2 V_2 + ...</text>
    <text x="148" y="166" text-anchor="middle" font-size="10.5" fill="#1e40af">Fixed neighbors: u_{-1}^p</text>
    <text x="148" y="184" text-anchor="middle" font-size="10.5" fill="#1e40af">Unstable modes: S_{j1}^{u&#x2032;} x_{j1}(N) = 0</text>
    <text x="148" y="202" text-anchor="middle" font-size="10.5" fill="#1e40af">Warm start: u&#x0303;_1^+ = (u_1(1),...,0)</text>

    <!-- Agent 2 -->
    <rect x="316" y="106" width="248" height="120" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="440" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Agent 2 Local Optimizer</text>
    <text x="440" y="148" text-anchor="middle" font-size="10.5" fill="#1e40af">min_{u_2 &#x2208; U_2}  &#x03C1;_1 V_1 + &#x03C1;_2 V_2 + ...</text>
    <text x="440" y="166" text-anchor="middle" font-size="10.5" fill="#1e40af">Fixed neighbors: u_{-2}^p</text>
    <text x="440" y="184" text-anchor="middle" font-size="10.5" fill="#1e40af">Lyapunov bound: |u_2| &#x2264; d_2 |x|</text>
    <text x="440" y="202" text-anchor="middle" font-size="10.5" fill="#1e40af">Nonlinear: Grad Proj + Step Pruning</text>

    <!-- Agent M -->
    <rect x="608" y="106" width="248" height="120" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="732" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Agent M Local Optimizer</text>
    <text x="732" y="148" text-anchor="middle" font-size="10.5" fill="#1e40af">min_{u_M &#x2208; U_M}  &#x2211;_j &#x03C1;_j V_j(x(0), u)</text>
    <text x="732" y="166" text-anchor="middle" font-size="10.5" fill="#1e40af">Shared Plantwide Cost V(x, u)</text>
    <text x="732" y="184" text-anchor="middle" font-size="10.5" fill="#1e40af">V(x, u^{p+1}) &#x2264; V(x, u^p)  (&#x2200;p &#x2265; 0)</text>
    <text x="732" y="202" text-anchor="middle" font-size="10.5" fill="#1e40af">Local Estimator: x&#x0302;_M, d&#x0302;_M</text>

    <!-- Comm arrows -->
    <line x1="148" y1="106" x2="148" y2="76" stroke="#059669" stroke-width="1.8" marker-end="url(#ch06-arrow-green)" marker-start="url(#ch06-arrow-green)"/>
    <line x1="440" y1="106" x2="440" y2="76" stroke="#059669" stroke-width="1.8" marker-end="url(#ch06-arrow-green)" marker-start="url(#ch06-arrow-green)"/>
    <line x1="732" y1="106" x2="732" y2="76" stroke="#059669" stroke-width="1.8" marker-end="url(#ch06-arrow-green)" marker-start="url(#ch06-arrow-green)"/>

    <!-- Coupled Plant -->
    <rect x="24" y="264" width="832" height="74" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
    <text x="440" y="286" text-anchor="middle" font-size="13" font-weight="700" fill="#991b1b">Coupled Multivariable Plant (Subsystems 1, 2, ..., M)</text>
    <text x="440" y="306" text-anchor="middle" font-size="11" fill="#7f1d1d">x_i^+ = A_i x_i + &#x2211;_j B_{ij} u_j   (or nonlinear dx_i/dt = f_i(x_1,...,x_M, u_1,...,u_M)),    y_i = C_i x_i</text>
    <text x="440" y="325" text-anchor="middle" font-size="10.5" fill="#991b1b">Uncoupled U = U_1 &#xD7; ... &#xD7; U_M &#x21D2; Converges to Centralized Optimum  |  Coupled H_1 u_1 + H_2 u_2 &#x2264; h &#x21D2; Stable but May Stick on Boundary</text>

    <!-- Control & Feedback Arrows -->
    <line x1="115" y1="226" x2="115" y2="262" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ch06-arrow-blue)"/>
    <text x="98" y="248" text-anchor="end" font-size="10.5" font-weight="600" fill="#1d4ed8">u_1(0)</text>
    <line x1="180" y1="264" x2="180" y2="228" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#ch06-arrow-red)"/>
    <text x="192" y="248" font-size="10.5" fill="#991b1b">y_1</text>

    <line x1="407" y1="226" x2="407" y2="262" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ch06-arrow-blue)"/>
    <text x="390" y="248" text-anchor="end" font-size="10.5" font-weight="600" fill="#1d4ed8">u_2(0)</text>
    <line x1="472" y1="264" x2="472" y2="228" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#ch06-arrow-red)"/>
    <text x="484" y="248" font-size="10.5" fill="#991b1b">y_2</text>

    <line x1="699" y1="226" x2="699" y2="262" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ch06-arrow-blue)"/>
    <text x="682" y="248" text-anchor="end" font-size="10.5" font-weight="600" fill="#1d4ed8">u_M(0)</text>
    <line x1="764" y1="264" x2="764" y2="228" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#ch06-arrow-red)"/>
    <text x="776" y="248" font-size="10.5" fill="#991b1b">y_M</text>
  </svg>
  <p class="diagram-caption">그림 1. 협력 분산 MPC(Cooperative DMPC)의 에이전트 간 정보 교환, 가우스-야코비 볼록 조합 업데이트, 및 결합 플랜트 폐루프 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 네 가지 분산 제어 아키텍처 비교
대규모 플랜트를 분산 제어할 때 근본적 장애물은 단순 계산량보다 **조직적·구조적 분할**(이미 개별 유닛별로 구축된 제어기들을 어떻게 조율할 것인가)이다.

| 아키텍처 | 최적화 변수 | 목적함수 | 통신 정보 | 공칭 폐루프 안정성 보장 |
| :--- | :--- | :--- | :--- | :--- |
| **Centralized** | 전체 $\mathbf{u} = (\mathbf{u}_1,\dots,\mathbf{u}_M)$ | 전체 $V = \sum \rho_i V_i$ | 불필요 (단일 제어기) | 보장 (성능 벤치마크) |
| **Decentralized** | 로컬 $\mathbf{u}_i$ | 로컬 $V_i$ (상호작용 무시) | 없음 | **미보장** (강한 결합 시 불안정) |
| **Noncooperative** | 로컬 $\mathbf{u}_i$ | 로컬 $V_i$ (이웃 입력 고려) | 이웃 입력 시퀀스 $\mathbf{u}_{-i}$ | **미보장** (Nash 불안정 또는 폐루프 불안정) |
| **Cooperative** | 로컬 $\mathbf{u}_i$ | **전체 $V = \sum \rho_i V_i$** | 이웃 $\mathbf{u}_{-i}$ 및 초기 상태 $\hat{x}_{-i}(0)$ | **보장** (임의의 반복 횟수 $p \ge 0$에서 지수 안정) |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 선형 MPC의 선형대수 구조와 Suboptimal MPC 안정성 (Section 6.1)

#### (1) Dense vs Banded Least Squares 계산 복잡도 (Table 6.1)
유한 구간 LQ 문제 $V(x(0), \mathbf{u}) = \frac{1}{2}(x(0)'Qx(0) + \mathbf{x}'\mathbf{Q}\mathbf{x} + \mathbf{u}'\mathbf{R}\mathbf{u})$ ($\mathbf{x} = \mathbf{A}x(0) + \mathbf{B}\mathbf{u}$)를 푸는 세 가지 방식의 FLOPs 복잡도는 다음과 같다.
- **Dense Least Squares (상태 소거)**: $\mathbf{u}^0(x(0)) = -(\mathbf{B}'\mathbf{Q}\mathbf{B} + \mathbf{R})^{-1}\mathbf{B}'\mathbf{Q}\mathbf{A}x(0)$는 $(mN \times mN)$ 밀집 행렬 역연산이 필요해 **$O(N^3 m^3)$**이 든다.
- **Banded Least Squares (상태 및 라그랑주 승수 유지)**: 변수 순서를 시간 인덱스별로 $(u(0), \lambda(1), x(1), u(1), \dots, \lambda(N), x(N))$로 재배열하면 대역폭(Bandwidth)이 $3n + m$, 차원이 $N(2n + m)$인 **대역 행렬(Banded Matrix, Eq. 6.4)**이 된다. 대역 행렬 분해 비용 $O(LM^2)$에 의해 복잡도가 예측 구간 $N$에 **선형**인 **$O(N(2n+m)(3n+m)^2)$**로 급감한다.
- **Dynamic Programming (Riccati)**: $O(N m^3)$. 게다가 대역 KKT 시스템의 마지막 블록부터 역방향 소거하면 정확히 $\lambda(k) = \Pi(k)x(k)$와 Riccati 점화식이 유도된다.

#### (2) 유한 반복 Suboptimal MPC의 지수 안정성 (Lemma 6.5)
분산 MPC는 샘플링 시간 내에 최적해에 도달하지 못하고 유한 횟수 $p$번만 반복하므로 본질적으로 **Suboptimal MPC**이다.
- **단순 비용 감소의 함정**: 웜 스타트(Warm Start) $\tilde{\mathbf{u}}^+ = (u(1), \dots, u(N-1), 0)$로부터 비용이 $V(x^+, \mathbf{u}^+) - V(x, \mathbf{u}) \le -c\lvert (x, u(0)) \rvert^2$만큼 감소하더라도, 이는 $x(k) \to 0$ (수렴성)은 보장하지만 $x(k)$가 작을 때 나머지 시퀀스 $\mathbf{u}(k)$가 커지는 것을 막지 못해 **$k > 0$에서의 균등 리아푸노프 안정성(Uniform Lyapunov Stability)이 깨질 수 있다**.
- **Lemma 6.5 (Exponential Stability of Suboptimal MPC)**: 원점 근방 $x \in r\mathcal{B}$에서 입력 크기 제약

$$\lvert \mathbf{u} \rvert \le d \lvert x \rvert, \qquad x \in r\mathcal{B}$$

을 명시적으로 추가하고 $\mathbb{U}$ 또는 $\mathcal{X}_N$이 콤팩트하면, 모든 $x \in \mathcal{X}_N$에 대해 $\lvert \mathbf{u} \rvert \le d'\lvert x \rvert$가 성립하므로 확장 상태 $(x, \mathbf{u})$에 대해 $V(x^+, \mathbf{u}^+) - V(x, \mathbf{u}) \le -a_3\lvert (x, \mathbf{u}) \rvert^2$이 유도되어 원점이 $\mathcal{X}_N$에서 **지수 안정**하다.

---

### 4.2 비제약 2-플레이어 게임: Noncooperative vs Cooperative (Section 6.2)
2-입력 2-출력 시스템의 각 입출력 쌍 $(u_j, y_i)$의 최소 실현 $(A_{ij}, B_{ij}, C_{ij})$로 서브시스템 상태를 구성하자.

$$x_1^+ = A_1 x_1 + B_{11} u_1 + B_{12} u_2, \qquad x_2^+ = A_2 x_2 + B_{22} u_2 + B_{21} u_1$$

여기서 $A_1 = \mathrm{diag}(A_{11}, A_{12})$, $B_{11} = [B_{11}' \; 0]'$, $B_{12} = [0 \; B_{12}']'$이고, 안정한 $A_i$에 대해 종단 비용 행렬 $P_{if}$는 리아푸노프 방정식 $A_i' P_{if} A_i - P_{if} = -Q_i$ (Eq. 6.8)의 해로 정한다.

#### (1) 비협력 게임 (Noncooperative Game)과 내시 균형(Nash Equilibrium)
플레이어 1은 상대의 계획 $\mathbf{u}_2^p$를 알려진 외란으로 보고 자기 비용 $V_1(x_1(0), \mathbf{u}_1, \mathbf{u}_2^p)$만 최소화한다. KKT 시스템(Eq. 6.12)의 해는 선형 형태 $\mathbf{u}_1^0 = K_1 x_1(0) + L_1 \mathbf{u}_2^p$이며, 가우스-야코비 **볼록 조합 스텝(Convex Step)**을 적용한다 ($w_1 + w_2 = 1$, $w_i \in (0, 1)$).

$$\begin{bmatrix} \mathbf{u}_1 \\ \mathbf{u}_2 \end{bmatrix}^{p+1} = \underbrace{\begin{bmatrix} w_1 K_1 & 0 \\ 0 & w_2 K_2 \end{bmatrix}}_{\mathbf{K}} \begin{bmatrix} x_1(0) \\ x_2(0) \end{bmatrix} + \underbrace{\begin{bmatrix} (1-w_1)I & w_1 L_1 \\ w_2 L_2 & (1-w_2)I \end{bmatrix}}_{\mathbf{L}} \begin{bmatrix} \mathbf{u}_1 \\ \mathbf{u}_2 \end{bmatrix}^p$$

- **수렴 조건**: $\rho(\mathbf{L}) < 1$이면 $p \to \infty$에서 가중치 $w_1, w_2$와 무관한 **내시 균형** $\mathbf{u}^\infty = (I - \mathbf{L})^{-1}\mathbf{K}x(0)$으로 수렴한다.
- **치명적 한계 (Examples 6.9–6.11)**:
  1. **Example 6.9**: 정상상태 결합은 약하지만 교차 채널 응답($u_2 \to y_1$, $u_1 \to y_2$)이 주 채널보다 빠르면 $\rho(\mathbf{L}) = 1.11 > 1$로 **내시 균형 자체가 불안정**해진다.
  2. **Example 6.10**: 입출력 페어링을 바꾸면 $\rho(\mathbf{L}) = 0.63 < 1$로 내시 균형은 수렴하지만, 정상상태 RGA(Relative Gain Array) 결합이 나빠져 폐루프 행렬 $\rho(A + BK) = 1.03 > 1$로 **개루프 안정 시스템을 불안정화**한다.

#### (2) 협력 게임 (Cooperative Game)과 전역 비용 감소
두 플레이어가 **플랜트 전체 목적함수** $V(x_1(0), x_2(0), \mathbf{u}_1, \mathbf{u}_2) = \rho_1 V_1 + \rho_2 V_2$ ($\rho_1 + \rho_2 = 1, \rho_i > 0$)를 공유한다.
- 플레이어 1은 자신의 입력 $\mathbf{u}_1$이 $x_2$에 미치는 영향($B_{21}$)까지 포함하여 최소화하며, $x_2$를 소거해도(Eq. 6.13) 결정 변수 크기는 비협력 게임과 동일하게 유지된다(추가로 필요한 통신은 $x_2(0)$뿐).
- 볼록 조합 업데이트는 다음과 같이 두 최적해의 볼록 결합으로 표현된다(Eq. 6.14).

$$(\mathbf{u}_1^{p+1}, \mathbf{u}_2^{p+1}) = w_1(\mathbf{u}_1^0, \mathbf{u}_2^p) + w_2(\mathbf{u}_1^p, \mathbf{u}_2^0)$$

- **단일 반복당 엄격한 이차 비용 감소 (Eq. 6.15)**: 전체 비용의 헤시안 $H_u = \mathbf{B}'\mathbf{Q}\mathbf{B} + \mathbf{R} > 0$에 대해,

$$V(x(0), \mathbf{u}^{p+1}) = V(x(0), \mathbf{u}^p) - \frac{1}{2}\big[\mathbf{u}^p - \mathbf{u}^0(x(0))\big]' P \big[\mathbf{u}^p - \mathbf{u}^0(x(0))\big], \qquad P > 0$$

- **임의의 유한 반복 $p \ge 0$에서의 지수 안정성**: 웜 스타트 $\tilde{\mathbf{u}}_i^+ = (u_i(1), \dots, u_i(N-1), 0)$와 리아푸노프 종단 비용(Eq. 6.8)에 의해,

$$V(x^+, \mathbf{u}^+) \le V(x^+, \tilde{\mathbf{u}}^+) = V(x, \mathbf{u}) - \rho_1 \ell_1(x_1, u_1) - \rho_2 \ell_2(x_2, u_2)$$

따라서 반복을 $p=1$회만 수행해도(심지어 $p=0$이어도) 폐루프 시스템은 지수 안정하며, $p \to \infty$이면 중앙집중 최적해로 수렴한다. 정상상태 목표 계산(Example 6.12)에서도 비협력 반복은 페어링에 따라 발산($\rho(L_s^{nc}) = 1.12$)하지만, 협력 반복은 페어링과 무관하게 항상 수렴($\rho(L_s^{co}) = 0.757$)한다.

---

### 4.3 제약 2-플레이어 및 $M$-플레이어 협력 DMPC (Sections 6.3–6.4)

#### (1) 불안정 모드 처리 (Real Schur Decomposition)
시스템 $A_{ij}$가 불안정 고유값을 포함할 때, 실수 슈어 분해(Real Schur Decomposition, Eq. 6.19)로 안정/불안정 부분공간을 분리한다.

$$A_{ij} = \begin{bmatrix} S_{ij}^s & S_{ij}^u \end{bmatrix} \begin{bmatrix} A_{ij}^s & * \\ 0 & A_{ij}^u \end{bmatrix} \begin{bmatrix} S_{ij}^{s\prime} \\ S_{ij}^{u\prime} \end{bmatrix}$$

- **종단 등식 제약**: 예측 구간 끝에서 불안정 모드를 정확히 0으로 소거한다: $S_{ji}^{u\prime} x_{ji}(N) = 0$ ($N \ge \max_i n_i^u$).
- **종단 비용**: 안정 부분공간 $A_i^s$에 대해서만 리아푸노프 방정식 $A_i^{s\prime} \Pi_i A_i^s - \Pi_i = -S_i^{s\prime} Q_i S_i^s$를 풀어 $P_{if} = S_i^s \Pi_i S_i^{s\prime}$로 둔다.

#### (2) 비결합(Uncoupled) vs 결합(Coupled) 입력 제약
볼록 조합 업데이트 $\mathbf{u}^{p+1} = \sum_{j=1}^M w_j (\mathbf{u}_1^p, \dots, \mathbf{u}_j^0, \dots, \mathbf{u}_M^p)$에 대해,
- **비결합 제약 ($\mathbf{u}_i \in \mathcal{U}_i$, $\mathcal{U} = \mathcal{U}_1 \times \dots \times \mathcal{U}_M$)**:
  1. **실현 가능성 유지**: $\mathbf{u}^p \in \mathcal{U} \implies \mathbf{u}^{p+1} \in \mathcal{U}$ ($\mathcal{U}_i$의 볼록성).
  2. **단조 비용 감소**: $V$의 볼록성과 각 에이전트의 최적성에 의해

$$V(x(0), \mathbf{u}^{p+1}) \le \sum_{j=1}^M w_j V(x(0), \mathbf{u}_j^0, \mathbf{u}_{-j}^p) \le \sum_{j=1}^M w_j V(x(0), \mathbf{u}^p) = V(x(0), \mathbf{u}^p)$$

  3. **중앙집중 최적해 수렴**: $p \to \infty$에서 KKT 조건이 일치하여 중앙집중 최적해로 수렴한다.
  4. **지수 안정성**: 원점 근방 제약 $\lvert \mathbf{u}_i \rvert \le d_i \sum_j \lvert x_{ji}(0) \rvert$을 포함하면 Lemma 6.5에 의해 임의의 $p \ge 0$에서 지수 안정하다.
- **결합 제약 ($H_1 \mathbf{u}_1 + H_2 \mathbf{u}_2 \le h$, 공유 자원 제약)**:
  - 성질 1(실현 가능성)과 성질 2(단조 비용 감소 → **폐루프 지수 안정성**)는 여전히 유지된다.
  - 그러나 **성질 3(중앙집중 최적해 수렴)은 깨진다** (Figure 6.6). 좌표축 방향 이동만 허용되므로 결합 제약 경계 위에서 두 에이전트 모두 단독으로 비용을 줄일 수 없어 비최적 경계점 $\mathbf{u}^p \ne \mathbf{u}_{ce}$에 **고착(Stuck)**될 수 있다. 이를 해결하려면 공유 자원을 배분하는 보조 플레이어(Resource Allocator)를 추가한다.

#### (3) 추정 오차 하의 지수 수렴 (Mixed-Norm Lyapunov, Section 6.3.3)
제약 협력 DMPC에 로컬 상태추정기($e^+ = A_L e$)를 결합할 때, $V(\hat{x}, \mathbf{u})$는 유계 집합에서 립시츠 연속이므로 추정 오차 $e$가 **1차 노름** 항 $+L_V'\lvert e \rvert$로 유입된다.
- **핵심 트릭 (Lemma 6.7 + Lemma 6.14)**: 추정 오차에 대한 리아푸노프 함수 $J(e)$를 2차 노름 $\lvert e \rvert^2$이 아니라 **1차 노름** $a\lvert e \rvert \le J(e) \le b\lvert e \rvert$, $J(e^+) - J(e) \le -c\lvert e \rvert$ (여기서 $c > L_V'$로 임의로 크게 선택 가능)로 구성하고 합성 리아푸노프 함수 $W(\hat{x}, \mathbf{u}, e) = V(\hat{x}, \mathbf{u}) + J(e)$를 취하면,

$$W(\hat{x}^+, \mathbf{u}^+, e^+) - W(\hat{x}, \mathbf{u}, e) \le -\tilde{c}\lvert \hat{x} \rvert^2 - (c - L_V')\lvert e \rvert \le -\bar{c}\big(\lvert \hat{x} \rvert^2 + \lvert e \rvert\big)$$

이 혼합 차수(Mixed Powers) 부등식과 Lemma 6.6에 의해 $(\hat{x}, e) \to (0, 0)$의 전역 점근 안정성 및 지수 수렴이 증명된다. 또한 적분 외란 모델($\mathrm{rank}\begin{bmatrix} I - A_i & -B_{di} \\ C_i & C_{di} \end{bmatrix} = n_i + p_i$, Assumption 6.15)을 결합하면 편차 변수 $(\tilde{x}, \tilde{u}) \to (0, 0)$이 되어 **분산 무정상편차(Zero Offset)** 추종을 달성한다.

---

### 4.4 비선형 분산 MPC (Nonlinear DMPC, Section 6.5)

#### (1) 비볼록성(Nonconvexity)의 함정
비선형 동역학 $\dot{x}_i = f_i(x_1, x_2, u_1, u_2)$에서는 목적함수 $V(\mathbf{u}_1, \mathbf{u}_2)$가 **비볼록(Nonconvex)**이다. Figure 6.7의 반례에서 보듯, 각 플레이어가 각자 비용을 줄이는 최적점 $(\mathbf{u}_1^0, \mathbf{u}_2^p)$과 $(\mathbf{u}_1^p, \mathbf{u}_2^0)$을 찾더라도 그 볼록 조합 $w_1(\mathbf{u}_1^0, \mathbf{u}_2^p) + w_2(\mathbf{u}_1^p, \mathbf{u}_2^0)$에서는 **오히려 비용 $V$가 증가**할 수 있어 선형 협력 DMPC의 안정성 논리가 무너진다.

#### (2) 비볼록 분산 기울기 투영 및 가지치기 알고리즘 (Section 6.5.2, Lemma 6.18)
코디네이터 없이 비볼록 비용 감소를 보장하기 위해 Stewart, Wright, & Rawlings (2011)의 분산 알고리즘을 사용한다.
1. **로컬 기울기 투영 + Armijo 백트래킹**: 각 에이전트 $i$는 투영점 $\bar{\mathbf{u}}_i^p = P_i(\mathbf{u}_i^p - \nabla_i V(\mathbf{u}^p))$과 탐색 방향 $\Delta_i^p = \bar{\mathbf{u}}_i^p - \mathbf{u}_i^p$에 대해 Armijo 조건을 만족하는 보폭 $\alpha_i^p$를 찾는다.

$$V(\mathbf{u}^p) - V(\mathbf{u}_i^p + \alpha_i^p \Delta_i^p, \mathbf{u}_{-i}^p) \ge -\sigma \alpha_i^p \nabla_i V(\mathbf{u}^p)' \Delta_i^p$$

2. **제안 스텝 교환 및 가지치기(Step Pruning)**: 모든 에이전트가 $\alpha_i^p \Delta_i^p$를 교환한 뒤 후보 스텝 $\mathbf{u}_i^{p+1} = \mathbf{u}_i^p + w_i \alpha_i^p \Delta_i^p$를 형성하고 다음 하강 조건(Eq. 6.33)을 각자 검사한다.

$$V(\mathbf{u}^{p+1}) \le \sum_{i=1}^M w_i V(\mathbf{u}_i^p + \alpha_i^p \Delta_i^p, \mathbf{u}_{-i}^p)$$

   만약 위 부등식이 깨지면, **비용 개선이 가장 적은 에이전트** $i_{\max} = \arg\max_i V(\mathbf{u}_i^p + \alpha_i^p \Delta_i^p, \mathbf{u}_{-i}^p)$의 가중치 $w_{i_{\max}} = 0$으로 제거하고 남은 $w_i$를 재정규화하여 조건이 성립할 때까지 반복한다(최악의 경우 최선 방향 1개만 남으면 등호로 반드시 성립!).
   - **Lemma 6.18**: 모든 반복에서 실현 가능성 유지, 엄격한 비용 감소 $V(\mathbf{u}^{p+1}) \le V(\mathbf{u}^p)$, 그리고 모든 집적점이 정상점(Stationary Point)임이 보장된다.

#### (3) 종단 제약 제거($\beta V_f$)와 점근 안정성 (Proposition 6.20, Theorem 6.21)
비선형 MPC의 종단 상태 제약 $\phi(N; x, \mathbf{u}) \in \mathbb{X}_f$는 입력 공간에서 **결합 제약(Coupled Input Constraint)**이 되어 분산 최적화를 방해한다. 이를 피하기 위해 종단 제약을 제거하고 대신 종단 비용에 가중치 $\beta \ge 1$을 곱한 목적함수 $V^\beta(x, \mathbf{u}) = \sum_{k=0}^{N-1}\ell(x(k), u(k)) + \beta V_f(x(N))$를 사용한다.
- **Proposition 6.20**: 충분히 큰 $\beta \ge \bar{\beta}$를 택하면 초기 상태-입력 쌍이 허용 집합 $\mathcal{Z}_0$에 있을 때, 명시적 종단 제약 없이도 모든 시간 $k \ge 0$에서 $\phi(N; x(k), \mathbf{u}(k)) \in \mathbb{X}_f$가 자동으로 유지된다.
- **Theorem 6.21**: 웜 스타트에 오프라인 로컬 종단 제어기 $\kappa_{if}(x(N))$을 붙여 매 샘플 비용 감소를 유도함으로써, 유한 반복 $p$만으로 비선형 분산 협력 MPC의 **점근 안정성(Asymptotic Stability)**이 보장된다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 비협력 DMPC는 모델 오차가 전혀 없는데도(이웃의 입력을 정확히 아는데도) 불안정해질 수 있는가?**
> - *생각해볼 점*: 탈중앙(Decentralized) 제어는 모델 오차($B_{12}, B_{21}$ 무시) 때문에 불안정하다고 이해할 수 있다. 그런데 비협력 DMPC는 상대의 입력 $\mathbf{u}_2$를 정확히 전달받아 모델에 반영하는데 왜 불안정해지는가?
> - *핵심 힌트 및 해설*: 비협력 게임에서 에이전트 1은 $V_1$만 보므로 $y_1$의 오차를 없애기 위해 $\mathbf{u}_1$을 과감히 움직인다. 이때 $\mathbf{u}_1$이 $B_{21}$을 통해 에이전트 2에 주는 피해(비용 증가)를 전혀 고려하지 않는다. 특히 Example 6.9처럼 교차 채널이 주 채널보다 빠르면, 에이전트 1의 보상 행동이 에이전트 2에 더 큰 외란을 주고, 에이전트 2의 반격이 다시 에이전트 1에 더 큰 외란을 주는 양의 피드백 악순환($\rho(\mathbf{L}) > 1$)이 발생한다.

> **고민 2. 협력 DMPC에서 결합 입력 제약($H_1 u_1 + H_2 u_2 \le h$)이 있으면 왜 중앙집중 최적해에 도달하지 못하면서도 안정성은 유지되는가?**
> - *생각해볼 점*: 최적성에 실패하는데 안정성은 왜 깨지지 않는가?
> - *핵심 힌트 및 해설*: 안정성 증명(Lemma 6.5)에 필요한 것은 각 샘플에서 **중앙집중 전역 최적해**를 찾는 것이 아니라, **실현 가능하고 웜 스타트 대비 비용이 증가하지 않는 해($V(x^+, \mathbf{u}^+) \le V(x^+, \tilde{\mathbf{u}}^+)$)**를 찾는 것뿐이다. 결합 제약 하에서 볼록 조합 업데이트가 경계에 고착되어도 그 지점은 여전히 실현 가능하며 웜 스타트보다 비용이 낮거나 같으므로 리아푸노프 감소 조건이 그대로 성립한다.

> **고민 3. Section 6.3.3에서 추정 오차 리아푸노프 함수 $J(e)$에 왜 $\lvert e \rvert^2$ 대신 1차 노름 $\lvert e \rvert$를 썼는가?**
> - *생각해볼 점*: 보통 선형 안정 시스템 $e^+ = A_L e$의 리아푸노프 함수는 $e'Pe \asymp \lvert e \rvert^2$이다. 만약 $J(e) \asymp \lvert e \rvert^2$를 쓰면 $W = V + J$의 차분 부등식에서 어떤 문제가 생기는가?
> - *핵심 힌트 및 해설*: 제약이 있는 MPC 가치함수 $V(\hat{x}, \mathbf{u})$는 유계 집합에서 립시츠 연속이므로 섭동 항이 $+L_V'\lvert e \rvert$ (1차)로 나타난다. 만약 $J(e^+) - J(e) \le -c\lvert e \rvert^2$ (2차)라면, $\lvert e \rvert$가 매우 작을 때($\lvert e \rvert \ll 1$) 1차 항 $+L_V'\lvert e \rvert$가 2차 음수 항 $-c\lvert e \rvert^2$을 항상 압도해 $W^+ - W < 0$을 보일 수 없다! 반면 1차 노름 $J(e) = (e'Pe)^{1/2}$을 쓰면 감소항이 $-c\lvert e \rvert$가 되어 $c > L_V'$만 잡으면 모든 작은 $e$에 대해 음수가 유지된다.

> **고민 4. 비선형 분산 MPC의 Step Pruning(Eq. 6.33)이 반드시 유한 스텝 내에 종료되고 비용 감소를 보장하는 이유는?**
> - *생각해볼 점*: 모든 에이전트의 가중치를 하나씩 지우다 보면 최악의 경우 어떤 상태에 도달하는가?
> - *핵심 힌트 및 해설*: 에이전트가 $M$명일 때 최대 $M-1$번 제거하면 비용 개선이 가장 큰 단 1명의 에이전트 $i^*$만 남고 $w_{i^*} = 1$이 된다. 이때 좌변 $V(\mathbf{u}^{p+1}) = V(\mathbf{u}_{i^*}^p + \alpha_{i^*}^p \Delta_{i^*}^p, \mathbf{u}_{-i^*}^p)$와 우변이 정확히 같아져 부등식 (6.33)이 무조건 만족되며, Armijo 조건(Eq. 6.31)에 의해 $V(\mathbf{u}^{p+1}) < V(\mathbf{u}^p)$가 보장된다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **다중 로봇·자율군집 제어(Multi-Agent Robotics)**: 본 챕터의 비협력 vs 협력 DMPC 구분과 결합 제약(충돌 회피 제약 등)의 경계 고착 문제는 현대 멀티로봇 DMPC(ADMM 기반 분산 최적화, Dual Decomposition, Sequential Convex Programming 등) 연구의 이론적 출발점이다.
- **Ch. 8 (Numerical Optimal Control)로의 연결**: Section 6.1.1의 대역 KKT 행렬(Banded Matrix) 구조와 Riccati 역방향 소거의 동치성은 Ch. 8의 Direct Multiple Shooting과 구조 활용 QP 솔버(HPIPM, acados 등)에서 $O(N)$ 복잡도를 달성하는 핵심 원리이다.
- **핵심 원전**: Venkat, Rawlings, & Wright (2006, 2007) — 선형 협력 DMPC; Stewart, Wright, & Rawlings (2011) — 비선형 비볼록 협력 DMPC.

## 7. 핵심 정리 체크리스트
- [ ] Dense Least Squares($O(N^3 m^3)$), Banded Least Squares($O(N(2n+m)(3n+m)^2)$), DP($O(Nm^3)$)의 차이와 대역 KKT-Riccati 동치성을 설명할 수 있다.
- [ ] Suboptimal MPC에서 균등 리아푸노프 안정성을 위해 $\lvert \mathbf{u} \rvert \le d\lvert x \rvert$ 제약이 왜 필요한지(Lemma 6.5) 설명할 수 있다.
- [ ] 비협력 DMPC의 두 가지 실패 모드(Nash 불안정 vs 폐루프 불안정)와 협력 DMPC가 임의의 $p \ge 1$에서 지수 안정한 이유를 수식으로 비교할 수 있다.
- [ ] 결합 제약 하의 경계 고착(Boundary Sticking) 현상과 비볼록 비선형 DMPC의 Step Pruning 및 $\beta V_f$ 종단 제약 제거 기법을 설명할 수 있다.
