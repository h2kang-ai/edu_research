---
id: "book-mpc-ch03"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 3"
title: "Ch. 3 강인 및 확률적 MPC (Robust & Stochastic MPC: Nominal Robustness · Min-Max · Tube MPC)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "control-nonlinear", "control-safety"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation", "safety"]
keywords: ["Robust MPC", "Inherent Robustness", "RGAS", "Min-Max MPC", "Tube MPC", "Pontryagin Difference", "mRPI", "Stochastic MPC", "Chance Constraints", "Scenario Optimization"]
summary: "유계·확률 외란 하에서 명목 MPC의 고유 강인성 한계(불연속성)를 규명하고, Min-Max 피드백 정책에서 실용적 선형·비선형 Tube MPC 및 시나리오 기반 확률적 MPC로 발전하는 강인 제어 이론을 체계화한 챕터."
relations:
  - target: "book-mpc-ch02"
    type: "extends"
    label: "명목 안정성 → 강인·튜브 MPC"
---

## 1. 챕터 핵심 요약
> 이 챕터는 가법 외란(Additive Disturbance)이 존재하는 불확실 시스템 $x^+ = f(x, u, w)$에서 **제약조건 만족과 강인 안정성(Robust Stability)을 어떻게 보장할 것인가**를 다룹니다. 먼저 불확실성 하에서는 개루프 입력열과 피드백 정책이 근본적으로 다르며, 명목 MPC가 불연속 제어 법칙을 낳을 경우 아무리 작은 외란에도 불안정해질 수 있음(**고유 강인성(Inherent Robustness)과 연속 Lyapunov 함수의 필요충분조건**)을 증명합니다. 이어서 이상적이지만 계산 불가능한 Min-Max DP를 거쳐, 오프라인 불변 집합 계산과 온라인 명목 MPC를 결합해 **명목 MPC 수준의 온라인 계산량으로 모든 외란 실현에 대한 제약 만족과 강인 지수 안정성을 달성하는 선형·비선형 튜브 MPC(Tube-Based MPC)**와, 시나리오 최적화 기반의 **확률적 MPC(Stochastic MPC)**를 단계별로 유도합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="선형 Tube-Based Robust MPC 구조 및 외곽 튜브 기하학">
    <defs>
      <marker id="arrow-ch03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch03-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch03-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
    </defs>

    <!-- Left Panel: Control Architecture -->
    <rect x="14" y="14" width="470" height="292" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="249" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Tube-Based Robust MPC Architecture</text>

    <!-- Nominal MPC -->
    <rect x="34" y="54" width="215" height="76" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="141" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8">Nominal MPC (Online QP)</text>
    <text x="141" y="94" text-anchor="middle" font-size="10.5" fill="#1e40af">x_bar^+ = A x_bar + B u_bar</text>
    <text x="141" y="112" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">Tightened: X ⊖ S_K(∞), U ⊖ K S_K(∞)</text>

    <!-- Ancillary Feedback -->
    <rect x="34" y="164" width="215" height="62" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="141" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Ancillary Feedback Law</text>
    <text x="141" y="205" text-anchor="middle" font-size="11" fill="#047857">u = u_bar + K(x - x_bar)</text>

    <!-- Uncertain Plant -->
    <rect x="296" y="106" width="168" height="76" rx="8" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
    <text x="380" y="130" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">Uncertain Plant</text>
    <text x="380" y="150" text-anchor="middle" font-size="11" fill="#334155">x^+ = Ax + Bu + w</text>
    <text x="380" y="169" text-anchor="middle" font-size="10.5" fill="#dc2626">w ∈ W (Bounded)</text>

    <!-- Disturbance Arrow -->
    <text x="380" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#dc2626">Disturbance w ∈ W</text>
    <line x1="380" y1="84" x2="380" y2="104" stroke="#dc2626" stroke-width="1.8" marker-end="url(#arrow-ch03-red)"/>

    <!-- Error Dynamics Badge -->
    <rect x="34" y="246" width="430" height="44" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>
    <text x="249" y="264" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">Decoupled Error Dynamics: e = x - x_bar  ⇒  e^+ = (A + BK)e + w</text>
    <text x="249" y="281" text-anchor="middle" font-size="10.5" fill="#78350f">If e(0) ∈ S_K(∞) (mRPI) ⇒ e(k) ∈ S_K(∞) ∀k ≥ 0 ⇒ x ∈ X, u ∈ U guaranteed</text>

    <!-- Connections in Left Panel -->
    <line x1="141" y1="130" x2="141" y2="162" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch03-blue)"/>
    <text x="172" y="150" font-size="10.5" font-weight="600" fill="#1d4ed8">x_bar, u_bar</text>
    <polyline points="249,195 274,195 274,144 294,144" fill="none" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch03)"/>
    <text x="272" y="138" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">u</text>
    <polyline points="380,182 380,214 251,214" fill="none" stroke="#1e293b" stroke-width="1.6" stroke-dasharray="4,2" marker-end="url(#arrow-ch03)"/>
    <text x="330" y="228" text-anchor="middle" font-size="10.5" font-weight="600" fill="#334155">actual state x</text>

    <!-- Right Panel: Tube Geometry -->
    <rect x="502" y="14" width="364" height="292" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="684" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Outer-Bounding Tube Geometry</text>

    <!-- Constraint boundary X -->
    <rect x="524" y="52" width="320" height="236" rx="8" fill="#ffffff" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="6,3"/>
    <text x="536" y="70" font-size="11" font-weight="700" fill="#dc2626">Original Constraint Set X</text>

    <!-- Tightened boundary X_bar -->
    <rect x="556" y="82" width="256" height="176" rx="6" fill="#f8fafc" stroke="#3b82f6" stroke-width="1.4" stroke-dasharray="4,3"/>
    <text x="566" y="98" font-size="10.5" font-weight="600" fill="#1d4ed8">Tightened Set X_bar = X ⊖ S_K(∞)</text>

    <!-- Tube Cross-sections (polygons/ellipses along trajectory) -->
    <ellipse cx="592" cy="212" rx="28" ry="22" fill="#dbeafe" fill-opacity="0.7" stroke="#2563eb" stroke-width="1.4"/>
    <ellipse cx="662" cy="176" rx="28" ry="22" fill="#dbeafe" fill-opacity="0.7" stroke="#2563eb" stroke-width="1.4"/>
    <ellipse cx="732" cy="154" rx="28" ry="22" fill="#dbeafe" fill-opacity="0.7" stroke="#2563eb" stroke-width="1.4"/>
    <ellipse cx="776" cy="144" rx="28" ry="22" fill="#dcfce7" fill-opacity="0.85" stroke="#059669" stroke-width="1.8"/>

    <!-- Nominal trajectory x_bar -->
    <polyline points="592,212 662,176 732,154 776,144" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>
    <circle cx="592" cy="212" r="3.5" fill="#1d4ed8"/>
    <circle cx="662" cy="176" r="3.5" fill="#1d4ed8"/>
    <circle cx="732" cy="154" r="3.5" fill="#1d4ed8"/>
    <circle cx="776" cy="144" r="4" fill="#065f46"/>

    <!-- Actual disturbed trajectory x -->
    <polyline points="582,222 672,165 722,164 786,136" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="3,2"/>
    <circle cx="582" cy="222" r="3" fill="#dc2626"/>
    <circle cx="672" cy="165" r="3" fill="#dc2626"/>
    <circle cx="722" cy="164" r="3" fill="#dc2626"/>
    <circle cx="786" cy="136" r="3" fill="#dc2626"/>

    <!-- Labels -->
    <text x="588" y="246" text-anchor="middle" font-size="10" font-weight="600" fill="#1e40af">x_bar(0) ⊕ S_K(∞)</text>
    <text x="776" y="179" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">S_K(∞) (RAS)</text>
    <text x="684" y="276" text-anchor="middle" font-size="10.5" fill="#334155">Blue: nominal x_bar(i)  |  Red: actual disturbed x(i)</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 3 선형 Tube-Based Robust MPC 아키텍처와 외곽 튜브 기하학: 축소 제약($\mathbb{X} \ominus S_K(\infty)$)을 만족하는 명목 궤적 $\bar{x}(i)$ 주위에 불변 단면 $S_K(\infty)$를 유지하여 실제 교란 궤적 $x(i)$가 원 제약 $\mathbb{X}$를 이탈하지 않도록 보장</p>
