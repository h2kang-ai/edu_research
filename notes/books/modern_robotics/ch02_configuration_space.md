---
id: "book-modern-robotics-ch02"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 2"
title: "Ch. 2 형상 공간 (Configuration Space: 자유도 · 위상 · 구속 조건)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["planning", "control-wbc"]
platform: ["general", "manipulator", "mobile"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["C-space", "DoF", "Grübler Formula", "Topology", "Holonomic", "Nonholonomic", "Pfaffian Constraints", "Task Space", "Workspace"]
summary: "강체와 다관절 로봇의 자유도(DoF)를 거리 보존 구속과 Grübler 공식으로 유도하고, 형상 공간(C-space)의 위상·표현법 및 홀로노믹·논홀로노믹 속도 구속 조건을 정식화하는 핵심 기초 장."
relations:
  - target: "book-modern-robotics-ch01"
    type: "builds_on"
    label: "메커니즘 수학화"
---

## 1. 챕터 핵심 요약
> "로봇이 지금 어디에 있는가?"라는 가장 근본적인 질문에 수학적으로 답하기 위해, 로봇의 모든 점의 위치를 완전히 지정하는 **형상(Configuration)**과 그 집합인 **형상 공간(C-space)**의 차원(DoF), 위상(Topology), 표현법(Explicit vs Implicit), 구속 조건(Holonomic vs Nonholonomic)을 정립한다. 본 장은 강체 자유도 계산과 **Grübler 공식**을 통해 개방·폐쇄 연쇄 메커니즘의 운동 자유도를 체계적으로 분석하며, 비유클리드 위상을 갖는 회전·관절 공간에서 특이점(Singularity)을 피하기 위해 왜 암시적 표현(회전행렬 $SO(3)$, 구속 방정식)을 도입해야 하는지 수학적 필연성을 제시한다. 나아가 적분 가능한 형상 구속과 적분 불가능한 Pfaffian 속도 구속의 차이를 규명하여, 이후 강체 운동(Ch. 3), 폐쇄 연쇄 기구학(Ch. 7), 모션 계획(Ch. 10), 바퀴형 모바일 로봇(Ch. 13)의 직접적인 토대가 된다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 2 형상 공간 핵심 개념 구조도">
    <defs>
      <marker id="arrow-ch2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
    </defs>

    <!-- Box 1: Physical Mechanism -->
    <rect x="20" y="25" width="185" height="90" rx="10" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
    <text x="112" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#166534">물리적 메커니즘</text>
    <text x="112" y="72" text-anchor="middle" font-size="11" fill="#15803d">Links (N) + Joints (J)</text>
    <text x="112" y="90" text-anchor="middle" font-size="11" fill="#334155">R, P, H (1) · C, U (2) · S (3)</text>
    <text x="112" y="106" text-anchor="middle" font-size="10" fill="#64748b">Open-Chain vs Closed-Chain</text>

    <!-- Arrow 1 -> 2 -->
    <line x1="205" y1="70" x2="245" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch2)"/>

    <!-- Box 2: DoF & Grubler -->
    <rect x="250" y="25" width="215" height="90" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="357" y="50" text-anchor="middle" font-size="13" font-weight="700" fill="#1e40af">자유도 (DoF) 산출</text>
    <text x="357" y="70" text-anchor="middle" font-size="11" fill="#1d4ed8">dof = m(N − 1 − J) + Σ fᵢ</text>
    <text x="357" y="88" text-anchor="middle" font-size="10.5" fill="#334155">m = 3 (평면), m = 6 (공간)</text>
    <text x="357" y="104" text-anchor="middle" font-size="10" fill="#dc2626">중복 구속 시 하한(Lower Bound)</text>

    <!-- Arrow 2 -> 3 -->
    <line x1="465" y1="70" x2="505" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch2)"/>

    <!-- Box 3: C-space Topology & Rep -->
    <rect x="510" y="25" width="345" height="90" rx="10" fill="#faf5ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="682" y="50" text-anchor="middle" font-size="13" font-weight="700" fill="#5b21b6">형상 공간 (C-space) 위상 · 표현</text>
    <text x="682" y="70" text-anchor="middle" font-size="11" fill="#6d28d9">위상: ℝⁿ, S¹, S², Tⁿ, SO(3), ℝ³ × SO(3)</text>
    <text x="682" y="88" text-anchor="middle" font-size="10.5" fill="#334155">Explicit (최소 좌표 · 특이점/Atlas) vs</text>
    <text x="682" y="104" text-anchor="middle" font-size="10.5" fill="#334155">Implicit (고차원 매입 + 구속 · 무특이점)</text>

    <!-- Downward Arrows -->
    <line x1="357" y1="115" x2="357" y2="160" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch2)"/>
    <line x1="682" y1="115" x2="682" y2="160" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch2)"/>

    <!-- Box 4: Constraints -->
    <rect x="20" y="165" width="445" height="120" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="242" y="190" text-anchor="middle" font-size="13" font-weight="700" fill="#92400e">구속 조건 (Constraints) : Pfaffian 형식 A(q)q̇ = 0</text>
    <rect x="36" y="203" width="200" height="68" rx="7" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="136" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="#78350f">Holonomic (적분 가능)</text>
    <text x="136" y="240" text-anchor="middle" font-size="10.5" fill="#334155">g(q) = 0 ⇒ (∂g/∂q) q̇ = 0</text>
    <text x="136" y="257" text-anchor="middle" font-size="10" fill="#92400e">C-space 차원 자체를 축소 (폐쇄 루프)</text>

    <rect x="250" y="203" width="200" height="68" rx="7" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
    <text x="350" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">Nonholonomic (적분 불가)</text>
    <text x="350" y="240" text-anchor="middle" font-size="10.5" fill="#334155">∄ g(q) s.t. ∂g/∂q = A(q)</text>
    <text x="350" y="257" text-anchor="middle" font-size="10" fill="#c2410c">허용 속도 차원만 축소 (구르는 동전)</text>

    <!-- Box 5: Task Space & Workspace -->
    <rect x="510" y="165" width="345" height="120" rx="10" fill="#ecfeff" stroke="#0891b2" stroke-width="2"/>
    <text x="682" y="190" text-anchor="middle" font-size="13" font-weight="700" fill="#155e75">말단 장치 공간 (End-Effector Spaces)</text>
    <rect x="526" y="203" width="152" height="68" rx="7" fill="#cffafe" stroke="#06b6d4" stroke-width="1.5"/>
    <text x="602" y="223" text-anchor="middle" font-size="11.5" font-weight="700" fill="#164e63">Task Space</text>
    <text x="602" y="241" text-anchor="middle" font-size="10" fill="#334155">작업이 자연스럽게 정의</text>
    <text x="602" y="257" text-anchor="middle" font-size="10" fill="#0e7490">로봇 구조와 독립</text>

    <rect x="690" y="203" width="150" height="68" rx="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <text x="765" y="223" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0c4a6e">Workspace</text>
    <text x="765" y="241" text-anchor="middle" font-size="10" fill="#334155">말단 도달 가능 형상 집합</text>
    <text x="765" y="257" text-anchor="middle" font-size="10" fill="#0369a1">로봇 기구 구조에 종속</text>

    <!-- Arrow 4 -> 5 -->
    <line x1="465" y1="225" x2="505" y2="225" stroke="#475569" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#arrow-ch2)"/>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 2 형상 공간의 4대 기둥: 자유도(Grübler), 위상·표현(Explicit/Implicit), 구속 조건(Holonomic/Nonholonomic), 말단 공간(Task Space/Workspace)</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 단순한 유클리드 좌표 $(x, y, z)$만으로는 부족한가?
