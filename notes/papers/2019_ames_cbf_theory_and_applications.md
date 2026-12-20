---
id: "paper-2019-ames-cbf-theory"
type: "paper"
title: "Control Barrier Functions: Theory and Applications"
authors: ["Aaron D. Ames", "Samuel Coogan", "Magnus Egerstedt", "Gennaro Notomista", "Koushil Sreenath", "Paulo Tabuada"]
year: 2019
venue: "IEEE ECC"
venue_tier: "Top-Conf"
doi: "10.23919/ECC.2019.8796030"
url: "https://arxiv.org/abs/1903.11199"
pdf_path: "library/papers/2019_ames_control_barrier_functions_theory_and_applications.pdf"
method: ["control-safety", "control-optimal", "multi-agent-theory"]
platform: ["general", "mobile"]
system_scale: ["single-agent", "multi-homogeneous"]
task: ["safety", "navigation", "coordination"]
keywords: ["CBF", "CLF", "ECBF", "QP", "ASIF", "KKT", "SOS", "HJI", "Safety", "MAS"]
summary: "제어 배리어 함수(CBF)의 전방 불변성 및 점근 안정성(강인성) 이론을 Nagumo 정리로부터 엄밀히 정립하고, ASIF/CLF-CBF-QP, 액추에이터 제약 하의 SOS·HJI 합성, 고차 상대 차수용 지수 CBF(ECBF), 비매끄러운 다중 제약 합성과 이족 보행·자율주행·세그웨이·멀티로봇 실증까지 총망라한 튜토리얼 논문입니다."
relations:
  - target: "book-modern-robotics-ch11"
    type: "textbook_foundation"
    label: "피드백 제어 확장"
  - target: "book-modern-robotics-ch10"
    type: "compares_with"
    label: "실시간 안전 보완"
  - target: "book-modern-robotics-ch13"
    type: "textbook_foundation"
    label: "모바일 로봇 적용"
---

## 1. 한 줄 핵심 요약
> 컴퓨터 과학의 안전성(Safety: 나쁜 일이 절대 일어나지 않음)과 활성(Liveness: 좋은 일이 결국 일어남) 개념을 비선형 제어 이론으로 옮기면, **CLF**가 평형점 수렴이라는 활성(Stability)을 다루는 반면 **CBF**는 상태가 안전 집합 $\mathcal{C}$를 절대 벗어나지 않는 **전방 불변성(Forward Invariance)**을 보장합니다. 본 논문은 경계에서만 정의되던 Nagumo 정리와 발산 문제가 있던 Reciprocal CBF를 넘어, 안전 집합 외부까지 잘 정의되어 외란 복원력까지 부여하는 **Zeroing CBF**를 표준화하고, 이를 제어 입력에 아핀(Affine)인 선형 부등식으로 변환해 실시간 볼록 **QP**(ASIF 및 CLF-CBF-QP)로 푸는 통합 프레임워크를 이론·합성(SOS/HJI)·고차 상대 차수(ECBF)·로봇 실증까지 완결성 있게 제시합니다.

## 2. 대표 블록다이어그램 (ASIF / CLF-CBF-QP 안전 제어 아키텍처)
<div class="diagram-card">
  <svg viewBox="0 0 860 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ames 2019 CBF 안전 필터 ASIF 및 CLF-CBF-QP 아키텍처 블록다이어그램">
    <defs>
      <marker id="arr-dark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626" />
      </marker>
      <marker id="arr-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#b45309" />
      </marker>
    </defs>

    <!-- Offline CBF Synthesis Box -->
    <rect x="332" y="12" width="296" height="52" rx="8" fill="#fffbeb" stroke="#d97706" stroke-width="1.8" stroke-dasharray="4,3"/>
    <text x="480" y="33" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">오프라인 안전 집합 C 및 CBF h(x) 합성</text>
    <text x="480" y="51" text-anchor="middle" font-size="10.5" fill="#b45309">액추에이터 제약 u ∈ U: SOS / HJI 도달성 · 고차 차수: ECBF (K_α)</text>

    <!-- Reference / Task -->
    <rect x="14" y="106" width="112" height="72" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>
    <text x="70" y="135" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">목표 / 태스크</text>
    <text x="70" y="155" text-anchor="middle" font-size="10.5" fill="#475569">CLF V(x) / Ref</text>

    <!-- Nominal Controller -->
    <rect x="156" y="106" width="136" height="72" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="224" y="134" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">Nominal Controller</text>
    <text x="224" y="154" text-anchor="middle" font-size="10.5" fill="#1d4ed8">PD / HZD / MPC / RL</text>
    <text x="224" y="169" text-anchor="middle" font-size="10" fill="#3b82f6">u_des = k(x)</text>

    <!-- ASIF / CLF-CBF-QP Core -->
    <rect x="332" y="84" width="296" height="136" rx="12" fill="#fef2f2" stroke="#dc2626" stroke-width="2.2"/>
    <text x="480" y="108" text-anchor="middle" font-size="13.5" font-weight="800" fill="#991b1b">ASIF / CLF-CBF-QP 실시간 안전 필터</text>
    <text x="480" y="129" text-anchor="middle" font-size="11.5" font-weight="700" fill="#b91c1c">min ½‖u − u_des‖²  (또는 ½ uᵀHu + pδ²)</text>
    <line x1="350" y1="138" x2="610" y2="138" stroke="#fecaca" stroke-width="1.2"/>
    <text x="480" y="156" text-anchor="middle" font-size="11" font-weight="600" fill="#7f1d1d">[Hard CBF]  L_f h + L_g h · u ≥ −α(h(x))</text>
    <text x="480" y="174" text-anchor="middle" font-size="10.5" fill="#991b1b">[Soft CLF]  L_f V + L_g V · u ≤ −γ(V(x)) + δ</text>
    <text x="480" y="192" text-anchor="middle" font-size="10.5" fill="#991b1b">[Input]  u ∈ [u_min, u_max],  다중 제약 min h_i</text>
    <text x="480" y="210" text-anchor="middle" font-size="10" fill="#b91c1c">KKT 투영 닫힌 해 / 실시간 QP (Segway 0.4 ms)</text>

    <!-- Plant -->
    <rect x="684" y="106" width="160" height="72" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="764" y="133" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Control-Affine Plant</text>
    <text x="764" y="152" text-anchor="middle" font-size="11.5" font-weight="600" fill="#047857">ẋ = f(x) + g(x)u</text>
    <text x="764" y="169" text-anchor="middle" font-size="10" fill="#059669">(외란 w / 충돌 충격 Δ)</text>

    <!-- Forward Arrows -->
    <line x1="126" y1="142" x2="156" y2="142" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-dark)"/>
    <line x1="292" y1="142" x2="332" y2="142" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-dark)"/>
    <text x="312" y="132" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2563eb">u_des</text>
    <line x1="628" y1="142" x2="684" y2="142" stroke="#dc2626" stroke-width="2.2" marker-end="url(#arr-red)"/>
    <text x="656" y="132" text-anchor="middle" font-size="10.5" font-weight="700" fill="#dc2626">u*(x)</text>

    <!-- Offline Synthesis Arrow -->
    <line x1="480" y1="64" x2="480" y2="84" stroke="#b45309" stroke-width="1.8" marker-end="url(#arr-amber)"/>

    <!-- Feedback Loop -->
    <path d="M 764 178 L 764 268 L 224 268 L 224 178" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-dark)"/>
    <path d="M 480 268 L 480 220" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-dark)"/>
    <text x="480" y="288" text-anchor="middle" font-size="11" fill="#334155">상태 피드백 x(t)  |  멀티로봇 확장 상태 χ_i = [x_iᵀ, E_i]ᵀ 및 이웃 위치 p(x_j) 관측</text>
  </svg>
  <p class="diagram-caption">그림 1. 오프라인 안전 집합 합성(SOS/HJI/ECBF), 명목 제어기(u_des), 그리고 안전 제약(Hard CBF)과 성능 제약(Soft CLF)을 실시간 중재하는 ASIF / CLF-CBF-QP 폐루프 구조</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 안전 검증·제어 기법의 한계와 동기
전통적인 비선형 제어 이론은 Lamport의 분류상 **활성(Liveness)**에 해당하는 점근 안정성($x(t) \to x^*$)을 리아푸노프 함수(Lyapunov Function)와 **CLF**로 체계화해 왔습니다. 그러나 자율주행 차량, 이족 보행 로봇, 다중 로봇 군집과 같은 안전 필수(Safety-Critical) 시스템에서는 목표 달성보다 "위험 영역에 진입하지 않는 것(**Safety = Set Invariance**)"이 우선됩니다. 기존 접근들은 다음의 근본적 한계를 지녔습니다.