</div>

## 3. 개념적 동기 및 물리적 직관
- **불확실성 하에서 개루프 vs. 피드백의 결정적 차이 (Sec. 3.1.2)**:
  결정론적 시스템($w \equiv 0$)에서는 개루프 최적 입력열 $\mathbf{u}^0(x)$과 DP 피드백 정책 $\boldsymbol{\pi}^0$이 정확히 같은 궤적을 만듭니다. 그러나 $x^+ = x + u + w$, $w \in [-1, 1]$에서 $N$스텝 후 최악 궤적 간 폭 $\lvert x^2(N) - x^1(N) \rvert$은 개루프 입력열의 경우 **$2N \to \infty$로 발산**하는 반면, 피드백 정책은 **$3.24$로 유계 수렴**합니다. 따라서 강인 MPC의 이상적 결정 변수는 입력열 $\mathbf{u}$가 아니라 **피드백 정책 $\boldsymbol{\pi} = (\mu_0(\cdot), \dots, \mu_{N-1}(\cdot))$**입니다.
- **왜 튜브(Tube)인가?**: 임의의 함수열 $\boldsymbol{\pi}$에 대한 최적화는 무한차원이라 온라인 풀이(또는 Min-Max DP)가 불가능합니다. 튜브 MPC는 정책을 **명목 입력열 $\bar{\mathbf{u}}$ + 오프라인 고정 국소 피드백 $K(x - \bar{x})$**로 단순 매개변수화하여, 모든 외란 실현이 명목 궤적 중심의 튜브 안에 갇히도록 만들고 온라인 계산량을 명목 MPC 수준으로 낮춥니다.

