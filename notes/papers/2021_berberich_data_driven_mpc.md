---
id: "paper-2021-berberich-data-driven-mpc"
type: "paper"
title: "Data-Driven Model Predictive Control With Stability and Robustness Guarantees"
authors: ["Julian Berberich", "Johannes Köhler", "Matthias A. Müller", "Frank Allgöwer"]
year: 2021
venue: "IEEE T-AC"
venue_tier: "SCIE-Top"
doi: "10.1109/TAC.2020.3000182"
url: "https://arxiv.org/abs/1906.04679"
pdf_path: "library/papers/2021_berberich_data_driven_mpc_stability_robustness.pdf"
method: ["control-optimal", "control-nonlinear"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation", "safety"]
keywords: ["Data-Driven MPC", "Willems' Fundamental Lemma", "Hankel Matrix", "Persistence of Excitation", "IOSS", "Robust MPC", "Terminal Equality Constraints", "DeePC"]
summary: "Willems' Fundamental Lemma 기반 행켈(Hankel) 행렬 표현에 종단 등식 제약(TEC), 슬랙 변수 및 릿지(Ridge) 정규화, n-스텝 실행을 결합해 순수 데이터기반 출력피드백 MPC 최초로 재귀적 실행가능성과 지수·실용적 지수 안정성을 증명한 논문."
relations:
  - target: "book-modern-robotics-ch11"
    type: "textbook_foundation"
    label: "모델기반 제어 → 데이터기반 MPC"
  - target: "paper-2019-ames-cbf-theory"
    type: "compares_with"
    label: "안전/제약 보장 제어 비교"
  - target: "paper-2019-hwangbo-legged-rl"
    type: "compares_with"
    label: "이론보장 데이터제어 vs RL"
---

## 1. 한 줄 핵심 요약
> 본 논문은 사전 시스템 식별(System Identification) 없이 단일 입출력 데이터 궤적만으로 미지의 LTI 시스템을 제어하는 순수 데이터기반 MPC(Data-Driven MPC)에서, 최초로 **폐루프 재귀적 실행가능성(Recursive Feasibility), 지수 안정성(Exponential Stability), 및 잡음 강인성(Robustness)**을 수학적으로 증명하였다. Willems' Fundamental Lemma의 행켈 행렬(Hankel Matrix) 모델에 종단 등식 제약(TEC)을 결합해 무잡음 환경의 지수 안정성을 보였고, 유계 출력 측정 잡음 환경에서는 슬랙 변수(Slack Variable) $\sigma$, 잡음 스케일 릿지 정규화($\lambda_\alpha \bar{\varepsilon}\Vert \alpha \Vert_2^2 + \lambda_\sigma \Vert \sigma \Vert_2^2$), 그리고 $n$-스텝 멀티스텝 실행을 도입해 잡음 크기에 비례하는 근방으로 수렴하는 **실용적 지수 안정성(Practical Exponential Stability)**을 확립하였다. 4-탱크(Four-Tank) 벤치마크에서 종단 제약이 없는 기존 DeePC 계열 기법이 발산하는 조건에서도 제안 기법은 안정적으로 평형점을 추종함을 검증하였다.

## 2. 대표 블록다이어그램 (Data-Driven Robust n-Step MPC Loop)
<div class="diagram-card">
  <svg viewBox="0 0 900 370" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Berberich et al. 2021 Robust Data-Driven n-Step MPC 블록다이어그램">
    <defs>
      <marker id="arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-slate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <marker id="arrow-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
      </marker>
      <marker id="arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Offline Data Box -->
    <rect x="20" y="18" width="860" height="78" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,4"/>
    <text x="36" y="38" font-size="12" font-weight="700" fill="#475569">OFFLINE PHASE (단일 개루프 데이터 수집 — 사전 시스템 식별 불필요)</text>

    <rect x="36" y="48" width="215" height="38" rx="7" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="143" y="64" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1e3a8a">PE 입력 u^d (Order L+2n)</text>
    <text x="143" y="79" text-anchor="middle" font-size="10.5" fill="#1d4ed8">길이 N, rank(H_{L+2n}(u^d)) = m(L+2n)</text>

    <line x1="251" y1="67" x2="294" y2="67" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow-slate)"/>

    <rect x="298" y="48" width="225" height="38" rx="7" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
    <text x="410" y="64" text-anchor="middle" font-size="11.5" font-weight="600" fill="#92400e">미지 LTI 플랜트 G + 잡음 ε^d</text>
    <text x="410" y="79" text-anchor="middle" font-size="10.5" fill="#b45309">ỹ^d = y^d + ε^d  (‖ε^d_k‖_∞ ≤ ε̄)</text>

    <line x1="523" y1="67" x2="566" y2="67" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow-slate)"/>

    <rect x="570" y="48" width="292" height="38" rx="7" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
    <text x="716" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">행켈 행렬 구축 [H_{L+n}(u^d); H_{L+n}(ỹ^d)]</text>
    <text x="716" y="79" text-anchor="middle" font-size="10.5" fill="#047857">비모수 암묵적 시스템 모델 (Implicit Model)</text>

    <!-- Arrow from Offline Hankel to Online MPC -->
    <path d="M 716 86 L 716 112 L 325 112 L 325 138" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="530" y="108" text-anchor="middle" font-size="10.5" font-weight="600" fill="#047857">행켈 예측 제약 전달 (고정 데이터 행렬)</text>

    <!-- Target Equilibrium -->
    <rect x="16" y="148" width="118" height="72" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="75" y="172" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">목표 평형점</text>
    <text x="75" y="191" text-anchor="middle" font-size="11.5" fill="#1d4ed8">(u^s, y^s)</text>
    <text x="75" y="209" text-anchor="middle" font-size="10" fill="#3b82f6">TEC: (u^s_n, y^s_n)</text>

    <line x1="134" y1="184" x2="158" y2="184" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- Online Robust MPC Optimization Block -->
    <rect x="162" y="142" width="322" height="122" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>
    <text x="323" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="#312e81">강인 데이터기반 MPC 최적화 (Eq. 6)</text>
    <text x="323" y="180" text-anchor="middle" font-size="10.2" fill="#3730a3">min_{α,σ,ū,ȳ} Σ ℓ(ū_k,ȳ_k) + λ_α ε̄‖α‖₂² + λ_σ‖σ‖₂²</text>
    <line x1="176" y1="189" x2="470" y2="189" stroke="#c7d2fe" stroke-width="1"/>
    <text x="323" y="205" text-anchor="middle" font-size="10" fill="#4338ca">• 동역학: [ū; ȳ + σ] = [H(u^d); H(ỹ^d)] α</text>
    <text x="323" y="221" text-anchor="middle" font-size="10" fill="#4338ca">• 초기조건(과거 n스텝): (ū_[-n,-1], ȳ_[-n,-1]) = (u, ỹ)</text>
    <text x="323" y="237" text-anchor="middle" font-size="10" fill="#4338ca">• 종단 제약(TEC): (ū_[L-n,L-1], ȳ_[L-n,L-1]) = (u^s_n, y^s_n)</text>
    <text x="323" y="253" text-anchor="middle" font-size="10" fill="#4338ca">• 입력 제약 ū_k ∈ U,  슬랙 ‖σ_k‖_∞ ≤ ε̄(1 + ‖α‖₁)</text>

    <!-- Multistep Execution Arrow -->
    <line x1="484" y1="196" x2="530" y2="196" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
    <text x="507" y="185" text-anchor="middle" font-size="10" font-weight="600" fill="#1e40af">ū*_[0,n-1]</text>

    <!-- n-Step Actuator / Hold Block -->
    <rect x="534" y="162" width="118" height="68" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.8"/>
    <text x="593" y="185" text-anchor="middle" font-size="11.5" font-weight="700" fill="#14532d">n-스텝 개루프 인가</text>
    <text x="593" y="203" text-anchor="middle" font-size="10.5" fill="#166534">u_[t,t+n-1] 적용</text>
    <text x="593" y="219" text-anchor="middle" font-size="10" fill="#15803d">(t ← t + n 갱신)</text>

    <line x1="652" y1="196" x2="684" y2="196" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- Plant Block -->
    <rect x="688" y="162" width="128" height="68" rx="8" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="752" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">미지 LTI 플랜트 G</text>
    <text x="752" y="203" text-anchor="middle" font-size="10.5" fill="#c2410c">x_{k+1} = Ax_k + Bu_k</text>
    <text x="752" y="219" text-anchor="middle" font-size="10.5" fill="#c2410c">y_k = Cx_k + Du_k</text>

    <!-- Noise Summing Junction -->
    <line x1="816" y1="196" x2="844" y2="196" stroke="#475569" stroke-width="2" marker-end="url(#arrow-slate)"/>
    <circle cx="858" cy="196" r="13" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
    <text x="858" y="201" text-anchor="middle" font-size="15" font-weight="700" fill="#dc2626">+</text>

    <!-- Online Noise Arrow -->
    <line x1="858" y1="138" x2="858" y2="179" stroke="#dc2626" stroke-width="1.8" marker-end="url(#arrow-red)"/>
    <text x="858" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#dc2626">측정 잡음 ε_k</text>
    <text x="858" y="136" text-anchor="middle" font-size="9.5" fill="#b91c1c">‖ε_k‖_∞ ≤ ε̄</text>

    <!-- Feedback Loop to Past n-step Window -->
    <path d="M 858 209 L 858 318 L 638 318" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#arrow-slate)"/>
    <text x="752" y="309" text-anchor="middle" font-size="10.5" font-weight="600" fill="#334155">잡음 포함 출력 ỹ_k = y_k + ε_k</text>

    <!-- Past n-step I/O Buffer -->
    <rect x="386" y="290" width="248" height="56" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="510" y="311" text-anchor="middle" font-size="10.8" font-weight="700" fill="#0f172a">과거 n-스텝 입출력 버퍼 (관측기 불필요)</text>
    <text x="510" y="331" text-anchor="middle" font-size="10.5" fill="#334155">ξ̃_t = [u_[t-n,t-1]; ỹ_[t-n,t-1]]</text>

    <!-- Input Tap into Buffer -->
    <path d="M 668 196 L 668 274 L 545 274 L 545 288" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-slate)"/>
    <text x="612" y="268" text-anchor="middle" font-size="9.8" fill="#475569">인가 입력 u 기록</text>

    <!-- Feedback Buffer to Online MPC -->
    <path d="M 386 318 L 323 318 L 323 268" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#arrow-slate)"/>
    <text x="268" y="306" text-anchor="middle" font-size="10.2" font-weight="600" fill="#334155">초기 내부상태 고정</text>
  </svg>
  <p class="diagram-caption">그림 1. Berberich et al. (2021) 강인 데이터기반 n-스텝 MPC 아키텍처. 오프라인 PE 데이터로 구축한 행켈 행렬이 동역학 모델을 대체하고, 과거 n-스텝 입출력 창이 상태 추정기 없이 초기 내부상태를 결정한다.</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 연구 동기 및 기존 기법의 한계