1. **Nagumo 정리 및 초기 배리어 인증(Barrier Certificates)의 경계 국한성**: $\dot{h}(x) \ge 0$ 조건을 경계 $\partial\mathcal{C}$ 위에서만 확인하면 제어기 합성 시 내부 영역에서 어떻게 부드럽게 개입해야 하는지 가이드가 없으며, 반대로 전체 집합 $\mathcal{C}$에서 $\dot{h}(x,u) \ge 0$을 강제하면(Wieland & Allgöwer 2007, Barrier Lyapunov Function 등) **모든 레벨 집합(Level Set)이 불변**이 되어 지나치게 보수적입니다.
2. **초기 역수형 배리어 함수(RCBF, Reciprocal CBF)의 발산과 강인성 부재**: $B(x) = 1/h(x)$ 형태는 경계 $\partial\mathcal{C}$에서 $B(x) \to \infty$로 발산하므로 수치적 특이성이 발생하고, 안전 집합 외부($x \notin \mathcal{C}$)에서는 아예 정의되지 않아 외란·모델링 오차로 경계를 살짝 넘었을 때 복귀를 보장할 수 없습니다.
3. **고차 상대 차수 및 액추에이터 포화 문제**: 위치 기반 안전 제약은 가속도·토크 입력 $u$에 대해 상대 차수(Relative Degree)가 $r \ge 2$인 경우가 대부분이며($L_g h(x) = 0$), 실제 물리 시스템의 입력 포화 $u \in U = [u_{\min}, u_{\max}]$를 무시하면 경계 근처에서 QP가 해를 잃는(Infeasibility) 치명적 실패가 발생합니다.

본 논문은 **Zeroing CBF**를 중심으로 이 세 가지 문제를 모두 포괄하는 통일된 수학적 프레임워크를 정립합니다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 정의역 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $x, \; u$ | $x \in D \subset \mathbb{R}^n, \; u \in U \subset \mathbb{R}^m$ | 시스템 상태 벡터 및 허용 제어 입력 벡터 |
| $f(x), \; g(x)$ | $f: D \to \mathbb{R}^n, \; g: D \to \mathbb{R}^{n \times m}$ | 제어 아핀 동역학 $\dot{x} = f(x) + g(x)u$의 국소 립시츠 벡터장 |
| $h(x)$ | $h: D \subset \mathbb{R}^n \to \mathbb{R}$ | 연속 미분 가능한 배리어 후보 함수 ($C^1$ 또는 $C^r$) |
| $\mathcal{C}, \; \partial\mathcal{C}, \; \text{Int}(\mathcal{C})$ | $\mathcal{C} \subset D \subset \mathbb{R}^n$ | 안전 집합 $\{x \in D : h(x) \ge 0\}$, 경계 $\{h=0\}$, 내부 $\{h>0\}$ |
| $L_f h(x), \; L_g h(x)$ | $\mathbb{R}, \; \mathbb{R}^{1 \times m}$ | 리 미분(Lie Derivatives): $\frac{\partial h}{\partial x} f(x)$와 $\frac{\partial h}{\partial x} g(x)$ |
| $\alpha(\cdot)$ | $\alpha : \mathbb{R} \to \mathbb{R}$ | 확장 클래스 $\mathcal{K}_\infty$ 함수 (전 실수선에서 순증가, $\alpha(0)=0$) |
| $\gamma(\cdot)$ | $\gamma : \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ | 클래스 $\mathcal{K}$ 함수 ($\gamma(0)=0$, 순증가) |
| $V(x), \; \delta$ | $V: D \to \mathbb{R}_{\ge 0}, \; \delta \in \mathbb{R}$ | 제어 리아푸노프 함수(CLF) 및 CLF 제약의 완화 변수(Slack/Relaxation) |
| $K_{\text{cbf}}(x), \; K_{\text{clf}}(x)$ | $\subseteq U$ | 상태 $x$에서 안전 조건 / 안정화 조건을 만족하는 허용 제어 입력 집합 |
| $u_{\text{des}}(x)$ (또는 $k(x)$) | $D \to \mathbb{R}^m$ | 안전성이 보장되지 않을 수 있는 기존 명목 제어기(Nominal Controller) 출력 |
| $\eta_b(x), \; K_\alpha$ | $\eta_b \in \mathbb{R}^r, \; K_\alpha \in \mathbb{R}^{1 \times r}$ | 상대 차수 $r$인 ECBF의 미분 상태 벡터 $[h, L_f h, \dots, L_f^{r-1}h]^\top$ 및 극배치 이득 |
| $\rho(x), \; \mathcal{A}, \; \beta(x)$ | $\rho: D \to \mathbb{R}, \; \beta: D \to U$ | 허용 상태 집합 $\mathcal{A}=\{x : \rho(x)\ge 0\}$ 및 명목 회피 제어기(Evading Maneuver) |
| $\chi_i, \; E_i, \; \rho_i(p_i)$ | $\chi_i = [x_i^\top, E_i]^\top$ | 멀티로봇 $i$의 에너지 확장 상태, 배터리 잔량, 충전소 복귀 필요 에너지 |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 Nagumo 정리에서 Reciprocal CBF를 거쳐 Zeroing CBF로

#### (1) 출발점: 제어 아핀 시스템과 Nagumo 정리
논문은 국소 립시츠(Locally Lipschitz)인 제어 아핀(Control-Affine) 비선형 시스템을 출발 모델로 둡니다(Eq. (1)).

$$\dot{x} = f(x) + g(x)u, \qquad x \in D \subset \mathbb{R}^n, \quad u \in U \subset \mathbb{R}^m$$

안전 집합 $\mathcal{C}$는 연속 미분 가능한 함수 $h : D \to \mathbb{R}$의 상위 레벨 집합(Superlevel Set)으로 정의합니다(Eq. (5)).

$$\mathcal{C} = \{x \in D : h(x) \ge 0\}, \quad \partial\mathcal{C} = \{x \in D : h(x) = 0\}, \quad \text{Int}(\mathcal{C}) = \{x \in D : h(x) > 0\}$$

자율 시스템 $\dot{x} = f_{\text{cl}}(x)$에서 $0$이 $h$의 정칙값(Regular Value), 즉 모든 $x \in \partial\mathcal{C}$에서 $\frac{\partial h}{\partial x}(x) \neq 0$이면, 집합 $\mathcal{C}$의 접원뿔(Tangent Cone) 조건을 제시하는 **Nagumo 정리(1942)**는 전방 불변성의 필요충분조건을 다음과 같이 줍니다.

$$\mathcal{C} \text{ is forward invariant} \iff \dot{h}(x) = \frac{\partial h}{\partial x}(x) f_{\text{cl}}(x) \ge 0 \quad \forall x \in \partial\mathcal{C}$$

기하학적으로 $\nabla h(x)$는 경계 $\partial\mathcal{C}$에서 안전 집합 **안쪽을 향하는 법선 벡터**이므로, $\dot{h}(x) = \nabla h(x)^\top f_{\text{cl}}(x) \ge 0$은 벡터장이 경계 바깥을 향하지 않음을 뜻합니다. 하지만 이 조건은 오직 $h(x)=0$인 얇은 초곡면 $\partial\mathcal{C}$ 위에서만 작용하므로, 내부 $h(x) > 0$에서의 제어 입력 선택 기준을 주지 못합니다. 반대로 이를 단순 확장해 $\forall x \in \mathcal{C}$에서 $\dot{h}(x,u) \ge 0$을 강제하면, 모든 $c > 0$에 대해 $\{h(x) \ge c\}$까지 불변이 되어 시스템이 경계 쪽으로 접근조차 못 하는 극심한 보수성(Conservatism)을 낳습니다.

#### (2) 중간 단계: Reciprocal CBF (RCBF)와 그 한계
이를 완화하기 위해 Ames 등(2014)이 처음 도입한 **Reciprocal CBF** $B : \text{Int}(\mathcal{C}) \to \mathbb{R}$는 경계에서 무한대로 발산하는 성질(Eq. (8))을 갖습니다(대표 예: $B(x) = \frac{1}{h(x)}$ 또는 $-\log\frac{h(x)}{1+h(x)}$).

$$\inf_{x \in \text{Int}(\mathcal{C})} B(x) \ge 0, \qquad \lim_{x \to \partial\mathcal{C}} B(x) = \infty$$

RCBF는 내부에서는 $B(x)$가 증가하는 것(즉 경계에 다가가는 것)을 허용하되, 경계에 가까워질수록 증가 속도의 상한 $\alpha(1/B(x))$가 $0$으로 줄어들도록 제한합니다(Eq. (9)).

$$\inf_{u \in U} \left[ L_f B(x) + L_g B(x) u \right] \le \alpha\!\left(\frac{1}{B(x)}\right)$$

실제로 $B(x) = 1/h(x)$를 대입해 연쇄 법칙을 적용해 보면 $\dot{B} = -\frac{\dot{h}}{h^2} \le \alpha(h)$이므로 $\dot{h} \ge -h^2 \alpha(h)$가 됩니다. 그러나 $B(x)$는 $h(x) \to 0^+$에서 $\frac{1}{h^2}$ 항이 폭발하여 수치적으로 불안정하고, **결정적으로 $h(x) < 0$인 외부 영역에서 정의되지 않아** 잡음이나 모델 오차로 상태가 $\mathcal{C}$ 밖으로 이탈했을 때 제어기가 동작 불능에 빠집니다.

#### (3) 최종 정식화: Zeroing CBF (ZCBF, Definition 2)
$B(x)$ 대신 경계에서 $0$으로 수렴하고 외부에서도 매끄럽게 음수 값을 갖는 $h(x)$ 자체에 직접 **확장 클래스 $\mathcal{K}_\infty$ 함수** $\alpha : (-\infty, \infty) \to (-\infty, \infty)$를 결합하면, $D \supset \mathcal{C}$ 전체에서 정의되는 현대적 **Zeroing CBF** 조건(Eq. (7))을 얻습니다.