고전적인 입자 역학에서는 점 질량의 위치를 유클리드 공간 $\mathbb{R}^3$의 벡터 하나로 기술한다. 그러나 로봇은 크기가 있고 변형되지 않는 **강체(Rigid Body)** 링크들이 관절(Joint)로 결합된 다물체 시스템이다.
1. **강체 내부의 무한히 많은 점**: 강체 위의 모든 점 좌표를 나열할 필요는 없으며, 강체 정의(점 간 거리 불변) 때문에 소수의 독립 좌표만으로 전체 점의 위치가 유일하게 결정된다.
2. **굽은 비유클리드 형상 공간**: 회전 관절의 각도 $\theta \in [0, 2\pi)$는 $0$과 $2\pi$가 이어진 원($S^1$)이며, 3차원 회전 공간 $SO(3)$ 역시 평평한 $\mathbb{R}^3$과 위상적으로 다르다. 이를 무리하게 최소 개수의 실수 좌표(예: 오일러 각, 위도·경도)로 펼치면 지구 북극점의 경도처럼 **표현 특이점(Representation Singularity, 짐벌 락 등)**이 필연적으로 발생한다.
3. **기구학적 구속의 이질성**: 폐쇄 루프(4절 링크 등)는 로봇이 도달할 수 있는 형상 자체를 저차원 곡면으로 제한하지만(Holonomic), 바퀴의 무미끄럼 구름 조건은 도달 가능한 형상 차원은 유지한 채 **순간 속도 방향만** 제한한다(Nonholonomic).

### 주요 기호 및 공간 정의 요약표

| 기호 | 의미 및 정의 | 차원 / 값의 범위 | 물리적 해석 |
| :--- | :--- | :--- | :--- |
| $q$ 또는 $\theta$ | 로봇 형상(Configuration) 벡터 | $\mathbb{R}^n$ (또는 매니폴드 $\mathcal{C}$) | 로봇의 모든 점 위치를 유일하게 지정하는 좌표 |
| $\text{dof}$ ($n$) | 자유도 (Degrees of Freedom) | 비음정수 $\mathbb{Z}_{\ge 0}$ | C-space의 차원 (최소 실수 좌표 개수) |
| $m$ | 단일 강체의 자유도 | $m=3$ (평면), $m=6$ (공간) | 비구속 강체 1개가 갖는 독립 운동 변수 수 |
| $N, J$ | 링크 수 (지면 포함), 관절 수 | 양의 정수 | 각 관절은 반드시 정확히 **두 개의 링크**만 연결 |
| $f_i, c_i$ | $i$번째 관절의 자유도 및 구속 수 | $f_i + c_i = m$ | 관절이 허용하는 운동 수($f_i$)와 막는 구속 수($c_i$) |
| $S^n, T^n, \mathbb{R}^n$ | $n$-구면, $n$-토러스, 유클리드 공간 | 각 $n$차원 매니폴드 | C-space의 위상적 형태 ($T^n = S^1 \times \cdots \times S^1$) |
| $g(\theta) = 0$ | 홀로노믹(Holonomic) 루프 폐합 구속 | $g: \mathbb{R}^n \to \mathbb{R}^k$ | C-space 차원을 $n-k$로 축소하는 등식 구속 |
| $A(q)\dot{q} = 0$ | Pfaffian 속도 구속 | $A(q) \in \mathbb{R}^{k \times n}$ | 속도에 대해 선형인 일반 구속 방정식 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 강체의 자유도 유도 (3 비공선점 거리 보존 구속)

**출발 정의 (Definition 2.1)**: 로봇의 형상(Configuration)은 로봇을 구성하는 모든 점의 위치를 완전히 지정하는 정보이며, 이를 표현하는 데 필요한 **실수 값 좌표의 최소 개수** $n$이 자유도(DoF), 가능한 모든 형상의 집합이 $n$차원 형상 공간(C-space)이다. (단, 동전의 앞면/뒷면처럼 이산 집합 $\{\text{heads}, \text{tails}\}$의 값은 연속 실수 변수가 아니므로 DoF에 포함하지 않는다.)

강체 자유도를 계산하는 가장 근본적인 원리는 다음과 같다.

$$\text{dof} = (\text{점들의 자유도 합}) - (\text{독립적인 구속 방정식의 수})$$

#### (1) 평면 강체 (Planar Rigid Body, 2D)의 자유도: $\text{dof} = 3$
탁자 위 평면에 놓인 동전(강체) 위에 한 직선 위에 있지 않은(noncollinear) 세 점 $A, B, C$를 고정하자. 평면 좌표계 $\hat{x}\text{–}\hat{y}$에서 세 점의 좌표는 $(x_A, y_A), (x_B, y_B), (x_C, y_C)$로 총 $2 \times 3 = 6$개의 실수 변수가 있다. 강체는 두 점 사이의 거리가 운동 중 항상 일정하므로 다음 3개의 등식 구속을 만족해야 한다.

$$d(A, B) = \sqrt{(x_A - x_B)^2 + (y_A - y_B)^2} = d_{AB}$$

$$d(B, C) = \sqrt{(x_B - x_C)^2 + (y_B - y_C)^2} = d_{BC}$$

$$d(A, C) = \sqrt{(x_A - x_C)^2 + (y_A - y_C)^2} = d_{AC}$$

