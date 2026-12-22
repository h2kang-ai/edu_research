---
id: "book-mpc-ch04"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 4"
title: "Ch. 4 상태추정과 이동 지평선 추정 (State Estimation: Full Information Estimation · MHE · EKF/UKF)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["estimation", "control-optimal"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["FIE", "MHE", "i-IOSS", "Arrival Cost", "Filtering Update", "Smoothing Update", "EKF", "UKF", "ISS Lyapunov", "RGAS"]
summary: "비선형·제약 시스템의 전체 정보 추정(FIE)과 이동 지평선 추정(MHE)의 강인 전역 점근 안정성(RGAS)을 i-IOSS 기반으로 증명하고, 도착 비용 근사(Filtering/Smoothing Update), 유계 외란 분석, EKF/UKF 비교 및 MHE-MPC 결합 안정성까지 체계화한 챕터."
relations:
  - target: "book-mpc-ch01"
    type: "extends"
    label: "KF → 제약 비선형 MHE"
  - target: "book-state-estimation-ch04"
    type: "compares_with"
    label: "배치 MAP/EKF vs MHE"
---

## 1. 챕터 핵심 요약
> 이 챕터는 잡음이 섞인 비선형 동적 시스템 $x^+ = f(x, w), \; y = h(x) + v$에서 측정 시퀀스로부터 상태를 추정하는 최적화 기반 이론을 정립합니다. 먼저 이론적 기준점인 **전체 정보 추정(FIE, Full Information Estimation)**이 비선형 검출가능성 조건인 **i-IOSS(Incremental Input/Output-to-State Stability)** 하에서 **강인 전역 점근 안정(RGAS)**임을 증명하고, 선형 레귤레이션과의 쌍대성을 정리합니다. 이어서 온라인 계산 가능성을 확보한 **이동 지평선 추정(MHE, Moving Horizon Estimation)**에서 과거 데이터를 요약하는 **사전 가중치(Prior Weighting)가 도착 비용(Arrival Cost)의 하계(Underbound)**가 되어야 함을 증명하며, 제약조건 처리, 필터링/스무딩 업데이트(이중 계산 보정), 유계 외란 하의 RAS, 그리고 EKF/UKF의 단기 지평선 증후군(Short Horizon Syndrome) 대비 MHE의 우월성 및 MHE-MPC 폐루프 결합 안정성(ISS-Lyapunov)까지 완결합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 315" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="이동 지평선 추정(MHE) 슬라이딩 윈도우, 도착 비용 근사 및 제약 최적화 구조">
    <defs>
      <marker id="arrow-ch04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch04-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed"/>
      </marker>
      <marker id="arrow-ch04-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Timeline header -->
    <rect x="16" y="16" width="848" height="106" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="37" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Sliding Measurement Horizon &amp; Arrival Cost Decomposition</text>

    <!-- Past Window -->
    <rect x="36" y="52" width="290" height="52" rx="8" fill="#f3e8ff" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="5,3"/>
    <text x="181" y="73" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b21b6">Past Data: y(0), ..., y(T - N - 1)</text>
    <text x="181" y="92" text-anchor="middle" font-size="10.5" fill="#6d28d9">Summarized by Prior Weight Γ_{T-N}(χ(T-N)) ≤ Z̃_{T-N}</text>

    <!-- Active Window -->
    <rect x="348" y="52" width="496" height="52" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="596" y="73" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">Active MHE Window (Length N): y(T - N), ..., y(T - 1)</text>
    <text x="596" y="92" text-anchor="middle" font-size="10.5" fill="#1e40af">Optimize χ(T-N) and ω = (ω(T-N), ..., ω(T-1))  |  ν(i) = y(i) - h(χ(i))</text>

    <!-- Connector arrow from Past to Active -->
    <line x1="326" y1="78" x2="346" y2="78" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-ch04-purple)"/>

    <!-- Lower Flow: Prior Update, MHE NLP, Output -->
    <!-- Prior Update Block -->
    <rect x="16" y="158" width="265" height="136" rx="10" fill="#faf5ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="148" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">Arrival Cost Approximation</text>
    <text x="148" y="201" text-anchor="middle" font-size="10.5" fill="#6d28d9">• Filtering Update: x̂(T-N | T-N), P^-(T-N)</text>
    <text x="148" y="220" text-anchor="middle" font-size="10.5" fill="#6d28d9">• Smoothing Update: x̂(T-N | T-2),</text>
    <text x="148" y="236" text-anchor="middle" font-size="10" fill="#7c3aed">  minus double-counted y_{T-N:T-2}</text>
    <rect x="34" y="250" width="229" height="30" rx="6" fill="#ede9fe" stroke="#8b5cf6" stroke-width="1"/>
    <text x="148" y="269" text-anchor="middle" font-size="10.5" font-weight="600" fill="#4c1d95">Key: Γ_k(p) ≤ Z̃_k(p) (Underbound)</text>

    <!-- MHE Optimization Block -->
    <rect x="322" y="158" width="320" height="136" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="482" y="180" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Constrained MHE Optimization</text>
    <text x="482" y="202" text-anchor="middle" font-size="11" fill="#047857">min Γ_{T-N}(χ(T-N)) + Σ ℓ_i(ω(i), ν(i))</text>
    <text x="482" y="222" text-anchor="middle" font-size="10.5" fill="#065f46">s.t. χ^+ = f(χ, ω),  y = h(χ) + ν</text>
    <rect x="344" y="238" width="276" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.3"/>
    <text x="482" y="255" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">Physical Constraints (Assump. 4.26)</text>
    <text x="482" y="271" text-anchor="middle" font-size="10" fill="#78350f">χ(i) ∈ X_i (e.g., c ≥ 0), ω(i) ∈ W_i, ν(i) ∈ V_i</text>

    <!-- Output & MPC Block -->
    <rect x="684" y="158" width="180" height="136" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
    <text x="774" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Optimal Estimate</text>
    <text x="774" y="204" text-anchor="middle" font-size="11.5" font-weight="700" fill="#059669">x̂(T) := x̂(T | T)</text>
    <line x1="704" y1="220" x2="844" y2="220" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="774" y="242" text-anchor="middle" font-size="11" font-weight="600" fill="#1e293b">→ MPC Regulator</text>
    <text x="774" y="261" text-anchor="middle" font-size="10" fill="#475569">u = κ_N(x̂(T))</text>
    <text x="774" y="278" text-anchor="middle" font-size="10" font-weight="600" fill="#2563eb">Combined RAS (Thm. 4.48)</text>

    <!-- Vertical / Horizontal Connectors -->
    <line x1="148" y1="104" x2="148" y2="156" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="4,2" marker-end="url(#arrow-ch04-purple)"/>
    <line x1="482" y1="104" x2="482" y2="156" stroke="#1e293b" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
    <line x1="281" y1="226" x2="320" y2="226" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-ch04-purple)"/>
    <line x1="642" y1="226" x2="682" y2="226" stroke="#059669" stroke-width="2" marker-end="url(#arrow-ch04-green)"/>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 4 이동 지평선 추정(MHE) 아키텍처: 과거 측정 정보를 도착 비용 하계 $\Gamma_{T-N}$으로 요약하고, 최근 $N$개 측정창에서 비선형 동역학과 물리적 제약($\mathbb{X}_i, \mathbb{W}_i, \mathbb{V}_i$)을 동시에 최적화하여 강인 상태추정치 $\hat{x}(T)$를 생성</p>