모델 예측 제어(MPC)는 입출력 제약조건과 최적 성능 지표를 동시에 다루는 강력한 제어 기법이지만, 전통적으로는 제1원리(First Principles) 또는 시스템 식별(System Identification)을 통해 정확한 수학적 플랜트 모델을 먼저 구축해야 한다. 최근 유한 샘플(Finite-Sample) 시스템 식별 오차 상계를 구해 강인 모델기반 MPC와 결합하려는 시도가 활발하지만, 보수적이지 않은(Non-conservative) 파라미터 추정 오차 상계를 도출하는 것은 여전히 어렵다. 한편 가우시안 프로세스(Gaussian Process) MPC나 적응/학습 기반 MPC는 초기 모델이나 온라인 추정을 필요로 하며 폐루프 이론 보장이 까다롭다.

이에 대한 대안으로 **행동 시스템 이론(Behavioral Systems Theory)**의 Willems' Fundamental Lemma(2005)를 활용해, 사전 식별 없이 과거 측정 궤적의 선형결합만으로 미래 궤적을 예측하는 **순수 데이터기반 MPC**(Yang & Li 2015, Coulson et al. 2019의 DeePC 등)가 주목받았다. 그러나 기존 연구들은 다음과 같은 근본적 한계를 안고 있었다.

- **이론적 안정성·실행가능성 부재**: 종단 성분(Terminal Ingredients: 종단 비용·종단 영역·종단 등식 제약)이나 충분한 예측 구간 하한(Lower Bound)을 포함하지 않아, 개루프 안정 시스템조차 짧은 예측 구간에서 폐루프가 **불안정(발산)**해질 수 있었다.
- **잡음 환경에서의 이중 교란 문제**: 실제 출력 측정 잡음은 (1) 온라인 초기 조건 피드백에 더해지는 **가산 측정 잡음**일 뿐 아니라, (2) 예측 모델 역할을 하는 행켈 행렬 자체를 오염시켜 결정 변수 $\alpha$에 곱해지는 **승산 모델 불확실성(Multiplicative Model Uncertainty)**으로 작용한다. 이에 대한 종단간(End-to-End) 폐루프 안정성 증명은 존재하지 않았다.

본 논문은 **단일 오프라인 PE 입출력 궤적**과 **시스템 차수 $n$의 상한(Upper Bound)**만으로 상태 관측기 없이 동작하는 출력피드백(Output-Feedback) 데이터기반 MPC를 설계하고, 무잡음 환경의 지수 안정성과 유계 잡음 환경의 실용적 지수 안정성을 엄밀히 증명한다.

### 3.2 핵심 기호 체계 (Notation Table)
| 기호 | 차원 / 정의 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $G$, $(A,B,C,D)$ | 미지 LTI 시스템 최소 실현 | 가제어(Controllable)·가관측(Observable) 최소 실현(Minimal Realization) |
| $n$ (및 lag $\nu$) | $n \in \mathbb{N}$ ($\nu \le n$) | 시스템 차수(Order). 행동 이론의 lag $\nu$에 대해 항상 $\nu \le n$이며, 본 논문은 $n$ 또는 $n$의 상한을 사용 |
| $m, p$ | $u_k \in \mathbb{R}^m,\; y_k \in \mathbb{R}^p$ | 제어 입력 차원 $m$, 측정 출력 차원 $p$ |
| $\{u_k^d, y_k^d\}_{k=0}^{N-1}$ | 길이 $N$ 오프라인 궤적 | 예측용 사전 측정 입출력 데이터(잡음 포함 출력은 $\tilde{y}_k^d = y_k^d + \varepsilon_k^d$) |
| $H_L(x)$ | $\mathbb{R}^{dL \times (N-L+1)}$ | 벡터열 $\{x_k\}_{k=0}^{N-1}$ ($x_k \in \mathbb{R}^d$)로 구성된 깊이 $L$ 블록 행켈 행렬 |
| $L$ | $L \ge n$ (명목), $L \ge 2n$ (강인) | MPC 예측 구간(Prediction Horizon). 총 예측 궤적 길이는 과거 $n$스텝 포함 $L+n$ |
| $L+n$ / $L+2n$ | PE 차수(Order) | Willems' Lemma(길이 $L$)는 $L+n$, MPC(길이 $L+n$)는 $L+2n$ 차수의 지속적 여기(PE) 필요 |
| $\alpha(t)$ | $\mathbb{R}^{N-L-n+1}$ | 행켈 행렬 열벡터들의 선형결합 가중치(MPC 핵심 결정 변수) |
| $\sigma(t)$ | $\mathbb{R}^{p(L+n)}$ | 잡음으로 인한 행켈 출력 등식 불일치를 흡수하는 슬랙 변수(Slack Variable) |
| $\lambda_\alpha, \lambda_\sigma$ | $\lambda_\alpha > 0,\; \lambda_\sigma > 0$ | 릿지 정규화 가중치. 비용항은 $\lambda_\alpha \bar{\varepsilon} \Vert \alpha(t) \Vert_2^2 + \lambda_\sigma \Vert \sigma(t) \Vert_2^2$ |
| $\bar{\varepsilon}$ | $\bar{\varepsilon} > 0$ | 가산 출력 측정 잡음의 $\ell_\infty$ 상계 ($\Vert \varepsilon_k^d \Vert_\infty \le \bar{\varepsilon},\; \Vert \varepsilon_k \Vert_\infty \le \bar{\varepsilon}$) |
| $(u^s, y^s)$, $(u_n^s, y_n^s)$ | $\mathbb{R}^{m+p}$, $\mathbb{R}^{n(m+p)}$ | 목표 평형 입출력 쌍 및 이를 $n$회 수직 적층한 종단 등식 제약 벡터 |
| $\ell(\bar{u}, \bar{y})$ | $\Vert \bar{u}-u^s \Vert_R^2 + \Vert \bar{y}-y^s \Vert_Q^2$ | 이차 단계 비용(Stage Cost), 가중 행렬 $Q \succ 0,\; R \succ 0$ |
| $\xi_t, \tilde{\xi}_t$ | $\mathbb{R}^{n(m+p)}$ | 과거 $n$-스텝 입출력 확장 상태 $\xi_t = [u_{[t-n,t-1]}^\top,\; y_{[t-n,t-1]}^\top]^\top$ 및 잡음 측정치 $\tilde{\xi}_t$ |
| $H_{ux},\; c_{\text{pe}}$ | $c_{\text{pe}} = \Vert H_{ux}^\dagger \Vert_2^2$ | 입력-초기상태 적층 행렬 $H_{ux}$의 우측 의사역행렬 노름 제곱(PE 강도의 역수 지표) |
| $W(\cdot),\; V_t$ | $V_t = J_L^*(\tilde{\xi}_t) + \gamma W(\xi_t)$ | IOSS 리아푸노프 함수 $W$와 최적 MPC 가치함수 $J_L^*$를 결합한 합성 리아푸노프 후보 |

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 행동 시스템 이론과 Willems' Fundamental Lemma (Theorem 1)
길이 $N$인 신호열 $\{x_k\}_{k=0}^{N-1}$ ($x_k \in \mathbb{R}^d$)에 대해 깊이(Depth) $L$의 **블록 행켈 행렬(Block Hankel Matrix)** $H_L(x)$는 다음과 같이 정의된다.

$$
H_L(x) := \begin{bmatrix} x_0 & x_1 & \cdots & x_{N-L} \\ x_1 & x_2 & \cdots & x_{N-L+1} \\ \vdots & \vdots & \ddots & \vdots \\ x_{L-1} & x_L & \cdots & x_{N-1} \end{bmatrix} \in \mathbb{R}^{dL \times (N-L+1)}
$$

각 열(Column)은 시간 이동된 길이 $L$짜리 부분 궤적(Window) $x_{[j, j+L-1]}$이다. 다음으로 입력 신호가 시스템의 모든 동적 모드를 충분히 자극함을 정량화하는 **지속적 여기(Persistence of Excitation, PE)**를 정의한다(Definition 1).

> **Definition 1 (Persistence of Excitation)**: 입력열 $\{u_k\}_{k=0}^{N-1}$ ($u_k \in \mathbb{R}^m$)이 행 계수 조건 $\operatorname{rank}(H_L(u)) = mL$을 만족하면, **차수 $L$의 지속적 여기(Persistently Exciting of Order $L$)**라 한다.