순차적으로 자유도를 소거하면 다음과 같다.
1. **점 $A$ 배치**: 평면 어디든 자유롭게 놓을 수 있으므로 **2 DoF** — $(x_A, y_A)$.
2. **점 $B$ 배치**: $d(A, B) = d_{AB}$ 구속 때문에 $A$ 중심 반지름 $d_{AB}$인 원 위에 놓여야 하므로 각도 $\phi_{AB}$ 하나만 자유롭다 — **1 DoF** ($2 - 1 = 1$).
3. **점 $C$ 배치**: $A$ 중심 원(반지름 $d_{AC}$)과 $B$ 중심 원(반지름 $d_{BC}$)의 교점에 있어야 한다. 두 원의 교점은 유한히 2개(앞면/뒷면)뿐이므로 연속 자유도는 $2 - 2 = 0$이다 — **0 DoF**.
4. **네 번째 점 $D$ 추가 시**: 변수 2개 $(x_D, y_D)$가 추가되지만, $A, B, C$로부터의 거리 구속 3개 중 2개가 독립이므로(나머지 1개는 중복 구속, redundant) $2 - 2 = 0$이 되어 자유도는 더 변하지 않는다.

따라서 평면 강체의 자유도는 $6 - 3 = 3$ (병진 2 + 회전 1)이며 $(x_A, y_A, \phi_{AB})$로 기술된다.

#### (2) 공간 강체 (Spatial Rigid Body, 3D)의 자유도: $\text{dof} = 6$
이제 동전이 3차원 공간에서 자유롭게 움직인다고 하자. 비공선 세 점 $A, B, C$는 총 $3 \times 3 = 9$개의 좌표를 가지며, 역시 3개의 독립 거리 보존 구속 $d_{AB}, d_{BC}, d_{AC}$를 만족한다.
1. **점 $A$ 배치**: $\mathbb{R}^3$ 공간 내 자유 배치 → **3 DoF** $(x_A, y_A, z_A)$.
2. **점 $B$ 배치**: $A$ 중심 반지름 $d_{AB}$인 구면($S^2$) 위에 존재해야 함 → 위도·경도 **2 DoF** ($3 - 1 = 2$).
3. **점 $C$ 배치**: $A$ 중심 구면과 $B$ 중심 구면의 교선은 (비공선 조건 하에서) 하나의 원($S^1$)이다 → 원 위의 각도 **1 DoF** ($3 - 2 = 1$).
4. **점 $D$ 추가 시**: 변수 3개가 늘지만 $A, B, C$와의 독립 거리 구속 3개가 이를 정확히 상쇄한다($3 - 3 = 0$; 앞/뒤 반전은 연속 운동으로 도달 불가능한 이산 선택).

따라서 공간 강체의 자유도는 다음과 같다.

$$\text{dof}_{\text{3D}} = 9 - 3 = 3 + 2 + 1 = 6 \quad (\text{병진 } 3 + \text{회전 } 3)$$

- **특수 경우 검증 (3D → 2D 환원)**: 공간 강체(6 DoF)에 평면 구속 $z_A = z_B = z_C = 0$ (독립 구속 3개)을 부과하면 $6 - 3 = 3$ DoF로 정확히 환원된다.
- **일반 $n$차원 확장 (Exercise 2.1)**: $n$차원 유클리드 공간에서 강체의 첫 점은 $n$, 둘째 점은 $n-1$, ..., $n$번째 점은 $1$의 자유도를 기여하므로 총 자유도는 다음과 같다.

$$\text{dof}_{n\text{D}} = \sum_{k=1}^{n} k = \frac{n(n+1)}{2} = \underbrace{n}_{\text{병진}} + \underbrace{\frac{n(n-1)}{2}}_{\text{회전}}$$

$n=2 \implies 2 + 1 = 3$, $n=3 \implies 3 + 3 = 6$이 일치함을 확인할 수 있다.

---

### 4.2 로봇 관절(Joints)과 Grübler 공식 단계별 유도

로봇은 여러 강체 링크들이 관절로 연결된 시스템이므로, 식 (2.1)을 강체 단위로 확장하면 다음의 기본 원리가 성립한다.

$$\text{dof} = (\text{강체들의 자유도 합}) - (\text{독립적인 관절 구속의 수})$$

#### 주요 로봇 관절의 자유도($f_i$)와 구속 수($c_i$)
정의상 모든 관절은 정확히 **두 개의 링크**만을 연결한다(3개 이상 링크가 한 점에 만나면 여러 관절이 중첩된 것으로 해석해야 한다). 각 관절이 허용하는 자유도 $f_i$와 강체 간에 부과하는 구속 수 $c_i$ 사이에는 항상 $f_i + c_i = m$ 관계가 성립한다.

| 관절 종류 (Joint Type) | 약어 | 운동 형태 | 자유도 $f_i$ | 평면 구속 $c_i$ ($m=3$) | 공간 구속 $c_i$ ($m=6$) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| 회전 관절 (Revolute / Hinge) | **R** | 관절 축 주위 순수 회전 | 1 | 2 | 5 |
| 직동 관절 (Prismatic / Sliding) | **P** | 관절 축 방향 직선 병진 | 1 | 2 | 5 |
| 나사 관절 (Helical / Screw) | **H** | 축 회전과 축 방향 병진의 연동 | 1 | N/A | 5 |
| 원통 관절 (Cylindrical) | **C** | 동일 축 주위 독립 회전 + 병진 | 2 | N/A | 4 |
| 유니버설 관절 (Universal) | **U** | 직교하는 두 R 관절의 직렬 결합 | 2 | N/A | 4 |
| 구면 관절 (Spherical / Ball-and-Socket) | **S** | 3축 자유 회전 (어깨 관절) | 3 | N/A | 3 |

#### Grübler 공식 (Proposition 2.2) 단계별 유도
지면(Ground)을 포함한 총 $N$개의 링크와 $J$개의 관절로 이루어진 메커니즘을 고려하자.
1. **비구속 링크의 자유도 합**: 지면(1개 링크)은 고정되어 있으므로 움직일 수 있는 링크는 $N - 1$개이다. 각 링크가 $m$개의 자유도를 가지므로 전체 강체 자유도 합은 $m(N - 1)$이다.
2. **관절 구속의 총합**: $i$번째 관절이 부과하는 구속 수는 $c_i = m - f_i$이다. **모든 관절 구속이 서로 선형 독립(Independent)**이라고 가정하면 총 구속 수는 $\sum_{i=1}^{J} c_i = \sum_{i=1}^{J} (m - f_i)$이다.
3. **자유도 차감 및 정리**:

