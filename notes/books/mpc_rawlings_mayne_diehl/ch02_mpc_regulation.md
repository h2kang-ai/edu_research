---
id: "book-mpc-ch02"
type: "book_chapter"
book_title: "Model Predictive Control: Theory, Computation, and Design (2nd Edition)"
chapter: "Ch. 2"
title: "Ch. 2 MPC 레귤레이션과 안정성 이론 (Regulation: Recursive Feasibility · Lyapunov Stability · Suboptimal & Economic MPC)"
authors: ["James B. Rawlings", "David Q. Mayne", "Moritz M. Diehl"]
year: 2017
venue: "Nob Hill Publishing"
venue_tier: "Book"
pdf_path: "library/books/rawlings_mayne_diehl_2017_mpc_2ed.pdf"
method: ["control-optimal", "control-nonlinear", "control-safety"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation", "safety"]
keywords: ["Recursive Feasibility", "Control Invariant Set", "Lyapunov Stability", "Terminal Ingredients", "CLF", "IOSS", "Suboptimal MPC", "Economic MPC", "Dissipativity"]
summary: "제약 비선형 MPC의 재귀적 실현성(Recursive Feasibility), 종단 비용·종단 영역 기반 Lyapunov 점근·지수 안정성 증명, 그리고 차선적(Suboptimal) 및 경제적(Economic) MPC의 이론적 토대를 정립하는 핵심 챕터."
relations:
  - target: "book-mpc-ch01"
    type: "builds_on"
    label: "LQR → 비선형 제약 MPC"
---

## 1. 챕터 핵심 요약
> 이 챕터는 외란이 없는 명목(Nominal) 비선형 제약 시스템 $x^+ = f(x, u)$에서 **유한 지평선 MPC가 왜, 어떤 조건 하에서 폐루프 안정성을 보장하는지**를 엄밀한 Lyapunov 이론으로 규명합니다. 핵심은 (1) 종단 영역 $\mathbb{X}_f$의 **제어 불변성(Control Invariance)**으로 최적화 문제의 **재귀적 실현성(Recursive Feasibility)**을 확보하고, (2) 종단 비용 $V_f$가 $\mathbb{X}_f$ 내에서 **국소 제어 Lyapunov 함수(Local CLF)** 조건을 만족하게 하여 최적 가치함수 $V_N^0(x)$ 자체가 폐루프 Lyapunov 함수가 되도록 만드는 것입니다. 나아가 종단 제약 생략($\beta V_f$), 비볼록 최적화에서 전역 최적해를 요구하지 않는 **차선적(Suboptimal) MPC**, 양의 정부호 비용이 아닌 일반 경제 비용을 최적화하는 **경제적(Economic) MPC(소산성 및 회전 비용)**, 그리고 이산 구동기(Discrete Actuators)까지 하나의 일관된 안정성 프레임워크로 확장합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 315" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MPC 재귀적 실현성과 Lyapunov 안정성 기하학: 중첩 실현 가능 영역 X_N과 시프트 궤적">
    <defs>
      <marker id="arrow-ch02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch02-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch02-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Left panel: Nested Feasibility & Shifted Trajectory Geometry -->
    <rect x="14" y="14" width="490" height="286" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="259" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Recursive Feasibility &amp; Shifted Trajectory Geometry</text>

    <!-- Outer X_N -->
    <ellipse cx="260" cy="172" rx="220" ry="110" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8" stroke-dasharray="6,3"/>
    <text x="88" y="96" font-size="11.5" font-weight="700" fill="#1d4ed8">X_N (Positive Invariant)</text>

    <!-- X_{N-1} -->
    <ellipse cx="282" cy="174" rx="158" ry="82" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <text x="165" y="122" font-size="11" font-weight="600" fill="#0369a1">X_{N-1} ⊂ X_N</text>

    <!-- Terminal Set X_f -->
    <ellipse cx="325" cy="178" rx="82" ry="48" fill="#dcfce7" stroke="#059669" stroke-width="2"/>
    <text x="325" y="148" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">X_f (Control Invariant)</text>
    <text x="325" y="216" text-anchor="middle" font-size="10" fill="#047857">V_f(f(x, κ_f)) - V_f(x) ≤ -ℓ(x, κ_f)</text>

    <!-- Origin -->
    <circle cx="325" cy="182" r="4" fill="#0f172a"/>
    <text x="336" y="186" font-size="11" font-weight="700" fill="#0f172a">0</text>

    <!-- State trajectory points -->
    <circle cx="88" cy="195" r="4.5" fill="#1d4ed8"/>
    <text x="78" y="214" font-size="11" font-weight="700" fill="#1d4ed8">x(0)</text>

    <circle cx="162" cy="178" r="4.5" fill="#2563eb"/>
    <text x="152" y="198" font-size="11" font-weight="700" fill="#2563eb">x^+</text>

    <circle cx="272" cy="166" r="4.5" fill="#2563eb"/>
    <text x="272" y="158" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">x^0(N) ∈ X_f</text>

    <circle cx="306" cy="176" r="4.5" fill="#059669"/>
    <text x="366" y="170" font-size="10.5" font-weight="600" fill="#059669">f(x^0(N), κ_f)</text>

    <!-- Arrows along trajectory -->
    <line x1="93" y1="194" x2="156" y2="179" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-ch02-blue)"/>
    <path d="M 167 177 Q 218 164 266 166" fill="none" stroke="#2563eb" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arrow-ch02-blue)"/>
    <line x1="277" y1="167" x2="300" y2="174" stroke="#059669" stroke-width="2.2" marker-end="url(#arrow-ch02-green)"/>

    <!-- Right panel: Proof Architecture -->
    <rect x="524" y="14" width="342" height="286" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="695" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Lyapunov Stability Proof Pipeline</text>

    <!-- Box 1 -->
    <rect x="544" y="50" width="302" height="52" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.6"/>
    <text x="695" y="70" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400e">1. Terminal Ingredients (Assump. 2.14)</text>
    <text x="695" y="89" text-anchor="middle" font-size="10.5" fill="#78350f">X_f control invariant + V_f local CLF</text>

    <!-- Box 2 -->
    <rect x="544" y="120" width="302" height="52" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.6"/>
    <text x="695" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">2. Shifted Candidate &amp; Descent</text>
    <text x="695" y="159" text-anchor="middle" font-size="10.5" fill="#047857">V_N^0(x^+) ≤ V_N(x^+, u_tilde) ≤ V_N^0(x) - ℓ(x, κ_N)</text>

    <!-- Box 3 -->
    <rect x="544" y="190" width="302" height="44" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>
    <text x="695" y="209" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">3. K_∞ Bounds (Prop. 2.16 / Assump. 2.17)</text>
    <text x="695" y="225" text-anchor="middle" font-size="10.5" fill="#1e40af">α_1(|x|) ≤ V_N^0(x) ≤ α_2(|x|) on X_N</text>

    <!-- Box 4 -->
    <rect x="544" y="250" width="302" height="38" rx="8" fill="#faf5ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="695" y="274" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">Asymptotic / Exponential Stability (Thm. 2.19)</text>

    <!-- Vertical connectors -->
    <line x1="695" y1="102" x2="695" y2="118" stroke="#1e293b" stroke-width="1.6" marker-end="url(#arrow-ch02)"/>
    <line x1="695" y1="172" x2="695" y2="188" stroke="#1e293b" stroke-width="1.6" marker-end="url(#arrow-ch02)"/>
    <line x1="695" y1="234" x2="695" y2="248" stroke="#1e293b" stroke-width="1.6" marker-end="url(#arrow-ch02)"/>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 2 MPC 안정성 이론의 기하학적 구조: 종단 불변 영역 $\mathbb{X}_f$로 진입한 예측 궤적을 시프트하여 다음 스텝의 실현 가능 후보해 $\tilde{\mathbf{u}}$를 구성하고, 최적 가치함수 $V_N^0(x)$의 Lyapunov 감소를 증명하는 파이프라인</p>