### 주요 기호 및 공간 정의 요약표

| 기호 | 정의 / 공간 | 의미 및 물리적 해석 |
| :--- | :--- | :--- |
| $x^+ = f(x, u, w)$ | $w \in \mathbb{W}$ (콤팩트 볼록) | 가법 외란 $w$를 포함하는 불확실 동역학 (명목: $\bar{f}(x, u) := f(x, u, 0)$) |
| $\boldsymbol{\pi} = (\mu_0, \dots, \mu_{N-1})$ | $\boldsymbol{\pi} \in \mathcal{M}(x)$ | 상태 피드백 제어 법칙들의 시퀀스(Feedback Policy) |
| $A \oplus B, \; A \ominus B$ | 집합 연산 (Def. 3.10) | Minkowski 합($\{a+b\}$) 및 Pontryagin 차($\{x \mid \{x\} \oplus B \subseteq A\}$) |
| $d_H(A, B)$ | Hausdorff 거리 | 두 집합 $A, B$ 사이의 최대 일방향 거리 $\max\{\sup_A d(a, B), \sup_B d(b, A)\}$ |
| $S_K(i), \; S_K(\infty)$ | $\sum_{j=0}^{i-1} A_K^j \mathbb{W}$ | $e^+ = A_K e + w$의 $i$스텝 도달 집합 및 최소 강인 양 불변 집합(mRPI) |
| $\bar{\mathbb{X}}, \bar{\mathbb{U}}, \bar{\mathbb{Z}}$ | $\mathbb{Z} \ominus (S_K(\infty) \times K S_K(\infty))$ | 명목 MPC에 부과되는 축소(Tightened) 제약 집합 |
| $\mathbb{P}\{x \in \mathbb{X}\} \ge 1 - \varepsilon$ | 확률 제약 (Chance Constraint) | 비유계/확률 외란에서 제약 위반 확률을 $\varepsilon$ 이하로 제한 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 명목(고유) 강인성(Inherent Robustness)과 Lyapunov 함수의 연속성
외란을 무시하고 설계한 명목 MPC가 작은 외란에 대해 자동으로 강인한가? 답은 **"항상 그렇지는 않다"**입니다.

**불연속 제어 법칙의 비강인성 반례 (Teel 2004, Eq. 3.4)**:
연속 동역학 $x^+ = \begin{bmatrix} x_1(1-u) \\ \lvert x \rvert u \end{bmatrix}$, $\mathbb{U} = [-1, 1]$, $N = 2$, $\mathbb{X}_f = \{0\}$에 대해 명목 MPC 법칙은 $x_1 \neq 0$일 때 $\kappa_2(x) = 1$, $x_1 = 0$일 때 $\kappa_2(x) = 0$이 됩니다.
- 외란이 없으면 모든 초기 상태에서 $2$스텝 만에 원점에 도달하는 **전역 점근 안정(GAS)** 시스템입니다.
- 그러나 아무리 작은 양의 상수 외란 $\delta > 0$을 $x_1$에 더하면 $x_1(k) = \delta \neq 0$이 유지되어 $\kappa_2(x) \equiv 1$이 되고, $x_2(k) > \varepsilon\sqrt{2} + k\delta \to \infty$로 **즉시 발산**합니다.

**강인 전역 점근 안정성(RGAS)과 연속 Lyapunov 함수의 필요충분조건 (Theorem 3.2 & 3.3)**:
국소 유계 시스템 $x^+ = f(x)$의 교란 시스템 $x^+ = f(x + e) + w$ ($\max\{\Vert e \Vert_\infty, \Vert w \Vert_\infty\} \le \delta$)이 임의의 $\varepsilon > 0$에 대해 충분히 작은 $\delta > 0$ 하에서 $\lvert \phi(k; x) \rvert_{\mathcal{A}} \le \beta(\lvert x \rvert_{\mathcal{A}}, k) + \varepsilon$을 만족할 때 $\mathcal{A}$를 **RGAS(Robustly Globally Asymptotically Stable)**라 합니다(Def. 3.1).
- **Theorem 3.2 (Kellet & Teel, 2004)**: 콤팩트 집합 $\mathcal{A}$가 $x^+ = f(x)$에 대해 RGAS일 필요충분조건은 시스템이 **연속 전역 Lyapunov 함수(Continuous Global Lyapunov Function)**를 갖는 것입니다.
- **Theorem 3.3 (정규화 차분 포함식)**: 이는 $f$의 정규화(Regularization) $F(x) := \bigcap_{\delta > 0} \overline{f(\{x\} \oplus \delta \mathcal{B})}$에 대해 차분 포함식 $x^+ \in F(x)$가 GAS인 것과 동치입니다.