$$\text{dof} = \underbrace{m(N - 1)}_{\text{강체 자유도 합}} - \underbrace{\sum_{i=1}^{J} c_i}_{\text{관절 구속 합}} = m(N - 1) - \sum_{i=1}^{J}(m - f_i)$$

$$= m(N - 1) - mJ + \sum_{i=1}^{J} f_i = m(N - 1 - J) + \sum_{i=1}^{J} f_i$$

- **핵심 전제 조건**: 모든 관절 구속이 독립일 때만 등호가 성립한다. 만약 구속 간에 중복(Redundancy)이 존재하면 실제 독립 구속 수가 $\sum c_i$보다 작아지므로, **Grübler 공식은 실제 자유도의 하한(Lower Bound)**만 제공한다.

#### 개방 연쇄 vs 폐쇄 연쇄 메커니즘 적용 검증
- **개방 연쇄 (Open-Chain / Serial) $k$R 평면 로봇**: 지면 포함 $N = k+1$, $J = k$, $f_i = 1$, $m = 3$.

$$\text{dof} = 3((k+1) - 1 - k) + k = k$$

  (개방 연쇄에서는 루프가 없으므로 $N - 1 = J$가 되어 $m(N-1-J) = 0$이 소거되고, 단순히 $\text{dof} = \sum_{i=1}^{J} f_i$가 된다.)
- **평면 4절 링크 (Planar Four-Bar Linkage, 폐쇄 연쇄)**: $m=3, N=4, J=4, f_i=1 \implies \text{dof} = 3(4-1-4)+4 = 1$.
- **슬라이더-크랭크 (Slider-Crank)**:
  - 해석 (i): 3R + 1P ($N=4, J=4, f_i=1$) $\implies 3(4-1-4)+4 = 1$.
  - 해석 (ii): 2R + 1 RP복합관절 ($N=3, J=3, f=(1,1,2)$) $\implies 3(3-1-3)+(1+1+2) = 1$.
- **평면 5절 링크 / 6절 링크 (Stephenson · Watt)**:
  - 5절 링크: $N=5, J=5 \implies 3(5-1-5)+5 = 2$.
  - 6절 링크: $N=6, J=7 \implies 3(6-1-7)+7 = 1$.
- **중첩 관절(Overlapping Joints) 주의 (Example 2.5)**: 3개 링크가 한 점에 만나는 지점은 관절 1개가 아니라 **2개의 R 관절이 중첩**된 것으로 세어야 한다($N=8, J=9 \implies 3(8-1-9)+9 = 3$).
- **Stewart–Gough 플랫폼 (6-UPS 병렬 로봇, $m=6$)**: 고정/이동 플랫폼 2개 + 6개 다리(각 2링크) $\implies N = 2 + 12 = 14$. 관절은 6U($f=2$), 6P($f=1$), 6S($f=3$)으로 $J = 18$.

$$\text{dof} = 6(14 - 1 - 18) + 6(2) + 6(1) + 6(3) = -30 + 36 = 6$$

  *(만약 하단 6U를 6S로 바꾸면 $\text{dof} = 12$가 되는데, 늘어난 6 DoF는 각 다리가 자신의 길이 축을 중심으로 헛도는 내부 비틀림 자유도이며 상판 움직임에는 영향을 주지 않는다.)*
- **Delta 로봇 ($m=6$, Example 2.7)**: 3개 다리 각각이 평행사변형 폐쇄 루프(3R, 4S, 5링크)를 가지며 상/하 플랫폼 포함 $N = 17, J = 21$ (9R + 12S).

$$\text{dof} = 6(17 - 1 - 21) + 9(1) + 12(3) = -30 + 45 = 15$$

  이 중 말단 플랫폼에 드러나는 자유도는 순수 병진 $(x, y, z)$의 **3 DoF**뿐이며, 나머지 12 DoF는 평행사변형 각 막대의 자전(Torsion) 내부 자유도이다.

#### Grübler 공식이 실패하는 반례 (Redundant Constraints & Singularities)
Grübler 공식은 기하학적 길이·각도 정보를 전혀 보지 않고 오직 링크·관절의 연결 위상(Topology)만 세기 때문에, 특수한 기하 구조에서는 실제보다 작은 값을 출력한다.

1. **중복 링크를 가진 평행사변형 링크 (Parallelogram Linkage, Example 2.6)**:
   - 일반적인 4절 평행사변형($N=4, J=4$)에 길이가 정확히 같고 평행한 세 번째 세로 링크와 2개의 R 관절을 추가하면 $N=5, J=6, f_i=1, m=3$이 된다.
   - Grübler 공식 적용: $\text{dof} = 3(5 - 1 - 6) + 6 = 0$ → **강체 구조물(움직일 수 없음)**로 판정!
   - **실제 물리**: 세 평행 링크의 길이가 정확히 같기 때문에 추가된 링크가 부과하는 구속은 기존 평행사변형 구속과 **완전히 종속(Redundant)**이다. 따라서 실제로는 부드럽게 움직이는 **1 DoF** 메커니즘이다. (단, 제작 오차로 추가 링크 길이가 미세하게라도 다르면 실제로 0 DoF로 고착된다!)
2. **특이 형상의 평면 5절 링크 (Singular Five-Bar Linkage)**:
   - 2 DoF 5절 링크의 지면 연결 관절 2개를 잠그면 보통 $2 - 2 = 0$ DoF 강체가 되어야 한다.
   - 그러나 가운데 두 링크 길이가 같고 정확히 겹쳐져(Overlap) 두 관절이 일치하는 **특이 형상(Singular Configuration)**에서는 겹쳐진 링크들이 자유롭게 회전하며 국소적으로 **1 DoF**가 갑자기 되살아난다.
3. **공간에서 해석한 평면 4절 링크 (고전적 함정)**:
   - 평면 4절 링크의 모든 회전축이 평행할 때, 이를 무심코 $m=6$ 공간 공식에 넣으면 $\text{dof} = 6(4-1-4) + 4(1) = -2$가 나온다! 이는 평행한 회전축 4개가 평면 밖 운동($z, \text{roll}, \text{pitch}$)을 중복 구속(3개의 중복 구속)하기 때문이다.

---

### 4.3 형상 공간의 위상(Topology)과 표현(Representation)

C-space의 **차원(DoF)**이 같더라도 공간의 전체적인 "모양"인 **위상(Topology)**은 완전히 다를 수 있다. 위상적으로 두 공간은 **자르거나 붙이지 않고(without cutting or gluing) 연속적으로 변형**하여 일치시킬 수 있을 때 **위상 동형(Topologically Equivalent / Homeomorphic)**이라 한다.