</div>

## 3. 개념적 동기 및 물리적 직관
- **DP의 실용적 구현으로서의 MPC**: 제약이 있는 비선형 최적 제어 문제 $\mathbb{P}_\infty(x)$를 오프라인 DP로 풀면 모든 상태에 대한 피드백 법칙 $\kappa_\infty(\cdot)$을 얻지만 차원의 저주(Curse of Dimensionality)로 고차원에서는 불가능합니다. MPC는 현재 상태 $x$에 대해서만 유한 지평선 개루프 최적화 $\mathbb{P}_N(x)$를 온라인으로 풀어 $\kappa_N(x) := u^0(0; x)$를 산출합니다. 명목(결정론적) 시스템에서는 매 시점 온라인 최적화 결과가 DP 피드백 법칙과 **정확히 일치**합니다.
- **왜 종단 비용 $V_f$와 종단 영역 $\mathbb{X}_f$가 필요한가?**: Ch. 1에서 확인했듯 유한 지평선 최적화는 근시안적이어서 폐루프 안정성을 보장하지 못합니다. 무한 지평선 잔여 비용 $V_\infty^0(x(N))$을 정확히 알 수 없으므로, 원점 근방의 제어 불변 집합 $\mathbb{X}_f$ 안에서 국소 안정화 제어기 $\kappa_f(x)$에 대한 상계 비용 $V_f(x)$를 부여하여 무한 지평선 안정성 구조를 유한 지평선으로 이식합니다.

### 주요 기호 및 공간 정의 요약표