**명목 MPC의 강인 안정성 (Proposition 3.5)**:
이차 비용($\ell, V_f$)과 연속 가치함수 $V_N^0(x)$가 성립하여 $c_1 \lvert x \rvert^2 \le V_N^0(x) \le c_2 \lvert x \rvert^2$, $V_N^0(\bar{x}^+) \le \gamma V_N^0(x)$ ($\gamma = 1 - c_1/c_2 \in (0, 1)$)를 만족한다고 하자. 실제 다음 상태 $x^+ = f(x, \kappa_N(x), w)$와 명목 예측 $\bar{x}^+ = f(x, \kappa_N(x), 0)$의 차이를 $V_N$의 연속성 상계 $\alpha_b(\lvert x^+ - \bar{x}^+ \rvert)$로 묶으면 다음을 얻습니다.

$$V_N^0(x^+) \le V_N(x^+, \tilde{\mathbf{u}}) \le V_N(\bar{x}^+, \tilde{\mathbf{u}}) + \alpha_b(\lvert x^+ - \bar{x}^+ \rvert) \le \gamma V_N^0(x) + \alpha_b(L \lvert w \rvert)$$

따라서 외란 크기 $\lvert \mathbb{W} \rvert \le \delta^*$가 충분히 작으면 준위 집합 $R_c := \operatorname{lev}_c V_N^0 \subseteq \mathcal{X}_N$과 원점 근방 $R_b := \operatorname{lev}_b V_N^0$ ($b < c$)가 모두 **강인 양 불변(RPI)**이 되며, $R_c$의 모든 초기 상태는 유한 시간 내에 $R_b$로 수렴해 머뭅니다.

---

### 4.2 Min-Max 동적 계획법과 매개변수화 Min-Max MPC (Sec. 3.3–3.4)
명시적으로 외란 $w \in \mathbb{W}$를 최악 경우(Worst-Case)로 고려하는 **Min-Max DP** 재귀식은 다음과 같습니다(Eq. 3.17–3.18).

$$V_i^0(x) = \min_{u \in \mathbb{U}(x)} \max_{w \in \mathbb{W}} \left\{ \ell(x, u, w) + V_{i-1}^0(f(x, u, w)) \mid f(x, u, \mathbb{W}) \subseteq \mathcal{X}_{i-1} \right\}$$

$$\mathcal{X}_i = \left\{ x \in \mathbb{X} \mid \exists u \in \mathbb{U}(x) \text{ s.t. } f(x, u, \mathbb{W}) \subseteq \mathcal{X}_{i-1} \right\}, \quad \mathcal{X}_0 = \mathbb{X}_f$$

**강인 기본 안정성 가정 (Assumption 3.8)**:
모든 $x \in \mathbb{X}_f$에 대해 $u = \kappa_f(x) \in \mathbb{U}(x)$가 존재하여 명목 감소 $V_f(f(x, u, 0)) \le V_f(x) - \ell(x, u, 0)$ 및 **강인 양 불변성** $f(x, u, w) \in \mathbb{X}_f \; (\forall w \in \mathbb{W})$을 만족해야 합니다. 외란에 의한 최대 잔여 증가량을 $\sigma := \max_{(x, w) \in \mathbb{X}_f \times \mathbb{W}} \{ V_f(f(x, \kappa_f(x), w)) - V_f(x) + \ell(x, \kappa_f(x), w) \} \ge 0$로 두면:

$$V_f(f(x, \kappa_f(x), w)) \le V_f(x) - \ell(x, \kappa_f(x), w) + \sigma, \quad \forall (x, w) \in \mathbb{X}_f \times \mathbb{W}$$

- **재귀적 실현성 (Theorem 3.9)**: $\mathcal{X}_N \supseteq \dots \supseteq \mathcal{X}_1 \supseteq \mathcal{X}_0 = \mathbb{X}_f$가 성립하고 각 $\mathcal{X}_i$는 강인 제어 불변입니다.
- **매개변수화 Min-Max MPC (Sec. 3.4)**: 정책을 $\mu(x, v_i) = v_i + Kx$ 등으로 매개변수화하여 온라인 최적화 시, 시프트 후보 정책 $\tilde{\boldsymbol{\pi}}(x) = (\boldsymbol{\pi}^0_{1:N-1}(x), \kappa_f)$로부터 다음 감쇠 부등식을 얻습니다.

$$V_N^0(x^+) \le V_N^0(x) - \alpha_1(\lvert x \rvert) + \sigma \le \gamma V_N^0(x) + \sigma$$

  따라서 $c > \sigma / (1 - \gamma)$인 준위 집합 $\operatorname{lev}_c V_N^0$로 유한 시간 내에 수렴하고 머뭅니다.