$$\sup_{u \in U} \left[ \dot{h}(x, u) \right] = \sup_{u \in U} \left[ L_f h(x) + L_g h(x) u \right] \ge -\alpha(h(x)), \qquad \forall x \in D$$

이 단일 부등식은 상태 위치에 따라 세 가지 물리적 역할을 동시에 수행합니다.
- **내부 ($h(x) > 0$)**: $-\alpha(h(x)) < 0$이므로 $\dot{h}$가 음수가 되는 것(안전 경계로 접근하는 것)을 허용하여 보수성을 제거합니다.
- **경계 ($h(x) = 0$)**: $-\alpha(0) = 0$이므로 $\dot{h} \ge 0$이 되어 Nagumo 조건으로 정확히 환원됩니다.
- **외부 ($h(x) < 0$)**: $\alpha$가 확장 클래스 $\mathcal{K}_\infty$이므로 $\alpha(h(x)) < 0 \implies -\alpha(h(x)) > 0$이 되어, $\dot{h} > 0$을 강제함으로써 이탈한 상태를 $\mathcal{C}$ 내부로 다시 끌어들입니다.

이에 대응하는 안전 제어 입력 집합(Eq. (10))은 제어 입력 $u$에 대한 **단일 선형(아핀) 반공간 제약**입니다.

$$K_{\text{cbf}}(x) := \left\{ u \in U : L_f h(x) + L_g h(x) u + \alpha(h(x)) \ge 0 \right\}$$

---

### 4.2 ASIF / CBF-QP의 KKT 조건 기반 해석적 닫힌 해(Closed-Form Min-Norm) 유도

기존 명목 제어기 $u_{\text{des}}(x) = k(x)$가 주어졌을 때, 입력 제약이 없는 경우($U = \mathbb{R}^m$) 명목 입력을 최소한으로 수정해 안전을 강제하는 **ASIF (CBF-QP)**는 다음과 같습니다(Section II-C).

$$u^*(x) = \arg\min_{u \in \mathbb{R}^m} \; \frac{1}{2} \| u - u_{\text{des}}(x) \|^2 \quad \text{s.t.} \quad L_f h(x) + L_g h(x) u \ge -\alpha(h(x))$$

이 문제는 강볼록(Strongly Convex) 목적함수와 단일 아핀 부등식 제약을 가지므로 **KKT(Karush–Kuhn–Tucker) 조건**이 전역 최적해의 필요충분조건입니다. 단계별로 닫힌 해를 유도합니다.

**Step 1. 변수 치환과 명목 안전 여유도 $\psi(x)$ 정의**
수정량(Correction)을 $\Delta u := u - u_{\text{des}}(x) \in \mathbb{R}^m$로 치환하고, 명목 제어기 $u_{\text{des}}(x)$가 CBF 제약을 얼마나 만족(또는 위반)하는지 나타내는 스칼라 여유도 함수 $\psi(x)$를 정의합니다.

$$\psi(x) := L_f h(x) + L_g h(x) u_{\text{des}}(x) + \alpha(h(x))$$

그러면 원래 CBF 제약 $L_f h(x) + L_g h(x)(u_{\text{des}}(x) + \Delta u) + \alpha(h(x)) \ge 0$은 다음과 같이 표준형 부등식 $c(\Delta u) \le 0$으로 정리됩니다.

$$\min_{\Delta u \in \mathbb{R}^m} \; \frac{1}{2} \Delta u^\top \Delta u \quad \text{s.t.} \quad -L_g h(x) \Delta u - \psi(x) \le 0$$

**Step 2. 라그랑지안 구성 및 KKT 4대 조건 전개**
라그랑주 승수 $\lambda \ge 0$를 도입하여 라그랑지안 $\mathcal{L}(\Delta u, \lambda)$를 세웁니다.

$$\mathcal{L}(\Delta u, \lambda) = \frac{1}{2} \Delta u^\top \Delta u + \lambda \left( -L_g h(x) \Delta u - \psi(x) \right)$$

KKT 필요충분조건은 다음 네 식으로 주어집니다.

$$
\begin{aligned}
\text{(1) 정류 조건 (Stationarity):} &\quad \nabla_{\Delta u} \mathcal{L} = \Delta u^* - \lambda^* L_g h(x)^\top = 0 \implies \Delta u^* = \lambda^* L_g h(x)^\top \\
\text{(2) 원문제 실행가능성 (Primal):} &\quad L_g h(x) \Delta u^* + \psi(x) \ge 0 \\
\text{(3) 쌍대 실행가능성 (Dual):} &\quad \lambda^* \ge 0 \\
\text{(4) 상보 여유성 (Complementary Slackness):} &\quad \lambda^* \left( L_g h(x) \Delta u^* + \psi(x) \right) = 0
\end{aligned}
$$

**Step 3. 비활성(Inactive) vs 활성(Active) 분기 풀이**
- **Case 1 — 제약 비활성 ($\psi(x) \ge 0$)**: 명목 제어기 $u_{\text{des}}(x)$ 자체가 이미 $K_{\text{cbf}}(x)$에 속합니다. $\lambda^* = 0$으로 두면 $\Delta u^* = 0$이 되고 원문제 실행가능성($0 + \psi(x) \ge 0$)과 상보 여유성이 모두 만족됩니다. 즉, 필터가 전혀 개입하지 않습니다($u^*(x) = u_{\text{des}}(x)$).
- **Case 2 — 제약 활성 ($\psi(x) < 0$)**: $\Delta u^* = 0$은 실행 불가능하므로 반드시 $\lambda^* > 0$이어야 하며, 상보 여유성에 의해 등호 제약이 성립합니다. 정류 조건 $\Delta u^* = \lambda^* L_g h(x)^\top$을 등호 제약에 대입합니다.

$$L_g h(x) \left( \lambda^* L_g h(x)^\top \right) + \psi(x) = \lambda^* \| L_g h(x) \|^2 + \psi(x) = 0$$

$h$가 CBF이므로 $\psi(x) < 0$인 점에서는 반드시 $L_g h(x) \neq 0$이어야 하며(만약 $L_g h(x) = 0$이면 Definition 2에 의해 $L_f h(x) + \alpha(h(x)) = \psi(x) \ge 0$이 강제됨), 따라서 양의 승수 $\lambda^*$가 유일하게 결정됩니다.

$$\lambda^* = \frac{-\psi(x)}{\| L_g h(x) \|^2} > 0, \qquad \Delta u^* = \frac{-\psi(x)}{\| L_g h(x) \|^2} L_g h(x)^\top$$

**Step 4. 최종 닫힌 해(Closed-Form Min-Norm Projection)**
두 경우를 $\max(0, -\psi(x))$로 통합하면, ASIF의 해는 명목 입력 $u_{\text{des}}(x)$를 안전 반공간 $K_{\text{cbf}}(x)$ 위로 **유클리드 직교 투영(Orthogonal Projection)**하는 명시적 공식으로 귀결됩니다.

$$u^*(x) = u_{\text{des}}(x) + \max\!\left(0, -\psi(x)\right) \frac{L_g h(x)^\top}{\| L_g h(x) \|^2}$$

기하학적으로 $L_g h(x)^\top$은 제어 입력 공간 $\mathbb{R}^m$에서 안전 함수 $h$를 가장 빠르게 증가시키는 방향(법선 방향)이며, 수정 크기는 정확히 위반량 $-\psi(x)$를 방향 민감도 $\|L_g h(x)\|$로 나눈 최소 노름(Min-Norm)입니다.

---

### 4.3 CLF-CBF-QP 통합 정식화 및 완화 변수 $\delta$의 비대칭 배치 원리

명목 제어기 $u_{\text{des}}$를 외부에서 주는 대신, 제어 리아푸노프 함수(CLF) $V(x)$를 통해 안정화(성능)와 안전성을 단일 최적화 문제로 통합할 수 있습니다(Section II-C). CLF 조건(Eq. (3)-(4))과 CBF 조건(Eq. (7)-(10))이 모두 $u$에 대해 아핀이므로 다음 **CLF-CBF-QP**가 구성됩니다.

$$(u^*(x), \delta^*(x)) = \arg\min_{(u, \delta) \in \mathbb{R}^{m+1}} \; \frac{1}{2} u^\top H(x) u + p \delta^2$$

$$
\text{s.t.} \quad \begin{cases}
L_f V(x) + L_g V(x) u \le -\gamma(V(x)) + \delta & \text{(CLF: 소프트 성능 제약)} \\
L_f h(x) + L_g h(x) u \ge -\alpha(h(x)) & \text{(CBF: 하드 안전 제약)}
\end{cases}
$$

여기서 $H(x) \succ 0$는 상태별 양정치 가중 행렬이고, $p > 0$는 CLF 완화 페널티입니다.

