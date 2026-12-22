---
id: "book-mpc-ch01"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 1"
title: "Ch. 1 모델 예측 제어 입문 (Getting Started with MPC: LQR · KF · MHE · Zero-Offset Tracking)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "estimation"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["MPC", "LQR", "Dynamic Programming", "DARE", "Kalman Filter", "MHE", "Arrival Cost", "Offset-Free Control"]
summary: "선형 이산시간 모델 기반의 MPC 전체 아키텍처(LQR 후방 DP · KF/MHE 전방 DP · 적분 외란 모델 기반 무오차 추종)를 수식으로 통합 정립하는 입문 챕터."
relations: []
---

## 1. 챕터 핵심 요약
> 이 챕터는 **모델 예측 제어(MPC, Model Predictive Control)**를 구성하는 세 기둥 — (1) 미래 예측 최적화인 **레귤레이터(Regulator)**, (2) 과거 측정치 기반의 **상태추정기(State Estimator)**, (3) 정상상태 목표를 계산하는 **타깃 선택기(Target Selector)** — 을 가장 투명한 선형 이산시간(Linear Discrete-Time) 환경에서 통합 정식화합니다. 후방 동적 계획법(Backward DP)으로 리카티 방정식(Riccati Equation)과 무한 지평선 LQR 안정성을 유도하고, 전방 동적 계획법(Forward DP)으로 칼만 필터(Kalman Filter)와 최소제곱·이동 지평선 추정(MHE)의 수학적 동치성을 증명합니다. 마지막으로 적분 외란 모델(Integrating Disturbance Model)을 결합하여 모델 불일치와 미측정 외란 하에서도 정상상태 오차 없는 추종(Offset-Free Control)을 보장하는 조건($n_d = p$)을 규명하며, 이후 챕터의 비선형·제약·강인 MPC 이론의 토대를 마련합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MPC 전체 아키텍처: Target Selector, Regulator, Plant, State Estimator">
    <defs>
      <marker id="arrow-ch01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch01-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
    </defs>

    <!-- Setpoint Input -->
    <rect x="16" y="42" width="110" height="58" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="71" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">Setpoints</text>
    <text x="71" y="85" text-anchor="middle" font-size="11" fill="#475569">r_sp, y_sp, u_sp</text>

    <!-- Target Selector -->
    <rect x="164" y="34" width="175" height="74" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="251" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">Target Selector</text>
    <text x="251" y="75" text-anchor="middle" font-size="11" fill="#1e40af">Steady-State QP (Qs, Rs)</text>
    <text x="251" y="92" text-anchor="middle" font-size="10.5" fill="#3b82f6">Compensates d_hat_s</text>

    <!-- Regulator -->
    <rect x="385" y="34" width="215" height="74" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="492" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">Receding Horizon Regulator</text>
    <text x="492" y="75" text-anchor="middle" font-size="11" fill="#047857">min V_N(x_tilde, u_tilde) (Q, R)</text>
    <text x="492" y="92" text-anchor="middle" font-size="10.5" fill="#059669">u(k) = u_tilde^0(0) + u_s</text>

    <!-- Constraints badge -->
    <rect x="412" y="118" width="160" height="26" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>
    <text x="492" y="135" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">Constraints: Fx + Eu ≤ e</text>
    <line x1="492" y1="118" x2="492" y2="108" stroke="#d97706" stroke-width="1.5"/>

    <!-- Plant -->
    <rect x="658" y="34" width="175" height="74" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
    <text x="745" y="58" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Physical Plant</text>
    <text x="745" y="77" text-anchor="middle" font-size="11" fill="#334155">x^+ = Ax + Bu + Gw</text>
    <text x="745" y="94" text-anchor="middle" font-size="11" fill="#334155">y = Cx + v</text>

    <!-- Disturbances -->
    <text x="745" y="16" text-anchor="middle" font-size="11" font-weight="600" fill="#dc2626">Disturbances (w, v)</text>
    <line x1="745" y1="20" x2="745" y2="32" stroke="#dc2626" stroke-width="1.8" marker-end="url(#arrow-ch01-red)"/>

    <!-- State & Disturbance Estimator -->
    <rect x="330" y="198" width="335" height="82" rx="10" fill="#faf5ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="497" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#5b21b6">Augmented State Estimator (KF / MHE)</text>
    <text x="497" y="240" text-anchor="middle" font-size="11" fill="#6d28d9">[x_hat; d_hat]^+ = [A Bd; 0 I][x_hat; d_hat] + [B; 0]u + L(y - y_hat)</text>
    <text x="497" y="259" text-anchor="middle" font-size="10.5" fill="#7c3aed">Forward DP / Arrival Cost V_k^-(x)  |  n_d = p for Zero Offset</text>

    <!-- Arrows -->
    <line x1="126" y1="71" x2="162" y2="71" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <line x1="339" y1="71" x2="383" y2="71" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <text x="361" y="63" text-anchor="middle" font-size="11" font-weight="600" fill="#1e293b">x_s, u_s</text>

    <line x1="600" y1="71" x2="656" y2="71" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <text x="628" y="63" text-anchor="middle" font-size="11" font-weight="600" fill="#1e293b">u(k)</text>

    <!-- u(k) tap to Estimator -->
    <circle cx="628" cy="71" r="3" fill="#334155"/>
    <polyline points="628,71 628,196" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-ch01)"/>

    <!-- y(k) feedback to Estimator -->
    <polyline points="833,71 856,71 856,239 667,239" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <text x="844" y="160" text-anchor="middle" font-size="11" font-weight="600" fill="#1e293b">y(k)</text>

    <!-- d_hat feedback to Target Selector -->
    <polyline points="330,248 251,248 251,110" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <text x="233" y="182" text-anchor="middle" font-size="11" font-weight="600" fill="#5b21b6">d_hat(k)</text>

    <!-- x_hat feedback to Regulator -->
    <polyline points="330,224 362,224 362,92 383,92" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-ch01)"/>
    <text x="345" y="162" text-anchor="middle" font-size="11" font-weight="600" fill="#5b21b6">x_hat(k)</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 1 MPC 3단 통합 구조 (Rawlings et al., Fig. 1.6): 타깃 선택기(Target Selector), 이동 지평선 레귤레이터(Regulator), 확장 상태·외란 추정기(KF/MHE)의 피드백 폐루프</p>