| 기호 | 정의 / 공간 | 의미 및 물리적 해석 |
| :--- | :--- | :--- |
| $x^+ = f(x, u)$ | $f: \mathbb{Z} \to \mathbb{R}^n$ | 연속 이산시간 비선형 동역학 ($f(0, 0) = 0$) |
| $\phi(k; x, \mathbf{u})$ | $\mathbb{R}^n$ | 초기 상태 $x$, 입력열 $\mathbf{u}$에 의한 시각 $k$의 시스템 해 |
| $\mathbb{Z}, \mathbb{X}, \mathbb{U}(x)$ | $\mathbb{Z} \subseteq \mathbb{R}^n \times \mathbb{R}^m$ | 결합 상태-입력 제약 집합 ($\mathbb{U}(x) := \{u \mid (x, u) \in \mathbb{Z}\}$) |
| $\mathbb{X}_f, V_f(x)$ | $\mathbb{X}_f \subseteq \mathbb{X}, \; V_f: \mathbb{X}_f \to \mathbb{R}_{\ge 0}$ | 종단 제약 집합(Terminal Set) 및 종단 비용(Terminal Cost) |
| $\mathcal{U}_N(x), \mathcal{X}_N$ | $\mathcal{U}_N(x) \subseteq \mathbb{R}^{Nm}, \; \mathcal{X}_N \subseteq \mathbb{X}$ | $x$에서 실현 가능한 입력열 집합 및 $N$스텝 제어가능 영역(흡인 영역) |
| $V_N^0(x), \kappa_N(x)$ | $V_N^0: \mathcal{X}_N \to \mathbb{R}_{\ge 0}$ | 최적 가치함수 및 암묵적 MPC 제어 법칙 ($\kappa_N(x) := u^0(0; x)$) |
| $\mathcal{K}, \mathcal{K}_\infty, \mathcal{KL}$ | 비교 함수족 | 안정성 정량화를 위한 연속·단조증가($\mathcal{K}$), 무계($\mathcal{K}_\infty$), 감쇠($\mathcal{KL}$) 함수 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 제약 비선형 MPC 정식화, 해의 존재성 및 연속성
유한 지평선 $N$에 대한 비용함수와 파라메트릭 최적화 문제 $\mathbb{P}_N(x)$는 다음과 같이 정의됩니다(Eq. 2.3–2.7).

$$V_N(x, \mathbf{u}) := \sum_{k=0}^{N-1} \ell(x(k), u(k)) + V_f(x(N)), \quad x(k) := \phi(k; x, \mathbf{u})$$

$$\mathbb{P}_N(x) : \quad V_N^0(x) := \min_{\mathbf{u}} \left\{ V_N(x, \mathbf{u}) \mid \mathbf{u} \in \mathcal{U}_N(x) \right\}$$

$$\mathcal{Z}_N := \left\{ (x, \mathbf{u}) \mid (\phi(k; x, \mathbf{u}), u(k)) \in \mathbb{Z} \; \forall k \in \mathbb{I}_{0:N-1}, \; \phi(N; x, \mathbf{u}) \in \mathbb{X}_f \right\}$$

$$\mathcal{U}_N(x) := \{ \mathbf{u} \mid (x, \mathbf{u}) \in \mathcal{Z}_N \}, \quad \mathcal{X}_N := \{ x \in \mathbb{X} \mid \mathcal{U}_N(x) \neq \emptyset \}$$

- **해의 존재성 (Proposition 2.4)**: $f, \ell, V_f$가 연속이고(Assumption 2.2), $\mathbb{Z}$가 닫혀 있으며 $\mathbb{U}(x), \mathbb{X}_f$가 콤팩트(Compact)하면(Assumption 2.3), Weierstrass 정리에 의해 모든 $x \in \mathcal{X}_N$에서 전역 최소해 $\mathbf{u}^0(x)$가 존재합니다.
- **가치함수와 제어 법칙의 연속성 (Theorem 2.7 & Example 2.8)**:
  - 상태 제약이 없거나($\mathbb{X} = \mathbb{X}_f = \mathbb{R}^n$), 시스템이 선형이고 $\mathbb{Z}$가 다면체(Polyhedral)이면 $V_N^0(x)$는 연속입니다. 해가 유일하면 $\kappa_N(x)$도 연속입니다(예: Example 2.6의 포화 선형 제어기 $\kappa_N(x) = \operatorname{sat}(-3x/5)$는 구간별 아핀(Piecewise Affine) 연속 함수).
  - 반면 비선형 시스템에 종단 등식 제약($\mathbb{X}_f = \{0\}$)이 있으면 Example 2.8($x_1^+ = x_1 + u, \; x_2^+ = x_2 + u^3$)처럼 $\mathcal{U}_N(x)$ 자체가 불연속적으로 변해 $V_N^0(x)$와 $\kappa_N(x)$ 모두 **불연속**이 될 수 있습니다. 이 불연속성은 Ch. 3의 강인성 분석에서 결정적 장애물이 됩니다.

---

### 4.2 동적 계획법(DP) 재귀식과 재귀적 실현성 (Recursive Feasibility)
남은 스텝 수 $j = 1, \dots, N$에 대한 DP 재귀식(Eq. 2.9–2.11)은 다음과 같습니다.

$$V_j^0(x) = \min_{u \in \mathbb{U}(x)} \left\{ \ell(x, u) + V_{j-1}^0(f(x, u)) \mid f(x, u) \in \mathcal{X}_{j-1} \right\}, \quad V_0^0(x) = V_f(x)$$