**왜 완화 변수 $\delta$를 CLF에만 두고 CBF에는 두지 않는가?**
1. **실행가능성(Feasibility) 보장**: 임의의 상태 $x$에서 안정화 반공간 $K_{\text{clf}}(x)$와 안전 반공간 $K_{\text{cbf}}(x)$는 서로소($K_{\text{clf}}(x) \cap K_{\text{cbf}}(x) = \emptyset$)일 수 있습니다(예: 목표 속도로 가속하면 앞차와 충돌하는 상황). CLF 제약에 자유 변수 $\delta \in \mathbb{R}$를 두면, $K_{\text{cbf}}(x) \neq \emptyset$인 한 임의의 안전 입력 $u \in K_{\text{cbf}}(x)$에 대해 $\delta = \max\!\left(0, \, L_f V(x) + L_g V(x) u + \gamma(V(x))\right)$를 택할 수 있으므로 **QP의 실행가능성이 무조건 보장**됩니다.
2. **안전 우선순위(Safety-over-Stability)의 수학적 강제**: 만약 $\delta_{\text{cbf}} > 0$을 CBF 쪽에 허용하면 $\dot{h} \ge -\alpha(h) - \delta_{\text{cbf}}$가 되어 $h(x)=0$ 경계에서 $\dot{h} < 0$이 허용됩니다. 이는 Nagumo 조건과 비교 보조정리 상계를 즉각 붕괴시켜 전방 불변성(안전) 증명을 무효화합니다. 반대로 CLF만 완화하면, 안전 여유가 충분할 때는 큰 페널티 $p$에 의해 $\delta^* = 0$이 되어 점근 안정성을 유지하고, 충돌 위험 시에만 최소한의 $\delta^* > 0$으로 성능을 일시 양보해 안전을 절대 수호합니다.

---

### 4.4 고차 상대 차수(Higher Relative Degree)와 지수 제어 배리어 함수(ECBF) 유도

로봇의 위치 기반 안전 제약(예: 장애물 거리, 발 착지 위치, 각도 제한)은 토크/힘 입력 $u$에 대해 첫 번째 미분에 $u$가 나타나지 않아 $L_g h(x) = 0$이 됩니다. 이때는 일반 CBF 조건(Eq. (7))에서 $u$가 사라지므로 제어가 불가능합니다. Section IV는 임의의 상대 차수 $r \ge 1$을 선형 제어 이론의 극배치(Pole Placement) 문제로 환원하는 **지수 제어 배리어 함수(ECBF, Exponential CBF)**를 유도합니다.

**Step 1. 상대 차수 $r$ 전개와 가상 선형 시스템 구성**
함수 $h(x)$가 $r$번 연속 미분 가능하고 모든 $x \in D$에서 $L_g h(x) = L_g L_f h(x) = \cdots = L_g L_f^{r-2} h(x) = 0$, 그리고 $L_g L_f^{r-1} h(x) \neq 0$을 만족하면, $h$의 $r$차 시간 미분은 입력 $u$에 아핀으로 나타납니다(Eq. (15)).

$$h^{(r)}(x, u) = L_f^r h(x) + L_g L_f^{r-1} h(x) u$$

배리어 함수와 그 $(r-1)$차까지의 시간 미분을 쌓은 횡단 상태 벡터 $\eta_b(x) \in \mathbb{R}^r$를 정의합니다(Eq. (16)).

$$\eta_b(x) := \begin{bmatrix} h(x) & \dot{h}(x) & \ddot{h}(x) & \cdots & h^{(r-1)}(x) \end{bmatrix}^\top = \begin{bmatrix} h(x) & L_f h(x) & L_f^2 h(x) & \cdots & L_f^{r-1} h(x) \end{bmatrix}^\top$$

이제 스칼라 가상 입력(Virtual Input) $\mu \in \mathbb{R}$을 $\mu := L_f^r h(x) + L_g L_f^{r-1} h(x) u$로 정의하면($L_g L_f^{r-1} h(x) \neq 0$이므로 $\mu$를 구현하는 $u$가 존재), $h(x)$의 동역학은 **제어가능 정준형(Controllable Canonical Form)의 선형 시불변(LTI) 시스템**으로 정확히 변환됩니다(Eqs. (17)–(18)).

$$\dot{\eta}_b(x) = F \eta_b(x) + G \mu, \qquad h(x) = C \eta_b(x)$$

$$F = \begin{bmatrix} 0 & 1 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \cdots & 0 \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & 0 & \cdots & 1 \\ 0 & 0 & 0 & \cdots & 0 \end{bmatrix} \in \mathbb{R}^{r \times r}, \qquad G = \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix} \in \mathbb{R}^r, \qquad C = \begin{bmatrix} 1 & 0 & \cdots & 0 \end{bmatrix} \in \mathbb{R}^{1 \times r}$$

**Step 2. 상태 피드백 부등식과 ECBF 정의 (Definition 7)**
행 벡터 이득 $K_\alpha = [\alpha_1, \alpha_2, \dots, \alpha_r] \in \mathbb{R}^{1 \times r}$에 대해 $\mu \ge -K_\alpha \eta_b(x)$, 즉

$$\sup_{u \in U} \left[ L_f^r h(x) + L_g L_f^{r-1} h(x) u \right] \ge -K_\alpha \eta_b(x)$$

를 만족하면, 비교 보조정리에 의해 $h(x(t)) \ge C e^{(F - G K_\alpha)t} \eta_b(x_0)$가 성립합니다(Eq. (19)). 특히 $r=1$이면 $-K_\alpha \eta_b(x) = -\alpha_1 h(x)$가 되어 선형 $\alpha(h) = \alpha_1 h$를 갖는 표준 CBF로 환원됩니다(Remark 9). 이를 QP에 넣으면 **CLF-ECBF-QP**가 됩니다.

$$(u^*, \mu^*, \delta^*) = \arg\min_{(u, \mu, \delta) \in \mathbb{R}^{m+2}} \; \frac{1}{2} u^\top H(x) u + p \delta^2$$

$$\text{s.t.} \quad L_f V(x) + L_g V(x) u \le -\gamma(V(x)) + \delta, \qquad L_f^r h(x) + L_g L_f^{r-1} h(x) u = \mu, \qquad \mu \ge -K_\alpha \eta_b(x)$$

**Step 3. 재귀적 부분집합을 통한 $K_\alpha$ 극배치 설계 (Section IV-B, Proposition 6, Theorems 7–8)**
폐루프 행렬 $F - G K_\alpha$의 특성 다항식은 $\lambda^r + \alpha_r \lambda^{r-1} + \cdots + \alpha_2 \lambda + \alpha_1 = 0$입니다. 이 특성 다항식을 모두 실수인 음의 고유값 $\lambda_i = -p_i < 0$ ($p_i > 0$, $i=1,\dots,r$)로 인수분해하여 $\prod_{i=1}^r (\lambda + p_i) = 0$이 되도록 잡으면, 다음의 재귀적 함수열 $\nu_i$와 상위 레벨 집합 $\mathcal{C}_i = \{x : \nu_i(x) \ge 0\}$를 정의할 수 있습니다.

$$\nu_0(x) = h(x), \qquad \nu_i(x) = \dot{\nu}_{i-1}(x) + p_i \nu_{i-1}(x) \quad (i = 1, \dots, r)$$

미분 연산자 $(\frac{d}{dt} + p_r)\cdots(\frac{d}{dt} + p_1) h(x) = \nu_r(x)$를 전개하면 정확히 $\nu_r(x) = h^{(r)} + K_\alpha \eta_b(x) = \mu + K_\alpha \eta_b(x)$가 됩니다! 따라서:
- **Proposition 6**: 각 $i \in \{1, \dots, r\}$에 대해 $p_i > 0$이고 $\mathcal{C}_i$가 전방 불변이면, $\mathcal{C}_{i-1}$의 경계($\nu_{i-1} = 0$)에서 $\dot{\nu}_{i-1} = \nu_i - p_i \nu_{i-1} = \nu_i \ge 0$이 성립하므로 $\mathcal{C}_{i-1}$도 전방 불변입니다.
- **Theorem 7 & Theorem 8 (극배치 설계 조건)**: $\mu \ge -K_\alpha \eta_b(x) \iff \nu_r(x) \ge 0$을 강제해 $\mathcal{C}_r$을 불변으로 만들고, 초기 상태가 모든 중첩 집합에 속하도록 $x_0 \in \bigcap_{i=0}^r \mathcal{C}_i$를 보장하면 귀납적으로 $\mathcal{C} = \mathcal{C}_0$이 전방 불변이 됩니다. 이를 위한 필요충분 설계 조건은 두 가지입니다.
  1. $F - G K_\alpha$가 **Hurwitz이자 완전 음수 고유값(Total Negative / 모든 극점이 음의 실수)**을 가져 진동 오버슈트(음수 딥)가 발생하지 않을 것 ($p_i > 0$).
  2. 초기 조건에서 $\nu_i(x_0) = \dot{\nu}_{i-1}(x_0) + p_i \nu_{i-1}(x_0) \ge 0$을 만족하도록 극점 크기를 선택할 것:

$$p_i \ge -\frac{\dot{\nu}_{i-1}(x_0)}{\nu_{i-1}(x_0)} \quad \Longleftrightarrow \quad \lambda_i(F - G K_\alpha) = -p_i \le \frac{\dot{\nu}_{i-1}(x_0)}{\nu_{i-1}(x_0)}, \qquad \forall i \in \{1, \dots, r\}$$