</div>

## 3. 개념적 동기 및 물리적 직관
- **왜 MPC인가?**: 고전 주파수 영역 제어(전달함수 $y(s) = G(s)u(s)$, PID)는 다변수(MIMO) 결합 시스템과 물리적 제약조건(구동기 포화, 안전 상태 경계, 입력 변화율 제한)을 체계적으로 다루기 어렵습니다. MPC는 **동적 모델로 미래 궤적을 예측**하고, 매 샘플링 시점마다 제약조건 하에서 비용함수를 **온라인 최적화**한 뒤 첫 번째 제어 입력만 적용(Receding Horizon)함으로써 피드백과 최적 제어를 결합합니다.
- **제어와 추정의 쌍대성(Duality)**: 레귤레이터는 현재 상태 $x(0)$에서 미래 입력 시퀀스를 결정하는 **후방 DP(Backward DP)** 문제이고, 상태추정기는 과거 측정 시퀀스 $y(0), \dots, y(T)$로부터 현재 상태 $x(T)$를 복원하는 **전방 DP(Forward DP)** 문제입니다.

### 주요 기호 및 공간 정의 요약표

| 기호 | 차원 / 공간 | 의미 및 물리적 해석 |
| :--- | :--- | :--- |
| $x(k), x^+$ | $\mathbb{R}^n$ | 현재 시각 $k$의 상태 벡터 및 다음 샘플 시각 $k+1$의 상태 |
| $u(k), y(k)$ | $\mathbb{R}^m, \mathbb{R}^p$ | 조작 입력(Manipulated Variable) 및 측정 출력(Measurement) |
| $r = Hy$ | $\mathbb{R}^{n_c}$ | 제어 변수(Controlled Variable), 출력의 선형 결합 ($n_c \le \min(m, p)$) |
| $w(k), v(k)$ | $\mathbb{R}^g, \mathbb{R}^p$ | 공정 외란(Process Noise) 및 측정 잡음(Measurement Noise) |
| $Q, R, P_f$ | $\mathbb{R}^{n \times n}, \mathbb{R}^{m \times m}, \mathbb{R}^{n \times n}$ | 레귤레이터 상태·입력·종단 가중행렬 ($Q, P_f \succeq 0, R \succ 0$) |
| $\Pi(k), K(k)$ | $\mathbb{R}^{n \times n}, \mathbb{R}^{m \times n}$ | 후방 리카티 비용 행렬(Cost-to-Go) 및 최적 상태 피드백 이득 |
| $P^-(k), P(k), L(k)$ | $\mathbb{R}^{n \times n}, \mathbb{R}^{n \times n}, \mathbb{R}^{n \times p}$ | 측정 전/후 상태 공분산 행렬 및 칼만 필터 이득 |
| $d \in \mathbb{R}^{n_d}$ | $\mathbb{R}^{n_d}$ | 무오차 추종을 위해 증강된 적분 외란 상태 ($d^+ = d + w_d$) |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 이산시간 상태공간 모델, 제약조건 증강 및 소프트 제약
연속시간 선형 시불변(LTI) 모델 $\dot{x} = A_c x + B_c u$의 해석해는 행렬 지수(Matrix Exponential)를 통한 컨볼루션 적분으로 주어집니다.

$$x(t) = e^{A_c t} x_0 + \int_0^t e^{A_c(t-\tau)} B_c u(\tau) \, d\tau$$

샘플링 주기 $\Delta$로 이산화하면 이산시간 상태공간 모델(Eq. 1.3)과 그 컨볼루션 합 해(Eq. 1.4)를 얻습니다.

$$x^+ = A x + B u, \quad y = C x + D u$$

$$x(k) = A^k x_0 + \sum_{j=0}^{k-1} A^{k-j-1} B u(j)$$