</div>

## 3. 개념적 동기 및 물리적 직관
- **왜 EKF/UKF가 아닌 MHE인가?**: 확장 칼만 필터(EKF)와 무향 칼만 필터(UKF)는 매 스텝 **단 하나의 최신 측정치($N=1$)만 반영**하는 1스텝 재귀 필터로, 비선형성이 강하거나 초기 오차가 클 때 국소 선형화 오차가 누적되어 발산하거나 물리적으로 불가능한 음의 농도·압력을 추정하는 **단기 지평선 증후군(Short Horizon Syndrome)**에 취약합니다. 반면 MHE는 최근 $N$개 측정 시퀀스를 비선형 모델과 물리적 제약조건($x \ge 0$ 등) 하에서 동시 최적화함으로써 큰 초기 외란에서도 정확히 회복합니다.
- **제어와 추정의 안정성 증명 차이**: Ch. 2의 레귤레이터는 최적 비용 $V_N^0(x)$가 시간에 따라 **단조 감소**하므로 그 자체가 Lyapunov 함수가 됩니다. 그러나 상태추정(FIE)은 시간이 지날수록 측정 데이터가 누적되므로 최적 비용 $V_T^0$가 **단조 비감소(Non-Decreasing)**합니다. 따라서 추정 안정성은 비용함수의 상계(참 궤적의 비용 $V_\infty$)와 비선형 검출가능성(**i-IOSS**)을 결합해 증명합니다.