- **계산 복잡도 병목**: $q_x$개의 상태 제약과 $N$스텝 지평선에서 외란 시퀀스 개수 $M$ (선형 다면체 $\mathbb{W}$의 꼭짓점이 $V$개이면 $M = V^N$)만큼 제약이 폭증해 총 $M N q_x$개 제약(산업 공정에서 $10^6$개 초과)이 발생하므로 온라인 풀이가 비현실적입니다.

---

### 4.3 선형 시스템의 튜브 기반 강인 MPC (Linear Tube-Based MPC, Sec. 3.5)
선형 가법 외란 시스템 $x^+ = Ax + Bu + w$ ($w \in \mathbb{W}$)에 대해 명목 모델 $\bar{x}^+ = A\bar{x} + B\bar{u}$과 **보조 피드백(Ancillary Feedback)** 결합 법칙을 적용합니다.

$$u = \bar{u} + K(x - \bar{x}), \quad e := x - \bar{x}$$

**단계별 유도 — 오차 동역학 분리 및 외곽 튜브(Outer-Bounding Tube)**:
1. 실제 상태와 명목 상태의 차이를 빼면 오차 동역학은 명목 입력 $\bar{u}$와 완전히 분리됩니다.

$$e^+ = x^+ - \bar{x}^+ = (Ax + B\bar{u} + BKe + w) - (A\bar{x} + B\bar{u}) = A_K e + w, \quad A_K := A + BK$$

2. $K$를 $A_K$가 Schur 안정(고유값이 단위원 내부)이 되도록 설계하면, $i$스텝 오차 도달 집합 $S_K(i) := \bigoplus_{j=0}^{i-1} A_K^j \mathbb{W}$은 Hausdorff 거리에서 극한 집합인 **최소 강인 양 불변 집합(mRPI)** $S_K(\infty) := \bigoplus_{j=0}^{\infty} A_K^j \mathbb{W}$으로 수렴합니다.
3. $S_K(\infty)$가 $e^+ = A_K e + w$의 강인 양 불변 집합이므로, 초기 오차 $e(0) \in S_K(\infty)$이면 **모든 $k \ge 0$과 모든 외란열에 대해 $e(k) \in S_K(\infty)$**, 즉 $x(k) \in \{\bar{x}(k)\} \oplus S_K(\infty)$가 보장됩니다.

**제약조건 축소(Constraint Tightening)와 유한 근사 (Raković et al., 2005)**:
실제 상태 $x = \bar{x} + e$와 입력 $u = \bar{u} + Ke$가 원 제약 $(x, u) \in \mathbb{Z} = \mathbb{X} \times \mathbb{U}$를 만족하려면, 명목 궤적 $(\bar{x}, \bar{u})$가 Pontryagin 차로 축소된 제약을 만족하면 됩니다.

$$\bar{\mathbb{X}} := \mathbb{X} \ominus S_K(\infty), \quad \bar{\mathbb{U}} := \mathbb{U} \ominus K S_K(\infty)$$

다면체 제약 $c^\top z \le d$ ($z = (x, u)$)에 대해 무한합 $\beta_\infty := \max_{e \in S_K(\infty)} c^\top (e, Ke)$을 정확히 계산하기 어려우므로, $A_K^N \mathbb{W} \subseteq \alpha \mathbb{W}$ 및 $K A_K^N \mathbb{W} \subseteq \alpha K \mathbb{W}$를 만족하는 유한 정수 $N$과 $\alpha \in (0, 1)$을 찾으면 기하급수 상계를 얻습니다.

$$\beta_\infty \le \beta_N + \alpha \beta_\infty \implies \beta_\infty \le (1 - \alpha)^{-1} \beta_N$$

따라서 명목 MPC에서 $c^\top \bar{z} \le d - (1 - \alpha)^{-1} \beta_N$을 부과하면 모든 실제 교란 궤적이 원 제약을 100% 만족하며, 명목 궤적 $\bar{x}(k) \to 0$에 따라 실제 상태는 $S_K(\infty)$로 **강인 점근 안정(RAS)** 수렴합니다(Proposition 3.12).

**개선된 튜브 MPC (Improved Tube MPC, Sec. 3.5.4, Prop. 3.14–3.15)**:
명목 초기 상태 $\bar{x}(0)$를 고정하지 않고, 매 스텝 온라인 최적화의 **결정 변수 $z$로 포함**시킵니다.

$$\mathbb{P}_N^*(x) : \quad \bar{V}_N^*(x) = \min_{z, \bar{\mathbf{u}}} \left\{ \bar{V}_N(z, \bar{\mathbf{u}}) \mid \bar{\mathbf{u}} \in \bar{\mathcal{U}}_N(z), \; x \in \{z\} \oplus S, \; z \in \bar{\mathbb{X}} \right\}$$