*(주의: 원문 Theorem 8 표기에서는 양의 극점 매개변수 $p_i$의 부등식 $p_i \ge -\frac{\dot{\nu}_{i-1}(x_0)}{\nu_{i-1}(x_0)}$을 고유값 $\lambda_i$에 그대로 옮겨 적는 부호 혼용이 있으나, 바로 앞 문단의 유도식 $\nu_i(x_0) = \dot{\nu}_{i-1}(x_0) + p_i \nu_{i-1}(x_0) \ge 0$으로부터 $p_i = -\lambda_i > 0$가 충분히 커야 초기 감소 속도를 감쇠시킬 수 있음이 명확합니다.)*

---

### 4.5 이산 시간 CBF(Discrete-Time CBF) 및 비매끄러운 불리언 합성(Nonsmooth Boolean Composition)

#### (1) 이산 시간 CBF (DT-CBF, 디지털 구현 확장)
본 ECC 2019 원문은 연속 시간 동역학(및 5-A절의 하이브리드 충격 사상)을 중심으로 전개되지만, 실제 임베디드 보드(예: BeagleBone Black $0.4\text{ ms}$ 제어 주기)나 이산 시간 동역학 $x_{k+1} = f_d(x_k, u_k)$에 직접 대응하는 **이산 시간 CBF(DT-CBF)** 조건(Agrawal & Sreenath 2017)은 Definition 2의 시간 미분 $\dot{h}$를 전진 차분 $\Delta h(x_k, u_k) := h(x_{k+1}) - h(x_k)$로 치환하여 유도됩니다.

$$\Delta h(x_k, u_k) := h(f_d(x_k, u_k)) - h(x_k) \ge -\gamma h(x_k) \quad \Longleftrightarrow \quad h(f_d(x_k, u_k)) \ge (1 - \gamma) h(x_k), \qquad \gamma \in (0, 1]$$

이 부등식을 귀납적으로 $k$번 적용하면 모든 $k \ge 0$에 대해

$$h(x_k) \ge (1 - \gamma)^k h(x_0) \ge 0 \qquad (\forall x_0 \in \mathcal{C})$$

가 성립하여 이산 시간 전방 불변성이 즉시 증명됩니다. 다만 연속 시간과 달리 $h(f_d(x_k, u_k))$가 일반적으로 $u_k$에 대해 비선형(비아핀)이므로, 실시간 QP로 풀기 위해서는 샘플링 주기 $\Delta t$가 충분히 작다는 가정 하에 1차 근사하거나(연속 CBF의 영차 홀드 이산화), 비선형 볼록/일반 최적화를 풀어야 합니다.

#### (2) 비매끄러운 불리언 합성 (Nonsmooth CBF & Boolean Composition, Section V-D)
멀티로봇 장기 자율 임무처럼 여러 안전 제약(배터리 방전 방지, 과충전 방지, 다중 로봇 간 충돌 회피)을 **동시에(Logical AND)** 만족해야 하는 경우, 논문은 각 로봇 $i$의 확장 상태 $\chi_i = [x_i^\top, E_i]^\top$와 에너지 동역학 $\dot{E}_i = \hat{f}(\chi_i) + \hat{g}(\chi_i) u_i$를 합쳐 제어 아핀 확장 모델 $\dot{\chi}_i = F(\chi_i) + G(\chi_i) u_i$를 세운 뒤, 다음 개별 배리어들을 정의합니다.

- **생존성(배터리 고갈 방지)**: 현재 위치 $p(x_i)$에서 충전소까지 복귀하는 데 필요한 에너지 $\rho_i(p(x_i))$와 최소 잔량 $E_{\min}$을 항상 확보

$$h_{c,i}(\chi_i) = E_i - E_{\min} - \rho_i(p(x_i)) \ge 0$$

- **과충전 방지**:

$$h_{o,i}(\chi_i) = E_{\max} - E_i \ge 0$$

- **로봇 간 충돌 회피** (안전 거리 $\Delta > 0$):

$$h_s(\chi_i, \chi_j) = \| p(x_i) - p(x_j) \|^2 - \Delta^2 \ge 0, \qquad \forall i \neq j$$

논리곱($\wedge$, AND)은 **최솟값($\min$) 연산**으로 정확히 인코딩됩니다(Eq. (22) 및 Section V-D).

$$h_{e,i}(\chi_i) = \min\!\left\{ h_{c,i}(\chi_i), \; h_{o,i}(\chi_i) \right\}, \qquad h_i(\chi_i) = \min\!\left\{ \min_k \{ h_{e,k}(\chi_k) \}, \; \min_{k \neq j} \{ h_s(\chi_k, \chi_j) \} \right\}$$

$\min$ 함수는 두 제약 값이 같아지는 경계에서 미분 불가능(Nonsmooth)하지만, Glotfelter 등(2017, [54])의 **비매끄러운 배리어 함수 이론**에 따라 일반화 기울기(Generalized Gradient / Clarke Subdifferential)를 사용해 거의 활성화된 제약들의 리 미분 부등식을 동시에 부과함으로써(Eq. (26)) 단일 볼록 QP로 통합할 수 있습니다.

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

### 5.1 Theorem 2 증명: 비교 보조정리(Comparison Lemma)에 의한 전방 불변성과 점근 안정성(강인성)

> **Theorem 2 (안전성 및 점근 안정성)**: $h : D \subset \mathbb{R}^n \to \mathbb{R}$이 $C^1$이고 $\mathcal{C} = \{x \in D : h(x) \ge 0\}$의 경계에서 $\frac{\partial h}{\partial x}(x) \neq 0$ (0이 정칙값, Remark 5)이며, $h$가 $D$ 위의 CBF이면, 임의의 립시츠 연속 제어기 $u(x) \in K_{\text{cbf}}(x)$는 (1) $\mathcal{C}$를 **전방 불변(Safe)**하게 만들고, (2) $\mathcal{C}$를 $D$에서 **점근적으로 안정(Asymptotically Stable)**하게 만든다.

**단계별 증명 논리 (Comparison Lemma + Nagumo)**
1. **스칼라 미분 부등식 도출**: $u(x) \in K_{\text{cbf}}(x)$가 국소 립시츠이므로 폐루프 시스템 $\dot{x} = f_{\text{cl}}(x) = f(x) + g(x)u(x)$는 최대 존재 구간 $I(x_0) = [0, \tau_{\max})$에서 유일한 해 $x(t)$를 갖습니다. 궤적 $x(t)$를 따라 $h(x(t))$의 시간 미분을 구하면 다음 1차원 스칼라 미분 부등식을 얻습니다.

$$\frac{d}{dt} h(x(t)) = L_f h(x(t)) + L_g h(x(t)) u(x(t)) \ge -\alpha(h(x(t)))$$

2. **비교 보조정리(Comparison Lemma, Khalil [33]) 적용**: 경계 비교 ODE $\dot{y} = -\alpha(y)$, $y(0) = h(x_0)$를 생각합니다. $\alpha$가 확장 클래스 $\mathcal{K}_\infty$ 함수(국소 립시츠 가정)이므로, 이 1차원 자율 시스템의 원점 $y=0$은 전역 점근 안정하며, 해는 클래스 $\mathcal{KL}$ 함수 $\beta$를 통해 $y(t) = \beta(y(0), t)$ (단, $y(0) < 0$일 때는 부호 대칭인 $-\tilde{\beta}(|y(0)|, t)$)로 표현됩니다. 비교 보조정리에 의해 모든 $t \in I(x_0)$에서 다음 하계가 성립합니다.

$$h(x(t)) \ge y(t) = \begin{cases} \beta(h(x_0), t) & \text{if } h(x_0) \ge 0 \\ -\tilde{\beta}(|h(x_0)|, t) & \text{if } h(x_0) < 0 \end{cases}$$

3. **결론 ① — 전방 불변성 ($x_0 \in \mathcal{C}$, 즉 $h(x_0) \ge 0$)**:
   - $h(x_0) > 0$이면 $\beta(h(x_0), t) > 0$이므로 모든 $t \in I(x_0)$에서 $h(x(t)) > 0$, 즉 $x(t) \in \text{Int}(\mathcal{C})$에 머뭅니다.
   - $h(x_0) = 0$($x_0 \in \partial\mathcal{C}$)이면 $y(t) \equiv 0$이므로 $h(x(t)) \ge 0$이 성립합니다(또는 $\frac{\partial h}{\partial x} \neq 0$ 정칙 조건 하에 $\dot{h} \ge -\alpha(0) = 0$이므로 Nagumo 정리에 의해 즉시 전방 불변).
4. **결론 ② — 점근 안정성 및 외란 강인성 ($x_0 \in D \setminus \mathcal{C}$, 즉 $h(x_0) < 0$)**:
   - 안전 집합 밖으로 외란에 의해 밀려나 $h(x_0) < 0$이 되더라도, $\alpha(h) < 0$이므로 $-\alpha(h) > 0$이 되어 $\dot{h} > 0$으로 단조 증가합니다.
   - 비교 하계 $-\tilde{\beta}(|h(x_0)|, t) \to 0$ as $t \to \infty$ (전방 완비성 가정 하)이므로, $\liminf_{t \to \infty} h(x(t)) \ge 0$이 강제됩니다. 즉, 궤적은 $\mathcal{C}$로 점근적으로 복귀합니다(Remark 6). 이것이 Zeroing CBF가 실물 로봇에서 센서 잡음·모델링 오차에 강한 근본 이유입니다.