**입력 변화율 제약(Rate-of-Change Constraint)의 상태 증강**:
구동기 변화율 제한 $-\Delta u_{\max} \le u(k) - u(k-1) \le \Delta u_{\max}$를 표준 상태공간 형식으로 유지하려면 직전 입력 $u(k-1)$을 상태로 증강합니다.

$$\tilde{x}(k) = \begin{bmatrix} x(k) \\ u(k-1) \end{bmatrix}, \quad \tilde{x}^+ = \begin{bmatrix} A & 0 \\ 0 & 0 \end{bmatrix} \tilde{x} + \begin{bmatrix} B \\ I \end{bmatrix} u, \quad F\tilde{x}(k) + Eu(k) \le e$$

**하드(Hard) 입력 제약 vs. 소프트(Soft) 상태 제약**:
입력 제약 $Eu(k) \le e$는 물리적 구동기 한계이므로 하드 제약으로 두어야 하지만, 상태/출력 제약 $Fx(k) \le f$는 예기치 못한 외란 시 최적화 비실현성(Infeasibility)을 유발할 수 있습니다. 이를 방지하기 위해 슬랙 변수(Slack Variable) $\varepsilon(k) \ge 0$을 도입하여 제약을 완화하고 비용함수에 큰 패널티를 부과합니다.

$$Fx(k) \le f + \varepsilon(k), \quad \varepsilon(k) \ge 0, \quad \tilde{u}(k) = \begin{bmatrix} u(k) \\ \varepsilon(k) \end{bmatrix}$$

- **물리적 의미**: 슬랙 변수 $\varepsilon$을 증강 입력으로 편입하면, 외란이 상태를 경계 밖으로 밀어내더라도 최적화 문제는 항상 해(Feasible Solution)를 가지며, 패널티를 통해 위반량을 최소화하면서 안전 영역으로 복귀합니다.

---

### 4.2 유한 지평선 LQ 제어와 후방 동적 계획법 (Backward DP)
상태가 완전 측정($C = I$)되는 무제약 선형 시스템 $x^+ = Ax + Bu$에 대해 $N$스텝 이차 비용함수(Quadratic Objective)를 최소화하는 문제를 고려합니다.

$$V(x(0), \mathbf{u}) = \sum_{k=0}^{N-1} \ell(x(k), u(k)) + \ell_N(x(N))$$

$$\ell(x, u) = \frac{1}{2}\left(x^\top Q x + u^\top R u\right), \quad \ell_N(x) = \frac{1}{2} x^\top P_f x$$

**보조 도구 — 두 이차함수의 합 (Example 1.1)**:
$V_1(x) = \frac{1}{2}(x - a)^\top A(x - a)$와 $V_2(x) = \frac{1}{2}(Cx - b)^\top B(Cx - b)$ ($A, B \succ 0$)의 합을 전개해 계수를 비교하면 다음의 완성된 이차 형식(Eq. 1.8)을 얻습니다.

$$V(x) = V_1(x) + V_2(x) = \frac{1}{2}\left((x - v)^\top H (x - v) + d\right)$$

$$H = A + C^\top B C, \quad v = H^{-1}(Aa + C^\top B b), \quad d = a^\top A a + b^\top B b - v^\top H v$$

**단계별 후방 DP 유도**:
$x(0)$가 주어졌으므로 마지막 단계 $k = N-1$부터 역순으로 최적화합니다.

1. **마지막 단계 ($k = N-1$)**: $x(N) = Ax(N-1) + Bu(N-1)$을 대입하고 Example 1.1을 $u(N-1)$에 대해 적용합니다.

$$\ell(x(N-1), u(N-1)) + \ell_N(x(N)) = \frac{1}{2}\left( \Vert x(N-1) \Vert_Q^2 + \Vert u(N-1) \Vert_R^2 + \Vert Ax(N-1) + Bu(N-1) \Vert_{P_f}^2 \right)$$

여기서 $H = R + B^\top P_f B$이므로 $u(N-1)$에 대한 최소값은 즉시 다음 선형 피드백과 이차 비용함수로 결정됩니다.

$$u_{N-1}^0(x) = K(N-1) x, \quad K(N-1) = -(B^\top P_f B + R)^{-1} B^\top P_f A$$

$$V_{N-1}^0(x) = \frac{1}{2} x^\top \Pi(N-1) x, \quad \Pi(N-1) = Q + A^\top P_f A - A^\top P_f B (B^\top P_f B + R)^{-1} B^\top P_f A$$

2. **귀납적 일반화 — 후방 리카티 반복 (Backward Riccati Iteration, Eq. 1.10–1.14)**:
$k = N-2$ 단계는 $\ell(x(N-2), u(N-2)) + V_{N-1}^0(x(N-1))$의 최소화이며, $P_f$가 $\Pi(N-1)$로 치환된 완전히 동일한 구조입니다. 따라서 $k = N, N-1, \dots, 1$에 대해 다음 반복식이 성립합니다.

$$\Pi(N) = P_f$$