- **이점**: 현재 실제 상태 $x$를 포함하는 튜브 중심 $z = \bar{x}^*(x)$ 중 가장 비용이 낮은 중심을 매 스텝 새로 선택하므로 수렴 속도가 빨라지고 흡인 영역이 $\bar{\mathcal{X}}_N \oplus S_K(\infty)$로 확장되며, **재귀적 실현성(Prop. 3.14)**과 **$S_K(\infty)$로의 강인 지수 안정성(Prop. 3.15)**이 보장됩니다.

---

### 4.4 비선형 시스템의 튜브 기반 MPC (Nonlinear Tube-Based MPC, Sec. 3.6)
비선형 시스템 $x^+ = f(x, u, w)$에서는 $e^+ = f(x, u, w) - f(\bar{x}, \bar{u}, 0)$이 선형처럼 분리되지 않아 단일 행렬 $K$와 고정 단면 $S_K(\infty)$를 구하기 어렵습니다. 이를 해결하기 위해 **2계층(Two-Layer) 비선형 튜브 MPC**를 구성합니다.

1. **상위 계층 — 중심 경로(Central-Path) 명목 궤적 생성**: 축소 제약 $(\bar{\mathbb{X}}, \bar{\mathbb{U}})$ 하에서 오프라인(또는 저주파) 명목 최적 제어 문제 $\bar{\mathbb{P}}_N(\bar{x}_0)$을 풀어 명목 궤적 $(\bar{\mathbf{x}}^0, \bar{\mathbf{u}}^0)$를 생성합니다($t \ge N$에서 $\bar{x}^0(t) = 0, \bar{u}^0(t) = 0$).
2. **하위 계층 — 보조 추종(Ancillary) MPC**: 선형 피드백 $u = \bar{u} + K(x - \bar{x})$ 대신, 실제 상태 $x$를 명목 궤적 $\bar{\mathbf{x}}^0$에 가깝게 유지하는 **종단 제약 없는 시변 MPC**를 온라인으로 풉니다(Eq. 3.22).

$$V_N(x, t, \mathbf{u}) := \sum_{i=0}^{N-1} \ell\left(x(i) - \bar{x}^0(t+i), \; u(i) - \bar{u}^0(t+i)\right) + \beta V_f^0(x(N))$$

   - 종단 제약 없이 가중치 $\beta \ge \beta_c := c / \delta$를 부여함으로써 튜브 $\mathbb{X}_t^c(\bar{\mathbf{x}}^0) := \{x \mid V_N^0(x, t) \le c\}$ 안에서 $x^0(N) \in \mathbb{X}_f$가 암묵적으로 만족됩니다(Proposition 3.16).
   - 상태 제약이 없는 제어 제약만의 문제이므로 $V_N^0(\cdot, t)$는 립시츠 연속(상수 $c_3$)이며, 다음 강인 감쇠 부등식이 성립합니다(Proposition 3.18).

$$V_N^0(f(x, \kappa_N(x, t), w), t+1) \le \gamma V_N^0(x, t) + c_3 \lvert w \rvert$$

   - 따라서 $d \ge \frac{c_3}{1-\gamma} \lvert \mathbb{W} \rvert$인 시변 준위 집합 튜브 $\mathbb{X}_t^d(\bar{\mathbf{x}}^0) := \operatorname{lev}_d V_N^0(\cdot, t)$가 **강인 양 불변**이 되며(Proposition 3.19), 하위 보조 MPC의 가중치나 샘플링 주기를 상위보다 공격적·고속으로 튜닝해 외란 억제 성능을 극대화할 수 있습니다(Example 3.20).

---

### 4.5 확률적 MPC와 시나리오 기반 제약 축소 (Stochastic MPC, Sec. 3.7)
외란 $w$가 확률 변수(또는 비유계 분포)일 때, 모든 외란에 대한 최악 경우(Robust) 제약 만족은 지나치게 보수적이거나 불가능합니다. 대신 기댓값 비용 $\mathbb{E}_{|x}[J_N(x, \boldsymbol{\pi}, \mathbf{w})]$를 최소화하고 **확률 제약(Chance Constraints)**을 부과합니다.

$$\mathbb{P}_{|x}\left\{ \phi(i; x, \boldsymbol{\pi}, \mathbf{w}) \in \mathbb{X} \right\} \ge 1 - \varepsilon, \quad \varepsilon \in (0, 1)$$