#### 대표 C-space 위상 및 카르테시안 곱(Cartesian Product)
- **1차원 기본 공간**:
  - 원 $S^1$: 끝이 연결되어 순환하는 1차원 구면 (무제한 회전 관절).
  - 실수 직선 $\mathbb{R}^1$ (또는 $\mathbb{E}^1$): 무한 직선. 열린 구간 $(a, b)$는 반원을 거쳐 직선으로 1:1 사영 가능하므로 $\mathbb{R}^1$과 위상 동형이다.
  - 닫힌 구간 $[a, b] \subset \mathbb{R}^1$: 끝점을 포함하므로 $\mathbb{R}^1$과 위상 동형이 아니다 (관절 한계가 있는 로봇).
- **고차원 및 곱 공간(Product Space)**:
  - **2R 평면 로봇**: $S^1 \times S^1 = T^2$ (2차원 토러스/도넛 표면). 주의: $T^2$는 구면 $S^2$와 위상적으로 완전히 다르다! (구면의 모든 폐곡선은 한 점으로 수축 가능하지만 토러스는 불가.)
  - **PR 로봇 / 회전 슬라이딩 노브**: $\mathbb{R}^1 \times S^1$ (원통 표면).
  - **평면 강체**: $\mathbb{R}^2 \times S^1$ (위치 $(x,y)$ + 자세 $\theta$).
  - **2R 팔이 달린 평면 모바일 로봇**: $\mathbb{R}^2 \times S^1 \times T^2 = \mathbb{R}^2 \times T^3$.
  - **3차원 공간 강체**: 위치 $\mathbb{R}^3$와 3차원 회전군 $SO(3)$의 곱인 $\mathbb{R}^3 \times SO(3)$ (Ch. 3에서 엄밀히 정식화). Ch. 2에서는 세 비공선점 유도 직관에 따라 국소 자유도 분해로 $\mathbb{R}^3 \times S^2 \times S^1$로 표기하기도 하나, 엄밀한 전역 위상 관점에서 $SO(3)$는 단위 구면 $S^3$의 대척점($q \sim -q$)을 붙인 실사영 공간 $\mathbb{R}P^3$과 위상 동형이며 $S^2 \times S^1$과는 전역 위상이 다르다(생각해볼 점 참고).

#### 명시적 매개화(Explicit Parametrization) vs 암시적 표현(Implicit Representation)
위상은 공간 자체의 고유 성질인 반면, 수치 계산을 위한 **좌표 표현(Representation)**은 엔지니어의 선택이다.

| 구분 | 명시적 매개화 (Explicit / Minimal Coordinates) | 암시적 표현 (Implicit / Embedded Representation) |
| :--- | :--- | :--- |
| **정의** | $n$차원 C-space를 정확히 $n$개의 최소 실수 파라미터로 표현 | $n$차원 C-space를 고차원 유클리드 공간 $\mathbb{R}^m$ ($m > n$)에 매입하고 $m-n$개 구속 부과 |
| **대표 예시** | 구면 $S^2$의 위도·경도 $(\phi, \lambda)$, 3D 회전의 Roll-Pitch-Yaw / 오일러 각 (3개) | 구면 $S^2$의 $(x,y,z)$ s.t. $x^2+y^2+z^2=1$, 회전행렬 $R \in \mathbb{R}^{3\times 3}$ (9개 변수, 6개 구속), 단위 쿼터니언 (4개 변수, 1개 구속) |
| **장점** | 저장 공간 최소, 구속 유지 연산 불필요 | **표현 특이점(Singularity) 완전 제거**, 단일 전역 표현, 선형대수 연산 용이, 폐쇄 연쇄 표현 자연스러움 |
| **단점** | 비유클리드 공간에서 **좌표 특이점 필연 발생** (북극점, 짐벌 락 → 일정 속도에서도 좌표 미분 발산!). 해결하려면 여러 좌표 조각(Chart)으로 구성된 **아틀라스(Atlas)** 전환 관리 필요 | 자유도보다 많은 숫자 저장, 수치 적분 시 구속 조건 이탈(Drift)을 막는 재정규화/매니폴드 투영 필요 |

> **Modern Robotics 교재의 핵심 철학**: C-space가 본질적으로 비유클리드(Curved)이기 때문에, 이 책은 오일러 각 같은 최소 좌표 대신 **회전행렬 $R \in SO(3)$ (9개 숫자, 6개 구속)** 및 **동차 변환 행렬 $T \in SE(3)$** 같은 암시적 표현을 일관되게 채택한다. (단위 쿼터니언은 4개 숫자로 $SO(3)$를 이중 피복(Double Covering: $q$와 $-q$가 같은 회전)하는 또 다른 무특이점 암시적 표현이다.)

---

### 4.4 형상 구속과 속도 구속: Holonomic vs Pfaffian Nonholonomic

#### (1) 홀로노믹 구속 (Holonomic / Integrable Constraints)
폐쇄 연쇄 로봇은 명시적 최소 좌표를 찾기 어렵지만, 전체 관절 좌표 $\theta = [\theta_1, \dots, \theta_n]^\top \in \mathbb{R}^n$에 **루프 폐합 방정식(Loop-Closure Equations)**을 부과하여 암시적으로 쉽게 표현할 수 있다.

예를 들어 링크 길이가 $L_1, L_2, L_3, L_4$인 평면 4절 링크(Figure 2.10)를 개방 연쇄처럼 펼친 뒤 끝점이 원점에 돌아오고 방향이 수평으로 닫히도록 쓰면 다음 $k=3$개의 방정식을 얻는다.

$$L_1 \cos\theta_1 + L_2 \cos(\theta_1+\theta_2) + L_3 \cos(\theta_1+\theta_2+\theta_3) + L_4 \cos(\theta_1+\theta_2+\theta_3+\theta_4) = 0$$

$$L_1 \sin\theta_1 + L_2 \sin(\theta_1+\theta_2) + L_3 \sin(\theta_1+\theta_2+\theta_3) + L_4 \sin(\theta_1+\theta_2+\theta_3+\theta_4) = 0$$

$$\theta_1 + \theta_2 + \theta_3 + \theta_4 - 2\pi = 0$$

일반적으로 $k$개의 독립 형상 구속은 다음과 같이 표현되며, 이를 **홀로노믹 구속(Holonomic Constraints)**이라 부른다. 이는 $\mathbb{R}^n$ 안에 매입된 $(n-k)$차원 곡면으로 C-space 차원을 직접 축소시킨다.