$$\Pi(k-1) = Q + A^\top \Pi(k) A - A^\top \Pi(k) B \left(B^\top \Pi(k) B + R\right)^{-1} B^\top \Pi(k) A$$

$$K(k) = -\left(B^\top \Pi(k+1) B + R\right)^{-1} B^\top \Pi(k+1) A, \quad V_k^0(x) = \frac{1}{2} x^\top \Pi(k) x$$

- **특수 경우 확인**: $R \to \infty$ (제어 비용 무한대)이면 $K(k) \to 0$이 되어 개루프(Open-Loop)가 되고, $\Pi(k-1) = Q + A^\top \Pi(k) A$ (이산 Lyapunov 방정식)로 환원됩니다.

---

### 4.3 무한 지평선 LQR, 제어가능성(Controllability) 및 안정성 보장
**유한 지평선 최적 제어의 함정 (Kalman, 1960)**:
$Q \succ 0, R \succ 0$을 골랐더라도 유한 지평선 $N$의 첫 이득 $u(k) = K_N(0) x(k)$를 이동 지평선으로 적용하면 **안정성이 보장되지 않습니다**. 예를 들어 불안정 영점($z = 3/2$)을 갖는 비최소 위상 시스템

$$A = \begin{bmatrix} 4/3 & -2/3 \\ 1 & 0 \end{bmatrix}, \quad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad C = \begin{bmatrix} -2/3 & 1 \end{bmatrix}$$

에 $Q = C^\top C + 0.001 I, R = 0.001, P_f = Q$를 적용하면:
- $N = 5$: $\operatorname{eig}(A + BK_5(0)) = \{1.307, -0.001\}$ → **폐루프 불안정!**
- $N = 7$: $\operatorname{eig}(A + BK_7(0)) = \{0.989, -0.001\}$ → 안정화 시작
- $N = \infty$: $\operatorname{eig}(A + BK_\infty(0)) = \{0.664, -0.001\}$ → 충분한 안정 여유 확보

**제어가능성(Controllability)과 Hautus 보조정리 (Lemma 1.2)**:
임의의 상태 $x$를 유한 시간 내에 임의의 $z$로 이동시킬 수 있으려면 Cayley-Hamilton 정리에 의해 $n$스텝 제어가능성 행렬 $\mathcal{C} = \begin{bmatrix} B & AB & \cdots & A^{n-1}B \end{bmatrix}$의 계수(Rank)가 $n$이어야 합니다. 이는 Hautus 조건과 동치입니다.

$$\operatorname{rank} \begin{bmatrix} \lambda I - A & B \end{bmatrix} = n, \quad \forall \lambda \in \operatorname{eig}(A)$$

**무한 지평선 LQR 수렴 증명 (Lemma 1.3) 및 DARE (Eq. 1.18)**:
$(A, B)$가 제어가능하고 $Q, R \succ 0$일 때, 무한 지평선 비용함수 $V(x, \mathbf{u}) = \frac{1}{2} \sum_{k=0}^{\infty} (x(k)^\top Q x(k) + u(k)^\top R u(k))$의 최적해 $V^0(x)$는 다음 3단계로 폐루프 수렴을 보장합니다.

1. **상계 존재(Upper Bound)**: 제어가능성에 의해 $n$스텝 안에 $x(n)=0$으로 보낸 뒤 $u(k)=0 \; (k \ge n)$을 가하는 실현 가능 입력열이 존재하므로, 모든 $x(0)$에 대해 $V^0(x(0)) < \infty$입니다.
2. **단조 감소(Monotonicity)**: 벨만 최적성 원리에 따라 폐루프 궤적을 따라 비용은 정확히 단계 비용만큼 감소합니다.

$$V^0(x(k+1)) = V^0(x(k)) - \frac{1}{2}\left(x(k)^\top Q x(k) + u(k)^\top R u(k)\right)$$

3. **수렴 결론**: 수열 $\{V^0(x(k))\}$는 단조 비증가하며 $0$으로 하계가 있으므로 수렴하고, 따라서 $x(k)^\top Q x(k) + u(k)^\top R u(k) \to 0$이 됩니다. $Q, R \succ 0$이므로 $x(k) \to 0, u(k) \to 0$입니다. 이때 정상상태 리카티 행렬 $\Pi \succ 0$은 **이산 대수 리카티 방정식(DARE, Discrete Algebraic Riccati Equation)**을 만족합니다.

$$\Pi = Q + A^\top \Pi A - A^\top \Pi B \left(B^\top \Pi B + R\right)^{-1} B^\top \Pi A, \quad K = -\left(B^\top \Pi B + R\right)^{-1} B^\top \Pi A$$

> **조건 완화**: $(A, B)$ 제어가능성은 **안정화가능성(Stabilizability)**으로 ($\lvert \lambda \rvert \ge 1$인 고유값에 대해서만 Hautus 조건 성립), $Q \succ 0$은 $Q \succeq 0$ 및 **$(A, Q^{1/2})$ 검출가능성(Detectability)**으로 완화할 수 있습니다.

---