**시나리오 최적화(Scenario Optimization)와 샘플 수 상계 (Calafiore & Campi 2006; Tempo et al. 2013, Eq. 3.23)**:
확률 제약 $\mathbb{P}\{g(\theta, \omega) \le \gamma\} \ge 1 - \varepsilon$을 직접 평가하는 대신, 독립 추출한 $M$개 시나리오 샘플 $\{\omega^1, \dots, \omega^M\}$에 대해 결정론적 볼록 최적화 $g(\theta, \omega^j) \le \gamma \; (\forall j = 1, \dots, M)$를 풉니다. 샘플 수 $M$이 다음 상계를 넘으면, 신뢰도 $1 - \beta$ 이상으로 원 확률 제약이 만족됩니다.

$$M^*(\varepsilon, \beta) = \frac{2}{\varepsilon} \left( \ln\left(\frac{1}{\beta}\right) + n_\theta \right)$$

**오프라인 시나리오 기반 확률적 튜브 MPC (Sec. 3.7.4, Eq. 3.24)**:
매 샘플 시점 온라인으로 수천 개 시나리오($M^* \approx 4400$)를 푸는 것은 불가능합니다. 대신 선형 튜브 구조 $u = \bar{u} + K(x - \bar{x})$를 유지하되:
- 입력 제약은 물리적 한계이므로 강인 축소 $\bar{\mathbb{U}} = \mathbb{U} \ominus K S_K(\infty)$를 유지합니다.
- 상태 제약 $c^\top x \le d$는 오프라인에서 $M \ge M^*(\varepsilon, \beta)$개의 외란 시퀀스 샘플 $\mathbf{w}^j$를 뽑아 다음 단순 볼록 문제를 1회 풀어 축소량 $f^0$를 구합니다.

$$\min_{f \in [0, d]} \left\{ f \mid c^\top e(i; \mathbf{w}^j) \le f, \; \forall i \in \mathbb{I}_{0:N-1}, \; \forall j \in \mathbb{I}_{1:M} \right\}$$

그러면 완화 축소 집합 $\bar{\mathbb{X}}_1 = \{x \mid c^\top x \le d - f^0\}$ ($\bar{\mathbb{X}} \subseteq \bar{\mathbb{X}}_1 \subseteq \mathbb{X}$)를 사용하는 명목 MPC는 온라인 계산량이 결정론적 MPC와 동일하면서도 위반 확률 $\varepsilon$ 이하를 보장합니다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)
> **고민 1. 왜 명목 MPC가 전역 점근 안정(GAS)을 달성했음에도 불구하고 Teel의 반례(Eq. 3.4)처럼 무한소 외란에 무너질 수 있는가?**
> - *생각해볼 점*: Theorem 2.19(명목 안정성)와 Theorem 3.2(강인 안정성)의 가정 차이는 정확히 무엇인가?
> - *핵심 힌트 및 해설*: Ch. 2의 명목 점근 안정성 증명(Theorem 2.19)은 가치함수 $V_N^0(x)$가 **원점에서만 연속**이면 충분하며(전체 영역 $\mathcal{X}_N$에서의 연속성 불필요), 제어 법칙 $\kappa_N(x)$의 연속성도 요구하지 않습니다. 반면 외란이 개입하면 $x^+ = f(x, \kappa_N(x)) + w$가 불연속 경계를 넘나들며 상태 점프를 일으킬 수 있으므로, Theorem 3.2가 요구하듯 **전체 영역에서의 연속 Lyapunov 함수**가 존재해야 고유 강인성(RGAS)이 성립합니다.

> **고민 2. 선형 튜브 MPC에서 보조 이득 $K$를 매우 크게(공격적으로) 잡으면 항상 유리한가?**
> - *생각해볼 점*: 축소 제약 집합 $\bar{\mathbb{X}} = \mathbb{X} \ominus S_K(\infty)$와 $\bar{\mathbb{U}} = \mathbb{U} \ominus K S_K(\infty)$ 사이의 트레이드오프를 살펴보라.
> - *핵심 힌트 및 해설*: $K$를 공격적으로 잡으면 $A_K = A + BK$의 고유값이 작아져 상태 오차 튜브 $S_K(\infty)$가 줄어들고 $\bar{\mathbb{X}}$가 넓어집니다. 그러나 동시에 입력 튜브 $K S_K(\infty)$가 커져 $\bar{\mathbb{U}} = \mathbb{U} \ominus K S_K(\infty)$가 급격히 좁아지거나 아예 공집합($K S_K(\infty) \not\subseteq \mathbb{U}$)이 될 수 있습니다. 따라서 $K$는 상태 제약 여유와 구동기 포화 여유 사이의 균형을 맞추어 설계(예: LQR 가중치 튜닝)해야 합니다.