$$g(\theta) = \begin{bmatrix} g_1(\theta_1, \dots, \theta_n) \\ \vdots \\ g_k(\theta_1, \dots, \theta_n) \end{bmatrix} = 0, \qquad g: \mathbb{R}^n \to \mathbb{R}^k$$

로봇이 궤적 $\theta(t)$를 따라 움직일 때 양변을 시간 $t$로 미분(연쇄 법칙)하면 속도 구속이 유도된다.

$$\frac{d}{dt}g(\theta(t)) = \begin{bmatrix} \frac{\partial g_1}{\partial \theta_1} & \cdots & \frac{\partial g_1}{\partial \theta_n} \\ \vdots & \ddots & \vdots \\ \frac{\partial g_k}{\partial \theta_1} & \cdots & \frac{\partial g_k}{\partial \theta_n} \end{bmatrix} \begin{bmatrix} \dot{\theta}_1 \\ \vdots \\ \dot{\theta}_n \end{bmatrix} = \frac{\partial g}{\partial \theta}(\theta)\,\dot{\theta} = 0$$

이를 일반 행렬 표기로 쓴 $A(\theta)\dot{\theta} = 0$ ($A(\theta) \in \mathbb{R}^{k \times n}$) 형태를 **파피안 구속(Pfaffian Constraints)**이라 한다. 홀로노믹 구속은 $A(\theta) = \frac{\partial g}{\partial \theta}(\theta)$를 만족하는 원시 함수 $g(\theta)$가 존재하므로 **적분 가능한 구속(Integrable Constraints)**이라고도 한다.

#### (2) 논홀로노믹 구속 (Nonholonomic / Nonintegrable Constraints): 구르는 동전 유도
반면, 속도 구속 $A(q)\dot{q} = 0$이 주어졌을 때 $\frac{\partial g}{\partial q} = A(q)$를 만족하는 미분 가능한 함수 $g(q)$가 존재하지 않는 경우가 있다. 이를 **논홀로노믹 구속(Nonholonomic Constraints)**이라 한다.

**대표 예제: 평면 위를 미끄러짐 없이 구르는 동전 (Rolling Coin, Figure 2.11)**
- 반지름 $r$인 동전이 수직으로 서서 평면 위를 구른다.
- 형상 변수: 접점 위치 $(x, y) \in \mathbb{R}^2$, 조향각(방향각) $\phi \in S^1$, 바퀴 자전각 $\theta \in S^1$.
- 따라서 형상 벡터는 $q = [q_1, q_2, q_3, q_4]^\top = [x, y, \phi, \theta]^\top$이며, C-space는 4차원 공간 $\mathbb{R}^2 \times T^2$이다.
- **무미끄럼 구름(Rolling Without Slipping) 조건**: 동전은 조향 방향 $(\cos\phi, \sin\phi)$으로만 전진하며, 전진 속력은 $r\dot{\theta}$이다.

$$\begin{bmatrix} \dot{x} \\ \dot{y} \end{bmatrix} = r\dot{\theta} \begin{bmatrix} \cos\phi \\ \sin\phi \end{bmatrix}$$

이를 $A(q)\dot{q} = 0$ 형태의 Pfaffian 구속으로 정리하면 다음과 같다 ($A(q) \in \mathbb{R}^{2 \times 4}$).

$$\begin{bmatrix} 1 & 0 & 0 & -r\cos q_3 \\ 0 & 1 & 0 & -r\sin q_3 \end{bmatrix} \begin{bmatrix} \dot{q}_1 \\ \dot{q}_2 \\ \dot{q}_3 \\ \dot{q}_4 \end{bmatrix} = 0$$

**적분 불가능성(Nonintegrability)의 엄밀한 모순 증명**:
만약 이 구속이 홀로노믹이라면 첫 번째 행에 대해 $\frac{\partial g_1}{\partial q} = [1,\; 0,\; 0,\; -r\cos q_3]$를 만족하는 $C^2$ 함수 $g_1(q)$가 존재해야 한다.
1. $\frac{\partial g_1}{\partial q_1} = 1 \implies g_1(q) = q_1 + h_1(q_2, q_3, q_4)$
2. $\frac{\partial g_1}{\partial q_2} = 0 \implies g_1$은 $q_2$에 무관
3. $\frac{\partial g_1}{\partial q_3} = 0 \implies g_1$은 $q_3$에 무관!
4. $\frac{\partial g_1}{\partial q_4} = -r\cos q_3 \implies g_1(q) = -rq_4\cos q_3 + h_4(q_1, q_2, q_3)$ (즉, $q_3$에 명시적으로 의존!)

이는 **Clairaut 정리(교차 편미분 대칭성)**로도 즉시 모순이 드러난다.

$$\frac{\partial}{\partial q_4}\left(\frac{\partial g_1}{\partial q_3}\right) = \frac{\partial (0)}{\partial q_4} = 0 \;\neq\; r\sin q_3 = \frac{\partial (-r\cos q_3)}{\partial q_3} = \frac{\partial}{\partial q_3}\left(\frac{\partial g_1}{\partial q_4}\right)$$

*(주의: 단, $A(q)\dot{q}=0$의 적분 가능성을 일반 다중 구속에 대해 완전히 판별할 때는 단순 기울기 존재성뿐 아니라 적분 인자 행렬 $M(q)$를 곱한 $M(q)A(q) = \frac{\partial g}{\partial q}$ 가능성까지 배제해야 하며, 이는 미분기하의 **Frobenius 정리(Lie Bracket 폐쇄성)**로 판정한다 — Ch. 13 확장.)*

- **물리적 의미 (결정적 차이)**:
  - 동전은 2개의 속도 구속 때문에 순간적으로 선택할 수 있는 **허용 속도 공간의 차원은 $4 - 2 = 2$** ($\dot{\phi}, \dot{\theta}$만 독립 제어 가능)로 줄어든다.
  - 그러나 평행 주차(Parallel Parking)처럼 전진·조향·후진을 조합하면 4차원 C-space $\mathbb{R}^2 \times T^2$의 **어느 점 $(x, y, \phi, \theta)$에나 도달 가능**하다! 즉, 논홀로노믹 구속은 허용 속도 차원만 줄일 뿐 **도달 가능한 C-space의 차원(DoF = 4)은 줄이지 않는다.** (Lynch & Park은 항상 C-space 차원을 DoF로 정의한다.)

---

### 4.5 작업 공간(Task Space)과 워크스페이스(Workspace)