### 주요 기호 및 공간 정의 요약표

| 기호 | 대응 역할 (Table 4.1) | 의미 및 물리적 해석 |
| :--- | :--- | :--- |
| $(x, w, y, v)$ | 실제 시스템 변수 | 참 상태, 공정 외란, 측정 출력($y = h(x) + v$), 측정 잡음 |
| $(\chi, \omega, \eta, \nu)$ | 최적화 결정 변수 | 상태·외란 결정 변수, 모델 출력($\eta = h(\chi)$), 측정 적합 오차($\nu = y - h(\chi)$) |
| $(\hat{x}, \hat{w}, \hat{y}, \hat{v})$ | 최적 추정치 | 최적화 해 $\hat{x}(T) := \hat{x}(T \mid T)$ (예측 형식 기준: $y(0), \dots, y(T-1)$ 사용) |
| $Z_T(p), \; \tilde{Z}_T(p)$ | 도착 비용 (Arrival Cost) | 시각 $T$에 상태 $p$에 도달하는 FIE / MHE 최소 과거 누적 비용 |
| $\Gamma_k(p)$ | 사전 가중치 (Prior Weighting) | MHE 윈도우 시작점 $T-N$에서 과거 정보를 요약하는 비용항 |
| i-IOSS / FSO | 비선형 검출·관측가능성 | 증분 입력/출력-상태 안정성(검출가능성 일반화) 및 최종 상태 관측가능성 |
| $a \vee b$ | $\max(a, b)$ | 유계 외란 분석(Sec. 4.4)에서 사용하는 최대값 표기 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 전체 정보 추정(FIE), i-IOSS 및 RGAS 안정성 증명 (Sec. 4.2)
시각 $T$까지 수집된 모든 측정치 $\mathbf{y} = (y(0), \dots, y(T-1))$와 초기 사전 정보 $\bar{x}_0$에 대한 **전체 정보 추정(FIE)** 문제는 다음과 같습니다(Eq. 4.2–4.3).

$$V_T(\chi(0), \boldsymbol{\omega}) = \ell_x(\chi(0) - \bar{x}_0) + \sum_{i=0}^{T-1} \ell_i(\omega(i), \nu(i)), \quad \text{s.t.} \; \chi^+ = f(\chi, \omega), \; y = h(\chi) + \nu$$

**비선형 검출가능성 — i-IOSS (Definition 4.1, Eq. 4.4)**:
임의의 두 초기 상태 $z_1, z_2$와 두 외란열 $\mathbf{w}_1, \mathbf{w}_2$에 대해 $\psi_1 \in \mathcal{KL}$ 및 $\gamma_w, \gamma_v \in \mathcal{K}$가 존재하여 다음을 만족하면 시스템을 **i-IOSS**라 합니다.

$$\lvert x(k; z_1, \mathbf{w}_1) - x(k; z_2, \mathbf{w}_2) \rvert \le \psi_1(\lvert z_1 - z_2 \rvert, k) + \gamma_w\left(\Vert \mathbf{w}_1 - \mathbf{w}_2 \Vert_{0:k-1}\right) + \gamma_v\left(\Vert h(\mathbf{x}_1) - h(\mathbf{x}_2) \Vert_{0:k-1}\right)$$

- **의미**: 두 궤적의 외란과 출력이 서로 가까워지면($w_1 \to w_2, \; y_1 \to y_2$), 초기 상태가 다르더라도 상태 궤적이 결국 일치($x_1(k) \to x_2(k)$)합니다(Proposition 4.2). 선형 시스템에서는 $(A, C)$ 검출가능성과 **정확히 동치**입니다.