$$\mathcal{X}_j = \left\{ x \in \mathbb{X} \mid \exists u \in \mathbb{U}(x) \text{ s.t. } f(x, u) \in \mathcal{X}_{j-1} \right\}, \quad \mathcal{X}_0 = \mathbb{X}_f$$

**재귀적 실현성 증명 (Proposition 2.10)**:
$\mathbb{X}_f$가 **제어 불변 집합(Control Invariant Set)**이라면(즉, 모든 $x \in \mathbb{X}_f$에 대해 $f(x, u) \in \mathbb{X}_f$인 $u \in \mathbb{U}(x)$ 존재), 수학적 귀납법으로 중첩 성질이 성립합니다.
1. $j = 1$: 모든 $x \in \mathcal{X}_0 = \mathbb{X}_f$에 대해 $f(x, u) \in \mathcal{X}_0$인 $u$가 있으므로 $\mathcal{X}_0 \subseteq \mathcal{X}_1$이며, $\mathcal{X}_1$도 제어 불변입니다.
2. 귀납 단계: $\mathcal{X}_{j-1} \subseteq \mathcal{X}_j$가 모든 $j \ge 1$에 성립합니다.
3. **결론**: 임의의 $x \in \mathcal{X}_N$에 MPC 입력 $\kappa_N(x)$를 가하면 다음 상태는 $x^+ = f(x, \kappa_N(x)) \in \mathcal{X}_{N-1} \subseteq \mathcal{X}_N$에 속합니다. 즉, $\mathcal{X}_N$은 폐루프 시스템 $x^+ = f(x, \kappa_N(x))$의 **양 불변 집합(Positive Invariant Set)**이며, 초기에 해가 존재하면 모든 미래 시점에서도 반드시 해가 존재합니다(**Recursive Feasibility**).

---

### 4.3 MPC의 Lyapunov 점근·지수 안정성 증명 (Theorem 2.19 & 2.21)
**기본 안정성 가정 (Assumption 2.14)**:
1. **(종단 불변성 및 국소 CLF 감소 조건)**: 모든 $x \in \mathbb{X}_f$에 대해 $(x, u) \in \mathbb{Z}$인 $u$가 존재하여 다음을 만족합니다.

$$f(x, u) \in \mathbb{X}_f, \quad V_f(f(x, u)) - V_f(x) \le -\ell(x, u)$$

2. **(단계 비용 하계 및 종단 비용 상계)**: $\mathcal{K}_\infty$ 함수 $\alpha_1, \alpha_f$가 존재하여 $\ell(x, u) \ge \alpha_1(\lvert x \rvert)$ ($\forall x \in \mathcal{X}_N$) 및 $V_f(x) \le \alpha_f(\lvert x \rvert)$ ($\forall x \in \mathbb{X}_f$)를 만족합니다.

**3단계 Lyapunov 조건 검증**:
1. **하계 (Lower Bound)**: $V_N^0(x) \ge \ell(x, \kappa_N(x)) \ge \alpha_1(\lvert x \rvert)$ ($\forall x \in \mathcal{X}_N$).
2. **감소 조건 (Descent Property, Eq. 2.17)**: 현재 상태 $x \in \mathcal{X}_N$의 최적 입력열을 $\mathbf{u}^0(x) = \{u^0(0; x), \dots, u^0(N-1; x)\}$, 최적 상태열을 $\mathbf{x}^0(x)$라 하자. 다음 상태 $x^+ = x^0(1; x)$에서 한 스텝 시프트하고 끝에 Assumption 2.14(a)의 종단 제어 $u_f \in \mathbb{U}(x^0(N; x))$를 붙인 **후보 입력열(Warm-Start Candidate)**을 구성합니다.

$$\tilde{\mathbf{u}} := \left\{ u^0(1; x), u^0(2; x), \dots, u^0(N-1; x), u_f \right\} \in \mathcal{U}_N(x^+)$$

최적성에 의해 $V_N^0(x^+) \le V_N(x^+, \tilde{\mathbf{u}})$이며, $j = 1, \dots, N-1$ 구간이 정확히 겹치므로 대수적으로 소거됩니다.

$$V_N(x^+, \tilde{\mathbf{u}}) = V_N^0(x) - \ell(x, \kappa_N(x)) - V_f(x^0(N; x)) + \ell(x^0(N; x), u_f) + V_f(f(x^0(N; x), u_f))$$

Assumption 2.14(a)에 의해 마지막 세 항의 합은 $0$ 이하이므로 즉시 다음 Lyapunov 감소 부등식을 얻습니다.

$$V_N^0(f(x, \kappa_N(x))) - V_N^0(x) \le -\ell(x, \kappa_N(x)) \le -\alpha_1(\lvert x \rvert), \quad \forall x \in \mathcal{X}_N$$

