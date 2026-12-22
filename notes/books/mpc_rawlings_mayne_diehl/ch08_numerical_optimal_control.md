---
id: "book-mpc-ch08"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 8"
title: "Ch. 8 수치 최적제어 (Numerical Optimal Control: Direct Multiple Shooting · Collocation · SQP · RTI · DDP)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "planning"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Numerical Optimal Control", "Direct Multiple Shooting", "Direct Collocation", "Algorithmic Differentiation", "SQP", "Gauss-Newton", "Interior Point Method", "Riccati Recursion", "Condensing", "DDP", "iLQR", "RTI"]
summary: "연속시간 비선형 MPC 문제를 실시간(밀리초 단위)으로 풀기 위한 수치 적분(RK4·Collocation), 자동미분(Forward/Reverse AD), 직접 이산화(Single/Multiple Shooting·Collocation), 비선형 최적화(SQP·Gauss-Newton·IPM), 블록-희소 선형대수(Riccati·Condensing·DDP/iLQR) 및 실시간 반복(RTI) 알고리즘을 체계적으로 정리한다."
relations:
  - target: "book-mpc-ch02"
    type: "builds_on"
    label: "비선형 MPC의 고속 수치 해법"
---

## 1. 챕터 핵심 요약
> MPC의 이론적 안정성이 확보되더라도, 실제 로봇·제어기에서 매 샘플링 주기 $\Delta t$ 안에 비선형 최적제어 문제(OCP)를 빠르고 신뢰성 있게 풀지 못하면 피드백 지연(Feedback Delay)으로 인해 폐루프 성능이 붕괴한다. Chapter 8은 연속시간 무한 차원 OCP를 유한 차원 비선형 계획법(NLP)으로 변환하는 **직접법("First Discretize, Then Optimize": Direct Single Shooting, Direct Multiple Shooting, Direct Collocation)**에서 출발하여, 정확한 미분을 기계 정밀도와 상수 배 비용으로 계산하는 **자동미분(Algorithmic Differentiation, AD)**, 부등식 제약 NLP를 푸는 **SQP(Gauss-Newton · BFGS) 및 비선형 내부점법(IPM)**의 수학적 원리를 전개한다. 이어서 이산시간 OCP의 부분 분리성(Partial Separability)이 만들어내는 **블록-대역(Block-Banded) KKT 구조**를 활용해 $O(N)$ 복잡도를 달성하는 **Riccati 점화식, Condensing, DDP/iLQR**을 통합적으로 비교하고, 준비 단계(Preparation Phase)와 피드백 단계(Feedback Phase)를 분리해 1회 SQP 반복으로 밀리초급 비선형 MPC를 구현하는 **실시간 반복(Real-Time Iteration, RTI)** 기법으로 마무리한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="수치 최적제어 및 실시간 반복(RTI) 파이프라인 블록다이어그램">
    <defs>
      <marker id="ch08-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="ch08-arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="ch08-arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="ch08-arrow-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
    </defs>

    <!-- Row 1: Continuous OCP -> Direct Transcription -> NLP -->
    <rect x="20" y="20" width="185" height="96" rx="9" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
    <text x="112" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#991b1b">1. Continuous OCP</text>
    <text x="112" y="61" text-anchor="middle" font-size="10.5" fill="#7f1d1d">min &#x222B; l_c(x, u) dt + V_f</text>
    <text x="112" y="79" text-anchor="middle" font-size="10.5" fill="#7f1d1d">dx/dt = f_c(x, u)</text>
    <text x="112" y="97" text-anchor="middle" font-size="10" fill="#991b1b">h(x, u) &#x2264; 0,  x(0) = x_0</text>

    <rect x="242" y="20" width="218" height="96" rx="9" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="351" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">2. Direct Discretization</text>
    <text x="351" y="61" text-anchor="middle" font-size="10.5" fill="#78350f">&#x2022; Single Shooting (Sequential)</text>
    <text x="351" y="79" text-anchor="middle" font-size="10.5" fill="#78350f">&#x2022; Multiple Shooting (RK4 / IRK)</text>
    <text x="351" y="97" text-anchor="middle" font-size="10.5" fill="#78350f">&#x2022; Direct Collocation (GL / Radau)</text>

    <rect x="498" y="20" width="176" height="96" rx="9" fill="#f3e8ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="586" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">3. Sensitivities (AD)</text>
    <text x="586" y="61" text-anchor="middle" font-size="10.5" fill="#6d28d9">Forward AD: (1+2m) cost(F)</text>
    <text x="586" y="79" text-anchor="middle" font-size="10.5" fill="#6d28d9">Reverse AD: (1+3p) cost(F)</text>
    <text x="586" y="97" text-anchor="middle" font-size="10" fill="#5b21b6">IND / CasADi (Machine Prec.)</text>

    <rect x="710" y="20" width="150" height="96" rx="9" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
    <text x="785" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">4. Structured NLP</text>
    <text x="785" y="61" text-anchor="middle" font-size="10.5" fill="#1e40af">min F(w)</text>
    <text x="785" y="79" text-anchor="middle" font-size="10.5" fill="#1e40af">s.t. G(x_0, w) = 0</text>
    <text x="785" y="97" text-anchor="middle" font-size="10.5" fill="#1e40af">H(w) &#x2264; 0 (Block-Sparse)</text>

    <!-- Row 1 Arrows -->
    <line x1="205" y1="68" x2="240" y2="68" stroke="#334155" stroke-width="1.8" marker-end="url(#ch08-arrow)"/>
    <line x1="460" y1="68" x2="496" y2="68" stroke="#334155" stroke-width="1.8" marker-end="url(#ch08-arrow)"/>
    <line x1="674" y1="68" x2="708" y2="68" stroke="#334155" stroke-width="1.8" marker-end="url(#ch08-arrow)"/>

    <!-- Row 2: Newton-Type Solvers & Linear Algebra -->
    <rect x="20" y="152" width="415" height="94" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="227" y="174" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">5. Newton-Type NLP Solvers (SQP vs Nonlinear IPM)</text>
    <text x="227" y="195" text-anchor="middle" font-size="10.5" fill="#1e40af">&#x2022; SQP: Linearize G, H &amp; Solve Convex QP (Exact / Gauss-Newton / BFGS)</text>
    <text x="227" y="213" text-anchor="middle" font-size="10.5" fill="#1e40af">&#x2022; Nonlinear IP (IPOPT): Log-Barrier -&#x03C4; &#x2211; log(s_i),  &#x03BC;_i s_i = &#x03C4; &#x2192; 0</text>
    <text x="227" y="231" text-anchor="middle" font-size="10.5" fill="#1e40af">&#x2022; Local Contraction: Exact (Quadratic), BFGS (Superlinear), GN (Linear)</text>

    <rect x="462" y="152" width="398" height="94" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="661" y="174" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">6. Band-Structured LQ Subproblem Solvers</text>
    <text x="661" y="195" text-anchor="middle" font-size="10.5" fill="#047857">&#x2022; Riccati Recursion: O(N(n&#xB3;+n&#xB2;m+nm&#xB2;+m&#xB3;)) — Linear in N</text>
    <text x="661" y="213" text-anchor="middle" font-size="10.5" fill="#047857">&#x2022; Condensing: O(N&#xB3;m&#xB3;) / O(N&#xB2;) — Best for small N, large n</text>
    <text x="661" y="231" text-anchor="middle" font-size="10.5" fill="#047857">&#x2022; DDP / iLQR: Riccati Backward + Nonlinear Feedback Forward Rollout</text>

    <!-- Downward & Connecting arrows -->
    <path d="M 785 116 L 785 135 L 227 135 L 227 150" fill="none" stroke="#2563eb" stroke-width="1.6" marker-end="url(#ch08-arrow-blue)"/>
    <line x1="435" y1="199" x2="460" y2="199" stroke="#059669" stroke-width="1.8" marker-end="url(#ch08-arrow-green)"/>

    <!-- Row 3: Real-Time Iteration (RTI) -->
    <rect x="20" y="274" width="840" height="66" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="440" y="295" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400e">7. Online Real-Time Iteration (RTI): 1 SQP Step per Sampling Interval &#x0394;t</text>
    <text x="440" y="314" text-anchor="middle" font-size="10.5" fill="#78350f">[Preparation Phase: &#x0394;t - &#x0394;t_fb] Linearize, Integrate, Build QP (before x_k arrives)  &#x2192;  [Feedback Phase: &#x0394;t_fb &#x226A; &#x0394;t] Embed x_k, Solve 1 QP &#x2192; Apply u_0</text>
    <text x="440" y="331" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">Tangential Predictor Error: ||z_{k+1} - z*(x_{k+1})|| = O( ||[z_k - z*(x_k); x_{k+1} - x_k]||&#xB2; )</text>

    <line x1="661" y1="246" x2="661" y2="272" stroke="#d97706" stroke-width="1.8" marker-end="url(#ch08-arrow-amber)"/>
    <line x1="227" y1="246" x2="227" y2="272" stroke="#d97706" stroke-width="1.8" marker-end="url(#ch08-arrow-amber)"/>
  </svg>
  <p class="diagram-caption">그림 1. 연속시간 비선형 OCP의 직접 이산화, 자동미분(AD), 구조 활용 SQP/IPM/Riccati/DDP 해법 및 실시간 반복(RTI) 파이프라인</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 "완벽한 오프라인 수렴"보다 "빠르고 정확한 근사"가 중요한가?
MPC는 이미 모델 오차와 유한 예측 구간 $N$에 의한 근사 오차를 내포한다. 따라서 최적화 문제를 기계 정밀도($10^{-12}$)까지 끝까지 풀려다 큰 피드백 지연 $\Delta t_{\mathrm{fb}}$을 발생시키는 것보다, **적절한 수치 기법 선택으로 계산 시간을 수 밀리초 이하로 줄이면서 안정적인 수렴률과 신뢰성을 확보하는 것**이 훨씬 중요하다.
- **MPC에서의 볼록성의 분수령 (Section 8.1.2)**: Rockafellar의 명언("최적화의 분수령은 선형/비선형이 아니라 볼록/비볼록이다")은 MPC에서 **선형 모델 = 볼록 최적화(전역 최적해 보장)** vs **비선형 모델 = 비볼록 최적화(국소 최적해만 보장, Example 8.1)**로 정확히 일치한다.
- **연속시간 OCP 해법 3대 계열 (Section 8.1.4)**:
  1. **HJB PDE 이산화**: 차원의 저주(Curse of Dimensionality)로 $n \lesssim 4$만 가능.
  2. **간접법(Indirect Methods, "First Optimize, Then Discretize")**: 폰트랴긴 최솟값 원리로 경계값 문제(BVP)를 유도 후 이산화 — 상태 제약의 활성 스위칭 구조 예측이 매우 어려움.
  3. **직접법(Direct Methods, "First Discretize, Then Optimize")**: OCP를 유한 차원 NLP로 먼저 변환 후 수치 최적화 적용 — **현대 비선형 MPC의 표준**.

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 수치 적분(RK4 · Implicit RK · Collocation)과 강성 ODE (Section 8.2)
초기값 문제 $\dot{x}(t) = f(t, x(t)), \; x(0) = x_0$의 1-스텝 적분기 $x_e(t+h) = x_e(t) + \Phi(t, x_e(t), h)$에서:
- **명시적 룽게-쿠타(Explicit RK)와 Butcher Tableau**: $s$-단계 명시적 RK는 최대 차수가 $s$이며, 4차 고전 RK4($s=4$, 전역 오차 $O(h^4)$)가 비강성 시스템의 표준이다.
- **강성(Stiff) 방정식과 A-안정성**: 테스트 ODE $\dot{x} = \lambda x$ ($\mathrm{Re}(\lambda) \ll 0$)에 명시적 오일러를 적용하면 $x_e(kh) = (1 + h\lambda)^k x_0$이므로 $h > 2/(-\lambda)$일 때 **시스템이 극도로 안정할수록 오히려 적분기가 발산**한다. 반면 암묵적 오일러(Implicit Euler)는 $x_e(kh) = x_0 / (1 - h\lambda)^k$로 모든 $\mathrm{Re}(\lambda) < 0$에서 안정(**A-stable**)하다.
- **콜로케이션(Collocation) 적분기 (Section 8.2.3)**: 구간 $[t, t+h]$에서 $s$개의 콜로케이션 점 $0 \le c_1 < \dots < c_s \le 1$을 택하고 도함수 $\dot{x}_e(\tau)$를 라그랑주 기저 $L_i((\tau-t)/h)$로 보간하면 Butcher Tableau 계수가 해석적으로 결정된다.

$$a_{ij} = \int_0^{c_i} L_j(\tilde{\tau}) \, d\tilde{\tau}, \qquad b_i = \int_0^1 L_i(\tilde{\tau}) \, d\tilde{\tau}$$

  - **Gauss-Legendre 콜로케이션(GL2, GL4)**: $s$-단계로 최대 가능 차수 **$2s$**를 달성하며 A-stable하다. (Radau IIA는 차수 $2s-1$이지만 L-stable하여 강성 ODE 및 Index-1 DAE $\dot{x} = f(t,x,z), \; 0 = g(t,x,z)$에 특히 강하다.)

---

### 4.2 뉴턴형 해법의 국소 수렴성과 자동미분 (Sections 8.3–8.4)

#### (1) 뉴턴형 반복의 국소 수축 정리 (Theorem 8.7)
비선형 방정식 $R(z) = 0$에 대한 뉴턴형 반복 $z_{k+1} = z_k - M_k^{-1} R(z_k)$ ($M_k \approx J(z_k) := \frac{\partial R}{\partial z}(z_k)$)에서, 립시츠 조건 $\lvert M_k^{-1}(J(z_k) - J(z)) \rvert \le \omega \lvert z_k - z \rvert$와 호환성 조건 $\lvert M_k^{-1}(J(z_k) - M_k) \rvert \le \kappa_k \le \kappa_{\max} < 1$이 성립하면 다음 **수축 부등식(Eq. 8.11)**이 성립한다.

$$\lvert z_{k+1} - z^* \rvert \le \left( \kappa_k + \frac{\omega}{2}\lvert z_k - z^* \rvert \right) \lvert z_k - z^* \rvert$$

- $\kappa_{\max} < 1$이면 **q-선형 수렴**, $\kappa_k \to 0$이면 **q-초선형(Superlinear) 수렴** (BFGS), $\kappa_{\max} = 0$ ($M_k = J(z_k)$, 정확 뉴턴)이면 **q-이차(Quadratic) 수렴** (약 6회 반복으로 기계 정밀도 도달). 또한 정확 뉴턴과 Gauss-Newton은 **아핀 불변(Affine Invariant)**이다.

#### (2) 자동미분(Algorithmic Differentiation, AD)의 암묵함수 해석 (Section 8.4.3)
함수 $F : \mathbb{R}^m \to \mathbb{R}^p$를 $N$개의 기본 연산으로 분해하면, 중간 변수 $x \in \mathbb{R}^{m+N}$에 대한 하삼각 비선형 방정식 $G(x, u) = 0$, $y = Cx$로 쓸 수 있다. 음함수 정리에 의해 $J(u) = C \left(-\frac{\partial G}{\partial x}\right)^{-1} B$ ($B = \frac{\partial G}{\partial u}$)이므로:

- **정방향 AD (Forward Mode, Eq. 8.14)**: 하삼각 시스템 $\left(-\frac{\partial G}{\partial x}\right)\dot{x} = B\dot{u}$을 정방향 소거하여 방향 도함수 $J\dot{u} = C\dot{x}$ 계산.

$$\mathrm{cost}(F, J) \le (1 + 2m)\,\mathrm{cost}(F)$$

- **역방향 AD (Reverse Mode, Eq. 8.15)**: 상삼각 전치 시스템 $\left(-\frac{\partial G}{\partial x}\right)'\bar{x} = C'\bar{y}$을 역방향 소거하여 전치 방향 도함수 $\bar{y}'J = \bar{x}'B$ 계산.

$$\mathrm{cost}(F, J) \le (1 + 3p)\,\mathrm{cost}(F)$$

  - **Cheap Gradient Result**: 스칼라 목적함수($p=1$)의 기울기 계산 비용이 입력 차원 $m$과 **무관하게** $\le 4\,\mathrm{cost}(F)$이다! 이산시간 OCP 목적함수 $J(\mathbf{u})$에 역방향 AD를 적용하면 곧바로 고전 최적제어의 **역방향 수반 방정식(Adjoint / Backward Sweep, Eq. 8.16)** $\bar{x}(k)' = \ell_x + \bar{x}(k+1)' f_x$, $\bar{u}(k)' = \ell_u + \bar{x}(k+1)' f_u$이 유도된다.
- **적분기 미분 (END vs IND)**: 적응형 적분기를 블랙박스로 차분(END)하면 스텝 크기 변화 때문에 미분이 불연속·부정확해진다. 반면 **내부 수치 미분(IND, Bock 1981)**은 공칭 궤적에서 결정된 스텝 크기와 뉴턴 행렬 시퀀스를 고정한 채 섭동 궤적을 함께 적분하여 정확도와 속도를 모두 높인다.

---

### 4.3 직접 최적제어 매개화 비교 (Section 8.5)
연속시간 OCP를 유한 차원 NLP $\min_w F(w)$ s.t. $G(x_0, w) = 0, \; H(w) \le 0$로 변환하는 세 가지 대표 기법을 비교한다.

| 기법 | 결정 변수 $w$ | 동역학 등식 제약 $G$ | 핵심 장단점 및 적용 대상 |
| :--- | :--- | :--- | :--- |
| **Direct Single Shooting** (Sequential, Eq. 8.22) | $s_0, q_0,\dots,q_{N-1}$ ($n + Nm$) | $s_0 - x_0 = 0$ (상태는 내부 적분으로 소거) | 변수 수 최소, 매 반복 물리적 궤적. **단점**: 밀집(Dense) 구조, 불안정 비선형 시스템에서 수축률 급락, 상태 초기화 불가. |
| **Direct Multiple Shooting** (Simultaneous, Eq. 8.23) | $s_0,\dots,s_N, q_0,\dots,q_{N-1}$ ($(N+1)n + Nm$) | $s_{i+1} = x_{e,i}(t_{i+1}; s_i, q_i)$ (구간별 독립 적분 + 연속성 제약) | 구간별 적분 **병렬화**, 상태 궤적 초기화 가능, **불안정·상태제약 시스템에서 높은 수축률**, 블록-희소 구조 유지. |
| **Direct Collocation** (Fully Simultaneous, Eq. 8.28) | $s, q$ + 내부 콜로케이션 상태 $S_{i,j}$ | $0 = G_i(s_i, S_i, q_i)$ (Eq. 8.27), $s_{i+1} = F_i(s_i, S_i, q_i)$ | 적분기 호출 없음(완전 대수 방정식), 강성 시스템·DAE에 강함, 극도로 희소(IPOPT와 궁합 최고). ($N=1$, 고차 $M$이면 **Pseudospectral**). |

> **Direct Collocation의 상태 표현($S_i$) vs 도함수 표현($K_i$)**: Eq. (8.25)–(8.27)처럼 Butcher 행렬의 역행렬 $D = A^{-1}$을 써서 도함수 $K_i$를 노드 상태 $S_i$로 치환하면 라그랑지안의 헤시안이 훨씬 희소해지므로 실무에서는 상태 표현 $S_i$를 표준으로 쓴다.

---

### 4.4 부등식 제약 NLP 해법: KKT · SQP · Gauss-Newton · IPM (Sections 8.6–8.7)
라그랑지안 $\mathcal{L}(x_0, w, \lambda, \mu) := F(w) + \lambda' G(x_0, w) + \mu' H(w)$에 대해:

1. **강한 2차 충분조건(Strong SOSC, Theorem 8.15)과 접선 예측기(Theorem 8.16)**:
   - KKT 조건(Eq. 8.31: $\nabla_w \mathcal{L} = 0$, $G = 0$, $0 \ge H(w^0) \perp \mu^0 \ge 0$)과 LICQ가 성립하고, 등식 제약 및 엄격 활성 부등식 제약($\mu_i > 0$)의 영공간 기저 $Z$ 위에서 축소 헤시안 $Z' \nabla_w^2 \mathcal{L} Z > 0$이면 **강정규(Strongly Regular) KKT 점**이다.
   - **Theorem 8.16**: 강정규 KKT 점 $(\bar{w}, \bar{\lambda}, \bar{\mu})$에서 선형화된 다음 QP(Eq. 8.33)의 해는 활성 집합이 바뀌는 비미분 점에서도 $O(\lvert x_0 - \bar{x}_0 \rvert^2)$ 오차의 **일반화 접선 예측기(Generalized Tangential Predictor)**를 제공한다.

$$\min_w \; F_L(w; \bar{w}) + \frac{1}{2}(w - \bar{w})' \nabla_w^2 \mathcal{L}(\bar{w}, \bar{\lambda}, \bar{\mu})(w - \bar{w}) \quad \text{s.t.} \quad G_L(x_0, w; \bar{w}) = 0, \; H_L(w; \bar{w}) \le 0$$

2. **SQP (Sequential Quadratic Programming, Section 8.7.1)**: 매 반복 위 QP(Eq. 8.41)를 풀되, $\nabla_w^2 \mathcal{L}$ 대신 양정치/반양정치 근사 $B_k$를 사용한다.
   - **Generalized Gauss-Newton (Eq. 8.39)**: 비선형 최소제곱 $F(w) = \frac{1}{2}\lvert M(w) \rvert^2$일 때 $B_{\mathrm{GN}} := M_w(\bar{w})' M_w(\bar{w}) \succeq 0$. 승수 $\lambda, \mu$와 2차 미분이 전혀 불필요하며 항상 반양정치, 작은 잔차에서 매우 빠른 선형 수렴.
   - **BFGS 업데이트**: 할선 조건 $B_{k+1}s_k = y_k$를 만족하는 랭크-2 업데이트로 초선형 수렴.
   - **장점**: 활성 집합을 QP 내부에서 즉시 탐지하며 **웜 스타트(Warm-Starting)**에 극도로 강함 (Multiple Shooting + RTI의 핵심).

3. **비선형 내부점법 (Nonlinear Interior Point Method, Section 8.7.2)**: 슬랙 $s > 0$과 로그 장벽 $-\tau \sum \log s_i$를 도입하여 비매끄러운 상보성 $0 \le s \perp \mu \ge 0$을 매끄러운 방정식 $\mu_i s_i = \tau$ (Eq. 8.43d)로 완화하고 $\tau \to 0$으로 줄이며 매 반복 선형 KKT 시스템 1회만 푼다 (대표 구현: **IPOPT**). Direct Collocation처럼 함수 평가가 싸고 웜 스타트가 약한 대규모 희소 NLP에 유리하다.

---

### 4.5 블록-대역 KKT 구조, Riccati · Condensing · DDP/iLQR (Section 8.8)
다중 슈팅 OCP(Eq. 8.45)의 라그랑지안은 시간 단계 $i$별로 **부분 분리(Partially Separable)**되어 있으므로, 정확 헤시안 $\nabla_w^2 \mathcal{L}$는 **블록 대각(Block-Diagonal, Eq. 8.46)**이고, 변수를 $z = (\lambda_0, x_0, u_0, \dots, \lambda_N, x_N)$ 순으로 정렬하면 KKT 행렬 $\bar{M}_{\mathrm{KKT}}$ (Eq. 8.49)는 대역폭 $2n+m$의 **블록-대역 행렬**이 된다. 매 SQP 반복의 하위 QP는 정확히 **시변 LQ 최적제어 문제(Eq. 8.50)**이다.

1. **Riccati 점화식 (Section 8.8.3, Eqs. 8.51–8.54)**: 블록-대역 KKT 시스템을 $O(N)$으로 분해·해결한다.
   - **역방향 행렬 점화식** ($P_N = \bar{P}_N$, $i = N-1,\dots,0$):

$$P_i = \bar{Q}_i + \bar{A}_i' P_{i+1} \bar{A}_i - (\bar{S}_i' + \bar{A}_i' P_{i+1}\bar{B}_i)(\bar{R}_i + \bar{B}_i' P_{i+1}\bar{B}_i)^{-1}(\bar{S}_i + \bar{B}_i' P_{i+1}\bar{A}_i)$$

   - **최적 아핀 피드백**: $u_i^0(x_i) = k_i + K_i x_i$, 여기서 $K_i = -(\bar{R}_i + \bar{B}_i' P_{i+1}\bar{B}_i)^{-1}(\bar{S}_i + \bar{B}_i' P_{i+1}\bar{A}_i)$.
   - **정방향 선형 시뮬레이션**: $x_0 = \bar{\bar{x}}_0$, $u_i = k_i + K_i x_i$, $x_{i+1} = \bar{b}_i + \bar{A}_i x_i + \bar{B}_i u_i$, $\lambda_i = p_i + P_i x_i$.
   - **복잡도**: $N\big(\frac{7}{3}n^3 + 4n^2 m + 2nm^2 + \frac{1}{3}m^3\big)$ FLOPs — 일반 대역 $LDL'$의 약 1/3 비용, 긴 구간 $N$에서 압도적 (BLASFEO / HPMPC / HPIPM).

2. **Condensing (Section 8.8.4)**: LQ 하위 문제에서 $x = \mathbf{A}^{-1}b + \mathbf{A}^{-1}\mathbf{I}\bar{\bar{x}}_0 + \mathbf{A}^{-1}\mathbf{B}u$로 상태를 소거하여 크기 $Nm$의 밀집 QP(Eq. 8.55)로 축소한다.
   - 복잡도는 $O(N^3 m^3)$ (또는 역방향 AD 기반 $O(N^2)$)이지만, **$N$이 짧고 $n \gg m$일 때** 밀집 활성집합 QP 솔버(qpOASES)와 결합하면 Riccati보다 빠르다. 둘을 절충한 것이 **Partial Condensing** (Axehill, 2015)이다.

3. **DDP (Differential Dynamic Programming)와 iLQR (Section 8.8.6)**:
   - Riccati의 **역방향 점화식(Eqs. 8.51–8.52)**은 동일하게 수행하되, 정방향 선형 시뮬레이션(Eq. 8.54b) 대신 **비선형 시스템에 아핀 피드백 법칙을 넣어 정방향 롤아웃(Eq. 8.57)**한다.

$$u_i := k_i + K_i x_i, \qquad x_{i+1} := f_i(x_i, u_i)$$

   - **DDP (Exact Hessian, Mayne 1966)**: 역방향 점화식 도중 $\bar{\lambda}_i = p_i + P_i \bar{x}_i$ (Eq. 8.58)를 함께 계산해 $f_i$의 2차 미분까지 헤시안에 포함 → **이차 수렴(Quadratic Convergence)** (단, 헤시안 부정치 가능성).
   - **iLQR (Gauss-Newton DDP, Li & Todorov 2004)**: 동역학 2차 미분($\bar{\lambda}_{i+1}' \nabla^2 f_i$)을 생략하고 Gauss-Newton 헤시안만 사용 → 항상 반양정치이고 구현이 간단해 로보틱스에서 널리 쓰이나 **선형 수렴**. (원형 DDP는 상태 제약 처리가 어려워 장벽/증강 라그랑지안 변형이 필요.)

---

### 4.6 온라인 고속화 및 실시간 반복 (Real-Time Iteration, RTI, Section 8.9)
매 샘플링 시간 $\Delta t$마다 변하는 초기 상태 $x_k$에 대해 문제 $\mathbb{P}_N(x_k)$를 끝까지 풀지 않고, **문제가 변하는 동안 매 스텝 단 1회의 SQP 반복만 수행**하는 연속법(Continuation Method)이 **RTI** (Diehl et al., 2002)이다.

1. **2단계 분할 (Preparation Phase + Feedback Phase)**:
   - **준비 단계 ($\Delta t - \Delta t_{\mathrm{fb}}$)**: 새 측정치 $x_{k+1}$이 도착하기 **전에**, 이전 해 $w_k$ 주변에서 적분·선형화·민감도 계산·헤시안 구성·(필요 시 Condensing)까지 QP 행렬 전체를 미리 조립한다.
   - **피드백 단계 ($\Delta t_{\mathrm{fb}} \ll \Delta t$)**: $x_{k+1}$이 도착하는 즉시 초기값 임베딩(Initial-Value Embedding) $s_0 - x_{k+1} = 0$만 대입하고 미리 조립된 QP 1회(Eq. 8.60)를 풀어 첫 제어 입력 $u_0$를 즉시 인가한다.
2. **수렴 및 추적 오차 보장 (Eq. 8.59)**: 정확 헤시안 RTI는 활성 집합이 변하는 비미분점도 자연스럽게 뛰어넘으며 다음 이차 오차 한계를 만족한다.

$$\lvert z_{k+1} - z^*(x_{k+1}) \rvert = O\left( \left\lvert \begin{bmatrix} z_k - z^*(x_k) \\ x_{k+1} - x_k \end{bmatrix} \right\rvert^2 \right)$$

즉, 상태 변화 $\lvert x_{k+1} - x_k \rvert$가 크면 접선 예측기로 작용하고, 평형점 근방에서 상태 변화가 작아지면 이차 수렴으로 정확 최적해에 달라붙는다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 Direct Multiple Shooting이 불안정 비선형 시스템에서 Direct Single Shooting보다 훨씬 빠르게 수렴하는가?**
> - *생각해볼 점*: 두 문제는 동일한 이산화와 적분기를 쓰면 수학적으로 완전히 동치인 최적해를 갖는다(Section 8.5.2). 그런데 왜 뉴턴형 반복의 수렴 속도와 수렴 영역이 크게 다른가?
> - *핵심 힌트 및 해설*: Single Shooting에서는 초기 입력 $u_0$의 작은 변화가 불안정 동역학을 따라 $N$ 스텝 지수적으로 증폭되어 최종 상태 $x_N$이 극도로 비선형화된다(예: $x_2 = \exp(\exp(x_0))$처럼 비선형성이 합성·증폭됨). 반면 Multiple Shooting은 구간 경계 상태 $s_i$를 독립 변수로 "들어 올려(Lifting)" 각 구간에서 짧은 시간만 적분하므로 비선형성 증폭이 억제되고, 심지어 사용자가 알고 있는 합리적 상태 궤적(예: 목표 자세)으로 $s_i$를 초기화할 수 있어 뉴턴 수축률이 극적으로 향상된다.

> **고민 2. 역방향 자동미분(Reverse AD)은 왜 입력 차원 $m = 10^6$이어도 기울기 계산 비용이 함수 평가의 4배 이하인가?**
> - *생각해볼 점*: 유한차분(Finite Differences)이나 정방향 AD는 $m$에 비례해 $m+1$번 호출해야 하는데, 역방향 AD는 무엇을 희생(트레이드오프)하여 $O(1)$ 시간 복잡도를 얻는가?
> - *핵심 힌트 및 해설*: Eq. (8.15)의 상삼각 전치 시스템 $\left(-\frac{\partial G}{\partial x}\right)'\bar{x} = C'\bar{y}$를 역방향으로 풀면 출력 차원 $p=1$에 대해 단 1회의 역방향 스윕만으로 모든 입력 편미분 $\bar{u}_1, \dots, \bar{u}_m$이 동시에 나온다. 대신 **정방향 평가 시 계산된 모든 중간 변수 $x_1, \dots, x_n$을 메모리에 저장**해 두어야 하므로 시간 복잡도를 획기적으로 줄이는 대신 **메모리 사용량(Tape / Checkpointing)**을 희생한다.

> **고민 3. iLQR과 DDP의 수식적 차이는 정확히 어느 한 항이며, 언제 iLQR이 느려지는가?**
> - *생각해볼 점*: Section 8.8.6의 헤시안 블록 $\nabla^2_{(x_i, u_i)}[\ell_i + \bar{\lambda}_{i+1}' f_i]$에서 iLQR은 무엇을 버리는가?
> - *핵심 힌트 및 해설*: iLQR은 동역학의 2차 텐서 항 $\bar{\lambda}_{i+1}' \nabla^2 f_i(x_i, u_i)$를 버리고 비용함수의 Gauss-Newton 헤시안만 남긴다. 따라서 잔차(추종 오차)가 작거나 동역학 비선형성이 약할 때는 $\bar{\lambda}_{i+1}$이 작아 빠르게 수렴하지만, 큰 잔차(예: 강한 비선형 스윙업이나 큰 외란)나 큰 곡률을 갖는 동역학에서는 정확 헤시안과의 괴리 $\kappa_k$가 커져 선형 수렴 속도가 눈에 띄게 느려진다.

> **고민 4. RTI에서 Shift Initialization이 Receding Horizon 문제에서는 항상 유리하지 않고, Shrinking Horizon 문제에서는 완벽한 이유는?**
> - *생각해볼 점*: Section 8.9.2 마지막 부분에서 저자들이 경고하는 Shift의 함정은 무엇인가?
> - *핵심 힌트 및 해설*: Shrinking Horizon($\mathbb{P}_{N-k}$)에서는 벨만 최적성 원리에 의해 이전 최적해의 첫 원소를 버린 나머지가 다음 스텝의 **정확한 최적해(Recursive Optimality)**가 된다. 반면 Receding Horizon($\mathbb{P}_N$)에서는 구간 끝에 새 스텝을 하나 덧붙여야 하므로, 짧은 구간 $N$과 타이트한 종단 제약이 있는 시불변 문제에서는 시프트한 해가 다음 문제의 최적해에서 오히려 멀어져 RTI의 수축을 방해할 수 있다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **현대 로보틱스·자율주행 실시간 NMPC 생태계**: 본 챕터의 이론은 Moritz Diehl 연구그룹과 공동연구자들이 개발한 오픈소스 소프트웨어 스택으로 직결된다 — **CasADi** (AD + 심볼릭 그래프), **acados / ACADO** (Multiple Shooting + RTI + C 코드 생성), **BLASFEO / HPIPM** (하드웨어 최적화 Riccati & Partial Condensing), **qpOASES** (밀집 활성집합 QP), **IPOPT** (대규모 희소 IPM), **Crocoddyl / OCS2** (로봇 전신 제어용 DDP/iLQR/SLQ).
- **Ch. 2–6과의 통합**: Ch. 2의 안정성 조건(종단 비용·제약), Ch. 4의 MHE(초기 상태 $s_0$가 자유 변수인 동일 구조의 OCP), Ch. 6의 대역 KKT 구조가 Ch. 8에서 단일 실시간 수치 엔진으로 완성된다.

## 7. 핵심 정리 체크리스트
- [ ] 강성(Stiff) ODE에서 명시적 RK가 발산하는 이유와 Gauss-Legendre / Radau 콜로케이션의 A-안정성·차수($2s$)를 설명할 수 있다.
- [ ] 암묵함수 $G(x, u) = 0$ 관점에서 Forward AD와 Reverse AD의 선형 시스템(Eqs. 8.14–8.15)과 Cheap Gradient Result를 유도할 수 있다.
- [ ] Direct Single Shooting, Direct Multiple Shooting, Direct Collocation의 변수·제약 구조와 장단점을 비교할 수 있다.
- [ ] SQP(Exact / Gauss-Newton / BFGS)와 Nonlinear IPM(Log-Barrier)의 차이, 그리고 블록-대역 KKT에서 Riccati($O(N)$) vs Condensing($O(N^3)/O(N^2)$) vs DDP/iLQR의 관계를 설명할 수 있다.
- [ ] RTI의 Preparation Phase와 Feedback Phase 분할 원리 및 일반화 접선 예측기(Theorem 8.16, Eq. 8.59)를 설명할 수 있다.