> **고민 3. 개선된 튜브 MPC(Sec. 3.5.4)에서 매 스텝 명목 상태 $\bar{x}$를 실제 상태 $x$로 단순히 리셋($\bar{x} \leftarrow x$)하지 않고 왜 $x \in \{z\} \oplus S$ 제약 하에 $z$를 최적화하는가?**
> - *생각해볼 점*: 만약 $\bar{x} \leftarrow x$로 강제 리셋하면 재귀적 실현성에 어떤 일이 벌어지는가?
> - *핵심 힌트 및 해설*: 실제 상태 $x$는 외란 $w$ 때문에 명목 축소 집합 $\bar{\mathbb{X}}$나 $\bar{\mathcal{X}}_N$ 바깥($\mathbb{X} \setminus \bar{\mathbb{X}}$)에 놓일 수 있습니다. 이때 $\bar{x} = x$로 리셋하면 명목 MPC 문제 $\bar{\mathbb{P}}_N(x)$ 자체가 **비실현(Infeasible)**이 되어 재귀적 실현성이 깨집니다. 반면 $x \in \{z\} \oplus S$ 제약 하에 $z$를 자유 변수로 최적화하면 이전 명목 예측 $\bar{x}^+$가 항상 유효한 실현 가능 웜스타트로 남으므로 재귀적 실현성이 100% 보존되면서도 더 빠른 수렴이 가능합니다.

> **고민 4. 시나리오 최적화 샘플 수 공식 $M^*(\varepsilon, \beta) = \frac{2}{\varepsilon}(\ln(1/\beta) + n_\theta)$에서 왜 $\beta = 10^{-9}$처럼 극단적으로 높은 신뢰도를 요구해도 샘플 수가 크게 늘지 않는가?**
> - *생각해볼 점*: $\varepsilon$에 대한 의존성($1/\varepsilon$)과 $\beta$에 대한 의존성($\ln(1/\beta)$)을 비교해 보라.
> - *핵심 힌트 및 해설*: $\beta$는 로그 항 $\ln(1/\beta)$로 들어가므로 $\beta$를 $10^{-3}$에서 $10^{-9}$로 백만 배 줄여도 $\ln(1/\beta)$는 $6.9$에서 $20.7$로 3배만 증가합니다. 반면 허용 위반 확률 $\varepsilon$은 반비례($1/\varepsilon$)하고 결정 변수 차원 $n_\theta$에는 선형 비례합니다. 바로 이 때문에 오프라인 스칼라 축소량 $f$ ($n_\theta = 1$) 최적화에 시나리오 기법을 적용하면 매우 실용적이지만, 고차원 온라인 정책 최적화에 직접 적용하면 제약이 수천만 개로 폭증합니다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 5 (출력 피드백 MPC)**: Ch. 3에서는 실제 상태 $x$가 정확히 측정된다고 가정했으나, Ch. 5에서는 추정 오차 $x - \hat{x}$를 추가 외란으로 취급해 상태추정기(MHE/Luenberger)와 튜브 MPC를 결합한 출력 피드백 강인 안정성을 다룹니다.
- **로보틱스·자율주행 응용**: 드론의 외풍(Wind Disturbance) 대응이나 자율주행차의 타이어 마찰 불확실성 하 안전 회피 제어에서 **Linear/Nonlinear Tube MPC**와 **Robust CBF-MPC**가 표준 안전 아키텍처로 활용됩니다. 특히 비선형 2계층 튜브 MPC(상위 계획기 + 고주파 추종 제어기)는 현대 로보틱스의 계층적 모션 플래닝·제어 스택의 수학적 원형입니다.
- **확률적·학습 기반 MPC**: 최근 가우시안 프로세스(GP-MPC)나 강화학습 기반 안전 필터 논문들은 모델 불확실성을 신뢰 타원체로 정량화하고 본 챕터의 제약 축소(Constraint Tightening) 및 확률 제약(Chance Constraints) 프레임워크를 직접 계승합니다.

## 7. 핵심 정리 체크리스트
- [ ] 불확실 시스템에서 개루프 입력열과 피드백 정책이 왜 다른 궤적 분산을 낳는지 수식과 예제로 설명할 수 있다.
- [ ] 명목 MPC의 고유 강인성(RGAS)이 Lyapunov 함수의 연속성과 필요충분관계임을 Teel의 반례와 Theorem 3.2로 설명할 수 있다.
- [ ] 선형 튜브 MPC에서 $u = \bar{u} + K(x - \bar{x})$를 대입해 오차 동역학 $e^+ = A_K e + w$를 분리하고, Pontryagin 차 기반 축소 제약 $\bar{\mathbb{X}} = \mathbb{X} \ominus S_K(\infty)$와 Raković의 유한 근사 상계를 유도할 수 있다.
- [ ] 비선형 튜브 MPC가 2계층 구조(중심 경로 + 보조 추종 MPC)와 가중 종단 비용 $\beta V_f^0$으로 시변 튜브 $\operatorname{lev}_d V_N^0(\cdot, t)$의 강인 양 불변성을 보장하는 원리를 이해한다.
- [ ] 시나리오 최적화 샘플 수 공식 $M^*(\varepsilon, \beta)$을 이용해 오프라인 확률적 튜브 제약 축소를 구성할 수 있다.