**FIE의 RGAS 증명 흐름 (Proposition 4.9 & Theorem 4.10)**:
외란 $(\mathbf{w}, \mathbf{v})$가 $\beta$-수렴(Assumption 4.6)하고 단계 비용이 양의 정부호(Assumption 4.7)일 때:
1. **최적 비용의 균일 상계**: 참 초기 상태 $x(0)$와 참 외란 $\mathbf{w}$는 FIE의 실현 가능 해이므로, 모든 $T \ge 0$에 대해 $V_T^0 \le V_T(x(0), \mathbf{w}) \le V_\infty \le \overline{\gamma}_x(\lvert x_0 - \bar{x}_0 \rvert) + \overline{\gamma}_w(\Vert (\mathbf{w}, \mathbf{v}) \Vert)$.
2. **추정 오차 유계성**: $\underline{\gamma}_x(\lvert \hat{x}(0 \mid k) - \bar{x}_0 \rvert) \le V_\infty$ 및 $\underline{\gamma}_w(\lvert (\hat{w}, \hat{v}) \rvert) \le V_\infty$를 삼각부등식과 i-IOSS 식에 대입하면 모든 $j \le k$에 대해 $\lvert x(j) - \hat{x}(j \mid k) \rvert \le \phi_x(\lvert x_0 - \bar{x}_0 \rvert) + \phi_w(\Vert (\mathbf{w}, \mathbf{v}) \Vert)$ (Eq. 4.10).
3. **점근 수렴**: 시각 $T$의 최적해를 $T-M$ 문제에 대입하면 $V_{T-M}^0 \le V_T^0 - \sum_{i=T-M}^{T-1} \ell_i(\hat{w}(i \mid T), \hat{v}(i \mid T))$이므로 $\{V_T^0\}$는 단조 비감소·상계 유계 → 수렴합니다. 따라서 최근 $M$구간의 $(\hat{w}, \hat{v}) \to 0$이 되고, i-IOSS를 구간 $[k, k+p]$에 적용하면 $\lvert x(k) - \hat{x}(k) \rvert \to 0$이 증명됩니다.
4. **RGAS 결론 (Eq. 4.9)**:

$$\lvert x(k; x_0, \mathbf{w}) - \hat{x}(k) \rvert \le \phi(\lvert x_0 - \bar{x}_0 \rvert, k) + \phi_w\left(\Vert (\mathbf{w}, \mathbf{v}) \Vert_{0:k-1}\right)$$

---

### 4.2 추정 오차 최적 제어 해석과 선형 쌍대성 (Sec. 4.2.1–4.2.2)
선형 가우시안 모델 $x^+ = Ax + Gw, \; y = Cx + v$의 무잡음 FIE를 추정 오차 $x_e(i \mid T) := x(i) - \hat{x}(i \mid T)$와 초기 오차 $a := x(0) - \bar{x}_0$로 다시 쓰면(Eq. 4.18–4.19):

$$\min_{x_e(0), \mathbf{w}} \frac{1}{2} \left( \Vert x_e(0) - a \Vert_{(P^-(0))^{-1}}^2 + \sum_{i=0}^{T-1} \left( \Vert C x_e(i) \Vert_{R^{-1}}^2 + \Vert w(i) \Vert_{Q^{-1}}^2 \right) \right), \quad \text{s.t.} \; x_e^+ = A x_e + G w$$

전방 DP로 풀면 최적 종단 추정 오차는 $x_e^0(k+1; a) = (A - L_e(k) C) x_e^0(k; a)$를 따르며, $L_e(k) = A P^-(k) C^\top (C P^-(k) C^\top + R)^{-1}$입니다. **Table 4.2의 쌍대 대응표**에 따라 $(A, B, C, Q, R, \Pi(k), K) \leftrightarrow (A^\top, C^\top, G^\top, Q, R, P^-(N-k), -L_e^\top)$가 완벽히 대응하며, **Lemma 4.11**($(A, B)$ 안정화가능 $\iff (A^\top, B^\top)$ 검출가능)을 통해 LQR 리카티 수렴 정리(Theorem 4.12)를 추정기의 지수 수렴으로 즉시 번역할 수 있습니다.

---

### 4.3 이동 지평선 추정(MHE): 영 사전 가중치 vs. 비영 사전 가중치 (Sec. 4.3)
시각 $T > N$에서 최근 $N$개 측정치만 사용하는 MHE 문제(Eq. 4.23)는 다음과 같습니다.

$$\tilde{V}_T(\chi(T-N), \boldsymbol{\omega}) = \Gamma_{T-N}(\chi(T-N)) + \sum_{i=T-N}^{T-1} \ell_i(\omega(i), \nu(i))$$

1. **영 사전 가중치 ($\Gamma_k \equiv 0$, Sec. 4.3.1)**:
   - 과거 데이터를 완전히 버리므로 i-IOSS만으로는 해의 존재성조차 보장되지 않으며, **관측가능성(Observability, Def. 4.13)**과 전역 $\mathcal{K}$-연속성(→ **최종 상태 관측가능성 FSO, Def. 4.14**)이 필요합니다.
   - $N \ge N_o$이면 $k \ge N_o$ 이후 초기 오차항 없이 $\lvert x(k) - \hat{x}(k) \rvert \le \phi_w(\Vert (\mathbf{w}, \mathbf{v}) \Vert_{0:k-1})$로 RGAS가 성립합니다(Theorem 4.18).