두 공간 모두 로봇 전체가 아니라 **말단 장치(End-Effector)**의 형상에 관한 개념이다.

| 개념 | 결정 요인 | 정의 | 대표 예시 |
| :--- | :--- | :--- | :--- |
| **C-space** | 로봇 전체 구조 | 로봇 모든 점의 위치를 지정하는 공간 | 7R 팔: $T^7$ (7 DoF) |
| **Task Space** | **작업(Task)** (로봇과 무관) | 수행하려는 작업이 자연스럽게 기술되는 공간 | 평면 필기: $\mathbb{R}^2$, 일반 강체 조작: $SE(3)$, 레이저 포인팅: $S^2$, 스프레이 도장(Example 2.10): $\mathbb{R}^3 \times S^2$ (노즐 축 자전 무관) |
| **Workspace** | **로봇 구조** (작업과 무관) | 로봇 말단 장치가 도달할 수 있는 형상들의 집합 | SCARA (RRRP, Example 2.9): Task Space $\mathbb{R}^3 \times S^1$, 도달 $(x,y,z)$ 영역이 Workspace |

**핵심 구분 사례 (Figure 2.12)**:
- **서로 다른 C-space → 같은 Workspace**: 링크 길이 3인 평면 2R 로봇($T^2$)과 링크 길이 2인 평면 3R 로봇($T^3$)은 끝점 $(x,y)$ 기준 모두 반지름 6인 원판(Disk)이라는 동일한 Workspace를 갖는다.
- **같은 C-space → 다른 Workspace**: 평면 2R($T^2$)은 평면 원판이 Workspace인 반면, 두 축이 직교하는 구면 2R($T^2$)은 구면 $S^2$가 Workspace이다.
- **잉여 자유도(Redundancy)**: 7R 로봇으로 6 DoF 공간 조작을 할 때, Task Space의 한 점에 대응하는 C-space 해가 무한히 많다(Inverse Kinematics의 다중해). 또한 Task Space의 모든 점이 Workspace에 포함되지는 않는다(칠판 끝부분처럼 닿지 않는 점 존재).

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 평면 4절 링크를 3차원 공간 Grübler 공식($m=6$)에 대입하면 왜 $\text{dof} = -2$가 나오는가?**
> - *생각해볼 점*: 현실의 4절 링크는 분명 3차원 공간에 존재하는 물체인데, $m=6$을 넣었을 때 음수가 나오는 수학적 이유는 무엇인가? 그렇다면 공간에서 $m=6$ 공식이 정확히 $\text{dof} = 1$을 주려면 관절 구성을 어떻게 바꿔야 하는가?
> - *핵심 힌트 및 해설*: 4개의 R 관절 축이 모두 평행($\hat{z}$ 방향)하기 때문에, 첫 3개의 R 관절만으로도 이미 링크 4가 $xy$ 평면을 벗어나지 못하도록($z, \text{roll}, \text{pitch}$ 3개 방향) 완전히 구속된다. 네 번째 R 관절 역시 동일한 3개 평면 외 방향을 또다시 구속하므로 **3개의 중복 구속(Redundant Constraints)**이 발생한다. 따라서 실제 독립 구속 수는 $4 \times 5 - 3 = 17$개이고, $\text{dof} = 6(4-1) - 17 = 1$이 된다. 만약 $m=6$에서 중복 구속 없이 1 DoF 4절 공간 루프를 만들려면, 축이 평행하지 않은 공간 4절 기구(예: RSSR이나 Bennett 메커니즘, 혹은 1R + 1U + 1S + 1C 등 $\sum f_i = 7$인 7-자유도 공간 루프: $6(4-1-4)+7 = 1$)로 구성해야 한다.

> **고민 2. 3차원 회전 공간 $SO(3)$는 정말로 $S^2 \times S^1$과 위상 동형(Homeomorphic)인가?**
> - *생각해볼 점*: Section 2.3.1에서는 점 $B$의 구면 $S^2$와 점 $C$의 원 $S^1$을 순차 선택해 3D 강체 C-space를 $\mathbb{R}^3 \times S^2 \times S^1$로 표기한다. 그런데 구면 위의 모든 점마다 연속적으로 "0도 기준선(접벡터)"을 하나씩 잡을 수 있을까?
> - *핵심 힌트 및 해설*: **아니오!** 유명한 **털난 공 정리(Hairy Ball Theorem)**에 의해 2차원 구면 $S^2$ 위에는 영벡터가 없는 연속 접벡터장을 전역적으로 정의할 수 없다(어딘가에는 소용돌이/특이점이 생김). 따라서 점 $B \in S^2$를 고른 뒤 점 $C$의 각도 $0^\circ$ 기준을 전역적으로 연속하게 정의할 수 없으며, $SO(3)$는 $S^2$ 위의 자명하지 않은 $S^1$-번들(Nontrivial Fiber Bundle)로서 전역 위상은 실사영 공간 $\mathbb{R}P^3 \cong S^3 / \{\pm 1\}$이다($S^2 \times S^1$과는 기본군(Fundamental Group)이 다름: $\pi_1(SO(3)) = \mathbb{Z}_2$ vs $\pi_1(S^2 \times S^1) = \mathbb{Z}$). 이것이 바로 롤-피치-요 각으로 $SO(3)$를 전역 매개화할 때 필연적으로 짐벌 락이 발생하는 위상적 본질이다!

> **고민 3. 왜 구르는 동전은 논홀로노믹인데, 한 직선 위만 앞뒤로 구르는 기차 바퀴는 홀로노믹인가?**
> - *생각해볼 점*: 조향각 $\phi$를 $\phi = 0$으로 고정하면 구르는 동전의 Pfaffian 식 $\dot{x} - r\dot{\theta}\cos\phi = 0,\; \dot{y} - r\dot{\theta}\sin\phi = 0$은 어떻게 변하는가? 적분 가능한가?
> - *핵심 힌트 및 해설*: $\phi \equiv 0$으로 고정하면 $\dot{x} - r\dot{\theta} = 0$과 $\dot{y} = 0$이 된다. 이는 즉시 적분되어 $g_1(x, \theta) = x - r\theta - x_0 = 0$, $g_2(y) = y - y_0 = 0$이라는 **홀로노믹 형상 구속**으로 환원된다! 즉, 조향각 $\phi$가 시간에 따라 변할 수 있고 그것이 비선형 함수 $\cos\phi, \sin\phi$를 통해 $\dot{\theta}$와 결합(비교환적 Lie Bracket 생성)되기 때문에 비로소 논홀로노믹성이 출현한다.