### 4.4 최적 상태추정: 확률적 칼만 필터 vs. 결정론적 최소제곱과 전방 DP
확률적 선형 모델 $x^+ = Ax + w$, $y = Cx + v$ ($x(0) \sim \mathcal{N}(\bar{x}(0), P^-(0))$, $w \sim \mathcal{N}(0, Q)$, $v \sim \mathcal{N}(0, R)$, 상호 독립)에 대해 두 가지 관점이 **정확히 동일한 재귀식**으로 귀결됨을 보입니다.

**관점 A — 조건부 가우시안 밀도 최대화 (Kalman Filter, Sec. 1.4.2)**:
시각 $k$에서 과거 측정치 $\mathbf{y}(k-1)$이 주어졌을 때 사전 분포가 $p(x(k) \mid \mathbf{y}(k-1)) = \mathcal{N}(\hat{x}^-(k), P^-(k))$라 하자.
1. **측정 업데이트(Measurement Update)**: $\begin{bmatrix} x(k) \\ y(k) \end{bmatrix} = \begin{bmatrix} I & 0 \\ C & I \end{bmatrix} \begin{bmatrix} x(k) \\ v(k) \end{bmatrix}$의 결합 정규분포에 조건부 정규분포 공식(Eq. 1.25)을 적용합니다.

$$L(k) = P^-(k) C^\top \left(C P^-(k) C^\top + R\right)^{-1}$$

$$\hat{x}(k) = \hat{x}^-(k) + L(k)\left(y(k) - C\hat{x}^-(k)\right)$$

$$P(k) = P^-(k) - P^-(k) C^\top \left(C P^-(k) C^\top + R\right)^{-1} C P^-(k)$$

2. **시간 예측(Time Forecast)**: $x(k+1) = A x(k) + w(k)$에 선형 변환 공식(Eq. 1.24)을 적용합니다.

$$\hat{x}^-(k+1) = A \hat{x}(k), \quad P^-(k+1) = A P(k) A^\top + Q$$

**관점 B — 결정론적 최소제곱과 전방 DP (Forward DP & Arrival Cost, Eq. 1.26–1.31)**:
전체 궤적 $\mathbf{x}(T) = (x(0), \dots, x(T))$에 대해 다음 가중 최소제곱 비용함수를 최소화합니다.

$$V_T(\mathbf{x}(T)) = \frac{1}{2}\left( \Vert x(0) - \bar{x}(0) \Vert_{(P^-(0))^{-1}}^2 + \sum_{k=0}^{T-1} \Vert x(k+1) - Ax(k) \Vert_{Q^{-1}}^2 + \sum_{k=0}^{T} \Vert y(k) - Cx(k) \Vert_{R^{-1}}^2 \right)$$

전방 DP로 $x(0)$부터 순차적으로 소거합니다. Example 1.1(c)의 역행렬 보조정리(Matrix Inversion Lemma) 형태를 적용하면:
1. $x(0)$에 대한 사전항과 $y(0)$ 측정항의 합은 $V_0(x(0)) = \frac{1}{2} \Vert x(0) - \hat{x}(0) \Vert_{P(0)^{-1}}^2$ (상수항 제외)로 합쳐집니다.
2. 여기에 전이항 $\frac{1}{2}\Vert x(1) - Ax(0) \Vert_{Q^{-1}}^2$을 더해 $x(0)$에 대해 최소화하면 **도착 비용(Arrival Cost)** $V_1^-(x(1))$을 얻습니다.

$$V_k^-(x(k)) := \min_{x(0), \dots, x(k-1)} \left[ \text{과거 } 0 \sim k-1 \text{ 단계의 총 비용} \right] = \frac{1}{2} \Vert x(k) - \hat{x}^-(k) \Vert_{(P^-(k))^{-1}}^2$$

이 도착 비용은 정확히 조건부 확률 밀도의 음의 로그와 대응합니다(Eq. 1.31).

$$p(x(k) \mid \mathbf{y}(k-1)) = \frac{1}{(2\pi)^{n/2} (\det P^-(k))^{1/2}} \exp\left(-V_k^-(x(k))\right)$$

---

### 4.5 이동 지평선 추정(MHE)과 추정기 수렴성
비선형 모델이나 상태 제약($x \ge 0$ 등)이 추가되면 전방 DP의 닫힌 해가 존재하지 않으며, 전체 정보 추정(FIE)은 $T \to \infty$에 따라 최적화 변수 크기가 무한히 커집니다. **이동 지평선 추정(MHE, Moving Horizon Estimation)**은 최근 $N$개 측정창 $\mathbf{y}_N(T) = (y(T-N), \dots, y(T))$만을 최적화하되, 윈도우 이전의 과거 정보를 **사전 가중치(Prior Weighting)** $\Gamma_{T-N}(x(T-N))$로 요약합니다(Eq. 1.32–1.34).

$$\hat{V}_T(\mathbf{x}_N(T)) = \Gamma_{T-N}(x(T-N)) + \frac{1}{2}\sum_{k=T-N}^{T-1} \Vert x(k+1) - Ax(k) \Vert_{Q^{-1}}^2 + \frac{1}{2}\sum_{k=T-N}^{T} \Vert y(k) - Cx(k) \Vert_{R^{-1}}^2$$