2. **비영 사전 가중치와 도착 비용 하계 (Sec. 4.3.2, Assumption 4.22)**:
   - FIE 도착 비용 $Z_T(p)$를 $\Gamma_k = Z_k$로 두면 MHE는 FIE와 완벽히 동치(Lemma 4.20)이나 계산 불가합니다.
   - 대신 MHE 도착 비용 $\tilde{Z}_k(p)$에 대해 **상계(Underbounding)와 하계 조건**을 만족하는 $\Gamma_k(p)$를 선택합니다(Eq. 4.31–4.32).

$$\tilde{V}_k^0 + \underline{\gamma}_p(\lvert p - \hat{x}(k) \rvert) \le \Gamma_k(p) \le \tilde{Z}_k(p)$$

   - **핵심 귀결 (Proposition 4.23)**: 귀납법으로 $\tilde{Z}_T(\cdot) \le Z_T(\cdot)$ 및 $\tilde{V}_T^0 \le V_T^0 \le V_\infty$가 성립합니다!
   - **연결(Concatenation) 증명 (Theorem 4.25)**: $\tilde{V}_T^0 \ge \tilde{V}_{T-N}^0 + \underline{\gamma}_p(\lvert \hat{x}(T-N \mid T) - \hat{x}(T-N \mid T-N) \rvert) + \sum_{i=T-N}^{T-1} \ell_i$ (Eq. 4.35)이므로 수열 $\{\tilde{V}_{T+iN}^0\}$가 수렴하고, 구간 경계의 상태 점프 $w_2(iN-1) := \hat{x}(iN \mid (i+1)N) - \hat{x}(iN \mid iN) \to 0$이 됩니다. 시각 $N, 2N, 3N, \dots$의 MHE 궤적을 이어 붙여 하나의 긴 궤적으로 만들고 MHE-검출가능성(Def. 4.24)을 적용하면 RGAS가 증명됩니다.

---

### 4.4 제약 MHE와 필터링 vs. 스무딩 업데이트 (Sec. 4.3.3–4.3.4)
- **제약 MHE (Assump. 4.26, Thm. 4.28)**: 실제 시스템이 만족하는 물리적 제약 $\chi(i) \in \mathbb{X}_i, \; \omega(i) \in \mathbb{W}_i, \; \nu(i) \in \mathbb{V}_i$를 추가하면 최적화 문제에 사전 물리 지식을 주입할 수 있으며, 실제 궤적이 항상 실현 가능하므로 RGAS 증명이 그대로 유지됩니다. *(주의: 실제 시스템이 위반하는 제약을 추정기에 넣으면 추정치가 참값으로 수렴하지 못합니다.)*
- **선형 제약 시스템의 필터링 업데이트 (Eq. 4.45)**: 무제약 칼만 필터의 도착 비용 $\Gamma_k(z) = \tilde{V}_k^0 + \frac{1}{2} \Vert z - \hat{x}(k) \Vert_{(P^-(k))^{-1}}^2$는 제약 도착 비용의 자동 하계(Underbound)이므로 RGAS를 보장합니다(Corollary 4.31). 단, $N$스텝 전의 필터링 추정치 $\hat{x}(T-N \mid T-N)$을 쓰므로 과거의 나쁜 추정치가 $N$스텝마다 주기적으로 영향을 줄 수 있습니다(Example 4.32).
- **스무딩 업데이트와 이중 계산 보정 (Rao et al. 2001, Eq. 4.47)**:
  대신 최신 데이터가 반영된 스무딩 추정치 $\hat{x}(T-N \mid T-2)$와 RTS 후방 재귀 공분산 $P(T-N \mid T-2)$를 사용하되, 윈도우 내부 데이터 $\mathbf{y}_{T-N:T-2}$가 사전항과 단계 비용에 **이중 계산(Double Counting)**되는 것을 막기 위해 해당 기여분을 정확히 차감합니다.