> **고민 4. 위도·경도 좌표로 지구 북극점 근처를 일정한 물리 속도 $v_0$로 지날 때 좌표 속도 $\dot{\lambda}$(경도 변화율)는 어떻게 되는가?**
> - *생각해볼 점*: 단위 구면 $x = \cos\phi\cos\lambda,\; y = \cos\phi\sin\lambda,\; z = \sin\phi$ (위도 $\phi \in [-\frac{\pi}{2}, \frac{\pi}{2}]$, 경도 $\lambda$)에서 유클리드 속력 $\sqrt{\dot{x}^2 + \dot{y}^2 + \dot{z}^2}$를 $\dot{\phi}, \dot{\lambda}$로 표현해보라.
> - *핵심 힌트 및 해설*: 미분하여 제곱합을 구하면 $v^2 = \dot{x}^2 + \dot{y}^2 + \dot{z}^2 = \dot{\phi}^2 + \cos^2\phi\,\dot{\lambda}^2$이다. 따라서 북극점($\phi \to \frac{\pi}{2}$) 근처에서 동서 방향 성분 속력 $v_\text{east} = \cos\phi\,\dot{\lambda}$가 유한한 상수 $v_0$를 유지하려면 $\dot{\lambda} = \frac{v_0}{\cos\phi} \to \infty$로 발산한다! 로봇 자세 제어나 상태추정(EKF)에서 오일러 각을 쓰면 피치각 $\pm 90^\circ$ 근처에서 자코비안 역행렬이 폭발하는 현상과 수학적으로 완전히 동일하다.

> **고민 5. 사람 팔(어깨 3 DoF + 팔꿈치 1 DoF + 손목 3 DoF = 7 DoF)의 손바닥을 책상에 고정한 채 팔꿈치를 돌려보라 (Exercise 2.2).**
> - *생각해볼 점*: 손바닥을 책상에 완전히 고정하는 행위는 몇 개의 독립 구속을 부과하는가? 남은 자유도(Swivel Angle)는 Grübler 공식과 일치하는가?
> - *핵심 힌트 및 해설*: 손바닥(강체)의 3차원 위치와 자세를 지면(책상)에 고정하면 총 **6개의 구속**이 부과된다. 따라서 $7 - 6 = 1$ DoF가 남으며, 실제로 손바닥과 어깨를 고정한 채 팔꿈치만 원호를 그리며 회전(1 DoF 자기운동, Self-Motion)할 수 있다. 이는 7 DoF 여유 자유도 매니퓰레이터(예: Franka Emika Panda, KUKA iiwa)가 말단 자세를 유지하면서 장애물을 회피하거나 관절 한계를 피하는 **영공간 투영(Null-Space Projection)** 제어의 물리적 직관이다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **후속 챕터 연결**:
  - **[Ch. 3 강체 운동](file:///home/robot/projects/edu_ws/notes/books/modern_robotics/ch03_rigid_body_motions.md)**: 본 장에서 도입한 강체 C-space의 암시적 표현을 리 군(Lie Group) $SO(3), SE(3)$와 리 대수(Lie Algebra) $\mathfrak{so}(3), \mathfrak{se}(3)$로 본격 정식화한다.
  - **Ch. 7 폐쇄 연쇄 기구학**: 본 장 Example 2.6에서 맛본 폐쇄 연쇄의 중복 구속과 C-space 특이점(Actuator/Constraint Singularity)을 자코비안 랭크로 엄밀히 분석한다.
  - **Ch. 10 모션 계획 (RRT, PRM)**: 장애물 집합을 C-space로 사상한 자유 형상 공간 $\mathcal{C}_{\text{free}}$ 위에서 경로를 탐색할 때, 토러스 $T^n$이나 $SO(3)$의 위상(주기적 감김, 측지 거리)을 정확히 반영해야 한다.
  - **Ch. 13 바퀴형 모바일 로봇**: 구르는 동전의 Pfaffian 구속을 차동 구동(Differential Drive), 애커만 조향(Car-like), 전방향 바퀴(Omnidirectional)로 확장하고 Lie Bracket으로 제어 가능성(Controllability)을 증명한다.
- **최신 로보틱스 연구 및 논문과의 접점**:
  - **매니폴드 상 상태추정 (FAST-LIO2, Barfoot State Estimation)**: 오일러 각 특이점을 피하기 위해 $SO(3)$ 매니폴드 위에서 암시적 표현과 국소 접공간 오차($\boxplus / \boxminus$)로 상태를 업데이트한다.
  - **전신 제어(WBC) 및 4족/휴머노이드 보행**: 양발이 지면에 닿은 이중 지지기(Double Support)는 본 장에서 정의한 **폐쇄 연쇄(Closed-Chain)**가 되어 발 접촉 구속($J_c \dot{q} = 0$)이 홀로노믹/Pfaffian 구속으로 QP 최적화에 직접 들어간다.
  - **모방학습·Diffusion Policy**: 말단 자세 예측 시 오일러 각 대신 연속적인 6D 회전 표현(회전행렬 첫 두 열)이나 쿼터니언을 쓰는 이유가 바로 본 장의 위상적 연속성과 특이점 회피 원리 때문이다.

## 7. 핵심 정리 체크리스트
- [ ] 비공선 세 점의 거리 보존 구속으로부터 2D(3 DoF), 3D(6 DoF), 일반 $n$D($n(n+1)/2$ DoF) 강체 자유도를 직접 유도할 수 있다.
- [ ] R, P, H, C, U, S 6종 관절의 자유도 $f_i$와 구속 수 $c_i$를 알고, Grübler 공식 $\text{dof} = m(N-1-J) + \sum f_i$를 유도·적용할 수 있다.
- [ ] 평행사변형 링크 등 Grübler 공식이 실제 자유도보다 작은 하한을 주는 이유(중복 구속·특이 형상)를 설명할 수 있다.
- [ ] $S^1, S^2, T^n, \mathbb{R}^n, SO(3)$의 위상 차이와 명시적 매개화(특이점/Atlas) vs 암시적 표현(고차원 매입+구속)의 트레이드오프를 설명할 수 있다.
- [ ] 루프 폐합 방정식 $g(q)=0$의 시간 미분으로 홀로노믹 Pfaffian 구속을 유도하고, 구르는 동전 예제에서 $A(q)\dot{q}=0$이 적분 불가능(Nonholonomic)함을 모순으로 증명할 수 있다.
- [ ] C-space, Task Space, Workspace의 정의 차이를 2R/3R/SCARA/도장 로봇 사례로 구분해 설명할 수 있다.