- **선형 가우시안 특수 경우**: $\Gamma_{T-N}(x) = V_{T-N}^-(x)$ (정확한 도착 비용)으로 설정하면 MHE는 전체 정보 최소제곱 및 칼만 필터와 **완벽히 동치**입니다. 반면 $\Gamma_{T-N} \equiv 0$으로 두는 것은 사전 분포의 분산을 무한대로 두어 과거 데이터를 완전히 버리는 것과 같습니다.

**관측가능성(Observability)과 추정기 수렴 (Lemma 1.4–1.6)**:
$(A, C)$의 관측가능성 행렬 $\mathcal{O} = \begin{bmatrix} C^\top & (CA)^\top & \cdots & (CA^{n-1})^\top \end{bmatrix}^\top$가 열 완전 계수($\operatorname{rank}(\mathcal{O}) = n$, 즉 모든 $\lambda \in \operatorname{eig}(A)$에 대해 $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = n$)를 만족하고 잡음이 없을 때:
1. **최적 비용 수렴 (Lemma 1.5)**: $T$시점의 최적 추정열을 $T-1$시점의 후보해로 쓰면 $V_{T-1}^0 \le V_T^0$ (단조 비감소)이고, 참 궤적을 대입하면 초기 오차 비용 $\frac{1}{2}\Vert x(0) - \bar{x}(0) \Vert_{(P^-(0))^{-1}}^2$으로 상계가 존재하므로 $V_T^0$는 수렴합니다.
2. **추정 오차 수렴 (Lemma 1.6)**: 비용 증가분이 $0$으로 수렴하므로 $n$스텝 구간의 추정 외란 $\hat{w}_T(j) \to 0$ 및 출력 잔차 $y(T+j) - C\hat{x}(T+j \mid T+n-1) \to 0$이 됩니다. 관측가능성 방정식에 대입하면 $\mathcal{O}(x(T) - \hat{x}(T \mid T+n-1)) \to 0$이 되고, $\mathcal{O}$가 열 독립이므로 $\hat{x}(T \mid T) \to x(T)$가 증명됩니다.

---

### 4.6 설정치 추종, 적분 외란 모델 및 무오차 제어 (Offset-Free MPC)
원점이 아닌 목표 설정치(Setpoint) $r_{\text{sp}} = H y_{\text{sp}}$를 추종하기 위해 편차 변수(Deviation Variables) $\tilde{x} = x - x_s, \; \tilde{u} = u - u_s$를 도입합니다. 정상상태 $(x_s, u_s)$가 모델 방정식 $(I - A)x_s - Bu_s = 0$을 만족하면 편차 변수도 동일한 동역학 $\tilde{x}^+ = A\tilde{x} + B\tilde{u}$를 따릅니다.

**적분 외란 모델 증강 (Internal Model Principle, Eq. 1.42–1.43)**:
모델 오차나 미측정 상수 외란 하에서도 정상상태 오차(Offset)를 제거하려면, 랜덤 워크 형태의 적분 외란 $d^+ = d + w_d$ ($d \in \mathbb{R}^{n_d}$)를 상태에 증강합니다.

$$\begin{bmatrix} x \\ d \end{bmatrix}^+ = \begin{bmatrix} A & B_d \\ 0 & I \end{bmatrix} \begin{bmatrix} x \\ d \end{bmatrix} + \begin{bmatrix} B \\ 0 \end{bmatrix} u + w, \quad y = \begin{bmatrix} C & C_d \end{bmatrix} \begin{bmatrix} x \\ d \end{bmatrix} + v$$

**증강 시스템의 검출가능성 조건 (Lemma 1.8 & Corollary 1.9)**:
$(A, C)$가 검출가능할 때, 증강 시스템이 검출가능하기 위한 필요충분조건은 고유값 $\lambda = 1$에서의 Hautus 조건입니다.

$$\operatorname{rank} \begin{bmatrix} I - A & -B_d \\ C & C_d \end{bmatrix} = n + n_d$$

이 행렬의 행 수는 $n + p$이므로 검출가능성을 만족하는 최대 외란 차원은 **$n_d \le p$** (측정 출력 개수 이하)입니다.

**정상상태 타깃 선택기 (Steady-State Target Selector, Eq. 1.45)**:
매 샘플 시각 추정된 외란 $\hat{d}_s = \hat{d}(k)$를 반영하여 다음 이차 계획법(QP)을 풀어 $(x_s, u_s)$를 갱신합니다.

$$\min_{x_s, u_s} \frac{1}{2} \left( \Vert u_s - u_{\text{sp}} \Vert_{R_s}^2 + \Vert C x_s + C_d \hat{d}_s - y_{\text{sp}} \Vert_{Q_s}^2 \right)$$

