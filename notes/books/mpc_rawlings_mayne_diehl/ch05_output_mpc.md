---
id: "book-mpc-ch05"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 5"
title: "Ch. 5 출력 피드백 MPC (Output MPC: State Estimator 결합 · Constraint Tightening · Offset-Free MPC)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "estimation", "control-safety"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation", "safety"]
keywords: ["Output MPC", "Tube MPC", "Luenberger Observer", "Constraint Tightening", "RPI Set", "Offset-Free MPC", "Disturbance Model", "Minkowski Sum", "Pontryagin Difference"]
summary: "상태를 직접 측정할 수 없는 제약 선형·비선형 시스템에서 상태추정기와 튜브 MPC를 이중 튜브(Inner/Outer Tube)로 결합하여 강인 제약 만족과 지수 안정성, 그리고 적분 외란 모델 기반의 무정상편차(Offset-Free) 추종을 달성하는 출력 피드백 MPC 이론을 정리한다."
relations:
  - target: "book-mpc-ch03"
    type: "builds_on"
    label: "튜브 MPC 결합"
  - target: "book-mpc-ch04"
    type: "builds_on"
    label: "상태추정기 결합"
---

## 1. 챕터 핵심 요약
> 실제 플랜트에서는 전체 상태 $x$가 아닌 잡음이 섞인 출력 $y = Cx + \nu$만 관측할 수 있으며, 제약조건과 비선형성이 존재하는 경우 고전 선형 제어의 분리 원리(Separation Principle)가 그대로 성립하지 않는다. Chapter 5는 추정 오차 $x_e = x - \hat{x}$와 공칭-추정 편차 $e = \hat{x} - \bar{x}$를 각각의 강인 양불변 집합(RPI Set) $\Sigma$와 $S$로 감싸는 **이중 튜브(Nested Tube) 출력 MPC** 구조를 제시한다. 이 구조는 공칭 상태 $\bar{x}$에 대해 축소된 제약집합($\bar{\mathbb{X}} = \mathbb{X} \ominus (S \oplus \Sigma)$, $\bar{\mathbb{U}} = \mathbb{U} \ominus KS$)으로 일반 MPC와 동일한 온라인 계산량을 유지하면서 실제 상태와 입력의 강인 제약 만족 및 지수 안정성을 보장한다. 더 나아가 적분 외란(Integrating Disturbance) 상태 $d$를 증강한 **Offset-Free Output MPC**로 확장하여 모델 불일치와 느리게 변하는 외란 하에서도 정상상태 추종 오차(Steady-State Offset)를 제거하는 조건과 재귀적 실현 가능성(Recursive Feasibility)을 분석한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="출력 피드백 튜브 MPC 및 Offset-Free MPC 블록다이어그램">
    <defs>
      <marker id="ch05-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="ch05-arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="ch05-arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
    </defs>

    <!-- Background Zone: Controller -->
    <rect x="18" y="18" width="520" height="200" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,4"/>
    <text x="34" y="38" font-size="12" font-weight="700" fill="#475569">Output Tube-MPC Controller (Online Complexity = Nominal MPC)</text>

    <!-- Target Calc -->
    <rect x="34" y="54" width="136" height="62" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="102" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">Target Calculation</text>
    <text x="102" y="93" text-anchor="middle" font-size="10.5" fill="#78350f">(&#x0078;&#x0304;&#x209B;, &#x0075;&#x0304;&#x209B;)(d&#x0302;, r&#x0304;)</text>
    <text x="102" y="108" text-anchor="middle" font-size="10" fill="#92400e">H(Cx&#x0304;&#x209B; + C_d d&#x0302;) = r&#x0304;</text>

    <!-- Nominal MPC -->
    <rect x="206" y="50" width="176" height="72" rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="294" y="71" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Nominal MPC P&#x0304;_N(x&#x0304;)</text>
    <text x="294" y="89" text-anchor="middle" font-size="10.5" fill="#1e40af">x&#x0304; &#x2208; X&#x0304; = X &#x2296; (S &#x2295; &#x03A3;)</text>
    <text x="294" y="106" text-anchor="middle" font-size="10.5" fill="#1e40af">u&#x0304; &#x2208; U&#x0304; = U &#x2296; KS</text>

    <!-- Ancillary Control Summing Junction -->
    <rect x="418" y="60" width="104" height="52" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="470" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Ancillary Law</text>
    <text x="470" y="99" text-anchor="middle" font-size="11" fill="#047857">u = u&#x0304; + K(x&#x0302; - x&#x0304;)</text>

    <!-- Nominal Model -->
    <rect x="206" y="146" width="176" height="54" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="294" y="168" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">Nominal System Model</text>
    <text x="294" y="186" text-anchor="middle" font-size="10.5" fill="#1e40af">x&#x0304;&#x207A; = Ax&#x0304; + B_d d&#x0302; + Bu&#x0304;</text>

    <!-- Plant -->
    <rect x="596" y="50" width="166" height="72" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
    <text x="679" y="73" text-anchor="middle" font-size="13" font-weight="700" fill="#991b1b">Uncertain Plant</text>
    <text x="679" y="91" text-anchor="middle" font-size="10.5" fill="#7f1d1d">x&#x207A; = Ax + B_d d + Bu + w</text>
    <text x="679" y="108" text-anchor="middle" font-size="10.5" fill="#7f1d1d">y = Cx + C_d d + &#x03BD;</text>

    <!-- Disturbance Inputs to Plant -->
    <text x="679" y="22" text-anchor="middle" font-size="10.5" font-weight="600" fill="#dc2626">w &#x2208; W, &#x03BD; &#x2208; N</text>
    <line x1="679" y1="27" x2="679" y2="48" stroke="#dc2626" stroke-width="1.6" marker-end="url(#ch05-arrow-red)"/>

    <!-- State Estimator -->
    <rect x="562" y="242" width="236" height="72" rx="10" fill="#f3e8ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="680" y="264" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">State / Disturbance Estimator</text>
    <text x="680" y="282" text-anchor="middle" font-size="10.5" fill="#6d28d9">x&#x0302;&#x207A; = Ax&#x0302; + Bu + L(y - Cx&#x0302;)</text>
    <text x="680" y="299" text-anchor="middle" font-size="10.5" fill="#6d28d9">x_e = x - x&#x0302; &#x2208; &#x03A3; (RPI Set)</text>

    <!-- Nested Tube Geometry Box -->
    <rect x="18" y="242" width="490" height="72" rx="10" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="34" y="263" font-size="12" font-weight="700" fill="#92400e">Nested Tube Containment (이중 튜브 포함 관계)</text>
    <text x="34" y="283" font-size="11" fill="#78350f">&#x2022; Inner Tube (추정 상태): x&#x0302;(i) &#x2208; {x&#x0304;(i)} &#x2295; S,   e = x&#x0302; - x&#x0304; &#x2208; S   (A_K S &#x2295; &#x0394; = S)</text>
    <text x="34" y="301" font-size="11" fill="#78350f">&#x2022; Outer Tube (실제 상태): x(i) &#x2208; {x&#x0304;(i)} &#x2295; &#x0393;,   &#x0393; = S &#x2295; &#x03A3;   &#x21D2; x(i) &#x2208; X, u(i) &#x2208; U</text>

    <!-- Arrows -->
    <!-- r_bar input -->
    <text x="102" y="138" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">Setpoint r&#x0304;</text>
    <line x1="102" y1="126" x2="102" y2="118" stroke="#d97706" stroke-width="1.6" marker-end="url(#ch05-arrow)"/>

    <!-- Target -> Nominal MPC -->
    <line x1="170" y1="85" x2="204" y2="85" stroke="#334155" stroke-width="1.6" marker-end="url(#ch05-arrow)"/>

    <!-- Nominal MPC -> Ancillary -->
    <line x1="382" y1="86" x2="416" y2="86" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ch05-arrow-blue)"/>
    <text x="399" y="79" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">u&#x0304;</text>

    <!-- Nominal MPC u_bar -> Nominal Model -->
    <path d="M 398 86 L 398 173 L 384 173" fill="none" stroke="#2563eb" stroke-width="1.4" marker-end="url(#ch05-arrow-blue)"/>
    <!-- Nominal Model x_bar -> Nominal MPC & Ancillary -->
    <path d="M 294 146 L 294 124" fill="none" stroke="#2563eb" stroke-width="1.4" marker-end="url(#ch05-arrow-blue)"/>
    <text x="282" y="138" text-anchor="end" font-size="10.5" fill="#1d4ed8">x&#x0304;</text>
    <path d="M 382 184 L 456 184 L 456 114" fill="none" stroke="#2563eb" stroke-width="1.4" marker-end="url(#ch05-arrow-blue)"/>
    <text x="448" y="150" text-anchor="end" font-size="10.5" fill="#1d4ed8">x&#x0304;</text>

    <!-- Ancillary -> Plant -->
    <line x1="522" y1="86" x2="594" y2="86" stroke="#334155" stroke-width="2" marker-end="url(#ch05-arrow)"/>
    <text x="558" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">u &#x2208; U</text>

    <!-- u branch to Estimator -->
    <path d="M 558 86 L 558 265 L 560 265" fill="none" stroke="#334155" stroke-width="1.4" stroke-dasharray="4,3" marker-end="url(#ch05-arrow)"/>

    <!-- Plant output y -> Estimator -->
    <path d="M 762 86 L 832 86 L 832 278 L 800 278" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#ch05-arrow)"/>
    <text x="844" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">y</text>

    <!-- Estimator x_hat -> Ancillary -->
    <path d="M 562 282 L 542 282 L 542 150 L 484 150 L 484 114" fill="none" stroke="#7c3aed" stroke-width="1.6" marker-end="url(#ch05-arrow)"/>
    <text x="530" y="210" text-anchor="end" font-size="10.5" font-weight="600" fill="#5b21b6">x&#x0302;, d&#x0302;</text>

    <!-- Estimator d_hat -> Target Calc -->
    <path d="M 562 296 L 520 296 L 520 230 L 66 230 L 66 118" fill="none" stroke="#7c3aed" stroke-width="1.3" stroke-dasharray="4,3" marker-end="url(#ch05-arrow)"/>
    <text x="150" y="225" text-anchor="middle" font-size="10" fill="#5b21b6">d&#x0302; (Offset-Free)</text>
  </svg>
  <p class="diagram-caption">그림 1. 출력 피드백 튜브 MPC(Output Tube-MPC) 및 Offset-Free MPC의 폐루프 구조와 이중 튜브(Inner Tube $S$, Outer Tube $\Gamma = S \oplus \Sigma$) 포함 관계</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 하이퍼상태(Hyperstate) 대신 이중 튜브를 쓰는가?
상태 $x(t)$를 직접 알 수 없고 잡음이 섞인 측정 $y(t)$만 주어질 때, 이론적으로 엄밀한 접근은 과거 정보 집합 $\mathcal{I}(t) := \{y(0),\dots,y(t-1), u(0),\dots,u(t-1)\}$와 초기 사전분포 $p(0)$로부터 조건부 확률밀도인 **하이퍼상태(Hyperstate)** $p(t) = p(x(t) \mid \mathcal{I}(t))$를 정의하고, 그 진화 방정식

$$p^+ = \mathcal{F}(p, u, \xi)$$

를 제어하는 것이다.
- **LQG(선형-이차-가우시안) 특수 경우**: $p(t) = \mathcal{N}(\hat{x}(t), \Pi(t))$로 유한 차원 매개화되어 칼만 필터(Kalman Filter)와 LQR의 **분리 원리(Separation Principle)**가 성립한다.
- **제약·비선형 시스템의 난점**: 제약조건 $x \in \mathbb{X}, u \in \mathbb{U}$가 존재하면 $p(t)$는 일반적으로 무한 차원 함수이며, 최적 출력 피드백 정책 $\mu(p)$ 계산은 계산적으로 불가능하다.
- **실용적 해법 (Nested Tube Output MPC)**: 추정 상태 $\hat{x}$의 진화 방정식 자체가 이노베이션(Innovation)을 유계 외란으로 갖는 불확실 시스템임을 관찰하고, Ch. 3의 튜브 MPC를 **추정 상태 $\hat{x}$에 적용**한다.
  1. **추정기 튜브(Estimator Tube)**: 실제 상태 $x$가 추정 상태 $\hat{x}$ 주변의 불변 집합 $\Sigma$ 안에 머무른다 ($x \in \{\hat{x}\} \oplus \Sigma$).
  2. **제어기 튜브(Controller Tube)**: 추정 상태 $\hat{x}$가 공칭 상태 $\bar{x}$ 주변의 불변 집합 $S$ 안에 머무른다 ($\hat{x} \in \{\bar{x}\} \oplus S$).
  3. **합성 외부 튜브(Outer Tube)**: 결과적으로 실제 상태는 $x \in \{\bar{x}\} \oplus \Gamma$ ($\Gamma := S \oplus \Sigma$) 안에 보장된다.

### 3.2 주요 기호 및 집합 요약표 (Table 5.1 기반)
| 기호 | 정의 및 관계 | 물리적 의미 |
| :--- | :--- | :--- |
| $x, \hat{x}, \bar{x} \in \mathbb{R}^n$ | 실제 상태, 추정 상태, 공칭 상태 | 3계층 상태 변수 ($x = \bar{x} + e + x_e$) |
| $x_e := x - \hat{x}$ | $x_e^+ = A_L x_e + w_e$, $x_e \in \Sigma$ | 상태 추정 오차 (Luenberger / KF 오차) |
| $e := \hat{x} - \bar{x}$ | $e^+ = A_K e + \delta$, $e \in S$ | 추정 상태와 공칭 궤적 간 추종 편차 |
| $w \in \mathbb{W}, \nu \in \mathbb{N}$ | 공정 외란 및 측정 잡음 (C-set) | 원점을 내부에 포함하는 볼록 콤팩트 집합 |
| $w_e := w - L\nu \in \mathbb{W}_e$ | $\mathbb{W}_e := \mathbb{W} \oplus (-L\mathbb{N})$ | 추정 오차 방정식의 합성 외란 |
| $\Sigma$ | $A_L \Sigma \oplus \mathbb{W}_e = \Sigma$ | 추정 오차 $x_e$의 최소 RPI 집합 |
| $\delta := L(Cx_e + \nu) \in \Delta$ | $\Delta := L(C\Sigma \oplus \mathbb{N})$ | 추정 상태 방정식에 유입되는 이노베이션 외란 |
| $S$ | $A_K S \oplus \Delta = S$ | 공칭-추정 편차 $e$의 최소 RPI 집합 |
| $\Gamma := S \oplus \Sigma$ | $x \in \{\bar{x}\} \oplus \Gamma$ | 실제 상태 $x$의 공칭 궤적 대비 총 불확실성 단면 |
| $\bar{\mathbb{X}}, \bar{\mathbb{U}}$ | $\bar{\mathbb{X}} \subseteq \mathbb{X} \ominus \Gamma$, $\bar{\mathbb{U}} \subseteq \mathbb{U} \ominus KS$ | 공칭 MPC용 축소 제약집합 (Tightened Constraints) |
| $d \in \mathbb{R}^p, \hat{d}$ | $d^+ = d + w_d$, $\zeta = (x, d)$ | Offset-Free MPC용 적분 외란 상태 및 증강 상태 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 시불변 선형 시스템의 상태추정기와 오차 RPI 집합 ($\Sigma$)
다음의 불확실 시불변 선형(LTI) 시스템을 고려하자.

$$x^+ = Ax + Bu + w, \qquad y = Cx + \nu$$

여기서 $(A, B)$는 가제어(Controllable), $(A, C)$는 가관측(Observable)이며, $w \in \mathbb{W} \subset \mathbb{R}^n$, $\nu \in \mathbb{N} \subset \mathbb{R}^p$는 원점을 내부에 포함하는 C-set(Convex, Compact set containing the origin)이다. 하드 제약조건은 $x \in \mathbb{X}$, $u \in \mathbb{U}$이다.

1. **관측기(Observer) 설계**: $\rho(A_L) < 1$ ($A_L := A - LC$)이 되도록 출력 주입 행렬(Output Injection Matrix) $L \in \mathbb{R}^{n \times p}$를 선택한다.

$$\hat{x}^+ = A\hat{x} + Bu + L(y - \hat{y}), \qquad \hat{y} = C\hat{x}$$

2. **추정 오차 동역학 유도**: $x_e := x - \hat{x}$로 정의하고 $y - \hat{y} = C(x - \hat{x}) + \nu = Cx_e + \nu$를 대입하면,

$$x_e^+ = (Ax + Bu + w) - \big(A\hat{x} + Bu + L(Cx_e + \nu)\big) = (A - LC)x_e + (w - L\nu) = A_L x_e + w_e$$

여기서 $w_e := w - L\nu \in \mathbb{W}_e := \mathbb{W} \oplus (-L\mathbb{N})$이다.

3. **최소 강인 양불변 집합(Minimal RPI Set) $\Sigma$**: $\rho(A_L) < 1$이고 $\mathbb{W}_e$가 C-set이므로, 다음 불변 방정식을 만족하는 유일한 최소 RPI 집합 $\Sigma \subset \mathbb{R}^n$이 존재한다(Kolmanovsky & Gilbert, 1998).

$$A_L \Sigma \oplus \mathbb{W}_e = \Sigma \iff \Sigma = \bigoplus_{j=0}^{\infty} A_L^j \mathbb{W}_e$$

- **Proposition 5.2 (Proximity of State and State Estimate)**: 초기 오차가 $x(0) \in \{\hat{x}(0)\} \oplus \Sigma$ (즉, $x_e(0) \in \Sigma$)를 만족하면, 모든 $i \in \mathbb{I}_{\ge 0}$와 모든 허용 외란 $(w, \nu)$에 대해 $x(i) \in \{\hat{x}(i)\} \oplus \Sigma$가 성립한다.
- **정상상태 가정의 정당성**: 초기 집합 $\Sigma(0) \supset \Sigma$인 경우에도 $\Sigma(i+1) = A_L \Sigma(i) \oplus \mathbb{W}_e$는 하우스도르프 거리(Hausdorff Metric) $d_H(\Sigma(i), \Sigma) \to 0$으로 지수 수렴한다.

---

### 4.2 추정 상태 $\hat{x}$의 튜브 제어와 이중 튜브 포함 관계 ($S, \Gamma$)
이제 실제 상태 $x$는 알 수 없지만 **추정 상태 $\hat{x}$는 정확히 알고 있다**. 관측기 방정식을 다시 쓰면,

$$\hat{x}^+ = A\hat{x} + Bu + \delta, \qquad \delta := L(Cx_e + \nu) \in \Delta := L(C\Sigma \oplus \mathbb{N})$$

이는 **상태($\hat{x}$)가 알려진 유계 외란($\delta \in \Delta$) 시스템**이므로 Ch. 3의 선형 튜브 MPC 기법을 그대로 적용할 수 있다.

1. **공칭 시스템과 보조 제어 법칙(Ancillary Control Law)**: $\rho(A_K) < 1$ ($A_K := A + BK$)인 피드백 이득 $K$를 선택하고, 공칭 상태 $\bar{x}$와 공칭 입력 $\bar{u}$에 대해 다음과 같이 제어 입력을 구성한다.

$$\bar{x}^+ = A\bar{x} + B\bar{u}, \qquad u = \bar{u} + K(\hat{x} - \bar{x}) = \bar{u} + Ke$$

2. **추종 편차 $e := \hat{x} - \bar{x}$의 동역학 유도**:

$$e^+ = \hat{x}^+ - \bar{x}^+ = \big(A\hat{x} + B(\bar{u} + Ke) + \delta\big) - (A\bar{x} + B\bar{u}) = (A + BK)e + \delta = A_K e + \delta$$

3. **내부 튜브 RPI 집합 $S$**: $\rho(A_K) < 1$이고 $\Delta$가 C-set이므로 최소 RPI 집합 $S$가 존재한다.

$$A_K S \oplus \Delta = S \iff S = \bigoplus_{j=0}^{\infty} A_K^j \Delta$$

- **Proposition 5.3**: 초기 조건 $\hat{x}(0) \in \{\bar{x}(0)\} \oplus S$ (예: $\bar{x}(0) = \hat{x}(0)$)이면, 모든 $i \ge 0$에 대해

$$\hat{x}(i) \in \{\bar{x}(i)\} \oplus S, \qquad u(i) = \bar{u}(i) + Ke(i) \in \{\bar{u}(i)\} \oplus KS$$

4. **이중 튜브 결합과 제약 축소(Constraint Tightening)**: 실제 상태는 $x = \bar{x} + e + x_e$이므로,

$$x(i) \in \{\bar{x}(i)\} \oplus \Gamma, \qquad \Gamma := S \oplus \Sigma$$

따라서 공칭 MPC 문제 $\bar{\mathbb{P}}_N(\bar{x})$에서 다음의 **축소된 제약집합**을 부과하면 실제 상태와 입력의 하드 제약($x \in \mathbb{X}, u \in \mathbb{U}$)이 모든 시간과 외란 실현에 대해 보장된다.

$$\bar{x}(k) \in \bar{\mathbb{X}} \subseteq \mathbb{X} \ominus \Gamma = \mathbb{X} \ominus (S \oplus \Sigma), \qquad \bar{u}(k) \in \bar{\mathbb{U}} \subseteq \mathbb{U} \ominus KS$$

> **Ch. 3(상태 피드백 튜브 MPC)과의 결정적 차이**: Ch. 3에서는 상태와 입력 제약 축소에 동일한 불변 집합 $Z$가 사용되었으나($\mathbb{X} \ominus Z$, $\mathbb{U} \ominus KZ$), Ch. 5의 출력 피드백에서는 **상태 제약은 외부 튜브 $\Gamma = S \oplus \Sigma$로 축소**하고, **입력 제약은 내부 튜브 $KS$로만 축소**한다. 보조 제어기 $K(\hat{x}-\bar{x})$가 추정 오차 $x_e$가 아니라 편차 $e = \hat{x}-\bar{x}$에만 비례하기 때문이다.

---

### 4.3 출력 MPC의 지수 안정성 및 결합 오차 집합 ($H\Phi$)
공칭 최적 제어 문제 $\bar{\mathbb{P}}_N(\bar{x})$는 표준 2차 비용함수 $\ell(\bar{x}, \bar{u}) = \frac{1}{2}(\lvert \bar{x} \rvert_Q^2 + \lvert \bar{u} \rvert_R^2)$, 종단 비용 $V_f(\bar{x}) = \frac{1}{2}\lvert \bar{x} \rvert_{P_f}^2$, 종단 집합 $\bar{\mathbb{X}}_f \subseteq \bar{\mathbb{X}}$로 정의되며, 공칭 MPC 제어법칙 $\bar{\kappa}_N(\bar{x}) := \bar{u}^0(0; \bar{x})$와 실제 적용 입력 $\kappa_N(\hat{x}, \bar{x}) := \bar{\kappa}_N(\bar{x}) + K(\hat{x} - \bar{x})$를 생성한다 (Algorithm 5.5).

- **Proposition 5.6 (Exponential Stability of Output MPC)**: 합성 상태 $\xi := (\hat{x}, \bar{x})$에 대해 목표 집합 $\mathcal{A} := S \times \{0\}$는 흡인 영역 $(\bar{\mathcal{X}}_N \oplus S) \times \bar{\mathcal{X}}_N$에서 **지수 안정(Exponentially Stable)**하다.
  - **증명 스케치**: 공칭 시스템의 지수 안정성으로부터 $\lvert \bar{x}(i) \rvert \le c \lvert \bar{x}(0) \rvert \gamma^i$ ($\gamma \in (0, 1)$). 또한 $\hat{x} = \bar{x} + e$ ($e \in S$)이므로 집합 $S$까지의 거리 $d(\hat{x}, S) = d(\bar{x} + e, S) \le d(\bar{x}+e, e) = \lvert \bar{x} \rvert$가 성립한다. 따라서

$$\lvert \xi(i) \rvert_{\mathcal{A}} = \lvert \hat{x}(i) \rvert_S + \lvert \bar{x}(i) \rvert \le 2\lvert \bar{x}(i) \rvert \le 2c\lvert \bar{x}(0) \rvert \gamma^i \le 2c\lvert \xi(0) \rvert \gamma^i$$

- **더 타이트한 실제 수렴 집합 $H\Phi \subseteq \Gamma$**: $\Gamma = S \oplus \Sigma$는 $e$와 $x_e$를 독립 최악값으로 합산하므로 보수적이다. 결합 오차 상태 $\eta := (x_e, e)$와 합성 외란 $\phi := (w, \nu) \in \Psi := \mathbb{W} \times \mathbb{N}$에 대해 연립 오차 시스템을 구성하면,

$$\eta^+ = A_e \eta + B_e \phi, \qquad A_e := \begin{bmatrix} A_L & 0 \\ LC & A_K \end{bmatrix}, \quad B_e := \begin{bmatrix} I & -L \\ 0 & L \end{bmatrix}$$

$A_e$가 블록 하삼각 행렬이므로 $\rho(A_e) = \max\{\rho(A_L), \rho(A_K)\} < 1$이다. 따라서 최소 RPI 집합 $\Phi = A_e \Phi \oplus B_e \Psi$가 존재하며, $x(i) = \bar{x}(i) + \begin{bmatrix} I_n & I_n \end{bmatrix}\eta(i)$이므로 실제 상태 $x(i)$는 $\Gamma$보다 작은 집합 $H\Phi$ ($H = [I_n \; I_n]$)로 지수 수렴한다.

---

### 4.4 고차원 시스템에서의 축소 제약 계산 (Support Function 근사)
다면체 집합 연산(Minkowski Sum $\oplus$, Pontryagin Difference $\ominus$)은 $n > 15$에서 수치적으로 불안정하다. 대신 $\mathbb{X}$의 각 선형 부등식 $c' x \le d$에 대해 **지지 함수(Support Function)**를 이용해 보수적 축소량 $\Delta_{\bar{X}}^\infty$를 직접 계산한다.

$$\Delta_{\bar{X}}^\infty = \max_{e \in S} c'e + \max_{x_e \in \Sigma} c'x_e$$

무한 급수를 유한 구간 $N$으로 자르기 위해 $A_K^N \mathbb{W} \subseteq \alpha \mathbb{W}$, $A_L^N \mathbb{N} \subseteq \alpha \mathbb{N}$ ($\alpha \in (0, 1)$)을 만족하는 $N$과 $\alpha$를 찾으면(기하급수 잔여항 보정 $(1-\alpha)^{-1}$), 축소된 제약은 다음과 같이 선형/볼록 최적화로 오프라인 계산된다.

$$c' \bar{x} \le d - (1 - \alpha)^{-1} \Delta_{\bar{X}}^N, \qquad c' \bar{u} \le d - (1 - \alpha)^{-1} \Delta_{\bar{U}}^N$$

여기서 $\Delta_{\bar{X}}^N$과 $\Delta_{\bar{U}}^N$은 각각 유한 합 $\sum_{j=0}^{N-1} c' A_K^j (LC x_e(j) + L\nu(j))$와 $\sum_{j=0}^{N-1} c' A_L^j (w(j) - L\nu(j))$, 그리고 $\sum_{j=0}^{N-1} c' K A_K^j (LC x_e(j) + L\nu(j))$의 최댓값이다.

---

### 4.5 무정상편차 출력 MPC (Offset-Free Output MPC)
지속적인 모델 오차나 느리게 변하는 외란 하에서 제어 변수 $r = Hy$가 목표값(Setpoint) $\bar{r}$을 정상상태 오차 없이($r_e := r - \bar{r} \to 0$) 추종하도록 **적분 외란 모델(Integrating Disturbance Model)** $d \in \mathbb{R}^p$를 도입한다.

$$x^+ = Ax + B_d d + Bu + w_x, \qquad d^+ = d + w_d, \qquad y = Cx + C_d d + \nu$$

1. **증강 상태추정기 (Augmented Observer)**: $\zeta := (x, d)$에 대해 증강 행렬을 정의한다.

$$A_e := \begin{bmatrix} A & B_d \\ 0 & I \end{bmatrix}, \quad B_e := \begin{bmatrix} B \\ 0 \end{bmatrix}, \quad C_e := \begin{bmatrix} C & C_d \end{bmatrix}$$

$(A_e, C_e)$가 가검출(Detectable)이면(충분조건: $(A, C)$ 가검출 및 $C_d$ 가역, 필요충분조건은 Lemma 1.8), $\rho(A_e - LC_e) < 1$인 $L = \begin{bmatrix} L_x \\ L_d \end{bmatrix}$로 추정기 $\hat{\zeta}^+ = A_e \hat{\zeta} + B_e u + L(y - C_e \hat{\zeta})$를 구성한다. 추정 오차 $\zeta_e := \zeta - \hat{\zeta}$는 RPI 집합 $\Phi = A_{eL}\Phi \oplus \mathbb{W}_e$에 머무르며, 사영을 통해 $x_e \in \Sigma_x$, $d_e \in \Sigma_d$를 얻는다.

2. **제어 불가능한 외란 채널의 분리**: $\hat{d}^+ = \hat{d} + \delta_d$ ($\delta_d := L_d y_e \in \Delta_d$)는 제어 불가능하므로, 공칭 모델은 $\hat{d}$를 상수로 고정한 $\bar{x}^+ = A\bar{x} + B_d \hat{d} + B\bar{u}$, $\bar{d}^+ = \bar{d}$를 사용한다. 그러면 편차 $e = \hat{x} - \bar{x}$는 $e^+ = A_K e + \delta_x$ ($\delta_x \in \Delta_x := L_x(C_e \Phi \oplus \mathbb{N})$)를 따르며, $S = A_K S \oplus \Delta_x$, $\Gamma = S \oplus \Sigma_x$가 된다.

3. **목표 평형점 계산 (Target Calculation)**: 매 스텝 현재 외란 추정치 $\hat{d}$와 목표값 $\bar{r}$에 대해 정상상태 평형 쌍 $(\bar{x}_s, \bar{u}_s)(\hat{d}, \bar{r})$을 푼다.

$$(\bar{x}_s, \bar{u}_s)(\hat{d}, \bar{r}) = \arg\min_{\bar{x}, \bar{u}} \Big\{ L(\bar{x}, \bar{u}) \;\Big|\; \bar{x} = A\bar{x} + B_d \hat{d} + B\bar{u},\; H(C\bar{x} + C_d \hat{d}) = \bar{r},\; \bar{x} \in \bar{\mathbb{X}},\; \bar{u} \in \bar{\mathbb{U}} \Big\}$$

등식 제약의 해 존재 조건은 $\begin{bmatrix} I - A & -B \\ HC & 0 \end{bmatrix}$가 Full Row Rank를 갖는 것이다.

4. **느리게 변하는 $\hat{d}$ 하의 수렴성 및 재귀적 실현 가능성 (Section 5.5.3)**:
   - 공칭 가치함수 $V_N^0(\bar{x}, \hat{d}, \bar{r})$는 고정된 $\hat{d}$에서 지수 감소를 만족하지만, 실제 다음 스텝에서는 $\hat{d}^+ = \hat{d} + \delta_d$로 목표점이 이동한다.
   - Proposition 3.4의 연속성 논증에 의해 $\mathcal{K}_\infty$ 함수 $\sigma(\cdot)$가 존재하여 다음 ISS형 감소 부등식이 성립한다.

$$V_N^0(\bar{x}^+, \hat{d}^+, \bar{r}) \le \gamma V_N^0(\bar{x}, \hat{d}, \bar{r}) + \sigma(\lvert \delta_d \rvert), \qquad \gamma := 1 - \frac{c_1}{c_2} \in (0, 1)$$

   - 따라서 $\lvert \bar{x}(i) - \bar{x}_s(\hat{d}(i), \bar{r}) \rvert$는 점근적으로 반경 $c = [\sigma(\lvert \delta_d \rvert)/(1-\gamma)]^{1/2}$인 집합 $\mathcal{C}$로 수렴하며, 실제 상태는 $\{\bar{x}_s(\hat{d}(i), \bar{r})\} \oplus \mathcal{C} \oplus S \oplus \Sigma_x$로 수렴한다. 외란($\mathbb{W}, \mathbb{N} \to \{0\}$)이 사라지면 $\mathcal{C}, S, \Sigma_x \to \{0\}$이 되어 **완전한 무정상편차 추종($r - \bar{r} \to 0$)**을 달성한다.
   - **재귀적 실현 가능성 조건**: 종단 집합 $\bar{\mathbb{X}}_f(\bar{x}_s) = \{x \mid V_f(x - \bar{x}_s) \le c\}$에서 종단 제어기 $\kappa_f$가 상태를 엄격히 내부의 수축 집합 $\{V_f \le e\}$ ($e < c$)로 보낸다면, $\hat{d} \mapsto \bar{x}_s(\hat{d}, \bar{r})$의 균등 연속성에 의해 **$\lvert \delta_d \rvert$가 충분히 작을 때** $\bar{x}_N^+$가 이동된 종단 집합 $\bar{\mathbb{X}}_f(\bar{x}_s(\hat{d}^+, \bar{r}))$ 안에 머물러 재귀적 실현 가능성이 보장된다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 입력 제약 축소에는 $\Gamma = S \oplus \Sigma$가 아니라 $S$만 등장하는가?**
> - *생각해볼 점*: 실제 상태 제약은 $\bar{\mathbb{X}} = \mathbb{X} \ominus (S \oplus \Sigma)$로 추정 오차 집합 $\Sigma$가 포함되는데, 입력 제약은 왜 $\bar{\mathbb{U}} = \mathbb{U} \ominus KS$로 $\Sigma$가 직접 보이지 않는가?
> - *핵심 힌트 및 해설*: 실제 플랜트에 인가되는 제어 입력은 $u = \bar{u} + K(\hat{x} - \bar{x}) = \bar{u} + Ke$이다. 제어기는 알 수 없는 $x$가 아닌 $\hat{x}$를 피드백하므로 $u - \bar{u} = Ke \in KS$만 발생한다. 물론 $\Sigma$가 완전히 무관한 것은 아니다—$\Sigma$가 커지면 이노베이션 외란 집합 $\Delta = L(C\Sigma \oplus \mathbb{N})$이 커지고, 그 결과 $S = A_K S \oplus \Delta$ 자체가 간접적으로 커져 $KS$를 키운다.

> **고민 2. 결합 오차 집합 $H\Phi$가 왜 $\Gamma = S \oplus \Sigma$보다 작거나 같은가?**
> - *생각해볼 점*: $x - \bar{x} = x_e + e$에서 $\Gamma = S \oplus \Sigma$는 어떤 보수성을 내포하고 있는가?
> - *핵심 힌트 및 해설*: $\Gamma = S \oplus \Sigma$는 $x_e \in \Sigma$를 최대로 만드는 외란 시퀀스 $(w_1, \nu_1)$와 $e \in S$를 최대로 만드는 외란 시퀀스 $(w_2, \nu_2)$를 서로 독립적으로 취해 합한 것과 같다. 반면 실제 물리 시스템에서는 **동일한 외란 $(w, \nu)$**가 $x_e$와 $e$를 동시에 구동한다($B_e = \begin{bmatrix} I & -L \\ 0 & L \end{bmatrix}$에서 측정 잡음 $\nu$가 $x_e$에는 $-L$, $e$에는 $+L$로 반대 부호로 작용함!). 따라서 결합 RPI 집합의 사영 $H\Phi$는 이러한 상관관계(상쇄 효과)를 보존하므로 $H\Phi \subseteq S \oplus \Sigma$로 더 타이트하다.

> **고민 3. Offset-Free MPC에서 관측기 이득 $L_d$를 너무 크게 설계하면 어떤 부작용이 생기는가?**
> - *생각해볼 점*: 외란 $d$를 빨리 추정하려고 $L_d$를 키우면 재귀적 실현 가능성과 수렴 반경 $\mathcal{C}$에 어떤 일이 벌어지는가?
> - *핵심 힌트 및 해설*: $\delta_d = L_d y_e = L_d(C_e \zeta_e + \nu)$이므로 $L_d$가 커지면 측정 잡음 $\nu$가 증폭되어 $\Delta_d$와 $\lvert \delta_d \rvert$가 커진다. 그러면 매 스텝 목표 평형점 $\bar{x}_s(\hat{d}, \bar{r})$이 급격히 요동쳐 (1) 종단 집합 이동에 따른 재귀적 실현 가능성 조건 $\lvert \delta_d \rvert \le a$가 깨질 수 있고, (2) 점근 오차 반경 $c = [\sigma(\lvert \delta_d \rvert)/(1-\gamma)]^{1/2}$가 커진다. 따라서 외란 추정기 대역폭은 "빠른 외란 추적"과 "재귀적 실현 가능성 및 잡음 억제" 사이의 트레이드오프로 조율해야 한다.

> **고민 4. 비선형 시스템에서 MHE + MPC 결합(Ch. 4.6)과 Ch. 5의 출력 튜브 MPC는 어떻게 다른가?**
> - *생각해볼 점*: 선형 출력 튜브 MPC는 하드 제약 만족을 보장하지만, 비선형 시스템으로 그대로 확장하기 어려운 이유는 무엇인가?
> - *핵심 힌트 및 해설*: 선형 시스템에서는 $x_e = x - \hat{x}$와 $e = \hat{x} - \bar{x}$의 오차 동역학이 공칭 궤적 $(\bar{x}, \bar{u})$과 분리(Decoupled)되어 오프라인으로 단일 불변 집합 $\Sigma, S$를 계산할 수 있다. 비선형 시스템에서는 선형화 오차와 야코비안이 상태에 의존해 추정 오차와 제어 입력이 강하게 결합되므로, Ch. 4.6처럼 ISS-Lyapunov 기반의 내재적 강인성(Inherent Robustness) 분석이나 Copp & Hespanha (2014)의 동시 Min-Max 추정-제어 접근이 필요하다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 3 (Tube MPC) & Ch. 4 (State Estimation) 통합**: Ch. 3의 상태 피드백 튜브 MPC와 Ch. 4의 상태추정 이론을 실제 출력 피드백 환경으로 통합한 완성형 아키텍처이다.
- **최신 로보틱스·제어 연구 연결**:
  - **Mayne et al. (2006, 2009)**의 시불변/시변 출력 튜브 MPC는 드론·자율주행 차량의 센서 잡음 하 안전 제약 제어(Safety-Critical Control)의 표준 기준선이 되었다.
  - **Limon et al. (2008), Ferramosca et al. (2009)**의 Tracking MPC (인공 평형점 $x_s$를 최적화 변수로 포함)는 본 챕터 5.5절의 목표점 이동 시 재귀적 실현 가능성 상실 문제를 근본적으로 해결하는 방향으로 발전하였다.
  - **Pannocchia & Rawlings (2003)**의 Offset-Free MPC 외란 모델링 프레임워크는 산업 공정 제어(MPC)와 로봇 외력 보상(Disturbance Observer + MPC)의 핵심 이론적 토대이다.

## 7. 핵심 정리 체크리스트
- [ ] 하이퍼상태(Hyperstate) 제어가 어려운 이유와 이중 튜브(Inner Tube $S$, Outer Tube $\Gamma = S \oplus \Sigma$)가 이를 어떻게 우회하는지 설명할 수 있다.
- [ ] $x_e^+ = A_L x_e + w_e$와 $e^+ = A_K e + \delta$를 직접 유도하고, $\Sigma$, $\Delta$, $S$, $\Gamma$의 포함 관계를 쓸 수 있다.
- [ ] 상태 제약은 $\mathbb{X} \ominus (S \oplus \Sigma)$로, 입력 제약은 $\mathbb{U} \ominus KS$로 축소되는 이유를 수식으로 설명할 수 있다.
- [ ] Offset-Free MPC에서 증강 관측기 $(A_e, C_e)$의 가검출 조건과 Target Calculation, 그리고 $\lvert \delta_d \rvert$가 재귀적 실현 가능성에 미치는 영향을 설명할 수 있다.
