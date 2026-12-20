---
id: "book-modern-robotics-ch12"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 12"
title: "Ch. 12 파지와 조작 (Grasping & Manipulation: 접촉 기구학 · Form/Force Closure · 마찰원뿔)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "planning"]
platform: ["manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["Contact Kinematics", "Form Closure", "Force Closure", "Coulomb Friction Cone", "Wrench Cone", "Moment Labeling", "Reuleaux Method", "Linear Programming", "Dynamic Grasp", "Jamming and Wedging"]
summary: "강체 접촉의 1차 기구학(비관통 부등식과 회전중심 도해), 폼 클로저(Form Closure)의 선형계획법(LP) 판정, 쿨롱 마찰원뿔과 포스 클로저(Force Closure), 힘-운동 쌍대성 및 동적/준정적 조작(밀기·페그 삽입)을 수식 중심으로 심층 전개"
relations:
  - target: "book-modern-robotics-ch03"
    type: "builds_on"
    label: "Twist-Wrench 쌍대성"
  - target: "book-modern-robotics-ch11"
    type: "builds_on"
    label: "접촉 힘 제어 연동"
---

## 1. 챕터 핵심 요약
> Ch. 11까지 로봇 자체의 기구학·동역학·계획·제어를 완성했다면, **Ch. 12는 로봇과 외부 물체 사이의 접촉 인터페이스(Contact Interface)**로 시야를 확장한다. 강체 간 접촉에서 발생하는 **비관통(Impenetrability) 기구학 구속**을 트위스트-렌치 쌍대성($\mathcal{F}^\top \mathcal{V} \ge 0$)으로 정식화하고, 마찰 없이 기하학만으로 물체를 완전 고정하는 **Form Closure**와 쿨롱 마찰원뿔(Coulomb Friction Cone)을 활용해 임의의 외란 렌치를 버티는 **Force Closure**의 필요충분조건을 양의 생성 공간($\mathrm{pos}(\cdot)$)과 선형계획법(LP)으로 엄밀히 도출한다. 나아가 접촉 모드(Rolling/Sliding/Breaking)에 따른 **힘 자유도와 운동 구속의 쌍대성**, 그리고 파지(Grasping)를 넘어 동적 파지(Dynamic Grasp), 밀기(Pushing), 페그 삽입(Peg-in-Hole)의 **Jamming/Wedging** 현상까지 강체 접촉 역학의 3요소(접촉 기구학 + 접촉력 모델 + 강체 동역학)로 통합 해석한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 12 파지와 조작 접촉 역학 통합 구조도">
    <defs>
      <marker id="arr12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Header banner -->
    <rect x="20" y="14" width="820" height="36" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="430" y="37" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">강체 조작(Rigid-Body Manipulation)의 3대 핵심 기둥과 폐루프 판정 구조</text>

    <!-- Pillar 1: Contact Kinematics -->
    <rect x="20" y="68" width="250" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="145" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">1. 접촉 기구학 (Contact Kinematics)</text>
    <text x="145" y="112" text-anchor="middle" font-size="11.5" fill="#1e40af">비관통: Fᵢᵀ(V_A − V_B) ≥ 0</text>
    <text x="145" y="132" text-anchor="middle" font-size="11" fill="#334155">접촉 모드 분류: R(구름) / S(미끄럼) / B(이탈)</text>
    <text x="145" y="150" text-anchor="middle" font-size="11" fill="#334155">평면 도해: Reuleaux CoR (+ / − / 0)</text>
    <text x="145" y="172" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">Form Closure: pos({Fᵢ}) = ℝ³ (≥4) / ℝ⁶ (≥7)</text>

    <!-- Pillar 2: Contact Forces & Friction -->
    <rect x="305" y="68" width="250" height="122" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="430" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">2. 접촉력과 마찰 (Contact Forces)</text>
    <text x="430" y="112" text-anchor="middle" font-size="11.5" fill="#047857">쿨롱 마찰원뿔: √(fₓ²+fᵧ²) ≤ μ f_z</text>
    <text x="430" y="132" text-anchor="middle" font-size="11" fill="#334155">합성 렌치콘: WC = pos({WCᵢ})</text>
    <text x="430" y="150" text-anchor="middle" font-size="11" fill="#334155">평면 도해: Moment Labeling (+ / −)</text>
    <text x="430" y="172" text-anchor="middle" font-size="11" font-weight="600" fill="#047857">Force Closure: LP 판정 (2D ≥2, 3D ≥3)</text>

    <!-- Pillar 3: Rigid-Body Dynamics -->
    <rect x="590" y="68" width="250" height="122" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="715" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#9a3412">3. 강체 동역학 (Ch. 8 결합)</text>
    <text x="715" y="112" text-anchor="middle" font-size="11.5" fill="#c2410c">F_ext + Σ kᵢ Fᵢ = G V̇ − [ad_V]ᵀ G V</text>
    <text x="715" y="132" text-anchor="middle" font-size="11" fill="#334155">준정적(Quasistatic): F_ext + Σ kᵢ Fᵢ = 0</text>
    <text x="715" y="150" text-anchor="middle" font-size="11" fill="#334155">접촉 모드별(3ⁿ) 정합성 검증 (Case Analysis)</text>
    <text x="715" y="172" text-anchor="middle" font-size="11" font-weight="600" fill="#c2410c">유일해 · 모호해(Ambiguity) · 불일치(Inconsistency)</text>

    <!-- Arrows down to unified box -->
    <line x1="145" y1="190" x2="145" y2="228" stroke="#334155" stroke-width="1.8" marker-end="url(#arr12)"/>
    <line x1="430" y1="190" x2="430" y2="228" stroke="#334155" stroke-width="1.8" marker-end="url(#arr12)"/>
    <line x1="715" y1="190" x2="715" y2="228" stroke="#334155" stroke-width="1.8" marker-end="url(#arr12)"/>

    <!-- Dual arrows between 1 and 2 -->
    <line x1="270" y1="128" x2="305" y2="128" stroke="#334155" stroke-width="1.6" marker-start="url(#arr12)" marker-end="url(#arr12)"/>
    <text x="287" y="119" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">쌍대성</text>

    <!-- Arrow between 2 and 3 -->
    <line x1="555" y1="128" x2="590" y2="128" stroke="#334155" stroke-width="1.6" marker-end="url(#arr12)"/>

    <!-- Bottom application box -->
    <rect x="20" y="232" width="820" height="72" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="430" y="255" text-anchor="middle" font-size="13" font-weight="700" fill="#5b21b6">조작 응용 및 분석 태스크 (Manipulation Tasks)</text>
    <text x="135" y="282" text-anchor="middle" font-size="11.5" fill="#334155">• 파지 품질 지표 (Inscribed Ball)</text>
    <text x="355" y="282" text-anchor="middle" font-size="11.5" fill="#334155">• 동적 파지 (관성력 활용 가속)</text>
    <text x="555" y="282" text-anchor="middle" font-size="11.5" fill="#334155">• 준정적 밀기 · 미터자 트릭</text>
    <text x="740" y="282" text-anchor="middle" font-size="11.5" fill="#334155">• Peg-in-Hole (Jamming / Wedging)</text>
  </svg>
  <p class="diagram-caption">그림 1. 강체 파지 및 조작의 3대 이론 축(접촉 기구학·마찰 접촉력·강체 동역학)과 Force/Form Closure 및 조작 응용으로의 연결</p>
</div>

## 3. 개념적 동기 및 물리적 직관
로봇이 자유 공간(Free Space)에서 움직일 때는 **양방향 구속(Bilateral Constraint)**인 관절 구속($g(\theta)=0$)과 선형 공간의 방정식만 다루면 된다. 그러나 물체를 쥐거나 밀거나 조립하는 순간, 접촉은 **단방향 부등식 구속(Unilateral Inequality Constraint)**을 만든다.
1. **밀 수는 있지만 당길 수는 없다**: 수직항력(Normal Force)은 물체 안쪽으로 미는 방향($f_n \ge 0$)만 가능하며, 접촉이 떨어지면 힘은 즉시 $0$이 된다.
2. **기하학적 비관통 조건도 부등식이다**: 두 강체는 서로 파고들 수 없지만($\dot{d} \ge 0$), 떨어지는 것($\dot{d} > 0$)은 허용된다.
3. **선형 공간(Linear Span)에서 볼록 원뿔(Positive / Conical Span)로**: 부호 제약($k_i \ge 0$) 때문에 일반 선형대수의 $\mathrm{span}(A)$ 대신 **양의 생성 공간(Positive Span)** $\mathrm{pos}(A)$와 **볼록 껍질(Convex Hull)** $\mathrm{conv}(A)$가 핵심 수학 도구가 된다.

### 선형대수 기초 정의 및 주요 기호 표
벡터 집합 $A = \{a_1, \dots, a_j\} \subset \mathbb{R}^n$에 대해 세 가지 생성 공간을 명확히 구분한다.

$$\mathrm{span}(A) = \left\{\sum_{i=1}^j k_i a_i \;\middle|\; k_i \in \mathbb{R}\right\}, \quad \mathrm{pos}(A) = \left\{\sum_{i=1}^j k_i a_i \;\middle|\; k_i \ge 0\right\}, \quad \mathrm{conv}(A) = \left\{\sum_{i=1}^j k_i a_i \;\middle|\; k_i \ge 0,\; \sum_{i=1}^j k_i = 1\right\}$$

명백히 $\mathrm{conv}(A) \subseteq \mathrm{pos}(A) \subseteq \mathrm{span}(A)$이며, 다음 두 정리가 Ch. 12 전체의 최소 접촉점 개수를 결정한다.
- **Fact 1**: $\mathbb{R}^n$을 **선형 생성($\mathrm{span}$)**하려면 최소 $n$개의 벡터가 필요하다.
- **Fact 2**: $\mathbb{R}^n$을 **양의 생성($\mathrm{pos}$)**하려면 최소 $n+1$개의 벡터가 필요하다. (임의의 $n$개 벡터 $a_1, \dots, a_n$에 대해서는 $a_i^\top c \le 0$을 만족하는 0이 아닌 벡터 $c \in \mathbb{R}^n$가 항상 존재하므로 $c$ 방향을 비음 조합으로 만들 수 없다. 반면 직교 기저 $a_1, \dots, a_n$에 $a_{n+1} = -\sum_{i=1}^n a_i$를 추가하면 $\mathbb{R}^n$ 전체를 양의 생성할 수 있다.)

| 기호 | 차원 | 물리적 의미 및 비고 |
| :--- | :---: | :--- |
| $q = (q_1, q_2)$ | 복합 형상 | 두 강체 $A, B$의 복합 형상 좌표 |
| $d(q)$ | $\mathbb{R}$ | 두 강체 사이의 부호 거리 함수 ($>0$: 분리, $=0$: 접촉, $<0$: 관통) |
| $\hat{n}$ | $\mathbb{R}^3$ | 세계 좌표계 $\{s\}$ 기준 **물체 $A$ 안쪽을 향하는** 단위 접촉 법선 벡터 |
| $p_A, p_B$ | $\mathbb{R}^3$ | 접촉 순간 공간 좌표계 $\{s\}$에서의 물체 $A, B$ 위 접촉점 위치 |
| $\mathcal{V}_A = (\omega_A, v_A)$ | $\mathbb{R}^6$ (2D: $\mathbb{R}^3$) | 공간 좌표계 $\{s\}$ 기준 물체 $A$의 공간 트위스트(Spatial Twist) |
| $\mathcal{F} = (m, f) = ([p_A]\hat{n}, \hat{n})$ | $\mathbb{R}^6$ (2D: $\mathbb{R}^3$) | 접촉 법선 $\hat{n}$ 방향 단위 힘에 대응하는 **접촉 법선 렌치(Contact Normal Wrench)** |
| $\mu, \alpha$ | $\mathbb{R}_+$ | 쿨롱 마찰계수 $\mu$ 및 마찰 반각(Friction Half-Angle) $\alpha = \tan^{-1}\mu$ |
| $\mathcal{WC}_i, \mathcal{WC}$ | $\subset \mathbb{R}^6$ (또는 $\mathbb{R}^3$) | 개별 접촉의 렌치 콘(Wrench Cone) 및 전체 합성 렌치 콘 $\mathrm{pos}(\{\mathcal{WC}_i\})$ |
| $\mathcal{G}$ | $\mathbb{R}^{6 \times 6}$ | 물체 질량중심 좌표계 기준 공간 관성 행렬(Spatial Inertia Matrix, Ch. 8) |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 접촉 기구학 (Contact Kinematics): 1차 비관통 부등식과 접촉 모드
두 강체 $A, B$가 단일 점에서 접촉($d(q)=0$)하고 있을 때, 궤적 $q(t)$를 따라 시간에 대해 미분하면 다음을 얻는다.

$$\dot{d} = \frac{\partial d}{\partial q}\dot{q}, \qquad \ddot{d} = \dot{q}^\top \frac{\partial^2 d}{\partial q^2}\dot{q} + \frac{\partial d}{\partial q}\ddot{q}$$

여기서 $\frac{\partial d}{\partial q}$는 **접촉 법선(Contact Normal)**에 대응하고, $\frac{\partial^2 d}{\partial q^2}$는 두 접촉면의 **상대 곡률(Relative Curvature)** 정보를 담는다. Ch. 12에서는 법선 정보만 사용하는 **1차 해석(First-Order Analysis)**을 기본으로 삼는다.
- $d = 0, \dot{d} < 0$: 즉시 관통(Infeasible / Penetration)
- $d = 0, \dot{d} > 0$: 접촉 이탈(Breaking Free, 라벨 **B**)
- $d = 0, \dot{d} = 0$: 1차 근사에서 접촉 유지(Active Constraint, **Roll–Slide** 운동)

#### 단계별 유도: 거리 미분 $\dot{d} \ge 0$에서 트위스트-렌치 부등식 $\mathcal{F}^\top(\mathcal{V}_A - \mathcal{V}_B) \ge 0$로
1. **접촉점 속도 표현**: 접촉 순간 $p_A = p_B = p$이며, 단위 법선 $\hat{n}$이 물체 $A$의 내부를 향하므로 두 점의 상대 속도를 법선 방향으로 투영하면 비관통 조건은 다음과 같다.

$$\dot{d} = \hat{n}^\top(\dot{p}_A - \dot{p}_B) \ge 0$$

2. **공간 트위스트와의 관계 대입** (Ch. 3 강체 속도 공식): 공간 좌표계 $\{s\}$에서 물체 $A$ 위 점 $p_A$의 선속도는 $\dot{p}_A = v_A + \omega_A \times p_A = v_A + [\omega_A]p_A$이다. 마찬가지로 $\dot{p}_B = v_B + \omega_B \times p_B$이며, 접촉 순간 $p_A = p_B$이므로 상대 속도는

$$\dot{p}_A - \dot{p}_B = (v_A - v_B) + (\omega_A - \omega_B) \times p_A$$

3. **스칼라 삼중곱(Scalar Triple Product) 항등식 적용**: $\hat{n}^\top \bigl((\omega_A - \omega_B) \times p_A\bigr) = (p_A \times \hat{n})^\top (\omega_A - \omega_B)$를 이용한다.

$$\hat{n}^\top(\dot{p}_A - \dot{p}_B) = (p_A \times \hat{n})^\top(\omega_A - \omega_B) + \hat{n}^\top(v_A - v_B)$$

4. **접촉 법선 렌치 $\mathcal{F}$ 정의**: 단위 법선 힘 $\hat{n}$이 점 $p_A$에 작용할 때 원점에 만드는 렌치 $\mathcal{F} = \begin{bmatrix} p_A \times \hat{n} \\ \hat{n} \end{bmatrix} = \begin{bmatrix} [p_A]\hat{n} \\ \hat{n} \end{bmatrix} \in \mathbb{R}^6$를 도입하면, 순수 기구학 조건이 놀랍도록 간결한 **가상 일률(Virtual Power) 부등식**으로 정리된다.

$$\mathcal{F}^\top(\mathcal{V}_A - \mathcal{V}_B) \ge 0 \quad \text{(비관통 구속, Impenetrability Constraint)}$$

- **고정 지지체($\mathcal{V}_B = 0$) 특수 경우**: $\mathcal{F}^\top \mathcal{V}_A \ge 0$로 단순화된다.
  - $\mathcal{F}^\top \mathcal{V}_A > 0$: 반발(Repelling) → 접촉 이탈(**B**).
  - $\mathcal{F}^\top \mathcal{V}_A = 0$: 상호 직교(Reciprocal) → 능동 구속(Active Constraint), **Roll–Slide** 운동.
- **구름(Rolling / Sticking, 라벨 R) vs 미끄럼(Sliding, 라벨 S)**:
  - 능동 구속 $\mathcal{F}^\top(\mathcal{V}_A - \mathcal{V}_B) = 0$ (1개 스칼라 방정식, 12차원 트위스트 공간의 11차원 초평면) 위에서 접촉점의 **모든 3방향 상대 속도가 0**이면 구름/고착(**R**)이다.

$$v_A + [\omega_A]p_A = v_B + [\omega_B]p_B \quad \text{(3개 스칼라 방정식, 9차원 초평면)}$$

  - 능동 구속은 만족하되 위 구름 조건을 만족하지 않으면(접선 방향 상대 속도 존재) 미끄럼(**S**)이다. 평면에서는 물체가 고정 접촉에 대해 오른쪽으로 미끄러지면 **$\mathrm{S_r}$**, 왼쪽으로 미끄러지면 **$\mathrm{S_l}$**로 세분한다.

#### 다중 접촉과 허용 트위스트 다면체 원뿔 (Feasible Twist Cone)
물체 $A$가 $n$개의 접촉(상대 물체 $j(i)$의 트위스트 $\mathcal{V}_{j(i)}$)을 가지면, 각 접촉이 6차원 트위스트 공간에서 하나의 반공간(Half-Space)을 잘라내어 **볼록 다면체(Polytope)**를 형성한다.

$$\mathcal{V}_{\text{feasible}} = \left\{\mathcal{V}_A \in \mathbb{R}^6 \;\middle|\; \mathcal{F}_i^\top(\mathcal{V}_A - \mathcal{V}_{j(i)}) \ge 0,\; i = 1,\dots,n\right\}$$

모든 상대 접촉체가 정지해 있으면($\mathcal{V}_{j(i)} = 0$) 모든 초평면이 원점을 지나므로, 허용 트위스트 집합은 원점에 꼭짓점을 둔 **동차 볼록 다면체 원뿔(Homogeneous Polyhedral Convex Cone)**이 된다. 또한 $n$개 접촉 각각의 라벨 $\{R, S, B\}$를 이어 붙인 것을 전체 시스템의 **접촉 모드(Contact Mode)**라 하며, 이론상 최대 $3^n$개가 존재하나 기구학적 모순으로 상당수는 불가능(Infeasible)하다.

- **선/면 접촉 및 마찰 근사 접촉 모델**:
  - 볼록-오목 꼭짓점, 선 접촉, 면 접촉은 1차 해석에서 **볼록 껍질 꼭짓점들에서의 유한 개 점 접촉 집합**과 동일하다.
  - 힘을 명시하지 않는 기구학 모델에서는 (1) **무마찰 점 접촉**(비관통 1식), (2) **마찰 점 접촉**(구름 구속 3식), (3) **연성 접촉(Soft-Finger Contact)**(구름 3식 + 법선축 회전 방지 1식 = 총 4식)으로 분류한다.

---

### 4.2 평면 도해법 (Reuleaux Method: 회전중심 CoR 표현)
평면 강체($\mathcal{V} = (\omega_z, v_x, v_y) \in \mathbb{R}^3$)의 경우, 공간 트위스트에서 순간 정지점(스크류 축이 평면과 만나는 점)인 **순간 회전중심(Center of Rotation, CoR)**을 다음과 같이 계산한다. 점 $p=(x,y)$의 속도 $\dot{p} = (v_x - \omega_z y,\; v_y + \omega_z x) = 0$을 풀면

$$(x_{\text{CoR}}, y_{\text{CoR}}) = \left(-\frac{v_y}{\omega_z},\; \frac{v_x}{\omega_z}\right)$$

원점에 꼭짓점을 둔 동차 트위스트 원뿔에서는 속도의 크기(양의 스케일링)가 무관하므로, 각 CoR에 회전 부호 **`+`** ($\omega_z > 0$, 반시계), **`−`** ($\omega_z < 0$, 시계), **`0`** ($\omega_z = 0$, 무한원점의 순수 병진) 라벨을 부여해 2차원 평면에 1:1로 투영할 수 있다.

- **Reuleaux 단일 접촉 라벨링 규칙**: 물체 안쪽으로 향하는 접촉 법선 벡터 화살표를 그렸을 때,
  - 법선 화살표의 **왼쪽** 반평면: **`+`** (반시계 회전 시 접촉점이 물체 안쪽/법선 방향으로 이동 → **B** 이탈)
  - 법선 화살표의 **오른쪽** 반평면: **`−`** (시계 회전 시 법선 방향으로 이동 → **B** 이탈)
  - **법선 직선 위**: **`±`** (접촉점이 접선 방향으로만 움직임 → **$\mathrm{S_r}$** 또는 **$\mathrm{S_l}$**, 접촉점 자체는 **`±, R`**)
- **다중 접촉 합성**: 각 접촉이 허용하는 부호 영역의 **교집합(일관되게 같은 부호로 라벨링된 영역)**이 허용 CoR 집합이 된다. 모든 점에 일관된 부호가 사라지면 허용 트위스트가 $\mathcal{V}=0$뿐이며, 이는 곧 **Form Closure**를 의미한다.

> **1차 해석의 한계(곡률 효과)**: Reuleaux 도해에서 `B`(이탈)와 관통(Penetration) 판정은 1차 도함수만으로 완벽히 정확하다. 그러나 법선 위의 `R`/`S` 판정은 $\dot{d}=0$인 경계 사례이므로, 2차 항($\frac{\partial^2 d}{\partial q^2}$, 접촉면 곡률)을 포함하면 실제로는 관통하거나 이탈할 수 있다(예: 정삼각형 각 변 중앙의 3점 접촉은 1차 해석상 중심 회전이 가능해 보이지만, 2차 곡률 해석에서는 기하학적으로 고정된다).

---

### 4.3 폼 클로저 (Form Closure)와 선형계획법(LP) 판정
**Form Closure(형상 구속)**란 마찰에 전혀 의존하지 않고 오직 정지한 접촉점들의 기하학적 배치만으로 물체의 모든 1차 운동을 차단하는 상태다.

#### 정리 (Theorem 12.6, Reuleaux / Somov-Mishra): 최소 접촉점 개수
정지 접촉 $j$개의 법선 렌치를 모은 행렬 $F = [\mathcal{F}_1, \mathcal{F}_2, \dots, \mathcal{F}_j] \in \mathbb{R}^{n \times j}$ (평면 $n=3$, 공간 $n=6$)에 대해, 1차 Form Closure 조건은 다음 동치 관계로 연결된다.

$$\left(\forall i,\; \mathcal{F}_i^\top \mathcal{V} \ge 0 \implies \mathcal{V} = 0\right) \iff \mathrm{pos}\left(\{\mathcal{F}_1, \dots, \mathcal{F}_j\}\right) = \mathbb{R}^n$$

**증명 직관 (Farkas' Lemma / 쌍대 원뿔)**: 만약 $\mathrm{pos}(\{\mathcal{F}_i\}) \ne \mathbb{R}^n$이면, 이 볼록 원뿔은 $\mathbb{R}^n$의 진부분집합이므로 분리 초평면(Separating Hyperplane) 법선 벡터 $\mathcal{V} \ne 0$가 존재하여 모든 $i$에 대해 $\mathcal{F}_i^\top \mathcal{V} \ge 0$을 만족한다. 즉 물체가 탈출할 수 있는 0이 아닌 트위스트 $\mathcal{V}$가 존재한다. 반대로 $\mathrm{pos}(\{\mathcal{F}_i\}) = \mathbb{R}^n$이면 어떤 0이 아닌 $\mathcal{V}$에 대해서도 $-\mathcal{V} = \sum_{i=1}^j k_i \mathcal{F}_i$ ($k_i \ge 0$)로 쓸 수 있고, 양변에 $\mathcal{V}^\top$를 내적하면 $-\Vert\mathcal{V}\Vert^2 = \sum k_i (\mathcal{F}_i^\top \mathcal{V}) < 0$이므로 최소 하나의 $i$에 대해 $\mathcal{F}_i^\top \mathcal{V} < 0$(관통)이 되어 움직일 수 없다.

따라서 서두의 **Fact 2** ($\mathbb{R}^n$을 양의 생성하려면 최소 $n+1$개 벡터 필요)로부터 즉시 다음 결론이 도출된다.
- **평면 강체 ($n=3$)**: 1차 Form Closure를 위해 **최소 $3 + 1 = 4$개**의 점 접촉이 필요하다.
- **3차원 공간 강체 ($n=6$)**: 1차 Form Closure를 위해 **최소 $6 + 1 = 7$개**의 점 접촉이 필요하다.
- **예외 물체(Exceptional Objects)**: 원판(2D), 구·원통·회전체(3D)처럼 모든 표면 법선이 공통 축/중심을 통과하는 물체는 아무리 많은 무마찰 접촉을 놓아도 대칭축 회전을 막을 수 없으므로 Form Closure가 불가능하다.

#### 선형계획법(LP) 기반 1차 Form Closure 필요충분 판정식 (Eq. 12.14)
$\mathrm{pos}(\{\mathcal{F}_1, \dots, \mathcal{F}_j\}) = \mathbb{R}^n$이 성립할 필요충분조건은 다음 두 가지다.
1. **Full Row Rank 조건**: $\mathrm{rank}(F) = n$ (렌치들이 $\mathbb{R}^n$ 전체를 선형 생성할 수 있어야 함).
2. **엄격한 양의 영공간 벡터 존재**: $\exists\, k \in \mathbb{R}^j$ such that $Fk = 0$ and $k_i > 0$ ($\forall i = 1,\dots,j$).
   - **왜 충분조건인가?**: 임의의 외란 렌치 $\mathcal{F}_{\text{ext}} \in \mathbb{R}^n$에 대해 $\mathrm{rank}(F)=n$이므로 $F\alpha = -\mathcal{F}_{\text{ext}}$인 실수 해 $\alpha \in \mathbb{R}^j$가 존재한다. 이때 충분히 큰 스칼라 $c > 0$를 택해 $\tilde{k} = \alpha + c k$를 만들면 $k_i > 0$이므로 모든 성분이 $\tilde{k}_i \ge 0$이 되면서 $F\tilde{k} = F\alpha + cFk = -\mathcal{F}_{\text{ext}}$를 만족한다! 즉 임의의 외란을 비음 조합으로 상쇄할 수 있다.

수치 최적화에서 엄격 부등식 $k_i > 0$은 동차성(스케일 불변성)을 이용해 $k_i \ge 1$로 바꿀 수 있으며, 목적함수 $\mathbf{1}^\top k$를 최소화하는 **선형계획법(LP)**으로 정확히 판정한다.

$$\min_{k \in \mathbb{R}^j} \;\mathbf{1}^\top k \qquad \text{subject to} \quad Fk = 0, \qquad k_i \ge 1 \;\; (i = 1, \dots, j)$$

- **판정 결론**: $\mathrm{rank}(F) = n$이고 위 LP에 실행 가능 해(Feasible Solution) $k$가 존재하면 **1차 Form Closure 성립**, 해가 없으면(Infeasible) 불성립이다.

#### 파지 품질 지표 (Grasp Quality Metric)
단순히 Form Closure 여부(이진 판정)를 넘어 "어느 파지가 더 견고한가?"를 정량화하기 위해, 각 접촉력에 상한 $f_i \in [0, f_{i,\max}]$을 둔 **가용 렌치 다면체**를 정의한다.

$$\mathcal{C}_{\mathcal{F}} = \left\{\sum_{i=1}^j f_i \mathcal{F}_i \;\middle|\; f_i \in [0, f_{i,\max}]\right\}$$

이 다면체 내부에 들어가는 **원점 중심 최대 내접구(Largest Inscribed Ball)의 반지름** $d = \mathrm{Qual}(\{\mathcal{F}_i\})$가 대표적인 파지 품질 지표다(최악 방향의 외란을 버틸 수 있는 최소 저항력 크기). 이때 모멘트와 힘의 단위를 맞추기 위해 물체의 특성 길이(Characteristic Length) $r$로 모멘트를 정규화($m/r$)하고, 좌표 원점을 물체 질량중심에 두어 원점 의존성을 제거한다.

---

### 4.4 쿨롱 마찰원뿔 (Coulomb Friction Cone)과 포스 클로저 (Force Closure)

#### 쿨롱 마찰 법칙과 다면체 원뿔 근사
접촉 법선이 $+\hat{z}$ 방향일 때, 수직항력 $f_z \ge 0$과 접선 마찰력 $(f_x, f_y)$는 **쿨롱 마찰원뿔(Friction Cone)**을 이룬다.

$$\sqrt{f_x^2 + f_y^2} \le \mu f_z, \qquad f_z \ge 0, \qquad \alpha = \tan^{-1}\mu$$

- **고착/구름(Sticking/Rolling, R)**: 접촉력은 마찰원뿔 **내부 또는 경계** 어디든 가능.
- **미끄럼(Sliding, S)** 또는 **미끄럼 직전(Incipient Slip)**: 접촉력은 반드시 마찰원뿔의 **경계**($f_t = \mu f_n$)에 놓이며, 접선 성분은 상대 미끄럼 속도의 **정반대 방향**(에너지 소산)으로 작용한다.
- **3D 다면체 피라미드 근사**: 3차원 원형 원뿔은 2차 원뿔(SOCP) 제약이므로, LP 기반 해석을 위해 보통 **내접 다면체 원뿔(Inscribed Polyhedral Cone)**로 보수적 근사한다. 예를 들어 4각 피라미드 근사는 다음 4개 모서리 벡터의 양의 생성으로 표현한다(마찰력을 과소평가하므로 안전 측 설계에 유리).

$$(\mu, 0, 1),\quad (-\mu, 0, 1),\quad (0, \mu, 1),\quad (0, -\mu, 1)$$

(단, 2차원 평면에서는 마찰원뿔이 정확히 2개 모서리 벡터의 양의 생성이므로 근사 오차가 전혀 없다.)

#### 합성 렌치 콘(Composite Wrench Cone)과 Force Closure
접촉점 $p_i$에서 마찰원뿔 모서리 힘 $f_{il}$을 렌치 $\mathcal{F}_{il} = ([p_i]f_{il}, f_{il})$로 변환하면 각 접촉의 렌치 콘 $\mathcal{WC}_i$를 얻고, 전체 접촉이 물체에 가할 수 있는 **합성 렌치 콘(Composite Wrench Cone)**은 이들의 양의 생성이다.

$$\mathcal{WC} = \mathrm{pos}\left(\{\mathcal{WC}_i\}\right) = \left\{\sum_i k_i \mathcal{F}_i \;\middle|\; \mathcal{F}_i \in \mathcal{WC}_i,\; k_i \ge 0\right\}$$

**Force Closure(힘 구속)**의 정의는 합성 렌치 콘이 전체 렌치 공간을 덮어, 임의의 외란 렌치 $\mathcal{F}_{\text{ext}}$를 비음 접촉력 조합으로 상쇄할 수 있는 상태다.

$$\mathcal{WC} = \mathbb{R}^n \iff \forall \mathcal{F}_{\text{ext}} \in \mathbb{R}^n,\; \exists\, k \ge 0 \text{ s.t. } Fk + \mathcal{F}_{\text{ext}} = 0$$

여기서 행렬 $F$의 열은 모든 접촉의 **마찰원뿔 모서리 렌치들**이다. 놀랍게도 **Force Closure의 대수적 LP 판정식은 Form Closure 식 (12.14)와 100% 동일**하다($\mathrm{rank}(F)=n$ 및 $Fk=0, k_i \ge 1$의 해 존재 여부). 특히 $\mu = 0$일 때 마찰원뿔이 법선 벡터 하나로 축퇴하므로 Force Closure는 곧바로 1차 Form Closure로 환원된다.

#### 평면 모멘트 라벨링(Moment Labeling)과 2D/3D 최소 접촉점 수
Mason이 도입한 **모멘트 라벨링(Moment Labeling)**은 동차 평면 렌치 콘을 2D 평면에 시각화하는 기법으로, Reuleaux의 CoR 도해와 완벽한 쌍대 구조를 이룬다.
- 힘 작용선(화살표)의 왼쪽 영역은 그 힘에 의해 반시계 모멘트를 받으므로 **`+`**, 오른쪽은 **`−`**, 선 위는 **`±`**로 표기한다.
- 여러 모서리 렌치들의 라벨이 **일관되게 겹치는 영역**만 남기고 모순되면 지운다.
- **Force Closure 판정**: 평면 위에 일관되게 라벨링된 점이 **단 하나도 남지 않으면** $\mathrm{pos}(\{\mathcal{F}_i\}) = \mathbb{R}^3$, 즉 Force Closure다!

1. **2D 평면에서의 Force Closure (최소 2점, Nguyen의 정리)**:
   - 각 마찰 접촉이 2개의 모서리 렌치를 제공하므로, 2개 접촉이면 총 $2 \times 2 = 4$개 렌치가 되어 $\mathbb{R}^3$을 양의 생성할 수 있다.
   - **기하학적 조건 (Antipodal Grasp)**: 두 접촉점을 잇는 선분(Line of Sight)이 **양쪽 마찰원뿔 내부에 모두 포함**될 때(두 접촉이 서로를 마찰원뿔 안에서 "바라볼(see)" 때) 평면 Force Closure가 성립한다.
2. **3D 공간에서의 Force Closure (최소 3점, Theorem 12.8 — Li, Hsu & Sastry)**:
   - 3D에서 2개의 마찰 점 접촉만으로는 두 점을 잇는 직선 축에 대한 비틀림 모멘트(Torsional Moment)를 막을 수 없으므로 불가능하다(단, Soft-Finger 접촉이면 2개로 가능).
   - 일직선상에 있지 않은 **3개의 마찰 점 접촉**이 평면 $S$를 정의할 때, **3D Force Closure가 성립할 필요충분조건**은 (i) 각 접촉의 3D 마찰원뿔이 평면 $S$와 교차해 2D 평면 원뿔을 만들고, (ii) 평면 $S$ 위에서 2D 평면 Force Closure가 성립하는 것이다.
   - **충분성 증명 핵심 (직교 분해 + 내력 증폭)**: 임의의 외란 $(\mathcal{F}_{\text{ext}})$을 평면 $S$ 성분과 법선 $N$($\hat{z}$) 성분으로 직교 분해하면,
     - 법선 방향 힘 $f_{\text{ext},N}$과 면내 모멘트 $m_{\text{ext},S}$에 대해서는 3개의 비공선(Non-collinear) 접촉점이 만드는 3개 연립선형방정식이 **유일한 법선 반력 해** $\{f_{1N}^*, f_{2N}^*, f_{3N}^*\}$를 가진다.
     - 평면 $S$가 2D Force Closure이므로 면내 외란을 버티는 힘 $\{f_{1S}, f_{2S}, f_{3S}\}$뿐 아니라, 외란이 0일 때 서로 상쇄되는 **내력(Internal Squeezing Forces)** $\eta_1 + \eta_2 + \eta_3 = 0,\; \sum r_i \times \eta_i = 0$이 마찰원뿔 내부에 존재한다.
     - 이 내력 $\eta_i$의 크기를 충분히 키워 $f_i = f_{iN}^* + f_{iS} + \eta_i$로 합치면, 법선 성분 $f_{iN}^*$ 때문에 원뿔 밖으로 삐져나가려던 총 접촉력이 다시 3D 마찰원뿔 안으로 완전히 들어오게 된다!

---

### 4.5 힘과 운동 자유도의 쌍대성 (Duality of Force & Motion Freedoms)
Ch. 12의 모든 접촉 기구학과 힘 모델은 다음의 아름다운 쌍대 법칙으로 귀결된다: **단일 점 접촉이 물체의 운동에 부과하는 등식 구속의 수 = 그 접촉이 허용하는 렌치(힘) 자유도의 수**.

| 접촉 모드 | 운동 등식 구속 수 (3D / 2D) | 접촉력 자유도 수 (3D / 2D) | 물리적 의미 |
| :--- | :---: | :---: | :--- |
| **B (Breaking / 이탈)** | $0 \;/\; 0$ | $0 \;/\; 0$ | 접촉 해제 → 구속도 없고 접촉력도 $0$ |
| **S (Sliding / 미끄럼)** | $1 \;/\; 1$ | $1 \;/\; 1$ | 법선 방향 유지($\mathcal{F}^\top \mathcal{V}=0$) 1개 구속; 힘은 미끄럼 반대쪽 마찰원뿔 모서리 위 크기($f_n$) 1자유도만 남음 |
| **R (Rolling / 고착)** | $3 \;/\; 2$ | $3 \;/\; 2$ | 접촉점 속도 완전 고정(3D: 3식, 2D: 2식); 힘은 마찰원뿔 내부의 임의 벡터(3D: 3자유도, 2D: 2자유도) 가능 |

---

### 4.6 강체 조작(Manipulation): 동역학 결합, 동적 파지, 준정적 조작, Jamming & Wedging
파지를 넘어 밀기·굴리기·조립을 풀려면 Ch. 8의 공간 강체 동역학 방정식에 접촉 렌치 콘을 결합해야 한다(질량중심 좌표계 기준):

$$\mathcal{F}_{\text{ext}} + \sum_i k_i \mathcal{F}_i = \mathcal{G}\dot{\mathcal{V}} - [\mathrm{ad}_{\mathcal{V}}]^\top \mathcal{G}\mathcal{V}, \qquad k_i \ge 0,\quad \mathcal{F}_i \in \mathcal{WC}_i$$

속도와 가속도가 매우 작은 **준정적(Quasistatic) 조작**에서는 관성항을 무시하여 순수 힘 평형식 $\mathcal{F}_{\text{ext}} + \sum_i k_i \mathcal{F}_i = 0$으로 단순화된다.

#### 접촉 모드 사례 분석 (Contact Mode Case Analysis)과 강체-쿨롱 역설
주어진 초기 상태와 제어 입력에서 물체의 실제 가속도 $\dot{\mathcal{V}}$와 접촉력을 구하는 절차:
1. 가능한 모든 접촉 모드(최대 $3^n$가지 R/S/B 조합)를 열거한다.
2. 각 모드에 대해 (i) 모드에 맞는 운동학 구속을 만족하는 $\dot{\mathcal{V}}$와 (ii) 쿨롱 마찰 법칙을 만족하는 접촉력 $\sum k_i \mathcal{F}_i$가 동역학 방정식을 동시에 만족하는지 검사한다.
- **중요한 이론적 한계**: 완전 강체(Rigid Body) 가정과 쿨롱 마찰을 결합하면 **해가 2개 이상 존재하는 모호성(Ambiguity)**이나 **해가 아예 없는 불일치성(Inconsistency, Painlevé 역설)**이 발생할 수 있다. 현실에서는 미세 탄성 변형이 이를 해소하며, 시뮬레이션에서는 선형/비선형 상보성 문제(**LCP / NCP**)로 정식화해 푼다.

#### 대표 조작 메커니즘 3가지
1. **동적 파지 (Dynamic Grasp, Example 12.9)**:
   - 정지 상태에서는 중력 렌치 $(0, 0, -mg)$가 두 손가락의 합성 렌치 콘 밖에 있어 떨어지는 블록이라도, 손가락이 왼쪽으로 가속도 $a_x$로 가속하면 요구 렌치 $(0, ma_x, mg)$가 합성 렌치 콘 내부로 진입한다.
   - 연립식 $k_1 \mathcal{F}_1 + k_2 \mathcal{F}_2 + k_3 \mathcal{F}_3 + (0,0,-mg) = (0, ma_x, 0)$을 풀면 $k_1, k_2, k_3 \ge 0$ 조건으로부터 $-5g \le a_x \le -g$일 때 **관성력을 이용해 물체를 떨어뜨리지 않고 운반(RR 모드 유지)**할 수 있음이 도출된다.
2. **미터자 트릭 (Meter-Stick Trick, Example 12.10 — 준정적 마찰 스위칭)**:
   - 두 손가락 위에 수평으로 얹은 막대에서 오른쪽 손가락을 왼쪽으로 천천히 모을 때, 질량중심에 가까운 손가락이 더 큰 수직항력($f_n$)을 받으므로 최대 정지마찰력($\mu f_n$)도 더 크다.
   - 모멘트 라벨링으로 세 모드($\mathrm{RS_r}$, $\mathrm{S_lR}$, $\mathrm{S_lS_r}$)를 검사하면, 오직 **$\mathrm{S_lR}$(무거운 쪽 손가락은 고착, 가벼운 쪽 손가락이 미끄러짐)** 모드만 중력 평형을 만족한다. 결과적으로 질량중심은 항상 두 손가락 중앙으로 자동 수렴하며 막대는 떨어지지 않는다.
3. **페그 삽입 (Peg-in-Hole)의 Jamming vs Wedging (Example 12.12)**:
   - **Jamming (걸림)**: 삽입 중 2점 접촉 시 제어기가 가한 렌치 $\mathcal{F}_1$이 두 접촉의 합성 렌치 콘(반대 부호)에 의해 **균형 잡혀** 움직임이 멈추는 현상. 제어 렌치의 방향을 $\mathcal{F}_2$로 바꾸면(합성 렌치 콘 밖으로 벗어나면) 즉시 삽입이 재개된다.
   - **Wedging (쐐기 고착)**: 마찰계수가 너무 커서 두 접촉의 마찰원뿔이 서로의 원점을 바라보게 되어 **2점 Force Closure**가 형성된 상태. 이때는 외부에서 어떤 방향의 렌치를 가해도 접촉 내력이 상쇄해 버려 페그가 완전히 끼어버린다(구멍을 뽑거나 기하학적 각도를 바꾸지 않는 한 해결 불가).

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 $\mathrm{rank}(F) = n$만으로는 Form Closure가 보장되지 않으며, LP에서 $k_i \ge 1$을 요구하는가?**
> - *생각해볼 점*: 선형대수에서 열 행렬 $F \in \mathbb{R}^{n \times j}$가 풀 랭크($\mathrm{rank}(F)=n$)이면 $Fk = -\mathcal{F}_{\text{ext}}$는 언제나 해를 갖는다. 그런데 왜 굳이 $Fk = 0, k_i \ge 1$을 추가로 풀어야 하는가? 만약 $k_i \ge 0$만 조건으로 주면 어떻게 되는가?
> - *핵심 힌트 및 해설*: 일반 선형 해 $k$에는 **음수 성분($k_i < 0$)**이 섞일 수 있는데, 접촉은 물체를 "잡아당길" 수 없으므로 물리적으로 불가능하다. 반면 모든 성분이 엄격히 양수인 영공간 벡터 $k > 0$ ($Fk=0$)가 존재하면, 임의의 선형 해 $\alpha$에 $c k$를 더해 모든 성분을 양수로 밀어 올릴 수 있다($\alpha + c k \ge 0$). 만약 LP 제약에 $k_i \ge 1$ 대신 $k_i \ge 0$을 넣으면 $k = 0$이라는 자명한 해(Trivial Solution)가 항상 최소값 0으로 나와 판정이 무력화된다. $k_i > 0$은 양의 스케일링에 불변이므로 하한을 $1$로 정규화($k_i \ge 1$)해야 비자명한 양의 영공간 벡터 존재 여부를 정확히 판별할 수 있다.

> **고민 2. Form Closure와 Force Closure의 결정적 차이는 "마찰 유무"뿐인가? "Force Closure이면 물체가 절대 움직이지 않는다"는 명제는 참인가?**
> - *생각해볼 점*: 2개의 손가락이 마찰계수 $\mu=1$로 정삼각형을 마주 보며 쥐고 있어 Force Closure가 성립한다(Fig. 12.22(b)). 이때 손가락의 모터 토크가 0이거나 아주 작다면 삼각형은 중력을 버티고 공중에 떠 있을까?
> - *핵심 힌트 및 해설*: **거짓이다!** Ch. 12의 Force Closure 정의는 접촉의 기하학과 마찰원뿔이 **필요한 크기의 임의 렌치를 생성할 수 있는 능력(기하학적 가능성)**만을 판정한다. 실제로 물체가 중력을 버티려면 두 손가락이 서로를 누르는 충분한 **내력(Internal Squeezing Force)**을 모터가 능동적으로 가해 수직항력 $f_n$을 키우고, 그 결과 마찰원뿔 반경 $\mu f_n$이 중력 이상이 되어야 한다. 반면 Form Closure는 강체 손가락이 위치만 고정되어 있어도 수동적 반력만으로 기하학적으로 탈출 경로 자체가 봉쇄된다.

> **고민 3. 3D Force Closure에 왜 마찰 점 접촉 2개로는 부족하고 3개가 필요한가? 단, Soft-Finger라면 왜 2개로 충분한가?**
> - *생각해볼 점*: 두 손가락 끝점 $p_1, p_2$를 잇는 직선 축을 생각해보라. 두 접촉에서 발생하는 임의의 힘 벡터 $f_1, f_2$가 이 직선 축 주위에 만들 수 있는 토크(모멘트)는 얼마인가?
> - *핵심 힌트 및 해설*: 직선 $p_1 p_2$ 위를 원점으로 잡으면 $r_1, r_2$가 모두 직선 방향 단위벡터 $\hat{u}$와 평행하다. 따라서 $\hat{u}^\top (r_i \times f_i) = (\hat{u} \times r_i)^\top f_i = 0$이 되어, 점 접촉 $f_1, f_2$는 어떤 마찰계수를 갖더라도 **두 접촉을 잇는 축 주위의 순수 비틀림 모멘트를 전혀 생성할 수 없다** (물체가 두 손가락 사이에서 팽이처럼 회전). 반면 3개의 비공선 점은 평면 $S$를 형성해 모든 3축 모멘트를 만들 수 있고, 연성 손가락(Soft-Finger)은 유한한 접촉 면적 덕분에 법선축 비틀림 마찰 모멘트를 직접 제공할 수 있어 2개만으로도 3D Force Closure가 가능하다.

> **고민 4. 3D 원형 마찰원뿔을 다면체로 근사할 때 왜 외접(Circumscribed)이 아닌 내접(Inscribed) 피라미드를 쓰는가?**
> - *생각해볼 점*: 내접 4각 피라미드 모서리 $(\pm\mu, 0, 1), (0, \pm\mu, 1)$의 대각선 방향(45° 방향)에서 실제 허용되는 최대 접선력 크기는 $\mu f_z$ 대비 몇 배인가?
> - *핵심 힌트 및 해설*: 모서리 $(\mu, 0, 1)$과 $(0, \mu, 1)$의 중간인 $45^\circ$ 방향에서는 경계선이 직선이므로 최대 접선력이 $\frac{\mu}{\sqrt{2}} f_z \approx 0.707\mu f_z$로 줄어든다. 즉 **내접 원뿔은 실제 마찰력을 과소평가(Underestimate)**한다. 파지 계획이나 보행 WBC-QP에서 마찰력을 과대평가(외접 원뿔)하면 최적화는 안전하다고 판단하지만 실제 로봇에서는 미끄러짐(Slip)이 발생한다. 따라서 안전성을 보장하기 위해 항상 내접 다면체 원뿔을 사용하며, $8$각형 이상으로 모서리를 늘려 보수성을 완화한다.

> **고민 5. 직접 검증해보기 — Example 12.12의 Jamming과 Wedging을 제어기 관점에서 어떻게 구분·회피할 것인가?**
> - *생각해볼 점*: 페그 삽입 중 힘이 급증하며 진행이 멈췄다. 이때 힘/임피던스 제어기(Ch. 11)가 삽입 방향 힘만 무작정 키우면 Jamming과 Wedging에서 각각 어떤 결과가 발생하는가?
> - *핵심 힌트 및 해설*: **Jamming** 상태에서는 가해진 렌치의 힘-모멘트 비율이 잘못되어 접촉 렌치 콘 안에 걸린 것이므로, 힘의 크기만 키우면 반력도 비례해 커질 뿐 해결되지 않지만 **원격 순응 중심(RCC, Remote Center of Compliance)**이나 임피던스 제어로 모멘트/각도 방향을 조금만 보정하면 렌치가 콘 밖으로 빠져나와 매끄럽게 삽입된다. 반면 **Wedging**은 기하학적으로 2점 Force Closure가 형성된 상태이므로 어떤 방향으로 힘을 밀어 넣어도 내부 탄성 변형만 커질 뿐 빠지지 않는다. 따라서 Wedging 방지를 위해서는 삽입 깊이 $l$ 대비 마찰계수 $\mu$와 공차(Clearance) 조건(기하학적으로 두 마찰원뿔이 겹치지 않는 범위)을 설계 단계에서 만족시키거나, Wedging 감지 시 즉시 후퇴(Retract)해야 한다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **전신 제어(WBC) 및 4족/휴머노이드 보행 제어**: 본 챕터의 3D 내접 마찰 피라미드와 합성 렌치 콘(Contact Wrench Cone, CWC)은 현대 휴머노이드·4족 로봇의 **MPC / WBC-QP**에서 미끄러짐 방지 및 다중 접촉 균형 조건(ZMP의 3D 일반화)으로 그대로 삽입된다.
- **접촉 풍부 조작(Contact-Rich Manipulation)과 강화학습/모방학습**: 접촉 모드($3^n$ 조합 폭발)와 비미분성(Non-smoothness) 때문에 고전 계획이 어려운 영역에서 Diffusion Policy([[paper-2024-chi-diffusion-policy|Chi et al., 2024]])나 RL 기반 정책([[paper-2019-hwangbo-legged-rl|Hwangbo et al., 2019]])이 강력한 대안으로 부상했으며, 시뮬레이터(MuJoCo, Isaac Gym 등) 내부의 접촉 솔버는 Ch. 12 말미에 언급된 **LCP/NCP 및 볼록 접촉 최적화**에 기반한다.
- **[[book-modern-robotics-ch11|Ch. 11 로봇 제어]]와의 직접 연동**: Ch. 11의 하이브리드 모션-힘 제어와 임피던스 제어는 Ch. 12의 접촉 모드(R/S/B)와 쌍대성(운동 구속 수 = 힘 자유도 수) 위에서 비로소 물리적으로 일관된 제어 목표를 설정할 수 있다.

## 7. 핵심 정리 체크리스트
- [ ] 접촉 법선 비관통 조건 $\hat{n}^\top(\dot{p}_A - \dot{p}_B) \ge 0$에서 공간 트위스트-렌치 부등식 $\mathcal{F}^\top(\mathcal{V}_A - \mathcal{V}_B) \ge 0$을 직접 유도할 수 있다.
- [ ] 접촉 모드 R(구름), S(미끄럼), B(이탈) 각각의 운동 등식 구속 수와 접촉력 자유도 수의 쌍대성을 2D/3D에서 설명할 수 있다.
- [ ] 1차 Form Closure에 왜 2D 최소 4점, 3D 최소 7점이 필요한지 $\mathrm{pos}(\cdot)$ 성질로 증명하고, LP 판정식($Fk=0, k_i \ge 1, \mathrm{rank}(F)=n$)을 세울 수 있다.
- [ ] Reuleaux의 CoR 도해와 Mason의 모멘트 라벨링을 이용해 평면 강체의 허용 운동 및 Force Closure 여부를 판별할 수 있다.
- [ ] 2D 2점(Antipodal) 및 3D 3점(Theorem 12.8) Force Closure 조건과, 페그 삽입 시 Jamming과 Wedging의 구조적 차이를 구분할 수 있다.