3. **상계 (Upper Bound) 및 가치함수 단조성 (Proposition 2.18 & 2.16)**:
   - DP 재귀식에 귀납법을 적용하면 $V_{j+1}^0(x) \le V_j^0(x) \le V_f(x)$ ($\forall x \in \mathbb{X}_f$)가 성립합니다(Proposition 2.18).
   - 만약 $\mathbb{X}_f$가 원점을 내부(Interior)에 포함하면, $0 \le V_N^0(x) \le \alpha_f(\lvert x \rvert)$ ($\forall x \in \mathbb{X}_f$)이므로 $V_N^0$는 원점에서 연속이며, 국소 유계성(Proposition 2.15)에 의해 전체 $\mathcal{X}_N$으로 확장된 $\mathcal{K}_\infty$ 상계 $V_N^0(x) \le \alpha_2(\lvert x \rvert)$가 존재합니다(Proposition 2.16). ($\mathbb{X}_f = \{0\}$처럼 내부가 없으면 약제어가능성 Assumption 2.17을 별도 가정합니다.)

**결론 (Theorem 2.19 & 2.21)**:
$V_N^0(x)$가 $\mathcal{X}_N$ 위에서 Lyapunov 함수 조건을 모두 만족하므로, 원점은 $\mathcal{X}_N$에서 **점근 안정(AS)**입니다. 나아가 $\alpha_i(s) = c_i s^a$ 형태(예: 이차 비용 $a=2$)이면 **지수 안정(Exponentially Stable, ES)**이 보장됩니다.

**양의 반정부호 단계 비용 $\ell(y, u)$과 IOSS (Theorem 2.24)**:
출력 비용 $\ell(y, u) = \frac{1}{2}(y^\top Q_y y + u^\top R u)$처럼 상태에 대해 양의 반정부호($Q = C^\top Q_y C \succeq 0$)일 때는 $V_N^0(x)$만으로 하계를 얻을 수 없습니다. 이때 시스템이 **IOSS(Input/Output-to-State Stable, 선형에서는 $(A, C)$ 검출가능성과 동치)**이면 IOSS-Lyapunov 함수 $W(x)$가 존재하여 $V(x) = V_N^0(x) + W(x)$가 유효한 Lyapunov 함수가 되며 원점의 점근 안정성이 복구됩니다.

---

### 4.4 종단 요소($V_f, \mathbb{X}_f, \kappa_f$) 설계법과 종단 제약 생략
1. **제약 선형 시스템 (Sec. 2.5.4)**:
   - $(A, B)$가 안정화 가능할 때 무제약 무한 지평선 LQR 해 $P$ (DARE 해)와 이득 $K = -(B^\top P B + R)^{-1} B^\top P A$를 구해 $V_f(x) = \frac{1}{2} x^\top P x$로 둡니다.
   - $\mathbb{X}_f$는 폐루프 $x^+ = (A + BK)x$에 대한 **최대 제약 허용 불변 집합(Maximal Invariant Constraint Admissible Set)** $O_\infty \subseteq \{x \in \mathbb{X} \mid Kx \in \mathbb{U}\}$로 잡습니다.
   - **흥미로운 성질**: $V_f = V_\infty^{\text{uc}}$를 쓰면 $\mathbb{X}_f$ 안에서 제약이 비활성이므로 $V_N^0(x) = V_f(x)$ 및 $\kappa_N(x) = Kx$가 성립하며, $\mathbb{X}_f$ 자체가 MPC 폐루프의 양 불변 집합이 됩니다.
2. **제약 비선형 시스템의 국소 선형화 설계 (Sec. 2.5.5, Eq. 2.22–2.25)**:
   - 원점에서 선형화한 $(A, B) = (f_x(0,0), f_u(0,0))$에 대해 안정화 이득 $K$를 고르고, **여유 계수 $\gamma > 1$**을 곱한 Lyapunov 방정식을 풉니다.

$$A_K^\top P A_K + \gamma Q_K = P, \quad A_K := A + BK, \quad Q_K := Q + K^\top R K$$

   - 비선형 오차 $e(x) := f(x, Kx) - A_K x$는 $e(0) = 0, \; e_x(0) = 0$이므로 테일러 정리에 의해 원점 근방에서 $\lvert e(x) \rvert \le \frac{1}{2} c_\delta \lvert x \rvert^2$ (2차 미소량)입니다. 따라서 충분히 작은 타원체 준위 집합(Sublevel Set) $\mathbb{X}_f = \operatorname{lev}_a V_f = \{x \mid \frac{1}{2}x^\top P x \le a\}$ 안에서는 비선형 오차항 $(A_K x)^\top P e(x) + \frac{1}{2} e(x)^\top P e(x)$이 여유 항 $\frac{\gamma - 1}{2} x^\top Q_K x$에 흡수되어 $V_f(f(x, Kx)) - V_f(x) \le -\frac{1}{2} x^\top Q_K x$가 성립합니다.