$$\text{s.t.} \quad \begin{bmatrix} I - A & -B \\ HC & 0 \end{bmatrix} \begin{bmatrix} x_s \\ u_s \end{bmatrix} = \begin{bmatrix} B_d \hat{d}_s \\ r_{\text{sp}} - H C_d \hat{d}_s \end{bmatrix}, \quad E u_s \le e, \quad FC x_s \le f - FC_d \hat{d}_s$$

**무오차 제어 정리 (Lemma 1.10, Pannocchia & Rawlings 2003)**:
적분 외란의 개수를 **측정치 개수와 같게 ($n_d = p$)** 선택하고 검출가능성 조건을 만족시킬 때, 폐루프 시스템이 안정적으로 정상상태에 도달하고 제약조건이 비활성이라면(모델 불일치 여부와 무관하게) 제어 변수의 정상상태 오차는 정확히 $0$이 됩니다($H y_s = r_{\text{sp}}$).

- **핵심 메커니즘**: 추정기의 외란 업데이트 식은 $\hat{d}^+ = \hat{d} + L_d (y - C\hat{x} - C_d\hat{d})$입니다. 정상상태에서 $\hat{d}^+ = \hat{d}$가 되려면 출력 예측 오차 $(y_s - C\hat{x}_s - C_d\hat{d}_s)$가 행렬 $L_d \in \mathbb{R}^{n_d \times p}$의 영공간(Nullspace)에 놓여야 합니다. 만약 $n_d = n_c < p$로 설정하면 $L_d$가 비자명 영공간을 가져 출력 예측 오차가 $0$이 아닌 채로 수렴할 수 있으며, 이로 인해 오프셋이 남게 됩니다(Example 1.11의 화학 반응기에서 $n_d=2$일 때 오프셋 발생, $n_d=3=p$일 때 완전 제거). 반대로 $n_d = p$이면 $L_d$가 정방 가역행렬이 되어 영공간이 $\{0\}$뿐이므로 $y_s = C\hat{x}_s + C_d\hat{d}_s$가 강제되고, 타깃 선택기 제약 $H(C\hat{x}_s + C_d\hat{d}_s) = r_{\text{sp}}$에 의해 $H y_s = r_{\text{sp}}$가 보장됩니다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)
> **고민 1. 왜 $Q \succ 0, R \succ 0$인 유한 지평선 LQ 최적 제어가 폐루프를 불안정하게 만들 수 있는가?**
> - *생각해볼 점*: 매 스텝마다 양의 정부호 비용을 최소화하는데도 상태가 발산하는 물리적 이유는 무엇인가?
> - *핵심 힌트 및 해설*: 유한 지평선 $N$은 시각 $N$ 이후의 미래($k > N$)를 전혀 고려하지 않습니다(근시안적 최적화). 비최소 위상 시스템(불안정 영점)에서 $R$이 매우 작고 $Q \approx C^\top C$이면, 제어기는 처음 $N$스텝 동안 출력 $y$를 $0$으로 누르기 위해 불안정 영점을 역전(Invert)하는 큰 내부 상태 성장을 허용합니다. 시각 $N$ 이후의 폭발을 종단 비용 $P_f$가 막아주지 못하므로, 매 스텝 첫 입력만 반복 적용하면 내부 상태가 지수적으로 발산합니다. Chapter 2에서는 이를 해결하기 위해 종단 비용 $V_f$와 종단 영역 $\mathbb{X}_f$를 도입합니다.

> **고민 2. 칼만 필터의 측정 업데이트 공분산 $P(k) = P^-(k) - P^-(k)C^\top(CP^-(k)C^\top + R)^{-1}CP^-(k)$에서 $R \to 0$과 $R \to \infty$ 극한은 어떻게 되는가?**
> - *생각해볼 점*: 센서가 완벽할 때($R \to 0$)와 완전히 쓸모없을 때($R \to \infty$) 칼만 이득 $L(k)$와 사후 공분산 $P(k)$는 직관과 일치하는가?
> - *핵심 힌트 및 해설*: $R \to \infty$이면 $L(k) \to 0, \; P(k) \to P^-(k)$가 되어 측정을 완전히 무시하고 모델 예측 $\hat{x}^-(k)$만 신뢰합니다. 반대로 $C$가 가역이고 $R \to 0$이면 $L(k) \to C^{-1}$, $\hat{x}(k) \to C^{-1}y(k)$, $P(k) \to 0$이 되어 사전 예측을 무시하고 센서 측정치로 상태를 즉각 결정합니다.