이 행 계수 조건이 성립하려면 최소한 열의 개수가 행의 개수 이상이어야 하므로 $N - L + 1 \ge mL$, 즉 데이터 길이 조건 $N \ge (m+1)L - 1$이 필수적이다. 한편 시스템 $G$의 궤적은 최소 실현 $(A, B, C, D)$에 대해 초기상태 $\bar{x} \in \mathbb{R}^n$과 상태열 $\{x_k\}_{k=0}^N$이 존재하여 다음을 만족하는 입출력열 $\{u_k, y_k\}_{k=0}^{N-1}$로 정의된다(Definition 2).

$$
x_{k+1} = A x_k + B u_k, \quad x_0 = \bar{x}, \quad y_k = C x_k + D u_k, \quad k = 0, \dots, N-1
$$

이제 데이터기반 예측의 초석이 되는 **Willems' Fundamental Lemma**의 상태공간 표현(Theorem 1, [12], [16])을 제시하고 그 대수적 성립 원리를 유도한다.

> **Theorem 1 (Willems' Fundamental Lemma)**: $\{u_k^d, y_k^d\}_{k=0}^{N-1}$가 차수 $n$인 LTI 시스템 $G$(최소 실현, 즉 가제어·가관측)의 궤적이고, $u^d$가 **차수 $L+n$의 PE**라 하자. 그러면 임의의 길이 $L$ 시퀀스 $\{\bar{u}_k, \bar{y}_k\}_{k=0}^{L-1}$가 $G$의 유효한 궤적일 **필요충분조건(if and only if)**은 다음 선형 방정식을 만족하는 가중 벡터 $\alpha \in \mathbb{R}^{N-L+1}$가 존재하는 것이다.

$$
\begin{bmatrix} H_L(u^d) \\ H_L(y^d) \end{bmatrix} \alpha = \begin{bmatrix} \bar{u} \\ \bar{y} \end{bmatrix}
$$

**단계별 대수적 유도 (왜 성립하는가?)**:

**Step 1 (필요성 $\Leftarrow$, 선형 시불변성)**: 행켈 행렬의 각 $j$번째 열 $(u^d_{[j, j+L-1]}, y^d_{[j, j+L-1]})$은 시불변성(Time-Invariance)에 의해 시스템 $G$의 유효한 길이-$L$ 궤적이다. 선형성(Linearity)에 의해 유효 궤적들의 임의의 선형결합 $\sum_{j=0}^{N-L} \alpha_j (u^d_{[j,j+L-1]}, y^d_{[j,j+L-1]})$ 역시 반드시 $G$의 궤적이다.

**Step 2 (충분성 $\Rightarrow$, 가제어성 + PE 차수 $L+n$)**: 오프라인 데이터에 대응하는 미지의 내부 상태열을 $x^d$라 하고, 입력 행켈 행렬과 각 부분 궤적의 초기 상태 행렬을 적층한 행렬을 정의하자.

$$
H_{ux}^{(L)} := \begin{bmatrix} H_L(u^d) \\ H_1(x^d_{[0, N-L]}) \end{bmatrix} \in \mathbb{R}^{(mL + n) \times (N-L+1)}
$$

Willems et al. [12, Corollary 2]에 따르면, $(A, B)$가 가제어이고 $u^d$가 차수 $L+n$의 PE이면 $H_{ux}^{(L)}$은 **완전 행 계수(Full Row Rank)** $mL + n$을 갖는다. 따라서 임의의 목표 궤적 $(\bar{u}, \bar{y})$를 생성하는 초기상태 $\bar{x}_0 \in \mathbb{R}^n$과 입력 $\bar{u} \in \mathbb{R}^{mL}$에 대해 다음을 만족하는 $\alpha \in \mathbb{R}^{N-L+1}$이 반드시 존재한다.

$$
\begin{bmatrix} H_L(u^d) \\ H_1(x^d_{[0, N-L]}) \end{bmatrix} \alpha = \begin{bmatrix} \bar{u} \\ \bar{x}_0 \end{bmatrix}
$$

**Step 3 (출력 행렬의 자동 일치)**: LTI 시스템의 길이 $L$ 출력은 초기상태와 입력의 선형 사상 $y_{[0,L-1]} = \mathcal{O}_L x_0 + \mathcal{T}_L u_{[0,L-1]}$(여기서 $\mathcal{O}_L$은 확장 가관측성 행렬, $\mathcal{T}_L$은 블록 퇴플리츠(Block-Toeplitz) 임펄스 응답 행렬)으로 결정된다. 이를 행켈 행렬의 모든 열에 적용하면 $H_L(y^d) = \mathcal{O}_L H_1(x^d_{[0,N-L]}) + \mathcal{T}_L H_L(u^d)$가 성립하며, 양변 우측에 위 $\alpha$를 곱하면 다음이 즉시 얻어진다.

$$
H_L(y^d)\alpha = \mathcal{O}_L \bigl(H_1(x^d_{[0,N-L]})\alpha\bigr) + \mathcal{T}_L \bigl(H_L(u^d)\alpha\bigr) = \mathcal{O}_L \bar{x}_0 + \mathcal{T}_L \bar{u} = \bar{y}
$$

> **핵심 성질 (차수 상한과 Lag $\nu$)**: 차수 $L$의 PE 신호는 모든 $\tilde{L} \le L$에 대해서도 PE이다. 따라서 정확한 시스템 차수 $n$을 몰라도 **충분히 큰 상한 $\hat{n} \ge n$**을 사용하면 Theorem 1과 본 논문의 모든 정리가 그대로 유지된다. 또한 행동 시스템 이론의 lag $\nu$(출력만으로 내부상태를 유일하게 결정하는 최소 지연)는 항상 $\nu \le n$을 만족하므로, 길이 $n$ 이상의 입출력 궤적은 최소 실현의 내부 상태를 **유일하게** 고정한다.

### 4.2 명목 데이터기반 MPC 정식화 (Nominal Data-Driven MPC)
전통적 MPC에서는 상태 방정식 $x_{k+1} = Ax_k + Bu_k$와 현재 상태 측정치 $x_t$로 미래를 예측한다. 순수 데이터기반 출력피드백 MPC에서는 다음 두 가지 핵심 장치로 이를 완전히 대체한다.

1. **과거 $n$-스텝 입출력 매칭으로 초기 내부상태 고정**: 예측 궤적의 시간 인덱스를 $k \in \mathbb{I}_{[-n, L-1]}$로 확장(총 길이 $L+n$)하여, 앞선 $n$스텝 $(\bar{u}_{[-n,-1]}(t), \bar{y}_{[-n,-1]}(t))$을 실제 최근 측정치 $(u_{[t-n, t-1]}, y_{[t-n, t-1]})$과 일치시킨다. 가관측성에 의해 과거 $n$스텝 입출력은 시각 $t$의 내부 상태 $\bar{x}_0(t) = x_t$를 유일하게 결정한다. 초기 창이 $t$가 아닌 $t-1$에서 끝나는 이유는 직접 전달항 $D \neq 0$이 존재할 때 $u_t$가 $y_t$에 즉각 영향을 주기 때문이다.
2. **종단 등식 제약(Terminal Equality Constraint, TEC)**: 목표 평형점 $(u^s, y^s) \in \operatorname{int}(\mathbb{U} \times \mathbb{Y})$(Definition 3: 길이 $n+1$ 상수열이 $G$의 궤적)에 대해 예측 구간의 마지막 $n$스텝을 $(u_n^s, y_n^s)$로 고정한다. 이는 어떤 최소 실현에서도 종단 내부 상태 $\bar{x}_L(t) = x^s$를 강제한다.

이때 예측 궤적의 총 길이가 $L+n$이므로, Theorem 1을 적용하려면 오프라인 입력 $u^d$는 **차수 $(L+n)+n = L+2n$의 PE**여야 하며(Assumption 2), 종단 등식 제약을 수용하려면 **$L \ge n$**이어야 한다(Assumption 3). 이차 단계 비용 $\ell(\bar{u}, \bar{y}) = \Vert \bar{u} - u^s \Vert_R^2 + \Vert \bar{y} - y^s \Vert_Q^2$ ($Q, R \succ 0$)에 대한 명목 데이터기반 MPC 최적화 문제(Eq. 3)는 다음과 같다.

$$
J_L^*(u_{[t-n, t-1]}, y_{[t-n, t-1]}) = \min_{\alpha(t),\, \bar{u}(t),\, \bar{y}(t)} \sum_{k=0}^{L-1} \ell(\bar{u}_k(t), \bar{y}_k(t))
$$

$$
\text{s.t.} \quad \begin{bmatrix} \bar{u}_{[-n, L-1]}(t) \\ \bar{y}_{[-n, L-1]}(t) \end{bmatrix} = \begin{bmatrix} H_{L+n}(u^d) \\ H_{L+n}(y^d) \end{bmatrix} \alpha(t)
$$

$$
\begin{bmatrix} \bar{u}_{[-n, -1]}(t) \\ \bar{y}_{[-n, -1]}(t) \end{bmatrix} = \begin{bmatrix} u_{[t-n, t-1]} \\ y_{[t-n, t-1]} \end{bmatrix}, \qquad \begin{bmatrix} \bar{u}_{[L-n, L-1]}(t) \\ \bar{y}_{[L-n, L-1]}(t) \end{bmatrix} = \begin{bmatrix} u_n^s \\ y_n^s \end{bmatrix}
$$

$$
\bar{u}_k(t) \in \mathbb{U}, \quad \bar{y}_k(t) \in \mathbb{Y}, \qquad \forall k \in \mathbb{I}_{[0, L-1]}
$$

**Algorithm 1 (명목 1-스텝 실행)**: 매 시각 $t$마다 과거 $n$스텝 측정치를 받아 위 볼록 QP(다포체 제약 시)를 풀고, 첫 입력 $u_t = \bar{u}_0^*(t)$만 인가한 뒤 $t \leftarrow t+1$로 이동한다.

> **계산 복잡도 비교 (Remark 1)**: $\bar{u}(t), \bar{y}(t)$를 행켈 등식으로 소거(Condensed Formulation)하면 자유 결정 변수는 $\alpha(t) \in \mathbb{R}^{N-L-n+1}$뿐이다. PE 차수 $L+2n$의 최소 데이터 길이 $N - L - 2n + 1 = m(L+2n)$을 가정하면 결정 변수 수는 $m(L+2n) + n$개로, 모델기반 Condensed MPC($mL$개) 대비 **$2mn + n$개만 증가하며 이는 예측 구간 $L$과 무관**하다.

### 4.3 잡음 환경의 강인 데이터기반 MPC 유도 (Robust Data-Driven MPC)
현실에서는 오프라인 데이터와 온라인 측정 모두에 유계 가산 출력 잡음이 존재한다.

$$
\tilde{y}_k^d = y_k^d + \varepsilon_k^d, \quad \tilde{y}_k = y_k + \varepsilon_k, \qquad \Vert \varepsilon_k^d \Vert_\infty \le \bar{\varepsilon},\quad \Vert \varepsilon_k \Vert_\infty \le \bar{\varepsilon}
$$

**왜 단순 비정규화(Naive Unregularized) 행켈 MPC는 잡음 하에서 실패하는가?**
1. **초기·종단 등식의 실행 불가능(Infeasibility)**: 잡음이 섞인 행켈 행렬 $H_{L+n}(\tilde{y}^d) = H_{L+n}(y^d) + H_{L+n}(\varepsilon^d)$는 더 이상 정확한 시스템 궤적 부분공간(Subspace)을 생성하지 못하며, 온라인 초기 측정치 $\tilde{y}_{[t-n,t-1]}$도 실제 궤적에서 벗어나 있다. 따라서 엄격한 등식 제약은 즉시 해가 존재하지 않는(Infeasible) 상태에 빠진다.
2. **승산 잡음 증폭(Multiplicative Noise Amplification) 및 과적합**: 잡음 행켈 행렬은 결정 변수 $\alpha(t)$와 곱해져 $H_{L+n}(\varepsilon^d)\alpha(t)$로 예측에 유입된다. 행켈 행렬 $H_{L+n}(u^d)$는 열이 행보다 많아 큰 영공간(Nullspace)을 가지므로, 정규화가 없으면 최적화기가 비용을 낮추거나 잡음에 맞추기 위해 $\Vert \alpha(t) \Vert$를 비정상적으로 크게 키우며, 이는 잡음 오차 $\bar{\varepsilon}\Vert \alpha(t) \Vert_1$을 폭발시켜 예측과 실제 궤적을 완전히 괴리시킨다.

이를 극복하기 위해 본 논문은 다음 세 가지 요소를 도입한 **강인 데이터기반 MPC (Eq. 6)**를 정식화한다(단, Section IV에서는 출력 제약 없음 $\mathbb{Y} = \mathbb{R}^p$ 가정).

**(1) 슬랙 변수 $\sigma(t) \in \mathbb{R}^{p(L+n)}$ 도입**: 출력 행켈 등식을 $\bar{y}(t) + \sigma(t) = H_{L+n}(\tilde{y}^d)\alpha(t)$로 완화한다. 이때 실제 시스템 궤적이라면 오프라인 잡음 성분은 $H_{L+n}(\varepsilon^d)\alpha(t)$이고 초기 측정 잡음은 $-\varepsilon_{[t-n,t-1]}$이므로, 각 성분별 최댓값 부등식을 전개하면 다음의 자연스러운 잡음 일관성 상계가 유도된다(Eq. 15).

$$
\Vert H_{L+n}(\varepsilon^d)\alpha(t) \Vert_\infty = \max_{i \in \mathbb{I}_{[1, p(L+n)]}} \bigl\lvert e_i H_{L+n}(\varepsilon^d)\alpha(t) \bigr\rvert \le \bar{\varepsilon} \Vert \alpha(t) \Vert_1
$$

따라서 초기 구간의 측정 잡음 $\Vert \varepsilon_k \Vert_\infty \le \bar{\varepsilon}$까지 포함하면 슬랙 변수는 $\Vert \sigma_k(t) \Vert_\infty \le \bar{\varepsilon}(1 + \Vert \alpha(t) \Vert_1)$ 범위 안에서 잡음을 완벽히 흡수할 수 있다.

**(2) 잡음 스케일 릿지 정규화(Ridge Regularization)**: 목적함수에 $\lambda_\alpha \bar{\varepsilon}\Vert \alpha(t) \Vert_2^2 + \lambda_\sigma \Vert \sigma(t) \Vert_2^2$를 추가한다. $\alpha$ 페널티는 승산 잡음 증폭과 과적합을 억제하고, $\sigma$ 페널티는 예측 모델 불일치를 최소화한다. 특히 $\alpha$의 가중치에 $\bar{\varepsilon}$가 곱해져 있어 **$\bar{\varepsilon} = 0$일 때 $\sigma = 0$ 및 정규화 소멸로 명목 문제 (3)으로 정확히 환원**된다(Remark 2).

최종 강인 데이터기반 MPC 최적화 문제(Eq. 6)는 다음과 같다.

$$
J_L^*(u_{[t-n, t-1]}, \tilde{y}_{[t-n, t-1]}) = \min_{\alpha(t),\, \sigma(t),\, \bar{u}(t),\, \bar{y}(t)} \sum_{k=0}^{L-1} \ell(\bar{u}_k(t), \bar{y}_k(t)) + \lambda_\alpha \bar{\varepsilon}\Vert \alpha(t) \Vert_2^2 + \lambda_\sigma \Vert \sigma(t) \Vert_2^2
$$

$$
\text{s.t.} \quad \begin{bmatrix} \bar{u}(t) \\ \bar{y}(t) + \sigma(t) \end{bmatrix} = \begin{bmatrix} H_{L+n}(u^d) \\ H_{L+n}(\tilde{y}^d) \end{bmatrix} \alpha(t)
$$

$$
\begin{bmatrix} \bar{u}_{[-n, -1]}(t) \\ \bar{y}_{[-n, -1]}(t) \end{bmatrix} = \begin{bmatrix} u_{[t-n, t-1]} \\ \tilde{y}_{[t-n, t-1]} \end{bmatrix}, \qquad \begin{bmatrix} \bar{u}_{[L-n, L-1]}(t) \\ \bar{y}_{[L-n, L-1]}(t) \end{bmatrix} = \begin{bmatrix} u_n^s \\ y_n^s \end{bmatrix}, \quad \bar{u}_k(t) \in \mathbb{U}
$$

$$
\Vert \sigma_k(t) \Vert_\infty \le \bar{\varepsilon}\bigl(1 + \Vert \alpha(t) \Vert_1\bigr), \qquad \forall k \in \mathbb{I}_{[0, L-1]}
$$

> **실무 볼록화 포인트 (Remark 3)**: 마지막 슬랙 제약 $\Vert \sigma_k(t) \Vert_\infty \le \bar{\varepsilon}(1 + \Vert \alpha(t) \Vert_1)$은 우변의 $\Vert \alpha(t) \Vert_1$ 때문에 **비볼록(Nonconvex)**이다. 그러나 (a) 충분히 큰 상수 $c>0$에 대해 볼록 제약 $\Vert \sigma_k(t) \Vert_\infty \le c\bar{\varepsilon}$로 대체해도 동일한 이론 보장이 유지되며, (b) 실무에서는 $\lambda_\sigma$를 충분히 크게 설정하면 이 제약을 아예 생략해도 자동 만족되어 문제가 **엄격히 볼록한 QP(Strictly Convex QP)**로 환원된다.

**(3) $n$-스텝 멀티스텝 실행 (Algorithm 2)**: 시각 $t$에서 문제 (6)을 푼 뒤 첫 $n$개 입력 시퀀스 $u_{[t, t+n-1]} = \bar{u}^*_{[0, n-1]}(t)$를 연속으로 개루프 인가하고, $t \leftarrow t+n$에서 다시 최적화한다. 이때 예측 구간은 **$L \ge 2n$**이어야 한다(Assumption 4). 왜 1-스텝이 아니라 $n$-스텝을 쓰는지는 다음 절의 재귀적 실행가능성 증명에서 명확히 드러난다(1-스텝은 평형점 근방의 국소적 재귀 실행가능성만 보장, Remark 4).

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

일반성을 잃지 않고 분석에서는 평형점을 $(u^s, y^s) = (0, 0)$ (따라서 $x^s = 0$)으로 둔다(비영 평형점 확장은 Remark 5에서 정량 상수만 변함을 설명).

### 5.1 명목 경우: 재귀적 실행가능성 및 지수 안정성 (Theorem 2)
**전제 가정**: Assumption 1(실행가능 집합 $\mathbb{X}_L$ 위에서 $J_L^*(x) \le c_u \Vert x \Vert_2^2$ 이차 상계 존재 — 다포체 제약 LQ 설정에서 자동 성립), Assumption 2($u^d$는 차수 $L+2n$ PE), Assumption 3($L \ge n$).

**Step 1 (재귀적 실행가능성 및 가치함수 감소)**: 시각 $t$의 최적해 $(\bar{u}^*(t), \bar{y}^*(t))$를 1스텝 이동(Shift)하고 끝에 $(0, 0)$을 덧붙인 후보해 $(\bar{u}'(t+1), \bar{y}'(t+1))$를 구성한다. TEC에 의해 종단 상태가 $x^s = 0$이므로 이 후보해는 $G$의 유효한 궤적이고, Theorem 1에 의해 대응 $\alpha'(t+1)$이 존재한다. 후보해 비용으로부터 다음 감소 부등식이 얻어진다(Eq. 4).

$$
J_L^*(x_{t+1}) \le J_L^*(x_t) - \ell(\bar{u}_0^*(t), \bar{y}_0^*(t))
$$

**Step 2 (IOSS 리아푸노프 함수를 통한 가검출성 보완)**: 출력피드백 MPC의 단계 비용 $\ell(u, y) = \Vert u \Vert_R^2 + \Vert y \Vert_Q^2$는 상태 $x$에 대해 **양의 준정부호(Positive Semidefinite)**일 뿐이므로 $J_L^*(x)$ 단독으로는 지수 감소를 보이지 못한다. 그러나 최소 실현 $(A, B, C, D)$는 가관측(따라서 가검출)이므로 Cai & Teel [29]에 의해 다음을 만족하는 **IOSS 리아푸노프 함수** $W(x) = \Vert x \Vert_P^2$ ($P \succ 0$)와 상수 $c_1, c_2 > 0$가 존재한다(Eq. 5).

$$
W(Ax + Bu) - W(x) \le -\frac{1}{2}\Vert x \Vert_2^2 + c_1 \Vert u \Vert_2^2 + c_2 \Vert y \Vert_2^2
$$

**Step 3 (합성 리아푸노프 함수의 지수 감소)**: $V(x) = \gamma W(x) + J_L^*(x)$로 정의하고 가중치를 $\gamma = \frac{\lambda_{\min}(Q, R)}{\max\{c_1, c_2\}} > 0$로 선택하면, $\gamma(c_1 \Vert u_t \Vert_2^2 + c_2 \Vert y_t \Vert_2^2) \le \Vert u_t \Vert_R^2 + \Vert y_t \Vert_Q^2$로 상쇄되어 다음이 성립한다.

$$
V(x_{t+1}) - V(x_t) \le -\frac{\gamma}{2}\Vert x_t \Vert_2^2
$$

$V(x)$가 $\gamma \lambda_{\min}(P)\Vert x \Vert_2^2 \le V(x) \le (c_u + \gamma \lambda_{\max}(P))\Vert x \Vert_2^2$의 이차 상·하계를 가지므로, $x^s = 0$은 흡인 영역(ROA) $\mathbb{X}_L$에서 **지수 안정(Exponentially Stable)**이다.

### 5.2 강인 잡음 경우: 실용적 지수 안정성 증명 구조 (Lemma 1 → Lemma 2 → Proposition 1 → Theorem 3)
잡음 환경에서는 $J_L^*$가 $\alpha^*$에 의존하고 예측 궤적 $\bar{y}^*(t)$가 더 이상 실제 플랜트 궤적이 아니므로, 논문은 4단계의 정교한 기술적 장치를 연쇄적으로 쌓아 증명을 완성한다.

#### 1단계: 확장 상태 $\xi_t$와 국소 이차 상계 (Lemma 1)
최소 실현 상태 $x_t = 0$이더라도 과거 $n$-스텝 입출력 $(u_{[t-n,t-1]}, y_{[t-n,t-1]})$은 임의로 클 수 있고, 이 값이 $\alpha^*(t)$와 비용항 $\lambda_\alpha \bar{\varepsilon}\Vert \alpha^*(t) \Vert_2^2$을 키우므로 **$J_L^*$은 $x_t$의 이차 함수로 상계될 수 없다**. 이를 해결하기 위해 비최소(Non-minimal)이지만 가검출인 **확장 상태**를 정의한다.

$$
\xi_t := \begin{bmatrix} u_{[t-n, t-1]} \\ y_{[t-n, t-1]} \end{bmatrix}, \qquad \tilde{\xi}_t := \begin{bmatrix} u_{[t-n, t-1]} \\ \tilde{y}_{[t-n, t-1]} \end{bmatrix}, \qquad x_t = T \xi_t \implies \Vert x_t \Vert_2^2 \le \Gamma_x \Vert \xi_t \Vert_2^2
$$

합성 리아푸노프 후보를 $V_t := J_L^*(\tilde{\xi}_t) + \gamma W(\xi_t)$로 두고, $H_{ux} = \begin{bmatrix} H_{L+n}(u^d) \\ H_1(x^d_{[0, N-L-n]}) \end{bmatrix}$의 우측 의사역행렬을 이용해 **PE 정량 상수** $c_{\text{pe}} := \Vert H_{ux}^\dagger \Vert_2^2$를 정의한다(Eq. 7–8).

$\xi_t \in \mathbb{B}_\delta$에 대해 가제어성으로 $L-n$스텝($L \ge 2n$) 안에 상태를 $0$으로 보내는 제어 입력 $u_{[t, t+L-1]}$을 택하고, 후보 가중치와 슬랙을 다음과 같이 구성한다(Eq. 13–14).

$$
\alpha(t) = H_{ux}^\dagger \begin{bmatrix} u_{[t-n, t+L-1]} \\ x_{t-n} \end{bmatrix}, \qquad \sigma_{[-n,-1]}(t) = H_n(\varepsilon^d_{[0,N-L-1]})\alpha(t) - \varepsilon_{[t-n,t-1]}, \qquad \sigma_{[0,L-1]}(t) = H_L(\varepsilon^d_{[n,N-1]})\alpha(t)
$$

가관측성 행렬 좌측 의사역행렬 $\Phi^\dagger$로 $x_{t-n}$을 $\xi_t$의 선형 사상으로 묶어 상계하면(Eq. 16–19), **Lemma 1**의 상·하계가 유도된다(Eq. 11).

$$
\gamma \lambda_{\min}(P) \Vert \xi_t \Vert_2^2 \le V_t \le c_3 \Vert \xi_t \Vert_2^2 + c_4, \qquad c_4 = 2np\bar{\varepsilon}^2 \lambda_\sigma
$$

여기서 $c_3$는 $(\lambda_\alpha + c_5(L+2n)\lambda_\sigma \bar{\varepsilon}) c_{\text{pe}} \bar{\varepsilon}$ 항을 포함하고, 상수항 $c_4$는 $\xi_t = 0$일 때도 온라인 측정 잡음 $-\varepsilon_{[t-n,t-1]}$을 슬랙 $\sigma$가 보상해야 하므로 발생한다.

#### 2단계: 개루프 예측 오차 상계 (Lemma 2)
최적 입력 $\bar{u}^*(t)$를 실제 플랜트에 개루프 인가했을 때의 **진짜 출력 $\hat{y}$**와 MPC가 **예측한 출력 $\bar{y}^*(t)$** 사이의 차이를 정량화한다. 식 (6a)를 분해하면 다음과 같다.

$$
\bar{y}^*(t) = H_{L+n}(y^d)\alpha^*(t) + H_{L+n}(\varepsilon^d)\alpha^*(t) - \sigma^*(t)
$$

이때 $H_{L+n}(y^d)\alpha^*(t)$는 동일한 입력 $\bar{u}^*(t)$를 받되 초기 출력이 교란된 실제 시스템 $G$의 궤적이다. 따라서 차이 $y^-_{[t-n,t+L-1]} := \hat{y}_{[t-n,t+L-1]} - H_{L+n}(y^d)\alpha^*(t)$는 **영입력(Zero-Input) 자유 응답 궤적**이 되며, 초기 오차 $y^-_{[t-n,t-1]} = H_n(\varepsilon^d_{[0,N-L-1]})\alpha^*(t) - \varepsilon_{[t-n,t-1]} - \sigma^*_{[-n,-1]}(t)$로부터 가관측성 관계 $y^-_{t+k} = C A^{n+k} \Phi^\dagger y^-_{[t-n,t-1]}$로 전파된다. $\rho_{2,k} \ge \Vert CA^k \Phi^\dagger \Vert_2^2$, $\rho_{\infty,k} \ge \Vert CA^k \Phi^\dagger \Vert_\infty$를 정의하면 **Lemma 2**의 예측 오차 상계(Eq. 20–21)가 얻어진다.

$$
\Vert \hat{y}_{t+k} - \bar{y}_k^*(t) \Vert_\infty \le \bar{\varepsilon}\Vert \alpha^*(t) \Vert_1 + \Vert \sigma_k^*(t) \Vert_\infty + \rho_{\infty, n+k}\Bigl(\bar{\varepsilon}(\Vert \alpha^*(t) \Vert_1 + 1) + \Vert \sigma^*_{[-n,-1]}(t) \Vert_\infty\Bigr)
$$

$$
\Vert \hat{y}_{t+k} - \bar{y}_k^*(t) \Vert_2^2 \le 8 c_5 \bar{\varepsilon}^2 \Vert \alpha^*(t) \Vert_2^2 + 2\Vert \sigma_k^*(t) \Vert_2^2 + \rho_{2,n+k}\Bigl(16 n \bar{\varepsilon}^2 \bigl(c_5 \Vert \alpha^*(t) \Vert_2^2 + p\bigr) + 4 \Vert \sigma^*_{[-n,-1]}(t) \Vert_2^2\Bigr)
$$

#### 3단계: 데드비트(Deadbeat) 후보해를 이용한 $n$-스텝 실행가능성 (Proposition 1)
시각 $t$에서 $V_t \le V_{\text{ROA}}$라 하자. 정규화 항 덕분에 $\lambda_\alpha \bar{\varepsilon}\Vert \alpha^*(t) \Vert_2^2 \le V_{\text{ROA}}$이므로 $\Vert \alpha^*(t) \Vert_1 \le \sqrt{N-L-n+1}\sqrt{V_{\text{ROA}}/(\lambda_\alpha \bar{\varepsilon})}$가 되어, $\bar{\varepsilon}\Vert \alpha^*(t) \Vert_1 = \mathcal{O}(\sqrt{\bar{\varepsilon}})$로 작아진다. TEC에 의해 $\bar{y}^*_{[L-n,L-1]}(t) = 0$이므로, Lemma 2를 적용하면 시각 $t+L-n$에서의 실제 개루프 내부 상태 $\hat{x}_{t+L-n} = \Phi^\dagger \hat{y}_{[t+L-n, t+L-1]}$가 $\bar{\varepsilon} \to 0$일 때 $0$에 임의로 가까워진다.

이제 시각 $t+n$에서의 후보 궤적 $(\bar{u}'(t+n), \bar{y}'(t+n))$을 3구간으로 구성한다(논문 Fig. 1).
- **$k \in \mathbb{I}_{[0, L-2n-1]}$**: 기존 최적 입력을 $n$스텝 당긴 $\bar{u}^*_{k+n}(t)$와 그에 따른 **실제 개루프 출력 $\hat{y}_{t+n+k}$** 사용.
- **$k \in \mathbb{I}_{[L-2n, L-n-1]}$**: 작아진 상태 $\hat{x}_{t+L-n}$을 $n$스텝 만에 정확히 원점으로 보내는 **국소 데드비트(Deadbeat) 제어기** 적용($0 \in \operatorname{int}(\mathbb{U})$ 및 가제어성으로 입력 제약 만족, 비용 $\le \Gamma_{uy}\Vert \hat{x}_{t+L-n} \Vert_2^2$). 바로 이 **$n$-스텝 데드비트 구간을 확보하기 위해 $n$-스텝 실행과 $L \ge 2n$ 가정이 결정적**이다!
- **$k \in \mathbb{I}_{[L-n, L-1]}$**: $(0, 0)$을 채워 TEC (6c)를 정확히 만족.

이 후보 궤적은 실제 시스템 $G$의 유효 궤적이므로 $\alpha'(t+n) = H_{ux}^\dagger \begin{bmatrix} \bar{u}'_{[-n,L-1]}(t+n) \\ x_t \end{bmatrix}$와 $\sigma'(t+n) = H_{L+n}(\tilde{y}^d)\alpha'(t+n) - \bar{y}'(t+n)$이 제약 (6a)–(6d)를 모두 만족함을 증명한다(Proposition 1).

#### 4단계: 리아푸노프 감소, 불변성 및 실용적 지수 안정성 (Theorem 3)
> **Theorem 3 (Practical Exponential Stability)**: Assumptions 2, 4가 성립할 때, 임의의 $V_{\text{ROA}} > 0$에 대해 상수 구간 $[\underline{\lambda}_\alpha, \bar{\lambda}_\alpha]$, $[\underline{\lambda}_\sigma, \bar{\lambda}_\sigma]$가 존재하여, $\lambda_\alpha \in [\underline{\lambda}_\alpha, \bar{\lambda}_\alpha]$ 및 $\lambda_\sigma \in [\underline{\lambda}_\sigma, \bar{\lambda}_\sigma]$를 만족하면 상수 $\bar{\varepsilon}_0, \bar{c}_{\text{pe}} > 0$와 연속 순증가 함수 $\beta: [0, \bar{\varepsilon}_0] \to [0, V_{\text{ROA}}]$ ($\beta(0)=0$)가 존재한다. 이때 **$\bar{\varepsilon} \le \bar{\varepsilon}_0$ 및 $c_{\text{pe}}\bar{\varepsilon} \le \bar{c}_{\text{pe}}$**이면, 부준위 집합(Sublevel Set) $\{V_t \le V_{\text{ROA}}\}$은 **양의 불변(Positively Invariant)**이며(즉, 진정한 재귀적 실행가능성 성립), 폐루프 $V_t$는 영역 **$V_t \le \beta(\bar{\varepsilon})$로 지수 수렴**한다.

**핵심 증명 메커니즘 (상쇄와 수축의 구조)**:

**(i) 후보해 비용 비교 및 음의 정규화 항에 의한 오차 흡수**: $J_L^*(\tilde{\xi}_{t+n}) \le J_L(\tilde{\xi}_{t+n}, \alpha', \sigma')$을 $J_L^*(\tilde{\xi}_t)$로 전개하면(Eq. 30), 예측 오차로 인한 추가 비용(데드비트 구간 비용 Eq. 32, 구간 $[0, L-2n-1]$ 출력 차이 Eq. 35, $\alpha'$의 데드비트 입력 항 Eq. 38)은 모두 Lemma 2에 의해 $C_1 \Vert \alpha^*(t) \Vert_2^2 + C_2 \Vert \sigma^*(t) \Vert_2^2 + C_3$ 꼴($C_1, C_3 = \mathcal{O}(\bar{\varepsilon}^2)$)로 상계된다. 이때 좌변에서 빠지는 기존 정규화 비용 **$-\lambda_\alpha \bar{\varepsilon}\Vert \alpha^*(t) \Vert_2^2 - \lambda_\sigma \Vert \sigma^*(t) \Vert_2^2$**가 이 오차 항들을 완전히 덮어 상쇄하려면 $\lambda_\alpha \ge \underline{\lambda}_\alpha$ 및 $\lambda_\sigma \ge \underline{\lambda}_\sigma$가 필요하다.

**(ii) IOSS 결합을 통한 $n$-스텝 리아푸노프 부등식 (Eq. 41)**: $n$-스텝 IOSS 부등식과 $\gamma = \frac{\lambda_{\min}(Q, R)}{\max\{c_1, 2c_2\}}$, 그리고 $\lambda_{\min}(R)\Vert \bar{u}^*_{[0, L-n-1]}(t) \Vert_2^2 \le V_t$를 결합하면 다음 핵심 부등식이 도출된다.

$$
V_{t+n} - V_t \le \underbrace{\left((\lambda_\alpha + \lambda_\sigma c_7)\Gamma_x c_{\text{pe}}\bar{\varepsilon} - \frac{\gamma}{2}\right)}_{c_{10} - \gamma/2} \Vert \xi_t \Vert_2^2 + \underbrace{\frac{(\lambda_\alpha + \lambda_\sigma c_7)c_{\text{pe}}\bar{\varepsilon}}{\lambda_{\min}(R)}}_{c_{11}} V_t + c_9
$$

**(iii) 수축 부등식과 수렴 반경 $\beta(\bar{\varepsilon})$ 도출 (Eq. 42–43)**: Lemma 1의 국소 상계를 $V_t \le V_{\text{ROA}}$ 전체로 확장한 $V_t \le c_{3, V_{\text{ROA}}} \Vert \xi_t \Vert_2^2 + c_4$ ($c_{3,V_{\text{ROA}}} := \max\{c_3, (V_{\text{ROA}}-c_4)/\delta^2\}$)를 대입한다. 만약

$$
c_{12, V_{\text{ROA}}} := \frac{\gamma}{2} - c_{10} - c_{3, V_{\text{ROA}}} c_{11} > 0
$$

이 성립하면(즉, $\lambda_\alpha \le \bar{\lambda}_\alpha$, $\lambda_\sigma \le \bar{\lambda}_\sigma$이고 **PE 대 잡음 비율의 역수 $c_{\text{pe}}\bar{\varepsilon}$가 충분히 작으면**), 수렴 집합 크기 $\beta(\bar{\varepsilon}) := \frac{\frac{\gamma}{2}c_4 + c_{3, V_{\text{ROA}}} c_9}{c_{12, V_{\text{ROA}}}}$(특히 $V_{\text{ROA}} = \delta^2 c_3 + c_4$일 때 $c_{3, V_{\text{ROA}}} = c_3$)와 이동된 리아푸노프 변수 $V_{\beta, t} := V_t - \beta(\bar{\varepsilon})$에 대해 엄격한 지수 수축이 완성된다(Eq. 43).

$$
V_{\beta, t+n} \le \left(1 + c_{11} + \frac{c_{10} - \gamma/2}{c_{3, V_{\text{ROA}}}}\right) V_{\beta, t} = \left(1 - \frac{c_{12, V_{\text{ROA}}}}{c_{3, V_{\text{ROA}}}}\right) V_{\beta, t}, \qquad 1 - \frac{c_{12, V_{\text{ROA}}}}{c_{3, V_{\text{ROA}}}} < 1
$$

따라서 $V_t \le V_{\text{ROA}}$는 매 $n$-스텝마다 유지(불변성)되며, $V_t$는 반경 $\beta(\bar{\varepsilon})$ 안으로 지수적으로 수렴한다. $\Vert \xi_t \Vert_2^2 \le \frac{1}{\gamma \lambda_{\min}(P)} V_t$이므로 확장 상태와 실제 상태 모두 잡음에 비례하는 근방으로 지수 안정화된다.

### 5.3 파라미터 트레이드오프 및 가정 위배 시 붕괴 지점 분석
- **$\lambda_\alpha \in [\underline{\lambda}_\alpha, \bar{\lambda}_\alpha]$의 양면 트레이드오프**:
  - **너무 작으면 ($\lambda_\alpha < \underline{\lambda}_\alpha$)**: $-\lambda_\alpha \bar{\varepsilon}\Vert \alpha^* \Vert_2^2$가 예측 오차 증폭항 $C_1 \Vert \alpha^* \Vert_2^2$을 상쇄하지 못해 폐루프가 **불안정**해진다.
  - **너무 크면 ($\lambda_\alpha > \bar{\lambda}_\alpha$)**: $c_{10}, c_{11}$이 커져 $c_{12} > 0$ 조건이 깨지고(ROA 축소), 무잡음에서도 $0$이 아닌 최적 $\alpha^*$를 과도하게 억제해 정상상태 추종 오차(Tracking Bias)가 커진다.
- **$\lambda_\sigma \in [\underline{\lambda}_\sigma, \bar{\lambda}_\sigma]$의 트레이드오프**:
  - **너무 작으면**: 특히 비볼록 제약 (6d)를 생략한 실무 구현에서 슬랙 $\sigma^*$가 커져 예측 모델과 실제 시스템의 괴리가 커지고 불안정해진다.
  - **너무 크면**: $c_4 = 2np\bar{\varepsilon}^2 \lambda_\sigma$와 $\lambda_\sigma c_{\text{pe}}\bar{\varepsilon}^2$ 항이 커져 수렴 반경 $\beta(\bar{\varepsilon})$와 잡음 민감도가 악화된다.
- **신호 대 잡음비(PE-to-Noise Ratio, $c_{\text{pe}}\bar{\varepsilon}$)**: $U = H_{L+n}(u^d)$가 $\rho I \preceq U U^\top \preceq \nu I$를 만족할 때 $\Vert U^\dagger \Vert_2^2 \le \nu / \rho^2$이다(Eq. 9–10). 오프라인 입력 크기를 $c > 1$배 키우면 $c_{\text{pe}}$가 약 $1/c^2$배 감소하고, 데이터 길이 $N$을 늘려도 최소 고유값 $\rho$가 커져 $c_{\text{pe}}$가 작아진다. $c_{\text{pe}}\bar{\varepsilon} \to 0$일수록 ROA($V_{\text{ROA}}$)는 초기 실행가능 집합 전체로 확장되고, 수렴 오차 $\beta(\bar{\varepsilon})$도 줄어든다. 단, $N$이 커지면 온라인 결정 변수 $\alpha \in \mathbb{R}^{N-L-n+1}$의 차원도 선형 증가하는 **계산량-강인성 트레이드오프**가 발생한다.
- **PE 조건(Assumption 2) 실패 시**: $H_{ux}$가 완전 행 계수를 잃어 $H_{ux}^\dagger$가 존재하지 않으며($c_{\text{pe}} = \infty$), 행켈 행렬이 시스템의 전체 궤적 공간을 생성하지 못해 후보해 존재성(Theorem 1, Lemma 1, Proposition 1) 자체가 붕괴한다.
- **시스템 차수 $n$을 과소 추정($\hat{n} < n$)할 경우**: 과거 $\hat{n}$스텝 입출력만으로 내부 상태 $x_t$가 유일하게 결정되지 않으며(가관측성 행렬이 완전 열 계수 미달), 마지막 $\hat{n}$스텝의 TEC도 $\bar{x}_L(t) = x^s$를 보장하지 못해 폐루프가 발산할 수 있다. 반대로 $n$을 과대 추정($\hat{n} > n$)하는 것은 $L \ge 2\hat{n}$과 PE 차수 $L+2\hat{n}$만 지키면 이론적 안정성을 완벽히 보존한다.

## 6. 주요 가정과 한계 (Assumptions & Limitations)

### 6.1 핵심 가정 요약
1. **최소 실현 LTI 시스템**: 플랜트 $G$는 가제어·가관측인 선형 시불변 시스템이며, 차수 $n$의 상한이 알려져 있다.
2. **지속적 여기(PE) 차수 $L+2n$ (Assumption 2)**: 오프라인 입력 $u^d$가 차수 $L+2n$의 PE를 만족한다.
3. **예측 구간 하한**: 명목 MPC는 $L \ge n$ (Assumption 3), 강인 $n$-스텝 MPC는 데드비트 구간 확보를 위해 $L \ge 2n$ (Assumption 4).
4. **알려진 평형점과 내부 조건**: $(u^s, y^s) \in \operatorname{int}(\mathbb{U} \times \mathbb{Y})$가 실제 시스템 $G$의 평형점이다.
5. **유계 가산 출력 잡음**: 오프라인·온라인 모두 $\Vert \varepsilon_k^d \Vert_\infty, \Vert \varepsilon_k \Vert_\infty \le \bar{\varepsilon}$로 유계이며, 강인 분석(Section IV)에서는 출력 제약이 없다($\mathbb{Y} = \mathbb{R}^p$).

### 6.2 이론적·실무적 한계
- **정성적(Qualitative) 조건의 보수성 (Remark 6)**: Theorem 3의 증명 과정에서 $(a+b)^2 \le 2(a^2+b^2)$ 같은 보수적 부등식을 다수 사용하므로, 실제 허용 잡음 상계 $\bar{\varepsilon}_0$나 정규화 구간 $[\underline{\lambda}_\alpha, \bar{\lambda}_\alpha]$를 사전에 해석적으로 계산하기는 어렵다.
- **선형성 한정**: 실제 비선형 시스템에 온라인 데이터 갱신이나 국소 선형 근사로 적용할 수 있으나(Remark 7), 비선형 동역학에 대한 엄밀한 폐루프 안정성 증명은 향후 과제로 남겨두었다.
- **출력 제약 및 미지 평형점 미포함**: 본 논문의 강인 정리에서는 출력 제약을 제외했고 정확한 평형점 $(u^s, y^s)$를 가정했으나, 저자들은 직후 후속 연구에서 인공 평형점(Artificial Equilibrium) 온라인 최적화 [27]와 축소된 출력 제약(Tightened Output Constraints) [31]으로 이를 확장하였다.
- **온라인 복잡도의 $N$ 의존성**: 모델 식별 기반 MPC는 오프라인 데이터 길이 $N$이 늘어도 온라인 QP 크기가 불변이지만, 행켈 기반 MPC는 $\alpha \in \mathbb{R}^{N-L-n+1}$의 차원이 $N$에 따라 커진다.

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 검증 환경: 4-탱크 시스템 (Four-Tank System, Section V)
개루프는 안정하지만 종단 제약 없는 짧은 구간 MPC를 적용하면 불안정해지는 대표적 벤치마크인 Raff et al. [38]의 선형화 4-탱크 시스템($n=4, m=2, p=2$)을 사용한다.

$$
x_{k+1} = \begin{bmatrix} 0.921 & 0 & 0.041 & 0 \\ 0 & 0.918 & 0 & 0.033 \\ 0 & 0 & 0.924 & 0 \\ 0 & 0 & 0 & 0.937 \end{bmatrix} x_k + \begin{bmatrix} 0.017 & 0.001 \\ 0.001 & 0.023 \\ 0 & 0.061 \\ 0.072 & 0 \end{bmatrix} u_k, \qquad y_k = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{bmatrix} x_k
$$

- **실험 설정**: 제어기는 위 행렬을 전혀 모르며, 개루프에서 무작위 입력 $u_k^d \in [-1, 1]^2$로 수집한 길이 $N = 400$의 입출력 데이터만 사용한다. 오프라인·온라인 모두 균일 분포 잡음 $\bar{\varepsilon} = 0.002$가 더해진다.
- **목표 및 설계 파라미터**: 목표 평형점 $(u^s, y^s) = \bigl([1,\; 1]^\top,\; [0.65,\; 0.77]^\top\bigr)$, 입출력 제약 없음, 예측 구간 $L = 30$, 가중치 $Q = 3 I_p$, $R = 10^{-4} I_m$, $\lambda_\sigma = 1000$, $\lambda_\alpha \bar{\varepsilon} = 0.1$ ($\lambda_\alpha = 50$). 비볼록 제약 (6d)는 최적화에서 제외했으나 위 파라미터에서 자동 만족됨을 확인하였다.

### 7.2 베이스라인 비교 및 파라미터 민감도(Ablation) 결과
| 비교 기법 / 실험 항목 | 관측된 폐루프 거동 및 정량 결과 | 이론(Theorem 3)과의 정합성 |
| :--- | :--- | :--- |
| **제안 기법 — TEC (1-step)** | 초기값 $y \approx (0.4, 0.4)$에서 약 100~150 스텝 내 목표 $(0.65, 0.77)$ 근방으로 안정 수렴 | 1-스텝도 국소 실행가능성(Remark 4) 및 우수한 실무 성능 발휘 |
| **제안 기법 — TEC ($n$-step)** | 1-스텝과 거의 유사한 과도 응답을 보이며 $y_2$ 정상상태 추종 정확도는 **1-스텝보다 소폭 우수** | Theorem 3의 전역적 부준위 집합 불변성 및 실용적 지수 안정성 검증 |
| **기존 기법 — UCON (종단 제약 없음, [20]–[22])** | 1-스텝 및 $n$-스텝 모두 **발산** ($y_1$은 ~230 스텝에서 $1.0$ 초과, $y_2$는 ~210 스텝에서 $0.4$ 미만으로 이탈) | 종단 성분 부재 시 개루프 안정 플랜트도 불안정화 가능함을 실증 |
| **$\lambda_\alpha \bar{\varepsilon}$ 민감도** | **$0.05 \le \lambda_\alpha \bar{\varepsilon} \le 0.5$**에서 우수. 하한 미만 시 **발산**, 상한 초과 시 정상상태 오차 증가 | Theorem 3의 양측 경계 $\underline{\lambda}_\alpha \le \lambda_\alpha \le \bar{\lambda}_\alpha$ 직접 확인 |
| **$\lambda_\sigma$ 민감도** | **$\lambda_\sigma < 500$**에서 불안정 가능(슬랙 과대). 본 예제에서는 상한으로 인한 성능 저하는 미관측 | 제약 (6d) 생략 시 충분한 $\lambda_\sigma$가 예측 정확도 유지에 필수 |
| **입력 가중치 $R$** | $R$이 너무 작으면 잡음 강인성 급락; $R$을 충분히 키우면 UCON도 안정화됨 | 식 (41)의 $c_{11} \propto 1/\lambda_{\min}(R)$ 의존성과 정확히 일치 |
| **시스템 차수 추정 $\hat{n}$** | 실제 $n=4$에 대해 상한 $\hat{n} = 10$은 정상 안정화; **$\hat{n} < 4$**로 과소 추정 시 **불안정 가능** | 차수 상한만으로 충분하지만 과소 추정 시 상태 유일성 붕괴 |
| **예측 구간 $L$** | 대략 **$7 \le L \le 70$** 범위에서 양호. 너무 짧으면 TEC 가제어성 부족, 너무 길면 정상상태 오차 증가 | 큰 $L$은 $H_{L+n}$의 조건수 악화로 $c_{\text{pe}}$를 키워 오차 증가 |
| **PE 크기 $\Vert u^d \Vert$ 및 잡음 $\bar{\varepsilon}$** | $\Vert u^d \Vert$ 증가($c_{\text{pe}}$ 감소) 시 추종 오차 감소; $\bar{\varepsilon}$ 증가 시 정상상태 오차 확대 | $\beta(\bar{\varepsilon})$의 단조 증가 및 $c_{\text{pe}}\bar{\varepsilon}$ 의존성 확인 |

### 7.3 실무 구현 체크리스트
- **비볼록 제약 (6d) 제거 + QP 솔버 활용**: $\lambda_\sigma$를 $Q, R$ 대비 충분히 크게(예: $10^3$ 수준) 설정하면 (6d) 없이 표준 볼록 QP로 빠르게 풀 수 있으며, 사후적으로 $\Vert \sigma_k^* \Vert_\infty \le \bar{\varepsilon}(1 + \Vert \alpha^* \Vert_1)$ 충족 여부를 점검하면 된다.
- **입력 여기 설계**: 오프라인 데이터 수집 시 안전 범위 안에서 가능한 진폭이 크고 주파수 대역이 풍부한 입력(예: PRBS 또는 균일 백색잡음)을 인가해 $c_{\text{pe}}$를 최소화하는 것이 온라인 제어 성능을 극대화한다.
- **예측 구간 $L$과 데이터 길이 $N$ 균형**: $L$을 무조건 늘리면 $c_{\text{pe}}$가 커져 오히려 잡음 환경의 정상상태 오차가 악화될 수 있으므로, $2n \le L \ll N/(m+1)$ 범위에서 적절히 선택한다.

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** Willems' Fundamental Lemma(Theorem 1)는 길이 $L$ 궤적에 대해 PE 차수 $L+n$을 요구하는데, 왜 본 논문의 MPC(Assumption 2)에서는 PE 차수가 $L+n$이 아니라 **$L+2n$**이어야 하는가?
> - *해설*: MPC가 행켈 행렬로 표현해야 하는 전체 궤적은 미래 예측 구간 $[0, L-1]$(길이 $L$)뿐 아니라 초기 내부 상태를 고정하기 위한 과거 입출력 창 $[-n, -1]$(길이 $n$)을 포함해 **총 길이 $L+n$**이다. 따라서 Theorem 1의 궤적 길이 자리에 $L+n$을 대입하면 필요한 PE 차수는 $(L+n) + n = L+2n$이 된다.

> **고민 2.** 강인 MPC 분석(Lemma 1)에서 왜 기존 최소 실현 상태 $x_t$ 대신 비최소 확장 상태 $\xi_t = [u_{[t-n,t-1]}^\top, y_{[t-n,t-1]}^\top]^\top$를 도입해야만 리아푸노프 함수 $V_t$의 이차 상계를 증명할 수 있었는가?
> - *해설*: 강인 MPC의 최적 비용 $J_L^*$에는 정규화 항 $\lambda_\alpha \bar{\varepsilon}\Vert \alpha^*(t) \Vert_2^2$이 들어 있는데, $\alpha^*(t)$는 초기 등식 제약 (6b)를 통해 과거 $n$스텝 입출력 $(u_{[t-n,t-1]}, \tilde{y}_{[t-n,t-1]})$을 맞춰야 한다. 현재 최소 상태 $x_t = 0$이더라도 과거 $n$스텝의 입출력 궤적 자체는 매우 클 수 있으므로(예: 큰 입력으로 방금 원점에 도달한 경우), $\Vert \alpha^*(t) \Vert_2^2$과 $J_L^*$은 $\Vert x_t \Vert_2^2$으로 상계될 수 없다. 반면 $\xi_t$를 상태로 삼으면 과거 창과 $x_{t-n}$이 모두 $\xi_t$의 선형 사상으로 묶여 $V_t \le c_3 \Vert \xi_t \Vert_2^2 + c_4$가 성립한다.

> **고민 3.** 왜 1-스텝 실행 대신 **$n$-스텝 멀티스텝 실행(Algorithm 2)**과 **$L \ge 2n$ (Assumption 4)**이 잡음 환경의 비국소적(Non-local) 재귀적 실행가능성 증명에 핵심적인가?
> - *해설*: 무잡음 명목 경우(Theorem 2)에는 종단 등식 제약으로 실제 종단 상태가 정확히 $x^s = 0$에 도달하므로 1스텝만 이동하고 $(0,0)$을 덧붙이면 즉시 실행가능하다. 그러나 잡음이 있으면 실제 개루프 종단 상태 $\hat{x}_{t+L-n}$은 정확히 $0$이 아니라 $\mathcal{O}(\sqrt{\bar{\varepsilon}})$ 크기의 잔류 오차를 갖는다. 이 잔류 상태를 다시 정확히 원점으로 되돌려 다음 TEC를 만족시키려면 가제어성 지수인 최소 **$n$스텝의 데드비트 제어 구간**이 필요하며, 1스텝만 전진하면 이 $n$스텝 여유 공간이 생기지 않는다(1스텝 실행에서는 상태가 애초에 원점 아주 가까이에 있을 때만 국소적으로 가능, Remark 4). 또한 데드비트 $n$스텝과 새 TEC $n$스텝을 모두 수용하려면 $L \ge 2n$이 필수다.

> **고민 4.** 강인 MPC 비용함수의 $\alpha$ 정규화 항이 단순 $\lambda_\alpha \Vert \alpha \Vert_2^2$가 아니라 **$\lambda_\alpha \bar{\varepsilon}\Vert \alpha \Vert_2^2$**로 잡음 상계 $\bar{\varepsilon}$를 곱해 스케일링한 수학적 이유는 무엇인가?
> - *해설*: 두 가지 핵심 이유가 있다. 첫째, $\bar{\varepsilon} \to 0$ 극한에서 정규화 항이 자연스럽게 $0$으로 소멸해 무잡음 명목 MPC(Eq. 3)의 최적성(무편향 추종)을 정확히 회복한다(Remark 2). 둘째, 증명(Proposition 1 및 Theorem 3)에서 $\lambda_\alpha \bar{\varepsilon}\Vert \alpha^* \Vert_2^2 \le V_{\text{ROA}}$로부터 $\bar{\varepsilon}\Vert \alpha^* \Vert_1 = \mathcal{O}(\sqrt{\bar{\varepsilon}})$가 유도되어 $\bar{\varepsilon} \to 0$일 때 개루프 예측 오차(Lemma 2)가 $0$으로 수렴하면서도, 리아푸노프 부등식 (41)의 페널티 유입 항 $c_{10}, c_{11}$이 $c_{\text{pe}}\bar{\varepsilon}$에 비례해 작아지도록 균형을 맞춘다.

## 9. 연관 연구 및 발전 흐름에서의 위치

- **모델기반 제어에서 데이터기반 MPC로의 전환** (`book-modern-robotics-ch11`): *Modern Robotics* Ch. 11이 다루는 고전적 모델기반 피드백·역동역학 제어는 정확한 물리 파라미터($M, C, g$ 또는 $A, B$)를 전제로 한다. 본 논문은 선형 동역학 영역에서 물리 파라미터 식별 단계를 완전히 제거하고, 오프라인 입출력 데이터 행렬만으로 모델기반 MPC와 동등한 폐루프 안정성 보장을 달성하는 패러다임 전환을 제시하였다.
- **안전·제약 보장 제어 기법과의 비교** (`paper-2019-ames-cbf-theory`): Ames et al. (2019)의 CBF-QP는 연속시간 비선형 모델(Control-Affine)을 바탕으로 1-스텝(Myopic) 최적화로 안전 집합의 전방 불변성(Forward Invariance)을 보장한다. 반면 본 논문의 데이터기반 MPC는 모델 없이 이산시간 LTI 시스템의 다스텝(Multi-step) 최적 궤적과 부준위 집합 불변성($V_t \le V_{\text{ROA}}$)을 보장하며, 출력 제약의 강인 만족은 후속 연구 [31]의 제약 축소(Constraint Tightening)로 확장된다.
- **이론보장 데이터제어 vs 강화학습(RL)** (`paper-2019-hwangbo-legged-rl`): Hwangbo et al. (2019) 같은 심층 RL은 고차원 비선형·접촉 역학(4족 보행 등)에서 탁월한 정책을 학습하지만 대량의 시뮬레이션 샘플이 필요하고 폐루프 안정성이나 제약 만족을 수학적으로 증명하기 어렵다. 본 논문은 적용 범위가 LTI 시스템으로 제한되는 대신, 단 하나의 짧은 개루프 데이터 궤적($N=400$)만으로 재귀적 실행가능성과 지수 안정성을 엄밀히 증명하는 대조적인 축을 대표한다.
- **직접 선행 및 후속 연구 흐름**: Willems et al. (2005) [12]의 Fundamental Lemma를 MPC에 적용한 Coulson et al. (2019)의 **DeePC** [21], [22]가 실용적 출발점이라면, 본 논문은 거기에 **최초의 폐루프 이론 보장(TEC + Ridge + $n$-step)**을 부여한 기념비적 작업이다. 이후 저자들은 인공 평형점 추종(Berberich et al., IFAC 2020 [27]), 강인 출력 제약 만족 [31], 그리고 선형 파라미터 가변(LPV)·비선형 데이터기반 MPC로 연구 지평을 넓혀 나갔다.