3. **종단 제약 $\mathbb{X}_f$ 생략 가능성 — 가중 종단 비용 $\beta V_f$ (Sec. 2.6, Theorem 2.41)**:
   - 종단 제약 $x(N) \in \mathbb{X}_f$를 제거하는 대신 종단 비용을 $\beta V_f(x(N))$ ($\beta \ge 1$)로 증폭한 문제 $\mathbb{P}_N^\beta(x)$를 풉니다.
   - **핵심 논리 (Lemma 2.40)**: 최적 궤적의 끝점 $x^\beta(N; x) \notin \mathbb{X}_f$라면, 경로상의 모든 점 $x^\beta(i; x)$도 $\mathbb{X}_f$ 밖에 있어야 합니다(만약 중간에 $\mathbb{X}_f$에 진입했다면 $\kappa_f$를 따랐을 때 비용이 $\beta a$ 이하이므로 모순). 따라서 $\mathbb{X} \setminus \mathbb{X}_f$에서 $\ell(x, u) \ge d > 0$이면 총 비용은 $Nd + \beta a$를 초과합니다.
   - 대우 명제에 의해 초기 상태가 흡인 영역 $\Gamma_N^\beta := \{ x \mid \hat{V}_N^\beta(x) \le Nd + \beta a \}$에 속하면 **종단 제약 없이도 $x^\beta(N; x) \in \mathbb{X}_f$가 암묵적으로 자동 만족**되며, $\beta$를 키울수록 $\Gamma_N^\beta$가 확장됩니다.

---

### 4.5 차선적 MPC (Suboptimal MPC, Sec. 2.7)
비선형 MPC의 최적화 문제 $\mathbb{P}_N(x)$는 비볼록(Nonconvex)이므로 온라인에서 전역 최적해 $\mathbf{u}^0(x)$를 구하는 것은 사실상 불가능합니다. **차선적 MPC**는 전역 최적성 대신 **웜스타트(Warm-Start)보다 비용이 크지 않은 임의의 실현 가능 해**만으로 점근 안정성을 보장합니다(Scokaert et al. 1999; Allan et al. 2017).

- **허용 웜스타트와 확장 상태 $z = (x, \tilde{\mathbf{u}})$**:
  현재 상태 $x$와 허용 웜스타트 $\tilde{\mathbf{u}} \in \tilde{\mathcal{U}}_N(x)$ ($\mathbb{X}_f$ 안에서는 $V_N(x, \tilde{\mathbf{u}}) \le V_f(x)$ 강제)를 묶어 확장 상태 $z := (x, \tilde{\mathbf{u}})$를 정의합니다.
  매 스텝 $V_N(x, \mathbf{u}) \le V_N(x, \tilde{\mathbf{u}})$를 만족하는 임의의 실현 가능 입력열 $\mathbf{u}$를 계산해 첫 입력 $u(0)$를 인가하고, 다음 웜스타트 $\tilde{\mathbf{u}}^+$는 시프트 입력열 $\tilde{\mathbf{u}}_w(x, \mathbf{u}) = \{u(1), \dots, u(N-1), \kappa_f(x(N))\}$ (또는 $x^+ \in \mathbb{X}_f$일 때 더 낮은 비용의 $\tilde{\mathbf{u}}_f(x^+)$)로 갱신합니다.
- **차분 포함식(Difference Inclusion) 안정성 (Theorem 2.48)**:
  최적화 해가 유일하지 않으므로 $z^+ \in H(z)$의 차분 포함식으로 전개되며, 비용함수 $V_N(z)$ 자체가 확장 상태 공간 $\tilde{\mathcal{Z}}_N$ 위의 Lyapunov 함수가 되어 원점의 점근 안정성($\lvert x(k; z) \rvert \le \tilde{\beta}(\lvert x \rvert, k)$)이 보장됩니다.

---

### 4.6 경제적 MPC (Economic MPC, Sec. 2.8) 및 이산 구동기 (Sec. 2.9)
추종 비용 대신 원재료비·에너지 소비 등 일반 경제 비용 $\ell(x, u)$를 직접 최소화하면 $\ell(x, u)$는 정상상태 $(x_s, u_s)$에 대해 양의 정부호가 아니며, 오히려 주기적 진동(Cycling)이 정상상태 운전보다 경제적으로 유리할 수 있습니다.

1. **점근 평균 성능 보장 (Proposition 2.52)**:
   종단 등식 제약 $\mathbb{X}_f = \{x_s\}$ ($V_f \equiv 0$) 하에서 시프트 후보해를 비교하면 다음 부등식을 얻습니다(Eq. 2.34).

$$V_N^0(f(x, \kappa_N(x))) \le V_N^0(x) - \ell(x, \kappa_N(x)) + \ell(x_s, u_s)$$

   이를 $k = 0, \dots, t-1$까지 합하고 $t$로 나눈 뒤 $t \to \infty$ 극한을 취하면, 경제적 MPC의 장기 평균 비용은 항상 정상상태 비용보다 같거나 우수합니다.

$$\limsup_{t \to \infty} \frac{1}{t} \sum_{k=0}^{t-1} \ell(x(k), u(k)) \le \ell(x_s, u_s)$$