> **고민 3. 왜 무오차 추종(Offset-Free Control)을 위해 제어 변수 개수($n_c$)가 아니라 측정치 개수($p$)만큼의 적분 외란($n_d = p$)이 필요한가?**
> - *생각해볼 점*: 측정치가 3개($c, T, h$)이고 설정치를 맞추고 싶은 제어 변수는 2개($c, h$)일 때, 2개의 출력 적분 외란만 넣으면 안 되는 이유는 무엇인가?
> - *핵심 힌트 및 해설*: 증강 칼만 필터의 정상상태 조건은 $L_d(y_s - \hat{y}_s) = 0$입니다. $L_d \in \mathbb{R}^{n_d \times p}$이므로 $n_d < p$이면 $\mathcal{N}(L_d) \neq \{0\}$이 되어, 측정되지 않은 세 번째 출력($T$)의 모델 오차가 $L_d$를 통해 $c, h$의 추정치로 전파되면서도 $L_d(y_s - \hat{y}_s) = 0$을 만족하는 비영 오차 평형점에 머물 수 있습니다. 또한 Example 1.11(b)처럼 플랜트 자체에 적분기($h$ 탱크 수위)가 이미 존재할 때는 출력 외란 $C_d = I$를 넣으면 $\lambda=1$에서 계수 결손(Rank Deficiency)이 발생하므로, 입력 외란($B_d$)과 출력 외란($C_d$)을 적절히 조합해 검출가능성 조건 $\operatorname{rank}\begin{bmatrix} I-A & -B_d \\ C & C_d \end{bmatrix} = n+p$를 만족시켜야 합니다.

> **고민 4. 전방 DP로 유도한 최소제곱 추정기에서 왜 $P^-(k)$가 DARE의 쌍대(Dual) 형태를 띠는가?**
> - *생각해볼 점*: 레귤레이터의 $\Pi(k)$ 방정식과 추정기의 $P^-(k)$ 방정식에서 $(A, B, Q, R)$과 $(A^\top, C^\top, Q_{\text{est}}, R_{\text{est}})$를 대응시켜 보라.
> - *핵심 힌트 및 해설*: 레귤레이터의 $\Pi(k-1) = Q + A^\top \Pi(k) A - A^\top \Pi(k) B (B^\top \Pi(k) B + R)^{-1} B^\top \Pi(k) A$와 추정기의 $P^-(k+1) = Q_{\text{est}} + A P^-(k) A^\top - A P^-(k) C^\top (C P^-(k) C^\top + R_{\text{est}})^{-1} C P^-(k) A^\top$은 $A \leftrightarrow A^\top$, $B \leftrightarrow C^\top$, 시간 역전($k-1 \leftrightarrow k+1$)에 대해 완벽히 대칭입니다. 이 쌍대성 때문에 제어가능성/안정화가능성은 관측가능성/검출가능성과 정확히 1:1 대응합니다(Chapter 4에서 심화 증명).

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 2 (MPC 레귤레이션과 안정성)**: Ch. 1의 무제약 선형 LQR 수렴 증명(Lemma 1.3)을 제약조건과 비선형 동역학으로 일반화하여, 종단 비용 $V_f$와 종단 불변 집합 $\mathbb{X}_f$를 통한 Lyapunov 안정성 이론으로 확장합니다.
- **Ch. 3 (강인 및 확률적 MPC)**: Ch. 1에서는 외란을 확률 잡음으로만 추정했으나, Ch. 3에서는 유계 외란($w \in \mathbb{W}$) 하에서 제약조건 위반을 원천 차단하는 Min-Max MPC와 Tube MPC를 다룹니다.
- **Ch. 4 (상태추정과 MHE)**: Ch. 1.4.4에서 도입한 MHE의 사전 가중치 $\Gamma_{T-N}$를 비선형·제약 시스템에서 어떻게 근사(Arrival Cost Approximation)하고, i-IOSS(Incremental Input/Output-to-State Stability)를 통해 강인 안정성을 증명하는지 전개합니다.
- **로보틱스 응용**: 매니퓰레이터·사족보행 로봇의 전신 제어(Whole-Body MPC)에서는 입력 변화율 증강과 소프트 상태 제약(슬랙 변수)이 실시간 QP 실현성을 지키는 표준 기법으로 쓰이며, 외란 관측기(Disturbance Observer) 기반 무오차 추종은 적분 외란 모델의 직접적 응용입니다.

## 7. 핵심 정리 체크리스트
- [ ] 이산시간 LTI 시스템에서 입력 변화율 제약을 상태 증강으로 표현하고, 소프트 상태 제약(슬랙 변수 $\varepsilon$)이 왜 비실현성을 방지하는지 설명할 수 있다.
- [ ] Example 1.1의 이차함수 합 공식을 이용해 후방 DP로부터 리카티 반복식(1.10)–(1.14)을 직접 유도할 수 있다.
- [ ] 유한 지평선 LQ 제어가 불안정해질 수 있는 이유와, 무한 지평선 LQR이 제어가능성 및 $Q, R \succ 0$ 하에서 수렴하는 3단계 증명(상계·단조감소·수렴)을 서술할 수 있다.
- [ ] 전방 DP로 유도한 최소제곱 추정기의 도착 비용 $V_k^-(x)$가 칼만 필터의 조건부 정규분포와 수학적으로 동치임을 보일 수 있다.
- [ ] 적분 외란 모델의 검출가능성 조건($\operatorname{rank}\begin{bmatrix} I-A & -B_d \\ C & C_d \end{bmatrix} = n+n_d$)과 무오차 추종을 위해 $n_d = p$가 필요한 이유를 $L_d$의 영공간 관점에서 설명할 수 있다.