$$\tilde{Z}_{T-N}^e(z) = \tilde{V}_{T-1}^0 + \frac{1}{2} \Vert z - \hat{x}(T-N \mid T-2) \Vert_{P(T-N \mid T-2)^{-1}}^2 - \frac{1}{2} \Vert \mathbf{y}_{T-N:T-2} - \mathcal{O}_{N-1} z \Vert_{\mathcal{W}_{N-1}^{-1}}^2$$

  여기서 $\mathcal{W}_k = \operatorname{diag}_k(R) + \mathcal{O}_k \operatorname{diag}_k(Q) \mathcal{O}_k^\top$입니다. 무제약 선형에서는 $\tilde{Z}_T^e = Z_T$로 정확히 일치하며, 제약 시에도 유효한 하계로서 더 매끄러운 추정 성능을 냅니다.

---

### 4.5 유계(비수렴) 외란 하의 MHE 안정성 (Sec. 4.4)
외란 $(\mathbf{w}, \mathbf{v})$가 $0$으로 수렴하지 않고 유계($\Vert d \Vert \le \delta$)이기만 하면 FIE 비용이 $V_T \to \infty$로 발산해 기존 상계 논리가 깨집니다. Allan & Rawlings (2017)는 필터링 사전항에 **감쇠 가중 계수 $\mu > 0$**를 곱한 MHE 비용 $V_N = \mu \Gamma(\chi, \bar{x}) + \sum_{k=0}^{N-1} \ell(\omega(k), \nu(k))$로 이를 해결합니다.
- **핵심 조건 — 균일 i-IOSS 축소성 (Assumption 4.36, Eq. 4.49–4.50)**: 국소 지수 검출가능성에 해당하는 두 축소 조건 $\gamma_d(2\underline{\gamma}_s^{-1}(2\mu \overline{\gamma}_a(s))) \le \lambda s$와 $\beta(s, T) \le \lambda s$ ($\lambda \in (0, 1)$)를 가정합니다.
- **이름 없는 보조정리 (Proposition 4.38) 및 RAS 정리 (Theorem 4.39)**:
  지평선 길이 $N \ge T$를 충분히 길게, 사전 가중치 $\mu$를 충분히 작게 선택하면 $N$스텝마다 추정 오차가 축소 계수 $\eta \in (0, 1)$만큼 기하급수적으로 줄어듭니다($\lvert e(k + jN) \rvert \le \eta^j \phi_x(\lvert e_a \rvert) \vee \gamma_e(\Vert d \Vert)$).
- **선형 시스템 명시적 상계 (Example 4.40, Eq. 4.55–4.56)**:
  $\mu \le \frac{1}{8} \left(\frac{a_\ell}{a_\Gamma a_d^2}\right) \lambda^2$, $T \ge \max\left(1, \frac{\ln(\lambda / (3c))}{\ln \rho}\right)$로 $\mu$와 지평선 $N$을 구체적으로 산출할 수 있습니다.

---

### 4.6 EKF · UKF vs. MHE 비교 및 MHE-MPC 결합 안정성 (Sec. 4.5–4.6)

| 추정기 | 핵심 메커니즘 | 제약조건 처리 | 비선형·큰 초기오차 대응 | 계산량 |
| :--- | :--- | :--- | :--- | :--- |
| **EKF** | 1차 야코비안 선형화($A(k), G(k), C(k)$) 후 KF 적용 | 불가 (사후 클리핑 시 물리 모순 발생) | 취약 (발산·음의 농도 추정, Ex. 4.41) | 매우 낮음 ($O(n^3)$) |
| **UKF** | 결정론적 시그마 포인트($z^i, w_i$) 비선형 전파 (미분 불필요) | 시그마 포인트 스케일링/포화 시에도 위반 잔존 | EKF보다 우수하나 $N=1$ 단기 지평선 한계 동일 | 낮음 ($O(n^3)$) |
| **MHE** | 최근 $N$스텝 비선형 제약 최적화 + 도착 비용 근사 | **직접·정확 반영** ($\chi \in \mathbb{X}_i, \omega \in \mathbb{W}_i$) | **매우 강인** (큰 초기 외란에서 정확 복원, Fig. 4.7) | 중간~높음 (온라인 QP/NLP) |

**MHE와 MPC의 결합 폐루프 안정성 (Sec. 4.6, Theorem 4.48)**:
추정 오차 $e := x - \hat{x}$가 불연속일 수 있는 제어 법칙 $\kappa_N(\hat{x})$ 안에 들어가므로, 실제 상태 $x$ 대신 **추정 상태 $\hat{x}$의 동역학**으로 변환하여 $e$를 연속 함수 $f$ 내부로 이동시킵니다.

$$\hat{x}^+ = f(\hat{x} + e, \kappa_N(\hat{x}), w) - e^+, \quad d := (e, w, e^+)$$