### 5.2 Theorem 3(필요성) 및 QP 해의 립시츠 연속성(Lipschitz Continuity)과 붕괴 조건

- **Theorem 3 (콤팩트 집합에서의 필요성)**: $\mathcal{C}$가 유계 폐집합(Compact)이고 $\frac{\partial h}{\partial x}(x) \neq 0 \; (\forall x \in \partial\mathcal{C})$일 때, $\mathcal{C}$를 전방 불변으로 만드는 제어 법칙 $u = k(x)$가 존재한다면 $h|_{\mathcal{C}}$는 반드시 $\mathcal{C}$ 위의 CBF입니다. 즉, CBF 조건(Eq. (7))은 **필요충분(최소 보수적, Minimally Restrictive)** 조건입니다.
- **QP 제어기 $u^*(x)$의 립시츠 연속성 (Section II-C, Ames et al. [21] Theorem 3)**: Theorem 2가 성립하려면 폐루프 ODE $\dot{x} = f(x) + g(x) u^*(x)$가 유일한 고전해(또는 Carathéodory 해)를 가져야 하므로, QP의 해 사상 $x \mapsto u^*(x)$가 **국소 립시츠 연속**임이 보장되어야 합니다. [21]에서 증명된 핵심 조건은 $f, g, \nabla h, \nabla V, \alpha, \gamma, H$가 국소 립시츠이고, CBF 제약에 대해 **엄격한 상대 차수 1 조건($L_g h(x) \neq 0$)** (또는 $L_g h(x) = 0$인 점에서 엄격 부등식 $L_f h(x) + \alpha(h(x)) > 0$) 및 LICQ(선형 독립 제약 자격)가 성립하는 것입니다.
- **검증이 깨지는 3가지 실패 시나리오**:
  1. **경계에서의 제어 불가점 ($L_g h(x) = 0$ on $\partial\mathcal{C}$)**: 만약 $x \in \partial\mathcal{C}$에서 $L_g h(x) = 0$이면서 $L_f h(x) < 0$이면 어떤 $u$로도 $\dot{h} \ge 0$을 만들 수 없어 CBF 정의 자체가 깨집니다. 또 $L_g h(x) \to 0$으로 접근할 때 KKT 닫힌 해의 분모 $\|L_g h(x)\|^2 \to 0$이 되어 제어 입력이 발산하고 립시츠 연속성이 상실됩니다.
  2. **액추에이터 포화($u \in [u_{\min}, u_{\max}]$)에 의한 QP Infeasibility**: $U = \mathbb{R}^m$에서는 $L_g h \neq 0$이면 항상 해가 존재하지만, 유계 입력 집합 $U$에서는 $\max_{u \in U} [L_f h(x) + L_g h(x) u] < -\alpha(h(x))$가 되는 상태(예: 너무 빠른 속도로 벽에 다가간 상태)가 생깁니다. 이때 QP가 해를 잃고 안전 보장이 붕괴합니다.
  3. **정칙값 조건 위배 ($\nabla h(x) = 0$ on $\partial\mathcal{C}$)**: 경계에서 기울기가 소멸하면 Nagumo 정리의 접원뿔 조건이 $\dot{h} \ge 0$과 동치가 되지 않아 불변성 증명이 무효화됩니다(Remark 5).

### 5.3 액추에이터 포화 하의 CBF 합성: 대피 궤적(Theorem 4), SOS 프로그래밍(Proposition 5), HJ 도달성 분석

단순한 물리적 허용 영역 $\mathcal{A} = \{x \in D : \rho(x) \ge 0\}$은 액추에이터 포화 $u \in U$ 때문에 그 자체가 전방 불변이 아닐 수 있습니다. 따라서 $\mathcal{C} = \{x : h(x) \ge 0\} \subseteq \mathcal{A}$가 되는 **진부분집합(Safe Subset)**의 CBF $h(x)$를 합성해야 합니다(Eq. (11)). 논문은 세 가지 합성 전략을 제시합니다.

1. **명목 회피 기동(Nominal Evading Maneuver) 기반 구성적 CBF (Theorem 4, Eq. (12))**: 급제동·회피 조향 같은 알려진 국소 립시츠 제어기 $\beta : D \to U$를 적용했을 때의 궤적 $\varphi_\beta(\tau, x)$를 따라 $\rho$의 하한을 취합니다.

$$h(x) = \inf_{\tau \in [0, \infty)} \rho(\varphi_\beta(\tau, x))$$

   각 $x$에서 최솟값 도달점 $x^*$가 유일하면 Theorem 4에 의해 (i) $h$는 유효한 CBF이고, (ii) $\mathcal{C} \subseteq \mathcal{A}$이며, (iii) 모든 $x \in \mathcal{C}$에서 $\beta(x) \in K_{\text{cbf}}(x)$가 보장되어 **QP 실행가능성($U$ 내에서 해 존재)이 100% 보장**됩니다. 다만 고차원에서는 수치 시뮬레이션과 기울기 $\nabla h$ 계산 비용이 큽니다.
2. **제곱합(SOS, Sums-of-Squares) 프로그래밍 (Proposition 5, Eqs. (13)–(14))**: $f, g, \rho, \beta$가 다항식일 때, 다항식 $h(x)$와 양의 상수 $a > 0, \epsilon > 0$, 그리고 SOS 다항식 $s_1(x), s_2(x) \in \Sigma[x]$가 다음을 만족하면 $h$는 $\mathcal{C} \subseteq \mathcal{A}$ 및 $\beta(x) \in K_{\text{cbf}}(x)$를 만족하는 CBF입니다.

$$-h(x) - \epsilon + s_1(x) \rho(x) \in \Sigma[x] \qquad \text{(Eq. 13)}$$

$$L_f h(x) + L_g h(x) \beta(x) + a h(x) - s_2(x) h(x) \in \Sigma[x] \qquad \text{(Eq. 14)}$$

   - **S-절차(S-Procedure) 검증**: Eq. (13)에서 SOS는 항상 $\ge 0$이고 $s_1(x) \ge 0$이므로, $\rho(x) < 0$이면 $-h(x) - \epsilon \ge -s_1(x)\rho(x) \ge 0 \implies h(x) \le -\epsilon < 0$이 되어 대우 명제로 $\mathcal{C} \subseteq \mathcal{A}$가 성립합니다. Eq. (14)에서 $h(x) \ge 0$이고 $s_2(x) \ge 0$이면 $L_f h + L_g h \beta + a h \ge s_2(x) h(x) \ge 0$이 되어 $\alpha(s) = as$인 CBF 조건이 만족됩니다.
   - **쌍선형성(Bilinearity) 해결**: $(a, s_2)$와 $h$의 곱($a h(x)$, $s_2(x) h(x)$)은 결정 변수에 쌍선형이므로 단일 SDP(반정부호 계획법)로 풀 수 없으며, $(a, s_2)$ 고정 ↔ $h$ 고정을 번갈아 푸는 **교대 반복(Alternating SOS/SDP)**으로 해결합니다.
3. **Hamilton–Jacobi (HJI) 도달성 분석 + 다항식 회귀 (Section V-C, Segway 적용)**: 비다항식 동역학과 엄격한 입력 포화($u \in [-15, 15]\text{ V}$) 및 상태 제약이 얽힌 경우, 먼저 오프라인으로 상태공간 격자 위에서 HJI 편미분 방정식을 풀어 **최대 제어 불변 안전 집합(Viability Kernel) $\mathcal{C}$**을 수치적으로 구한 뒤, 이를 다항식 회귀(Polynomial Regression)로 근사해 미분 가능한 해석적 CBF $h(x)$를 추출합니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
- **핵심 가정**:
  1. 시스템 동역학이 제어 아핀 형태 $\dot{x} = f(x) + g(x)u$이며 $f, g$가 정확히 알려져 있고 국소 립시츠임.
  2. 전체 상태 $x(t)$가 실시간으로 정확히 관측(Full State Feedback)됨.
  3. 고차 상대 차수 제약의 경우 $D$ 전역에서 균일한 상대 차수 $r$을 유지($L_g L_f^{r-1} h(x) \neq 0$).
- **이론적·구현적 한계**:
  1. **근시안적(Myopic) 최적화**: CBF-QP는 현재 시각 $t$의 순간 미분 조건만 보는 점별(Pointwise) 최적화이므로, 예측 구간(Horizon)을 내다보는 MPC와 달리 국소 정체(Deadlock)나 비최적 궤적에 빠질 수 있습니다.
  2. **다중 CBF와 입력 포화의 충돌**: 여러 안전 제약 $h_1, \dots, h_k$와 입력 한계 $u \in U$가 동시에 활성화될 때 교집합이 공집합이 되는 **QP Infeasibility** 문제가 발생할 수 있으며, 이를 사전에 배제하려면 HJI/SOS 합성 또는 백업 제어기(Backup CBF)가 필요합니다.
  3. **차원의 저주(Curse of Dimensionality)**: HJI 도달성 격자 계산(세그웨이 3차원 $75^3$)이나 고차 다항식 SOS 프로그래밍은 상태 차원이 커지면(예: $n > 6$) 계산량이 지수적으로 폭증합니다.
  4. **모델 불확실성과 샘플링 지연**: 연속 시간 이론은 무한 주파수 업데이트를 가정하므로, 큰 샘플링 주기 $\Delta t$나 미모델링 외란이 있을 때는 강인 CBF(Robust / ISSf-CBF)나 이산 시간 보정이 필요합니다.