2. **엄격 소산성(Strict Dissipativity)과 회전 단계 비용 (Def. 2.53 & Theorem 2.56)**:
   시스템이 공급률(Supply Rate) $s(x, u) = \ell(x, u) - \ell(x_s, u_s)$에 대해 저장 함수(Storage Function) $\lambda: \mathbb{X} \to \mathbb{R}$를 갖는 **엄격 소산(Strictly Dissipative)** 조건을 만족한다고 하자.

$$\lambda(f(x, u)) - \lambda(x) \le \ell(x, u) - \ell(x_s, u_s) - \alpha(\lvert x - x_s \rvert)$$

   이때 **회전 단계 비용(Rotated Stage Cost)** $\tilde{\ell}(x, u)$를 정의합니다(Diehl et al., 2011).

$$\tilde{\ell}(x, u) := \ell(x, u) - \ell(x_s, u_s) + \lambda(x) - \lambda(f(x, u)) \ge \alpha(\lvert x - x_s \rvert)$$

   $N$스텝 합산 시 망원급수(Telescoping Sum)로 중간 $\lambda$ 항이 모두 소거되고 $x(N) = x_s$가 고정되어 있으므로, 회전 총 비용 $\tilde{V}_N(x, \mathbf{u})$는 원래 비용 $V_N(x, \mathbf{u})$와 상수항만 다릅니다(Eq. 2.38).

$$\tilde{V}_N(x, \mathbf{u}) = V_N(x, \mathbf{u}) - N\ell(x_s, u_s) + \lambda(x) - \lambda(x_s)$$

   따라서 두 문제는 **정확히 동일한 최적 제어 법칙 $\kappa_N(x)$**를 산출하며, $\tilde{V}_N^0(x)$가 양의 정부호 Lyapunov 함수 역할을 하여 $x_s$의 점근 안정성이 증명됩니다.

3. **이산 구동기 (Discrete Actuators, Sec. 2.9)**:
   On/Off 스위치나 정수형 입력이 포함되어 $\mathbb{U}$가 비연결(Disconnected) 집합이 되더라도, Assumption 2.3은 $\mathbb{U}$의 볼록성이나 내부 존재가 아닌 **콤팩트성(닫힘+유계)**만 요구합니다. 따라서 Theorem 2.19, 2.24, 2.39, 2.56의 명목 안정성 이론이 **그대로 성립**하며, 다만 실현 가능 영역 $\mathcal{X}_N$이 비연결 집합이 될 수 있음에 유의해야 합니다(Example 2.58).

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)
> **고민 1. 비선형 시스템의 종단 비용 설계(Sec. 2.5.5)에서 Lyapunov 방정식 $A_K^\top P A_K + \gamma Q_K = P$에 왜 $\gamma = 1$이 아니라 $\gamma > 1$을 곱하는가?**
> - *생각해볼 점*: 선형 시스템에서는 $\gamma = 1$로 충분한데, 비선형 시스템에서 $\gamma = 1$을 쓰면 어떤 문제가 발생하는가?
> - *핵심 힌트 및 해설*: $\gamma = 1$이면 선형화 모델에서 $V_f(A_K x) - V_f(x) = -\frac{1}{2} x^\top Q_K x$로 여유(Margin)가 정확히 $0$입니다. 실제 비선형 시스템 $f(x, Kx) = A_K x + e(x)$에는 2차 오차항 $e(x) = O(\lvert x \rvert^2)$가 존재하여 $(A_K x)^\top P e(x)$가 양수가 될 수 있고, 이 경우 아무리 작은 $\mathbb{X}_f$를 잡아도 $V_f(f(x, Kx)) - V_f(x) \le -\frac{1}{2}x^\top Q_K x$가 깨질 수 있습니다. $\gamma > 1$을 두면 $-\frac{\gamma - 1}{2} x^\top Q_K x$만큼의 2차 여유가 생겨, $O(\lvert x \rvert^3)$ 크기의 비선형 잔여항을 원점 근방에서 확실히 압도할 수 있습니다.

> **고민 2. 종단 제약 $\mathbb{X}_f$를 생략하고 $\beta V_f$를 쓰는 방식(Sec. 2.6)은 왜 실무에서 매력적이지만, 어떤 한계를 갖는가?**
> - *생각해볼 점*: $\mathbb{X}_f$를 없애면 최적화 문제가 어떻게 쉬워지며, 반대로 $\beta$를 키우거나 $N$이 짧을 때 어떤 문제가 생기는가?
> - *핵심 힌트 및 해설*: $\mathbb{X}_f$가 제거되면 비선형/타원체 종단 제약이나 복잡한 다면체 $O_\infty$ 제약을 풀지 않아도 되어 계산이 빨라지고 가치함수 연속성 확보에도 유리합니다. 그러나 (1) 안정성이 보장되는 흡인 영역 $\Gamma_N^\beta$가 사전에 명시적으로 주어지지 않고, (2) $\beta$를 너무 크게 잡으면 QP/NLP의 헤시안 조건수(Condition Number)가 악화되어 수치적 불안정성이 생기며, (3) 재귀적 실현성을 중첩 집합 $\mathcal{X}_j \subseteq \mathcal{X}_{j+1}$로 보장하려면 여전히 제어 불변 종단 제약이 필요조건입니다(Mayne, 2013).