시스템이 제어 입력 $\mathbf{u}$에 대해 균일한 **i-UIOSS(Def. 4.42)**를 만족해 추정 오차가 유계(Assumption 4.43)이고, MPC 종단 영역이 $\mathbb{X}_f = \operatorname{lev}_\alpha V_f$일 때, 시프트 후보 입력열 $\tilde{\mathbf{u}}$에 대한 $V_N(\cdot, \tilde{\mathbf{u}})$의 연속성만으로도 다음 **ISS-Lyapunov 감소 부등식(Eq. 4.62)**이 성립합니다.

$$V_N^0(\hat{x}^+) \le V_N^0(\hat{x}) - \alpha_1(\lvert \hat{x} \rvert) + \sigma(\Vert d \Vert)$$

따라서 **놀랍게도 $V_N^0(\cdot)$나 $\kappa_N(\cdot)$이 연속일 필요 없이도** 결합 MHE/MPC 폐루프 시스템은 충분히 작은 외란 $\Vert d \Vert \le \delta$ 하에서 강인 점근 안정(RAS)입니다(Theorem 4.48).

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)
> **고민 1. MHE에서 사전 가중치 $\Gamma_k(p)$가 도착 비용 $\tilde{Z}_k(p)$의 상계(Overbound)가 아니라 왜 반드시 하계(Underbound, $\Gamma_k \le \tilde{Z}_k$)여야 하는가?**
> - *생각해볼 점*: 만약 $\Gamma_k(p) > \tilde{Z}_k(p)$이면 Proposition 4.23($\tilde{V}_T^0 \le V_T^0 \le V_\infty$)에 어떤 문제가 생기는가?
> - *핵심 힌트 및 해설*: $\Gamma_k(p)$가 실제 도착 비용보다 크면 과거 정보를 **과신(Overconfidence)**하는 셈이 되어 MHE 비용이 FIE 비용 상계 $V_\infty$를 넘어 무한히 증가할 수 있고, 수렴 증명의 핵심인 $\tilde{V}_T^0 \le V_\infty$가 깨집니다. 반대로 하계 $\Gamma_k(p) \le \tilde{Z}_k(p)$를 유지하면 과거 정보를 보수적으로(분산을 더 크게) 반영하게 되어 새로운 측정 데이터로 오류를 수정할 여지가 남고, $\tilde{V}_T^0 \le V_T^0 \le V_\infty$가 모든 시점에서 보장됩니다.

> **고민 2. 스무딩 업데이트(Eq. 4.47)에서 세 번째 음수 항 $-\frac{1}{2}\Vert \mathbf{y}_{T-N:T-2} - \mathcal{O}_{N-1} z \Vert_{\mathcal{W}_{N-1}^{-1}}^2$을 빼주지 않으면 어떤 현상이 발생하는가?**
> - *생각해볼 점*: 스무딩 추정치 $\hat{x}(T-N \mid T-2)$를 계산할 때 이미 어떤 측정치들이 사용되었는지 그림 4.3(본문 Fig. 4.3)의 시간축을 그려 확인해 보라.
> - *핵심 힌트 및 해설*: $\hat{x}(T-N \mid T-2)$는 $y(0), \dots, y(T-2)$를 모두 사용해 얻은 추정치이므로 윈도우 안의 측정치 $\mathbf{y}_{T-N:T-2}$가 이미 반영되어 있습니다. 이를 빼지 않고 MHE 단계 비용 $\sum_{i=T-N}^{T-1} \ell_i$에 또 더하면 $\mathbf{y}_{T-N:T-2}$가 **두 번 가중**되어 추정치가 과도하게 경직되고, 도착 비용 하계 조건 $\Gamma_{T-N} \le \tilde{Z}_{T-N}$이 깨져 안정성 보장이 무너질 수 있습니다.

> **고민 3. 유계(비수렴) 외란 하의 MHE(Theorem 4.39)에서 왜 지평선 길이 $N$은 충분히 커야 하고($N \ge T$), 사전 가중치 계수 $\mu$는 충분히 작아야 하는가?**
> - *생각해볼 점*: Example 4.40의 두 부등식(Eq. 4.55–4.56)이 물리적으로 무엇을 의미하는지 해석해 보라.
> - *핵심 힌트 및 해설*: $N$이 충분히 길어야($\beta(s, N) \le \lambda s$) 윈도우 시작점의 초기 오차가 i-IOSS 감쇠를 통해 충분히 줄어듭니다. 동시에 사전 가중치 $\mu$가 너무 크면 윈도우 시작점의 낡은 사전 추정치 $\bar{x} = \hat{x}(t-N)$에 집착하여 새로운 $N$개 측정치의 교정 효과를 방해합니다. 따라서 $\mu$를 작게 낮춰 과거 오차의 전파를 억제하고 $N$을 늘려 관측 정보를 확보해야 $N$스텝마다 오차가 확실히 축소($\eta < 1$)됩니다.