---

## 7. 실험 및 사례 연구 검증 (Experimental & Case Study Verification)

### 7.1 자율주행 적응 순항 제어(ACC) 및 차선 유지(LK) — 정식화 및 Khepera 실증 (Section V-B)
자율주행 ADAS에서 두 안전 모듈(ACC + LK)을 동시 구동하는 문제를 검증합니다.

1. **표준 제동 한계 포함 ACC CBF 정식화 (Ames et al. [20], [21] 원형)**: 자차 속도 $v$, 선행차 속도 $v_0$, 차간거리 $z$, 최소 시간 차간거리(Time-Headway) $T_h$, 최대 감속도 $c_d g$ 하에서 급제동 시에도 충돌하지 않는 안전 차간거리 배리어 함수는 다음과 같습니다.

$$h_{\text{acc}}(x) = z - T_h v - \frac{1}{2} \frac{(v - v_0)^2}{c_d g}$$

   마지막 항 $\frac{1}{2}\frac{(v-v_0)^2}{c_d g}$는 자차가 선행차 속도 $v_0$까지 감속하는 데 필요한 물리적 제동 거리를 반영하여, 액추에이터 감속 한계 $c_d g$ 하에서도 전방 불변성을 유지하게 합니다.

2. **ECC 2019 Khepera 모바일 로봇 동시 ACC(ASR) + LK 실증 (Eq. (21))**: 5차원 유니사이클 동역학 $x = [p_x, p_y, v, \psi, \omega]^\top$, 제어 입력 $u = [u_l, u_a]^\top$ (종방향 힘, 각토크)에 대해 다음 두 CBF와 속도·경로 추종 CLF를 단일 CLF-CBF-QP로 통합했습니다.

$$h_{\text{asr}}(x) = D - \tau v_f, \qquad h_{\text{lk}}(x) = d_{\max} - \operatorname{sign}(v_{\text{lat}}) y_{\text{lat}} - \frac{1}{2} \frac{v_{\text{lat}}^2}{a_{\max}}$$

   - 여기서 $D$는 선행 로봇과의 거리, $\tau$는 최소 Time-Headway, $v_f$는 추종 차량 속도, $y_{\text{lat}}, v_{\text{lat}}$는 차선 중심 기준 횡방향 거리·속도, $d_{\max}$는 차선 반폭, $a_{\max}$는 최대 횡가속도입니다($h_{\text{lk}}$의 마지막 항이 위 ACC 공식의 제동 거리 항과 정확히 같은 구조).
   - **검증 결과 (Fig. 3)**: 시뮬레이션과 실제 Khepera 로봇 실험 모두에서 선행 로봇 추종과 차선 유지가 동시에 작동하며 $h_{\text{asr}}(x(t)) \ge 0$, $h_{\text{lk}}(x(t)) \ge 0$이 전 구간 유지되었습니다.

### 7.2 이족 보행 로봇(DURUS) 징검다리 보행 — 하이브리드 시스템 & 상대 차수 2 ECBF (Section V-A)
- **모델**: 단지지기(연속 동역학 $\dot{x} = f(x) + g(x)u$, $x \notin S$)와 착지 충격 사상($x^+ = \Delta(x^-)$, $x \in S$)으로 구성된 하이브리드 시스템(Eq. (20)). 보행 안정화는 **HZD(Hybrid Zero Dynamics)**와 충격 팽창보다 빠르게 수축하는 **RES-CLF** ($\dot{V}(x, u) \le -\frac{1}{\epsilon}\gamma(V(x))$, $0 < \epsilon < 1$)로 구성했습니다.
- **종단 시각 제약을 점별 ECBF로 변환**: 스윙 발 위치 $F(x)$가 보행 끝 시점에 징검다리 구간 $[l_{\min}, l_{\max}]$에 정확히 착지하도록, 지지 발 $O$ 기준 두 원 $(O_1, R_1)$ 내부와 $(O_2, R_2)$ 외부의 교집합으로 두 개의 **상대 차수 2** 배리어 함수를 구성했습니다.

$$h_1(x) = R_1 - O_1 F(x) \ge 0, \qquad h_2(x) = O_2 F(x) - R_2 \ge 0$$

- **ECBF 제약 및 결과 (Fig. 2)**: $L_f^2 h_i + L_g L_f h_i u \ge -\alpha_{i,1} h_i - \alpha_{i,2} \dot{h}_i$를 CLF-ECBF-QP로 실시간 풀이해, 보폭이 계속 바뀌는 3D 징검다리 지형에서 $h_1, h_2 \ge 0$을 만족하며 안정적으로 보행함을 시뮬레이션으로 검증했습니다.

### 7.3 세그웨이(Ninebot) 동적 균형 안전 필터 — HJ 도달성 합성 & 0.4 ms 실시간 구현 (Section V-C)
- **플랫폼 및 제약**: 정적으로 불안정한 이륜 도립진자(Ninebot Segway, 전장부 커스텀 개조). 상태 $x = [v, \phi, \dot{\phi}]^\top$, 입력은 모터 전압 $u \in [-15, 15]\text{ V}$. 안전 및 물리 실현 제약은 피치각 $\vert \phi \vert \le \frac{\pi}{12}\text{ rad}$, 각속도 $\vert \dot{\phi} \vert \le 2\pi\text{ rad/s}$, 전진 속도 $\vert v \vert \le 5\text{ m/s}$입니다.
- **왜 단순 $h_1 = -\phi + \pi/12$, $h_2 = \phi + \pi/12$는 실패하는가?**: 단순 각도 배리어는 전압 포화($\pm 15\text{ V}$)와 각속도 관성을 반영하지 못해 실물에서 전복됩니다. 이를 해결하기 위해 상태공간을 $75 \times 75 \times 75$ 격자로 분할해 **Hamilton–Jacobi (HJI) 도달성 분석**으로 실현 가능한 안전 집합 $\mathcal{C}$를 계산한 뒤, 다항식 회귀로 해석적 CBF $h(x)$를 합성했습니다.
- **실시간 검증 및 외란 실험 (Fig. 5)**:
  - **연산 속도**: BeagleBone Black 임베디드 보드에서 ASIF(CBF-QP) 평균 풀이 시간 **$0.4\text{ ms}$** 달성 ($2.5\text{ kHz}$ 상당).
  - **안전 필터링 검증**: 기존 PD 명목 제어기에 안전 한계 $\pi/12$를 초과하는 정현파 목표 각도를 인가했을 때, ASIF OFF 시에는 한계를 이탈했으나 ASIF ON 시에는 $\vert \phi \vert \le \pi/12$ 내부에 완벽히 제한되었습니다.
  - **물리적 외란(Kick) 검증**: 주행 중 로봇을 발로 차는 강한 충격 외란을 가했을 때, CBF 없는 PD 제어기는 전복되었으나 ASIF 활성화 시 직립 균형을 회복했습니다.

### 7.4 Robotarium 멀티로봇 장기 자율 임무 — Voronoi 커버리지 + 배터리·충돌 비매끄러운 CBF (Section V-D)
- **임무 설정**: 6대의 지상 모바일 로봇이 (시뮬레이션된) 단일 배터리 수명보다 훨씬 긴 시간 동안 직사각형 영역 $\Omega$의 환경 감시(Voronoi 커버리지)를 지속 수행하며, 동시에 이동하는 **2대의 장애물 로봇** 및 동료 로봇과의 충돌을 회피하고, 6개의 충전소에서 자율 충전해야 합니다.
- **태스크의 CBF 정식화 (Eqs. (23)–(26))**: Voronoi 분할 $\{\Omega_1, \dots, \Omega_N\}$과 중요도 밀도 $\phi(q) \ge 0$에 대한 커버리지 비용을 $J(x) = \sum_{i=1}^N \int_{\Omega_i} \|p(x_i) - q\|^2 \phi(q)\,dq$로 두고, 태스크 배리어 $h_t(\chi) = -J(x)$를 정의해 다음 통합 QP를 풉니다.

$$\min_{u_1, \dots, u_N, \delta} \; \sum_{i=1}^N \|u_i\|^2 + \kappa \vert \delta \vert^2$$

$$\text{s.t.} \quad L_F h_i(\chi_i) + L_G h_i(\chi_i) u_i \ge -\alpha(h_i(\chi_i)) \; (\forall i), \qquad L_F h_t(\chi) + L_G h_t(\chi) u \ge -\alpha(h_t(\chi)) - \delta$$

- **검증 결과 (Fig. 6)**: 생존성 제약($h_i$: 배터리 고갈·과충전 방지 + 로봇·장애물 충돌 회피)은 하드 제약으로, 커버리지 태스크($h_t$)는 $\delta$로 완화되는 소프트 제약으로 작동하여, 6대 로봇이 임무를 유지하면서도 배터리 임계치 도달 전 스스로 충전소로 이동·충전(파란 원 → 노란 원) 후 복귀하는 장기 자율성을 실물 테스트베드에서 입증했습니다.