> **고민 3. 차선적 MPC(Suboptimal MPC)에서 왜 원래 상태 $x$만으로 Lyapunov 함수를 정의하지 못하고 확장 상태 $z = (x, \tilde{\mathbf{u}})$를 도입해야 하는가?**
> - *생각해볼 점*: 같은 상태 $x$에 도달했더라도 웜스타트 $\tilde{\mathbf{u}}$가 다르면 비용 $V_N(x, \tilde{\mathbf{u}})$가 달라진다. 이것이 표준 Lyapunov 정리 적용을 어떻게 가로막는가?
> - *핵심 힌트 및 해설*: 표준 Lyapunov 함수 $V(x)$는 상태 $x$의 단일값 함수(Single-Valued Function)여야 합니다. 그러나 차선적 MPC에서는 전역 최적해를 구하지 않으므로 같은 $x$에서도 어떤 웜스타트 $\tilde{\mathbf{u}}$에서 출발했느냐에 따라 다음 입력과 비용이 달라집니다. 따라서 $(x, \tilde{\mathbf{u}})$를 하나의 동적 상태로 보고 차분 포함식 $z^+ \in H(z)$에 대해 $V_N(z)$를 Lyapunov 함수로 증명한 뒤, Proposition 2.44($\lvert \tilde{\mathbf{u}} \rvert \le \alpha_r(\lvert x \rvert)$)를 통해 $x$만의 점근 수렴 상계를 이끌어냅니다.

> **고민 4. 경제적 MPC에서 시스템이 엄격 소산(Strictly Dissipative)이 아니라면 어떤 동적 현상이 발생할 수 있는가?**
> - *생각해볼 점*: Proposition 2.52의 평균 성능 부등식과 회전 비용(Eq. 2.38)을 비교해 보라.
> - *핵심 힌트 및 해설*: 엄격 소산성이 깨지면 최적 정상상태 $(x_s, u_s)$보다 **주기적 궤도(Periodic Operation / Limit Cycle)**의 시간 평균 경제 비용이 더 낮아질 수 있습니다. 이 경우 경제적 MPC는 의도적으로 $x_s$를 불안정화하고 주기적 운전을 선택하여 정상상태보다 더 높은 경제적 이득을 달성합니다(Proposition 2.52는 여전히 성립).

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 3 (강인 및 확률적 MPC)**: Ch. 2의 안정성은 다음 상태가 예측과 정확히 일치한다($x^+ = f(x, u)$)는 명목 가정에 의존합니다. Ch. 3에서는 외란 $w$가 개입할 때 가치함수 $V_N^0$의 연속성이 **명목 강인성(Inherent Robustness)**을 결정함을 보이고, 외란 하에서도 재귀적 실현성을 지키는 **Tube MPC**로 확장합니다.
- **Ch. 6 & Ch. 8 (실시간 수치 최적화)**: Ch. 2.7의 차선적 MPC 이론은 비선형 MPC에서 매 스텝 단 몇 회의 SQP 반복(Real-Time Iteration, RTI)만 수행해도 안정성을 유지할 수 있는 이론적 근거를 제공합니다.
- **로보틱스·안전 제어(CBF-MPC) 연결**: 최근 로보틱스 논문에서 제어 장벽 함수(CBF)와 MPC를 결합할 때, 본 챕터의 제어 불변 집합 $\mathbb{X}_f$와 국소 CLF 감소 조건(Assumption 2.14)이 안전 집합 전방 불변성(Forward Invariance)과 안정성을 동시에 보증하는 핵심 수학적 뼈대로 사용됩니다.

## 7. 핵심 정리 체크리스트
- [ ] 종단 집합 $\mathbb{X}_f$의 제어 불변성으로부터 $\mathcal{X}_0 \subseteq \mathcal{X}_1 \subseteq \dots \subseteq \mathcal{X}_N$ 및 재귀적 실현성을 귀납적으로 증명할 수 있다.
- [ ] 시프트 후보 입력열 $\tilde{\mathbf{u}}$를 이용해 Assumption 2.14로부터 $V_N^0(x^+) - V_N^0(x) \le -\ell(x, \kappa_N(x))$를 직접 유도할 수 있다.
- [ ] 비선형 시스템의 국소 선형화 종단 비용 설계에서 $\gamma > 1$이 필요한 이유와 타원체 종단 영역 $\operatorname{lev}_a V_f$의 결정 원리를 설명할 수 있다.
- [ ] 차선적 MPC가 전역 최적해 없이도 확장 상태 $z = (x, \tilde{\mathbf{u}})$의 차분 포함식 Lyapunov 분석으로 안정성을 보장하는 구조를 이해한다.
- [ ] 경제적 MPC에서 엄격 소산성과 회전 단계 비용 $\tilde{\ell}(x, u)$의 망원급수 소거가 어떻게 정상상태 점근 안정성 증명으로 이어지는지 유도할 수 있다.