> **고민 4. Example 4.41의 가역 화학 반응기에서 EKF에 사후 클리핑($\hat{c}_j \ge 0$)을 적용했는데도 왜 압력 추정치가 실제보다 100배 이상 폭주했는가?**
> - *생각해볼 점*: EKF의 상태 추정치만 $0$으로 잘라낼 때 공분산 $P(k)$와 모델 동역학 일관성에 어떤 일이 생기는가?
> - *핵심 힌트 및 해설*: 사후 클리핑(Clipping)은 최적화 문제의 제약조건으로 일관되게 반영된 것이 아니라 칼만 업데이트 이후 사후적으로 상태만 억지로 투영한 것입니다. 이로 인해 수정된 상태와 공분산 행렬 $P(k)$ 사이의 상관관계가 깨지고, $y = RT(c_A + c_B + c_C)$라는 측정 방정식과의 정합성도 무너집니다. 반면 제약 MHE는 비음수 제약 $c_A, c_B, c_C \ge 0$ 하에서 전체 $N$스텝의 비선형 ODE와 측정 방정식을 동시에 만족하는 최적 궤적을 찾으므로 물리적 일관성을 유지하며 빠르게 수렴합니다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Barfoot *State Estimation for Robotics* Ch. 4와의 비교**: 로보틱스 SLAM의 슬라이딩 윈도우 배치 MAP 추정(SWF, Sliding Window Filter)에서 오래된 포즈를 슈어 보완(Schur Complement)으로 **주변화(Marginalization)**하여 선형 사전항(Prior Factor)을 만드는 과정은 정확히 본 챕터의 **도착 비용(Arrival Cost) 근사**와 수학적으로 동일한 원리입니다. 다만 로보틱스 SWF는 1회 선형화 고정(First-Estimates Jacobian, FEJ)으로 일관성을 지키는 데 초점을 두고, 제어 이론 MHE는 i-IOSS와 하계 조건($\Gamma_k \le \tilde{Z}_k$)으로 강인 점근 안정성(RGAS)을 엄밀히 증명하는 데 초점을 둡니다.
- **Ch. 5 (출력 피드백 MPC)**: 본 챕터 Sec. 4.6의 MHE-MPC 결합 안정성(Theorem 4.48)을 본격적으로 확장하여, 출력 피드백 환경에서의 튜브 MPC 및 옵저버 기반 강인 제어를 다룹니다.
- **실시간 MHE 구현 (Ch. 8)**: 비선형 MHE의 온라인 계산 부담을 줄이기 위해 Real-Time Iteration(RTI) SQP와 Condensing/Riccati 기반 고속 풀이법이 드론·로봇의 고속 상태추정에 널리 응용됩니다.

## 7. 핵심 정리 체크리스트
- [ ] i-IOSS(Definition 4.1)의 수식을 쓰고, 선형 시스템에서 $(A, C)$ 검출가능성과 동치임을 설명할 수 있다.
- [ ] FIE의 최적 비용 $V_T^0$가 단조 비감소·상계 유계임을 이용해 RGAS(Theorem 4.10)를 증명하는 핵심 단계를 서술할 수 있다.
- [ ] MHE의 사전 가중치 $\Gamma_k(p)$가 도착 비용 $\tilde{Z}_k(p)$의 하계(Underbound)여야 하는 이유와, 스무딩 업데이트(Eq. 4.47)에서 이중 계산 보정항의 역할을 설명할 수 있다.
- [ ] 유계(비수렴) 외란 하의 MHE(Theorem 4.39)에서 지평선 길이 $N$과 사전 가중치 $\mu$가 만족해야 할 조건의 물리적 의미를 이해한다.
- [ ] EKF/UKF가 단기 지평선 증후군($N=1$)과 제약 처리 한계로 실패하는 사례를 설명하고, 결합 MHE/MPC가 $V_N^0$의 연속성 없이도 ISS-Lyapunov로 RAS가 되는 원리(Theorem 4.48)를 설명할 수 있다.