### 7.5 사례 연구 종합 비교 및 실무 구현 포인트

| 적용 분야 | 플랫폼 / 검증 | 상태 차원 & 입력 | 사용된 CBF 유형 & 합성법 | 핵심 정량·정성 검증 성과 |
| :--- | :--- | :--- | :--- | :--- |
| 이족 보행 (V-A) | DURUS (3D 시뮬레이션) | 하이브리드 다자유도 | 상대 차수 2 **ECBF** + **RES-CLF** | 가변 보폭 징검다리 위 $h_1, h_2 \ge 0$ 정밀 착지 |
| 자율주행 ADAS (V-B) | Khepera (시뮬레이션 + 실물) | 5D 유니사이클, $(u_l, u_a)$ | **CLF-CBF-QP** ($h_{\text{asr}}, h_{\text{lk}}$) | 차간거리 + 차선 유지 동시 $h \ge 0$ 검증 |
| 도립진자 균형 (V-C) | Ninebot Segway (실물) | 3D $(v, \phi, \dot{\phi})$, $u \in [-15, 15]\text{ V}$ | **ASIF** + **HJI 도달성** ($75^3$ 격자) + 다항식 회귀 | BeagleBone Black **$0.4\text{ ms}$**, $\vert \phi \vert \le \pi/12$, 발차기 외란 생존 |
| 장기 자율 감시 (V-D) | Robotarium (실물 6+2대) | 확장 상태 $\chi_i = [x_i^\top, E_i]^\top$ | **비매끄러운 $\min$ 합성 CBF** + 완화 태스크 CBF | 배터리 생존 + 2대 동적 장애물 회피 + 지속 Voronoi 커버리지 |

- **실무 구현 팁**:
  - $\alpha(h) = \gamma_0 h$ (선형) 선택 시 기울기 $\gamma_0$가 너무 작으면 경계에서 멀리 떨어져 있을 때부터 과도하게 브레이크를 밟아 보수적이 되고, 너무 크면 경계 직전에서 급격한 고이득 입력(액추에이터 포화 위험)이 발생합니다.
  - 액추에이터 포화가 중요한 실물 로봇에서는 단순 기하학적 $h(x)$ 대신 제동 거리 항($-\frac{1}{2}v^2/a_{\max}$)을 해석적으로 포함하거나 오프라인 HJI/SOS로 실현 가능한 안전 집합을 미리 추출해야 QP Infeasibility를 피할 수 있습니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** Definition 2에서 $\alpha$가 단순 클래스 $\mathcal{K}$ 함수($[0, \infty) \to [0, \infty)$)가 아니라 **확장 클래스 $\mathcal{K}_\infty$ 함수**($(-\infty, \infty) \to (-\infty, \infty)$)여야 하는 결정적 이유는 무엇인가?
> - *해설*: 안전 집합 내부($h \ge 0$)의 전방 불변성만 증명한다면 $[0, \infty)$에서 정의된 일반 클래스 $\mathcal{K}$ 함수로도 충분합니다. 그러나 실제 로봇은 센서 잡음·모델 오차·외란으로 인해 $h(x) < 0$인 안전 집합 밖으로 순간 이탈할 수 있습니다. $\alpha$가 음수 영역까지 순증가하며 $\alpha(0)=0$을 만족하는 **확장 클래스 $\mathcal{K}_\infty$** 함수여야 $h < 0$일 때 $-\alpha(h) > 0$이 되어 $\dot{h} > 0$을 강제하고, Theorem 2의 두 번째 결론인 **점근 안정성(외부에서의 복원력)**이 성립합니다.

> **고민 2.** 상대 차수 $r=2$인 ECBF에서 폐루프 행렬 $F - G K_\alpha$가 Hurwitz이기만 하면(예: 고유값이 $-1 \pm 3j$인 복소 켤레 극점) 왜 안전성이 깨질 수 있는가?
> - *해설*: 복소 켤레 극점은 선형 시스템 $h(t) = C e^{(F - G K_\alpha)t} \eta_b(x_0)$를 시간 $t \to \infty$에서 $0$으로 수렴시키지만, **감쇠 진동(Underdamped Oscillation)**을 유발해 중간 시각에 $h(t)$가 $0$ 아래(음수, 즉 안전 위반 영역)로 오버슈트할 수 있습니다. 따라서 Theorem 8은 단순 Hurwitz보다 강한 **완전 음의 실수 극점(Overdamped / Critically Damped)**과 초기 속도 조건 $p_i \ge -\dot{\nu}_{i-1}(x_0)/\nu_{i-1}(x_0)$을 함께 요구합니다.

> **고민 3.** ASIF의 KKT 닫힌 해 $u^*(x) = u_{\text{des}}(x) + \max(0, -\psi(x)) \frac{L_g h(x)^\top}{\|L_g h(x)\|^2}$에서, 만약 $L_g h(x) = 0$이 되는 상태에 도달하거나 입력 포화 $u \in [u_{\min}, u_{\max}]$가 추가되면 어떤 현상이 발생하는가?
> - *해설*: (1) $L_g h(x) = 0$일 때 만약 $L_f h(x) + \alpha(h(x)) \ge 0$이라면 $\psi(x) \ge 0$이므로 비활성 분기($\Delta u^* = 0$)가 선택되지만, $L_g h(x) \to 0$이면서 $\psi(x) < 0$에 가까워지면 분모 $\|L_g h(x)\|^2 \to 0$으로 인해 제어 입력이 무한대로 발산하며 립시츠 연속성이 깨집니다(이 경우 고차 ECBF나 안전 집합 재설계가 필요). (2) 유계 입력 $u \in [u_{\min}, u_{\max}]$가 추가되면 단일 부등식 KKT 닫힌 해는 더 이상 성립하지 않고 다중 활성 제약이 있는 일반 QP를 풀어야 하며, $\max_{u \in U} L_g h(x) u < -L_f h(x) - \alpha(h(x))$인 상태에서는 **QP Infeasibility**가 발생하므로 Section III의 대피 궤적/SOS/HJI 합성이 필수입니다.

> **고민 4.** CLF-CBF-QP에서 안전과 성능이 충돌할 때 CLF에만 완화 변수 $\delta$를 두어 해결했다. 그렇다면 서로 충돌하는 **두 개 이상의 CBF**(예: 왼쪽 장애물 회피 $h_1$과 오른쪽 장애물 회피 $h_2$, 혹은 배터리 $h_e$와 충돌 $h_s$)가 동시에 존재할 때는 어떻게 대처해야 하는가?
> - *해설*: 다중 CBF 제약은 교집합 $\bigcap_i K_{\text{cbf}, i}(x)$이 공집합이 되지 않도록 **단일 합성 안전 집합**(예: HJI 도달성이나 SOS로 다중 성능 함수 $\rho_1, \dots, \rho_k$를 모두 내포하는 하나의 불변 집합 $\mathcal{C}$를 합성)을 구성하거나, Robotarium 사례처럼 덜 치명적인 제약(커버리지 태스크 $h_t$)에 계층적 완화 변수 $\delta$를 부여해 우선순위 계층을 명확히 분리해야 합니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **교재 기반 연결**:
  - [[book-modern-robotics-ch11]]의 고전 피드백 제어(PID, 계산 토크, 임피던스 제어)가 출력 추종과 안정성(Liveness)을 담당한다면, 본 논문은 그 위에 **수학적 전방 불변성(Safety) 보장 층**을 실시간 QP로 얹는 현대 안전 필수 제어의 표준을 세웠습니다.
  - [[book-modern-robotics-ch10]]의 전역 모션 계획(RRT, PRM, 궤적 최적화)은 계산 시간 제약 때문에 동적 외란·예측 불가 장애물에 즉각 대응하기 어렵지만, ASIF(CBF-QP)는 밀리초($0.4\text{ ms}$) 단위의 국소 실시간 안전 필터로 이를 상호 보완합니다.
  - [[book-modern-robotics-ch13]]의 바퀴형 모바일 로봇 기구학·동역학(유니사이클, 차동 구동) 모델은 본 논문 Section V-B(Khepera 자율주행)와 Section V-D(Robotarium 군집)의 직접적인 제어 아핀 플랜트로 활용됩니다.
- **멀티에이전트 및 후속 발전 흐름**:
  - 본 논문의 Robotarium 실증은 **하위 연속 동역학 수준에서 동종 멀티로봇의 충돌 회피와 에너지 생존성을 보장**하는 분산/통합 안전 제어이며, 상위 계층에서 **이산 작업 할당·선후 스케줄링**을 다루는 [[paper-2025-dai-hetero-mrta]] 같은 MRTA 프레임워크와 결합해 계층적 자율 시스템을 이룹니다.
  - 이 튜토리얼 이후 CBF 이론은 **High-Order CBF (HOCBF, Xiao & Belta)**, 모델 불확실성을 다루는 **Input-to-State Safe CBF (ISSf-CBF) 및 학습 기반 CBF**, 샘플링 지연을 다루는 **Discrete-Time / Sampled-Data CBF**, 그리고 강화학습(RL) 정책의 안전한 탐색·배포를 위한 **Safe RL + ASIF** 분야로 폭발적으로 확장되었습니다.
