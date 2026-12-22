---
id: "book-mpc-ch07"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 7"
title: "Ch. 7 명시적 MPC와 파라메트릭 프로그래밍 (Explicit Control Laws: mpQP · mpLP · Critical Regions)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Explicit MPC", "mpQP", "mpLP", "mpPWQP", "Critical Region", "Polar Cone", "Farkas Lemma", "Piecewise Affine", "Dynamic Programming", "Point Location"]
summary: "다면체 제약을 갖는 선형 이차/선형 MPC를 다중 파라메트릭 프로그래밍(mpQP, mpLP) 및 극원뿔(Polar Cone) 최적성 조건으로 해석하여, 오프라인으로 다면체 분할(Critical Regions) 위의 연속 조각별 아핀(PWA) 명시적 제어 법칙을 유도하고 DP 기반 mpPWQP 확장과 계산 복잡도 한계를 정리한다."
relations:
  - target: "book-mpc-ch02"
    type: "extends"
    label: "온라인 QP → 오프라인 다면체 제어법칙"
---

## 1. 챕터 핵심 요약
> 온라인 MPC는 매 샘플링 시간마다 최적화 문제를 풀어 암묵적 제어 법칙(Implicit Control Law) $\kappa(x)$를 생성하지만, 샘플링 주기가 극도로 짧거나 임베디드 연산 자원이 제한된 저차원 선형 시스템에서는 오프라인에서 미리 제어 법칙 전체를 해석적으로 구해 두는 **명시적 MPC(Explicit MPC)**가 강력한 대안이 된다. Chapter 7은 다면체(Polyhedral) 제약이 있는 선형 시스템의 2차 비용($\ell_2$) 및 선형/$\ell_1$/$\ell_\infty$ 비용 MPC를 **다중 파라메트릭 이차/선형 프로그래밍(mpQP / mpLP)**으로 정식화한다. KKT 승수 기반 유도에서 발생하는 퇴화(Degeneracy) 문제를 피하기 위해 **극원뿔(Polar Cone)과 파르카스 보조정리(Farkas's Lemma)**를 도입하여, 임계 영역(Critical Region) $R_x^0$가 유한 개의 다면체 분할을 이루며 최적 제어 법칙 $u^0(x)$은 **연속·립시츠 조각별 아핀(PWA)**, 가치함수 $V^0(x)$는 **조각별 이차(PWQ) 또는 조각별 아핀(PWA)**임을 기하학적으로 증명한다. 또한 결정 변수 차원 $Nm$의 폭증을 완화하는 동적 계획법(DP) 기반 **파라메트릭 조각별 이차 프로그래밍(mpPWQP)**과 임계 영역 수 폭발이라는 실무적 한계도 함께 다룬다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 345" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="명시적 MPC의 오프라인 파라메트릭 분할 및 온라인 룩업 구조">
    <defs>
      <marker id="ch07-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="ch07-arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="ch07-arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Offline Zone -->
    <rect x="18" y="16" width="844" height="162" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
    <text x="34" y="38" font-size="12.5" font-weight="700" fill="#334155">OFFLINE PHASE: Multi-Parametric Programming (mpQP / mpLP / DP-mpPWQP)</text>

    <!-- Box 1: Constrained MPC -->
    <rect x="34" y="54" width="186" height="106" rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
    <text x="127" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Constrained Linear MPC</text>
    <text x="127" y="95" text-anchor="middle" font-size="10.5" fill="#1e40af">min_u  V(x, u)</text>
    <text x="127" y="113" text-anchor="middle" font-size="10.5" fill="#1e40af">s.t. M u &#x2264; N x + p</text>
    <text x="127" y="131" text-anchor="middle" font-size="10" fill="#1e40af">x &#x2208; X (Parameter)</text>
    <text x="127" y="148" text-anchor="middle" font-size="10" fill="#1e40af">u &#x2208; R^{Nm} (or DP: R^m)</text>

    <!-- Box 2: Polar Cone Optimality -->
    <rect x="258" y="54" width="236" height="106" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="376" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">Active Set &amp; Polar Cone Condition</text>
    <text x="376" y="95" text-anchor="middle" font-size="10.5" fill="#78350f">Equality QP: M_x^0 u = N_x^0 w + p_x^0</text>
    <text x="376" y="113" text-anchor="middle" font-size="10.5" fill="#78350f">&#x21D2; u_x^0(w) = K_x w + k_x</text>
    <text x="376" y="131" text-anchor="middle" font-size="10.5" fill="#78350f">Primal: u_x^0(w) &#x2208; U(w)</text>
    <text x="376" y="148" text-anchor="middle" font-size="10.5" fill="#78350f">Dual: -&#x2207;_u V(w, u_x^0) &#x2208; C^*(x, u^0)</text>

    <!-- Box 3: Polyhedral Partition -->
    <rect x="532" y="54" width="312" height="106" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="688" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Polyhedral Partition {R_i} (Critical Regions)</text>
    <text x="688" y="95" text-anchor="middle" font-size="10.5" fill="#047857">R_i = { x | F_i x &#x2264; f_i },   X = &#x222A;_i R_i</text>
    <text x="688" y="113" text-anchor="middle" font-size="10.5" fill="#047857">Control Law: u^0(x) = K_i x + k_i  (Continuous PWA)</text>
    <text x="688" y="131" text-anchor="middle" font-size="10.5" fill="#047857">Value Fn: V^0(x) = PWQ (mpQP) / PWA (mpLP)</text>
    <text x="688" y="148" text-anchor="middle" font-size="10" fill="#065f46">Stored as Lookup Table / Search Tree</text>

    <!-- Offline arrows -->
    <line x1="220" y1="107" x2="256" y2="107" stroke="#334155" stroke-width="1.8" marker-end="url(#ch07-arrow)"/>
    <line x1="494" y1="107" x2="530" y2="107" stroke="#334155" stroke-width="1.8" marker-end="url(#ch07-arrow)"/>

    <!-- Online Zone -->
    <rect x="18" y="200" width="844" height="128" rx="12" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.6" stroke-dasharray="6,4"/>
    <text x="34" y="222" font-size="12.5" font-weight="700" fill="#92400e">ONLINE PHASE: Real-Time Feedback Execution (No Online QP Solver Needed)</text>

    <!-- Point Location -->
    <rect x="120" y="240" width="210" height="70" rx="8" fill="#ffffff" stroke="#d97706" stroke-width="1.8"/>
    <text x="225" y="263" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">1. Point Location</text>
    <text x="225" y="282" text-anchor="middle" font-size="10.5" fill="#78350f">Find region i such that</text>
    <text x="225" y="299" text-anchor="middle" font-size="10.5" font-weight="600" fill="#78350f">F_i x(k) &#x2264; f_i  (x(k) &#x2208; R_i)</text>

    <!-- Affine Eval -->
    <rect x="378" y="240" width="196" height="70" rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
    <text x="476" y="263" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">2. Affine Evaluation</text>
    <text x="476" y="283" text-anchor="middle" font-size="11" font-weight="600" fill="#1e40af">u(k) = K_i x(k) + k_i</text>
    <text x="476" y="300" text-anchor="middle" font-size="10" fill="#1e40af">(First element of u^0(x))</text>

    <!-- Plant -->
    <rect x="622" y="240" width="212" height="70" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
    <text x="728" y="263" text-anchor="middle" font-size="12" font-weight="700" fill="#991b1b">3. Constrained Linear Plant</text>
    <text x="728" y="282" text-anchor="middle" font-size="10.5" fill="#7f1d1d">x^+ = A x + B u</text>
    <text x="728" y="299" text-anchor="middle" font-size="10" fill="#991b1b">x &#x2208; X,  u &#x2208; U</text>

    <!-- Offline to Online arrow -->
    <path d="M 688 160 L 688 190 L 225 190 L 225 238" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#ch07-arrow-green)"/>
    <text x="456" y="185" text-anchor="middle" font-size="10.5" font-weight="600" fill="#065f46">Export { (F_i, f_i, K_i, k_i) }</text>

    <!-- Online loop arrows -->
    <line x1="330" y1="275" x2="376" y2="275" stroke="#334155" stroke-width="1.8" marker-end="url(#ch07-arrow)"/>
    <line x1="574" y1="275" x2="620" y2="275" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ch07-arrow-blue)"/>
    <text x="597" y="267" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">u(k)</text>
    <path d="M 728 310 L 728 320 L 62 320 L 62 275 L 118 275" fill="none" stroke="#334155" stroke-width="1.6" marker-end="url(#ch07-arrow)"/>
    <text x="86" y="268" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a">x(k)</text>
  </svg>
  <p class="diagram-caption">그림 1. 명시적 MPC(Explicit MPC)의 오프라인 파라메트릭 다면체 분할(Critical Regions) 생성과 온라인 Point Location + 아핀 제어 평가 루프</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 "명시적 MPC"라 부르며 언제 유용한가?
- **암묵적(Implicit) vs 명시적(Explicit) 제어 법칙**: 일반 MPC는 매 상태 $x$에서 최적화를 풀어 $u = \kappa(x)$를 암묵적으로 정의한다. 반면 파라메트릭 프로그래밍 $\mathbb{P}(x) : V^0(x) = \min_u \{V(x, u) \mid u \in \mathcal{U}(x)\}$는 해 자체가 점(Point)이 아닌 **함수** $x \mapsto u^0(x)$와 $x \mapsto V^0(x)$이다.
- **저자들의 현실적 경고 (Section 7.1)**: Explicit MPC는 기존 온라인 MPC를 전면 대체하는 만능 기법이 아니다. 임계 영역의 수가 제약 개수에 따라 기하급수적으로 커질 수 있으므로, **상태 차원이 낮고($n \lesssim 4$) 샘플링 속도가 매우 빠른 응용**(예: 전력전자 컨버터, 차량 섀시 제어, 저차원 액추에이터)에서 특히 위력을 발휘한다.

### 3.2 주요 기호 및 정의 요약표
| 기호 | 정의 | 기하학적·최적화 의미 |
| :--- | :--- | :--- |
| $Z \subset \mathbb{R}^n \times \mathbb{R}^m$ | $Z := \{(x, u) \mid Mu \le Nx + p\}$ | 상태-입력 결합 다면체 제약 집합 |
| $\mathcal{U}(x), \mathcal{X}$ | $\mathcal{U}(x) := \{u \mid (x, u) \in Z\}$, $\mathcal{X} := \{x \mid \mathcal{U}(x) \ne \emptyset\}$ | 상태 $x$에서의 허용 입력 집합과 실행 가능 영역($Z$의 $x$-사영) |
| $I(x, u), I^0(x)$ | $\{i \in \mathbb{I}_{1:r} \mid M_i u = N_i x + p_i\}$, $I^0(x) := I(x, u^0(x))$ | 활성 제약(Active Constraints) 인덱스 집합 |
| $C(x, u)$ | $\{h \in \mathbb{R}^m \mid M_i h \le 0, \; \forall i \in I(x, u)\}$ | $(x, u)$에서의 1차 실현 가능 방향 원뿔(Cone of Feasible Directions) |
| $C^*(x, u)$ | $\{g \in \mathbb{R}^m \mid \langle g, h \rangle \le 0, \; \forall h \in C(x, u)\}$ | 극원뿔(Polar Cone) $= \mathrm{cone}\{M_i' \mid i \in I(x, u)\}$ (정규 법선 원뿔) |
| $R_x^0$ | $\{w \mid u_x^0(w) \in \mathcal{U}(w), \; -\nabla_u V(w, u_x^0(w)) \in C^*(x, u^0(x))\}$ | 활성 집합 $I^0(x)$가 유지되는 임계 영역(Critical Region, 다면체) |
| PWA / PWQ | Piecewise Affine / Piecewise Quadratic | 다면체 분할 $\mathcal{P} = \{R_i\}$ 위에서 조각별 아핀 / 조각별 이차 함수 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 극원뿔(Polar Cone) 기반 볼록 최적화 최적성 조건 (Section 7.3.3)
KKT 승수 $\lambda$를 직접 다루면 활성 제약 행렬 $M_x^0$가 행 풀랭크(LICQ)가 아닐 때(Degeneracy) 승수가 유일하지 않아 임계 영역 구성이 까다로워진다. 본 책은 **기하학적 극원뿔 조건**을 사용하여 이를 우회한다.

1. **볼록 집합 위의 변분 부등식 (Proposition 7.6)**: $u \mapsto V(x, u)$가 볼록·미분가능하고 $\mathcal{U}(x)$가 볼록이면, $u$가 최적해일 필요충분조건은

$$u \in \mathcal{U}(x), \qquad \langle \nabla_u V(x, u), \, v - u \rangle \ge 0 \quad \forall v \in \mathcal{U}(x)$$

2. **실현 가능 방향 원뿔 $C(x, u)$로의 확장 (Proposition 7.7)**: 다면체 $\mathcal{U}(x) = \{v \mid Mv \le Nx + p\}$에서 $C(x, u) := \{h \mid M_i h \le 0, \; i \in I(x, u)\}$라 하면, $\mathcal{U}(x) - \{u\} \subseteq C(x, u)$이고 임의의 $h^* \in C(x, u)$에 대해 충분히 작은 $1/\gamma$를 곱하면 $\mathcal{U}(x) - \{u\}$에 들어가므로 위 조건은 다음과 동치이다.

$$u \in \mathcal{U}(x), \qquad \langle -\nabla_u V(x, u), \, h \rangle \le 0 \quad \forall h \in C(x, u)$$

3. **파르카스 보조정리(Farkas's Lemma, Proposition 7.5) 적용 → Proposition 7.8**: 다면체 원뿔 $C = \{h \mid Ah \le 0\}$의 극원뿔은 행벡터들이 생성하는 원뿔 $C^* = \mathrm{cone}\{a_i' \mid i \in \mathbb{I}_{1:m}\}$이다. 따라서 선형 부등식 제약 문제의 **필요충분 최적성 조건**은 두 다면체 포함 관계로 요약된다.

$$u \in \mathcal{U}(x) \quad \text{and} \quad -\nabla_u V(x, u) \in C^*(x, u) = \mathrm{cone}\{M_i' \mid i \in I(x, u)\}$$

여기서 극원뿔 $C^*(x, u)$ 역시 다면체이므로 적당한 행렬 $L_z$에 대해 $C^*(z) = \{g \in \mathbb{R}^m \mid L_z g \le 0\}$로 표현된다.

---

### 4.2 다중 파라메트릭 이차 프로그래밍 (mpQP, Section 7.3)
엄격 볼록(Assumption 7.3: $\mathcal{Q} = \begin{bmatrix} Q & S' \\ S & R \end{bmatrix} > 0$)인 2차 비용함수와 다면체 제약을 고려하자.

$$V^0(x) = \min_u \left\{ \frac{1}{2}x'Qx + u'Sx + \frac{1}{2}u'Ru + q'x + r'u + c \;\middle|\; Mu \le Nx + p \right\}$$

기울기는 $\nabla_u V(x, u) = Ru + Sx + r$이다.

1. **점 $x$에서의 등식 제약 QP 구성**: 임의의 $x \in \mathcal{X}$에서 유일한 최적해 $u^0(x)$와 활성 집합 $I^0(x)$를 구한다. 그러면 $M_x^0 u^0(x) = N_x^0 x + p_x^0$ (Eq. 7.1)이 성립한다. 이제 $x$ 근방의 임의의 파라미터 $w$에 대해 **동일한 활성 등식 제약**을 고정한 단순 등식 제약 QP $\mathbb{P}_x(w)$를 푼다.

$$u_x^0(w) = \arg\min_u \big\{ V(w, u) \;\big|\; M_x^0 u = N_x^0 w + p_x^0 \big\}$$

등식 제약 QP는 선형 KKT 방정식으로 해석적으로 풀리므로, 해는 $w$에 대한 **아핀 함수**, 가치함수는 **이차 함수**가 된다 (Eqs. 7.3–7.4).

$$u_x^0(w) = K_x w + k_x, \qquad V_x^0(w) = \frac{1}{2}w' Q_x w + r_x' w + s_x$$

2. **임계 영역(Critical Region) $R_x^0$ 유도 (Eq. 7.5, Proposition 7.9)**: $u_x^0(w)$가 원래 부등식 제약 문제 $\mathbb{P}(w)$의 최적해가 되기 위한 집합을 정의하자.

$$R_x^0 := \Big\{ w \in \mathbb{R}^n \;\Big|\; \underbrace{u_x^0(w) \in \mathcal{U}(w)}_{\text{원시 실현 가능성 (Primal)}}, \quad \underbrace{-\nabla_u V\big(w, u_x^0(w)\big) \in C^*\big(x, u^0(x)\big)}_{\text{쌍대 최적성 (Dual / Polar Cone)}} \Big\}$$

   - **증명 핵심**: $w \in R_x^0$이면 등식 제약 $M_x^0 u_x^0(w) = N_x^0 w + p_x^0$에 의해 $I(w, u_x^0(w)) \supseteq I(x, u^0(x))$가 성립한다. 활성 제약이 더 많거나 같으므로 실현 가능 원뿔은 작아지고($C(w, u_x^0(w)) \subseteq C(x, u^0(x))$), 그 극원뿔은 커진다($C^*(w, u_x^0(w)) \supseteq C^*(x, u^0(x))$). 따라서 $-\nabla_u V(w, u_x^0(w)) \in C^*(x, u^0(x)) \subseteq C^*(w, u_x^0(w))$가 되어 Proposition 7.8에 의해 $u_x^0(w)$가 $\mathbb{P}(w)$의 **전역 최적해**이다!
   - **다면체성(Polyhedrality)**: 원시 조건 $M(K_x w + k_x) \le Nw + p$와 쌍대 조건 $-L_x^0\big(R(K_x w + k_x) + Sw + r\big) \le 0$ 모두 $w$에 대한 선형 부등식이므로 $R_x^0 = \{w \mid F_x w \le f_x\}$는 다면체이다.

3. **유한 분할 및 연속성 (Propositions 7.10 & 7.13)**:
   - $R_x^0$는 활성 집합 $I^0(x) \subseteq \{1, \dots, r\}$에 의해 결정되므로, 서로 다른 임계 영역의 개수는 최대 $2^r$ 이하로 **유한**하다.
   - 따라서 $u^0(x)$는 다면체 분할 $\{R_i\}$ 위에서 **조각별 아핀(PWA)**, $V^0(x)$는 **조각별 이차(PWQ)**이다.
   - 엄격 볼록성($R > 0$)에 의해 $u^0(x)$가 모든 $x \in \mathcal{X}$에서 유일하므로, 인접 영역의 교집합 $x \in \bigcap_{i \in J} R_i$에서 모든 $u_i(x) = u^0(x)$가 일치한다. 따라서 **$u^0(\cdot)$와 $V^0(\cdot)$는 $\mathcal{X}$에서 연속이며 유계 집합에서 립시츠 연속(Lipschitz Continuous)**이다.

---

### 4.3 제약 선형 이차 MPC로의 적용 및 DP 기반 mpPWQP (Sections 7.4–7.6)

1. **일괄(Batch) mpQP 변환 (Section 7.4)**: $x(i) = A^i x + M_i \mathbf{u}$를 대입하여 상태를 소거하면, 제약 LQ MPC는 결정 변수 $\mathbf{u} \in \mathbb{R}^{Nm}$에 대한 표준 mpQP로 귀착된다 (Eqs. 7.12–7.13).

$$V_N^0(x) = \min_{\mathbf{u}} \left\{ \frac{1}{2}x'Qx + \frac{1}{2}\mathbf{u}'\mathbf{R}\mathbf{u} + \mathbf{u}'\mathbf{S}x \;\middle|\; M\mathbf{u} \le Nx + p \right\}$$

   - Receding horizon 제어 법칙 $\kappa_N(x) = u^0(0; x)$ 역시 $\mathcal{X}_N$의 다면체 분할 위에서 연속 PWA이다 (Figure 7.6).

2. **동적 계획법(DP)과 mpPWQP (Sections 7.5–7.6)**: 일괄 변환의 결정 변수 차원 $Nm$이 크므로, DP 역방향 점화식(Eqs. 7.18–7.19)을 쓰면 각 단계의 결정 변수 차원이 $m$으로 줄어든다.

$$V_{j+1}^0(x) = \min_u \big\{ \ell(x, u) + V_j^0(Ax + Bu) \;\big|\; u \in \mathbb{U}, \; Ax + Bu \in \mathcal{X}_j \big\}$$

   - **난점**: $j \ge 1$부터 $V_j^0(\cdot)$가 단일 이차함수가 아니라 **조각별 이차함수(PWQ)**이므로, 매 단계 문제는 **파라메트릭 조각별 이차 프로그래밍(mpPWQP)**이 된다.
   - **해법 (Propositions 7.16–7.18)**: $Z$의 분할 $\{Z_i\}$ 위에서 각 인공 하위 문제 $\mathbb{P}_i(x)$를 정의하고, 활성 다면체 집합 $S^0(x) := \{i \mid (x, u^0(x)) \in Z_i\}$에 속한 모든 $i$에 대해 동시 최적성(Proposition 7.16)과 극원뿔 조건을 부과하면, 임계 영역 $R_x$는 여전히 다면체이고 $V_{j+1}^0$는 PWQ, $\kappa_{j+1}$은 연속 PWA임이 귀납적으로 보존된다.

---

### 4.4 다중 파라메트릭 선형 프로그래밍 (mpLP)과 $\ell_1 / \ell_\infty$ MPC (Sections 7.7–7.8)
비용함수가 선형 $V(x, u) = q'x + r'u$이고 제약이 $Mu \le Nx + p$인 mpLP를 고려하자 ($\ell_1$ 또는 $\ell_\infty$ 노름 비용 $\lvert Qx \rvert_p + \lvert Ru \rvert_p$도 슬랙 변수를 도입하면 정확히 mpLP로 변환됨 — Exercise 7.6).

1. **mpQP와의 결정적 차이**:
   - 기울기 $\nabla_u V(x, u) = r$이 **$x$와 $u$에 무관한 상수 벡터**이다!
   - 최적해 $u^0(x)$가 유일할 때, 해는 다면체 $\mathcal{U}(x)$의 꼭짓점(Vertex)이며, 가역인 $m \times m$ 활성 행렬 $M_{I_x}$에 의해 비용과 무관하게 등식만으로 결정된다 (Eq. 7.21).

$$u_x^0(w) = K_x w + k_x, \qquad K_x := M_{I_x}^{-1} N_{I_x}, \quad k_x := M_{I_x}^{-1} p_{I_x}$$

2. **임계 영역의 극적 단순화 (Eq. 7.22, Proposition 7.20)**: $x$에서 이미 $-r \in C^*(x, u^0(x))$가 성립하므로, $w$가 변해도 쌍대 조건 $-\nabla_u V(w, u_x^0(w)) = -r \in C^*(x, u^0(x))$는 **자동으로 만족**된다! 따라서 임계 영역은 오직 **원시 실현 가능성(Primal Feasibility)** 조건만으로 결정된다.

$$R_x^0 = \big\{ w \in \mathbb{R}^n \;\big|\; u_x^0(w) \in \mathcal{U}(w) \big\} = \big\{ w \in \mathbb{R}^n \;\big|\; M(K_x w + k_x) \le Nw + p \big\}$$

3. **결론 (Proposition 7.21)**: 최적해가 유일하면 $u^0(\cdot)$와 $V^0(\cdot)$ 모두 다면체 분할 위에서 **연속 조각별 아핀(PWA)**이다. (단, 최적해가 면(Face) 전체로 비유일한 경우 집합값 함수가 될 수 있어 기호적 섭동(Symbolic Perturbation)으로 연속 선택자를 고른다.)

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 본 책은 전통적인 KKT 라그랑주 승수 $\lambda(w) \ge 0$ 대신 극원뿔 $C^*(x, u^0(x))$을 사용해 임계 영역 $R_x^0$를 정의했는가?**
> - *생각해볼 점*: 원시 퇴화(Primal Degeneracy), 즉 최적점에서 활성 제약 행렬 $M_x^0$의 행들이 선형 종속(LICQ 위반)일 때 KKT 방정식 $\begin{bmatrix} R & M_x^{0\prime} \\ M_x^0 & 0 \end{bmatrix}$에는 어떤 일이 벌어지는가?
> - *핵심 힌트 및 해설*: LICQ가 깨지면 KKT 행렬이 특이(Singular)해져 라그랑주 승수 $\lambda(w)$가 유일하게 결정되지 않으므로, $\lambda(w) \ge 0$을 $w$의 아핀 부등식으로 직접 쓸 수 없다. 반면 극원뿔 $C^*(x, u^0(x)) = \mathrm{cone}\{M_i' \mid i \in I^0(x)\}$은 행들의 선형 독립 여부와 무관하게 항상 잘 정의되는 다면체 원뿔이므로(Farkas's Lemma), 퇴화 상황에서도 임계 영역 $R_x^0$의 존재성과 다면체성이 깔끔하게 증명된다.

> **고민 2. mpLP에서 임계 영역 $R_x^0$의 정의(Eq. 7.22)에서 쌍대 조건(Polar Cone 조건)이 통째로 사라진 이유는 무엇인가?**
> - *생각해볼 점*: mpQP의 Eq. (7.5)와 mpLP의 Eq. (7.22)를 비교해 보라. 비용함수의 2차항이 0이 되면 기울기 $\nabla_u V$가 어떻게 변하는가?
> - *핵심 힌트 및 해설*: mpQP에서는 $\nabla_u V(w, u_x^0(w)) = R(K_x w + k_x) + Sw + r$이 $w$에 따라 변하므로, $w$가 커지면 음의 기울기가 극원뿔 $C^*$ 밖으로 벗어나 활성 제약이 비활성화(Drop)될 수 있다. 반면 mpLP에서는 $\nabla_u V \equiv r$로 상수이므로, 현재 꼭짓점이 원시적으로 실현 가능($u_x^0(w) \in \mathcal{U}(w)$)하기만 하면 $-r \in C^*(x, u^0(x)) \subseteq C^*(w, u_x^0(w))$가 영구히 유지된다.

> **고민 3. Exercise 7.7의 역설: 활성 제약의 선형 독립(LICQ)이 깨져도 MPC 제어 법칙 $\kappa_N(x)$는 왜 여전히 립시츠 연속인가?**
> - *생각해볼 점*: 일반적인 QP에서 제약 행렬 $D$를 섭동하면 LICQ가 없을 때 해가 불연속으로 튈 수 있다(Hager, 1979). 그런데 MPC 문제에서는 왜 $x$에 대해 항상 립시츠 연속인가?
> - *핵심 힌트 및 해설*: MPC에서 파라미터 $x$는 제약 행렬 $M$(즉 $D$)을 바꾸는 것이 아니라 **오직 우변 벡터 $Nx + p$와 목적함수 선형항 $S'x$에만 아핀하게 등장**한다! 행렬 $M$이 고정되어 있으므로 Proposition 7.13에 의해 LICQ가 성립하지 않더라도 엄격 볼록성($R > 0$)만으로 $u^0(x)$와 $V^0(x)$의 립시츠 연속성이 보장된다.

> **고민 4. 상태 차원 $n$이 작아도(예: $n=2$) 임계 영역이 $10^5$개를 넘을 수 있는 이유는 무엇인가?**
> - *생각해볼 점*: Section 7.9에서 저자들은 상태 차원 $n$이 복잡도의 신뢰할 만한 지표가 아니라고 지적한다. 임계 영역 수를 결정짓는 진짜 요인은 무엇인가?
> - *핵심 힌트 및 해설*: 임계 영역은 서로 다른 **활성 제약 조합(Active Set)** $I^0(x)$에 대응한다. 상태 차원이 $n=2$라도 예측 구간 $N$이 길거나 제약 개수 $r$이 많으면 가능한 활성 제약 조합의 상한 $2^r$이 폭발한다. 반대로 $n=80$이라도 제약이 거의 활성화되지 않는 문제라면 임계 영역은 수백 개에 불과할 수 있다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **오프라인 도구 및 근사 명시적 MPC**: MPT3(Multi-Parametric Toolbox 3, Herceg et al., 2013)가 본 챕터의 mpQP/mpLP 분할과 Point Location 탐색 트리(Binary Search Tree) 생성을 구현한 대표적 오픈소스 툴박스이다. 영역 수 폭발을 해결하기 위해 안정성과 재귀적 실현 가능성을 유지하면서 영역을 줄이는 **근사 명시적 MPC(Approximate Explicit MPC, Borrelli, Bemporad, & Morari, 2017)** 및 최근의 **신경망(ReLU NN) 기반 PWA 제어 법칙 모사 연구**로 직접 연결된다(ReLU 신경망 자체가 연속 PWA 함수이기 때문!).
- **Ch. 8 (Numerical Optimal Control)과의 대비**: Ch. 7이 오프라인 파라메트릭 분할로 온라인 솔버를 제거하는 접근이라면, Ch. 8은 온라인 솔버 자체를 밀리초 이하로 가속하여 고차원·비선형 MPC까지 실시간 해결하는 접근이다.

## 7. 핵심 정리 체크리스트
- [ ] 극원뿔(Polar Cone) $C^*(x, u)$과 파르카스 보조정리를 이용해 다면체 제약 볼록 최적화의 필요충분 조건(Proposition 7.8)을 유도할 수 있다.
- [ ] mpQP에서 임계 영역 $R_x^0$가 원시 실현 가능성과 쌍대 극원뿔 조건에 의해 다면체가 되는 과정을 수식으로 전개할 수 있다.
- [ ] mpQP(결과: PWA $u^0$, PWQ $V^0$)와 mpLP(결과: PWA $u^0$, PWA $V^0$, 쌍대 조건 자동 만족)의 구조적 차이를 설명할 수 있다.
- [ ] DP를 적용할 때 mpPWQP가 등장하는 이유와, Explicit MPC의 적용 한계(활성 제약 조합 폭발)를 설명할 수 있다.
