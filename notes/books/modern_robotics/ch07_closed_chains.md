---
id: "book-modern-robotics-ch07"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 7"
title: "Ch. 7 폐쇄 연쇄 기구학 (Kinematics of Closed Chains: 병렬 메커니즘 · Stewart-Gough · 특이점)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc"]
platform: ["general", "manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["Closed Chain", "Parallel Mechanism", "Stewart-Gough", "FK", "IK", "Constraint Jacobian", "Singularity", "DoF"]
summary: "폐쇄 루프 제약과 수동 관절을 포함하는 병렬 메커니즘의 기구학을 다루며, 3×RPR 및 6자유도 Stewart-Gough 플랫폼의 역·순기구학, 정역학 기반 자코비안 유도, 일반 병렬 메커니즘의 제약 자코비안, 그리고 3가지 폐쇄 연쇄 특이점을 단계별로 전개합니다."
relations:
  - target: "book-modern-robotics-ch06"
    type: "builds_on"
    label: "개방 → 폐쇄 연쇄 기구학"
---

## 1. 챕터 핵심 요약
> 개방 연쇄(Open Chain) 로봇은 모든 관절이 독립적으로 구동되어 순기구학(FK)은 단순하지만 역기구학(IK)이 어려운 반면, 하나 이상의 폐쇄 루프를 갖는 **폐쇄 연쇄(Closed Chain) · 병렬 메커니즘(Parallel Mechanism)**은 정확히 반대의 **쌍대성(Duality)**을 보입니다. 병렬 메커니즘은 대부분의 관절이 **수동 관절(Passive Joint)**이고 모든 다리(Leg)가 **루프 폐쇄 제약(Loop-Closure Constraint)**을 동시에 만족해야 하므로, 속도·힘 해석에 **제약 자코비안(Constraint Jacobian)**이 핵심 역할을 하며 개방 연쇄에는 없는 **구동기 특이점(Actuator Singularity)**과 **형상 공간 특이점(C-space Singularity)**이 새롭게 등장합니다. 본 챕터는 Stewart-Gough 플랫폼과 일반 병렬 기구학을 통해 다중 접촉(Multi-Contact) 보행 로봇이나 양팔 협조 조작처럼 폐쇄 루프를 형성하는 현대 로보틱스 시스템의 기하학적 토대를 제공합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="폐쇄 연쇄 기구학 쌍대성, 제약 자코비안, 3대 특이점 구조도">
    <defs>
      <marker id="arr-ch7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Left Box: Open vs Closed Duality -->
    <rect x="16" y="18" width="250" height="128" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>
    <text x="141" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">개방 vs 병렬 연쇄 쌍대성</text>
    <line x1="30" y1="52" x2="252" y2="52" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="28" y="73" font-size="11.5" font-weight="700" fill="#1d4ed8">Open Chain (직렬)</text>
    <text x="28" y="90" font-size="11" fill="#334155">• FK: 단순 (PoE 단일 해)</text>
    <text x="28" y="106" font-size="11" fill="#334155">• IK: 난해 (다중 해 / 수치 해법)</text>
    <text x="28" y="126" font-size="11.5" font-weight="700" fill="#059669">Parallel Chain (병렬): IK 단순, FK 난해</text>
    <text x="28" y="140" font-size="10.5" fill="#065f46">  (6-6 Stewart-Gough FK 최대 40실근)</text>

    <!-- Center Top: Loop Closure & Differential Kinematics -->
    <rect x="302" y="18" width="268" height="128" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="436" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">루프 폐쇄 제약 &amp; 미분 기구학</text>
    <line x1="316" y1="52" x2="556" y2="52" stroke="#a7f3d0" stroke-width="1.2"/>
    <text x="436" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#047857">g(q_a, q_p) = 0  ⇒  H_a q̇_a + H_p q̇_p = 0</text>
    <text x="436" y="97" text-anchor="middle" font-size="11.5" fill="#065f46">q̇_p = −H_p⁻¹ H_a q̇_a   (det H_p ≠ 0)</text>
    <text x="436" y="119" text-anchor="middle" font-size="11.5" fill="#065f46">말단 트위스트: V_s = J_a(q) q̇_a</text>
    <text x="436" y="138" text-anchor="middle" font-size="10.8" fill="#047857">Stewart-Gough: ṡ = J_s⁻¹ V_s,  F_s = J_s⁻ᵀ f</text>

    <!-- Right Top: Statics / Power Conservation -->
    <rect x="606" y="18" width="238" height="128" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="725" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">정역학 · 일률 보존 (Statics)</text>
    <line x1="620" y1="52" x2="830" y2="52" stroke="#bfdbfe" stroke-width="1.2"/>
    <text x="725" y="76" text-anchor="middle" font-size="11.5" fill="#1e40af">다리 힘: f_i = n̂_i τ_i (축 방향)</text>
    <text x="725" y="96" text-anchor="middle" font-size="11.5" fill="#1e40af">모멘트: m_i = r_i × f_i = a_i × f_i</text>
    <text x="725" y="118" text-anchor="middle" font-size="11.8" font-weight="700" fill="#1d4ed8">F_sᵀ V_s = τᵀ ṡ  ⇔  F_s = J_s⁻ᵀ τ</text>
    <text x="725" y="138" text-anchor="middle" font-size="10.5" fill="#3b82f6">6축 힘-토크 센서 원리와 직결</text>

    <!-- Arrows Top -->
    <line x1="266" y1="82" x2="302" y2="82" stroke="#334155" stroke-width="1.8" marker-end="url(#arr-ch7)"/>
    <line x1="570" y1="82" x2="606" y2="82" stroke="#334155" stroke-width="1.8" marker-end="url(#arr-ch7)"/>

    <!-- Bottom Banner: 3 Types of Singularities -->
    <rect x="16" y="176" width="828" height="118" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.8"/>
    <text x="430" y="199" text-anchor="middle" font-size="13.5" font-weight="800" fill="#92400e">폐쇄 연쇄의 3대 특이점 분류 (Rank Deficiency of H, H_p, J_a)</text>

    <!-- Box 1 -->
    <rect x="30" y="210" width="254" height="72" rx="8" fill="#ffffff" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="157" y="229" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">1. C-space 특이점 (rank H &lt; p)</text>
    <text x="157" y="248" text-anchor="middle" font-size="10.8" fill="#475569">다양체 분기(Bifurcation) · 자기교차</text>
    <text x="157" y="266" text-anchor="middle" font-size="10.5" fill="#64748b">구동기 배치·말단 위치와 무관 (기구 본질)</text>

    <!-- Box 2 -->
    <rect x="303" y="210" width="254" height="72" rx="8" fill="#ffffff" stroke="#dc2626" stroke-width="1.5"/>
    <text x="430" y="229" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c">2. 구동기 특이점 (rank H_p &lt; p)</text>
    <text x="430" y="248" text-anchor="middle" font-size="10.8" fill="#475569">구동기 고정 시에도 자유 운동 / 제어권 상실</text>
    <text x="430" y="266" text-anchor="middle" font-size="10.5" fill="#64748b">구동기 재배치 또는 잉여 구동으로 해소 가능</text>

    <!-- Box 3 -->
    <rect x="576" y="210" width="254" height="72" rx="8" fill="#ffffff" stroke="#7c3aed" stroke-width="1.5"/>
    <text x="703" y="229" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">3. 말단 특이점 (rank J_a 감소)</text>
    <text x="703" y="248" text-anchor="middle" font-size="10.8" fill="#475569">특정 방향 말단 속도 생성 불가</text>
    <text x="703" y="266" text-anchor="middle" font-size="10.5" fill="#64748b">개방 연쇄 특이점과 동치 (말단 프레임 의존)</text>

    <!-- Vertical Connector -->
    <line x1="436" y1="146" x2="436" y2="176" stroke="#334155" stroke-width="1.8" marker-end="url(#arr-ch7)"/>
  </svg>
  <p class="diagram-caption">그림 1. 폐쇄 연쇄(병렬 메커니즘)의 기구학적 쌍대성, 제약 자코비안 기반 미분 기구학 및 정역학, 그리고 3대 특이점 체계</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 폐쇄 연쇄(병렬 메커니즘)를 쓰는가?
산업용 6축 직렬 매니퓰레이터 같은 **개방 연쇄(Open Chain)**는 작업 공간이 넓고 기구학이 단순하지만, 베이스 관절 모터가 그보다 바깥쪽에 달린 모든 링크와 모터의 무게를 전부 떠받쳐야 합니다. 이로 인해 구조 강성(Stiffness)이 떨어지고, 링크 끝단으로 갈수록 관절 오차가 누적되며, 고속 기동 시 관성 부하가 급격히 커집니다.

반면 고정 플랫폼(Fixed Platform)과 이동 플랫폼(Moving Platform)을 여러 개의 다리(Leg)로 병렬 연결한 **병렬 메커니즘(Parallel Mechanism)**은 다음의 압도적 물리적 장점을 지닙니다.
- **고강성·고정밀도**: 하중이 여러 다리에 분산되며, 특히 각 다리가 축 방향 인장/압축력만 받는 구조(예: Stewart-Gough 플랫폼)에서는 굽힘 모멘트가 발생하지 않아 구조 강성이 극대화됩니다.
- **경량 가동부 · 초고속 동작**: Delta 로봇처럼 무거운 구동기를 전부 고정 베이스에 배치할 수 있어 이동 질량이 극도로 작고 수십 G 수준의 고속 픽앤플레이스(Pick-and-Place)가 가능합니다.
- **센서 응용**: Stewart-Gough 플랫폼의 6개 다리에 로드셀(Load Cell)을 장착하면 이동 플랫폼에 가해지는 6축 외력·모멘트(Wrench)를 역산하는 정밀 **6축 힘-토크 센서(6-Axis Force-Torque Sensor)**로 동작합니다.

### 3.2 개방 연쇄 vs 병렬 폐쇄 연쇄의 근본적 쌍대성 (Duality)
폐쇄 연쇄 해석이 개방 연쇄보다 훨씬 미묘해지는 근본 원인은 두 가지입니다.
1. **일부 관절만 구동된다(Partial Actuation)**: 전체 관절 $q$가 **능동(구동) 관절(Actuated Joints)** $q_a$와 **수동 관절(Passive Joints)** $q_p$로 나뉩니다. (구동 관절 수가 자유도보다 많으면 **잉여 구동(Redundantly Actuated)**이라 하며, 본 챕터는 주로 자유도와 구동 관절 수가 같은 **정확 구동(Exactly Actuated)** 메커니즘을 다룹니다.)
2. **루프 폐쇄 제약(Loop-Closure Constraints)**: 관절 변수들이 독립적으로 움직일 수 없고 비선형 기하학적 제약 방정식을 항상 만족해야 하며, 형상에 따라 제약식의 독립성(랭크) 자체가 변합니다.

| 비교 항목 | 개방 연쇄 (Open / Serial Chain) | 병렬 폐쇄 연쇄 (Parallel Closed Chain) |
| :--- | :--- | :--- |
| **순기구학 (FK)** | **단순 · 유일 해** (PoE 지수곱 직접 대입) | **매우 난해 · 다중 해** (비선형 연립방정식, 6-6 Stewart-Gough 최대 **40개** 실근) |
| **역기구학 (IK)** | **난해 · 다중 해** (기하학적 분해 또는 수치 해법) | **매우 단순 · 해석적 유일 해** (플랫폼 자세 $T_{sb}$가 주어지면 각 다리 길이가 독립 결정) |
| **미분 기구학 핵심 행렬** | 순기구학 자코비안 $J(\theta)$ ($\mathcal{V} = J\dot{\theta}$) | 역기구학 자코비안 $J^{-1}$ 및 제약 자코비안 $H = [H_a \; H_p]$ |
| **특이점의 본질** | 말단 자유도 손실 (운동 불가 방향 발생, 정적 힘 무한 지지) | 자유도 손실(말단)뿐 아니라 **자유도 획득/폭주(구동기 특이점)** 및 **C-space 분기** 발생 |
| **작업 공간 / 강성** | 넓은 작업 공간 / 낮은 강성·오차 누적 | 좁은 작업 공간 / 매우 높은 강성·하중 분산 |

### 3.3 주요 기호 및 공간 정의 요약표
| 기호 | 차원 / 공간 | 물리적 의미 |
| :--- | :--- | :--- |
| $\{s\},\; \{b\}$ | 좌표계 | 고정 플랫폼 기준 프레임 $\{s\}$ 및 이동 플랫폼 바디 프레임 $\{b\}$ |
| $T_{sb} = (R, p)$ | $SE(3)$ 또는 $SE(2)$ | $\{s\}$에서 본 이동 플랫폼 $\{b\}$의 회전 행렬 $R$과 원점 위치 $p$ |
| $a_i$ (또는 $q_i$) | $\mathbb{R}^2$ 또는 $\mathbb{R}^3$ | $\{s\}$ 원점에서 고정 플랫폼의 $i$번째 조인트 $A_i$까지의 상수 위치 벡터 ($\{s\}$ 표현) |
| $b_i$ | $\mathbb{R}^2$ 또는 $\mathbb{R}^3$ | $\{b\}$ 원점에서 이동 플랫폼의 $i$번째 조인트 $B_i$까지의 상수 위치 벡터 ($\{b\}$ 표현) |
| $r_i = p + R b_i$ | $\mathbb{R}^3$ | $\{s\}$에서 표현한 이동 플랫폼 $i$번째 조인트 $B_i$의 현재 위치 |
| $d_i,\; s_i,\; \hat{n}_i$ | $\mathbb{R}^3,\; \mathbb{R}_{>0},\; S^2$ | $i$번째 다리 벡터 $d_i = r_i - a_i$, 다리 길이 $s_i = \Vert d_i \Vert$, 다리 방향 단위 벡터 $\hat{n}_i = d_i / s_i$ |
| $q = (q_a, q_p)$ | $\mathbb{R}^{a+p}$ | 능동(구동) 관절 $q_a \in \mathbb{R}^a$와 수동 관절 $q_p \in \mathbb{R}^p$로 분할된 전체 관절 벡터 |
| $H(q) = [H_a \; H_p]$ | $\mathbb{R}^{p \times (a+p)}$ | 루프 폐쇄 제약의 미분으로 얻어지는 제약 자코비안(Constraint Jacobian) |
| $\mathcal{V}_s,\; \mathcal{F}_s$ | $\mathbb{R}^6$ | $\{s\}$ 표현 공간 트위스트 $(\omega_s, v_s)$ 및 공간 렌치 $(m_s, f_s)$ |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 평면 $3 \times \text{RPR}$ 병렬 메커니즘: 역기구학의 단순성과 순기구학의 6차 다항식
가장 기본적인 3자유도 평면 병렬 메커니즘인 **$3 \times \text{RPR}$ 메커니즘**을 살펴봅니다. 세 개의 다리가 각각 회전(R, 수동)–직동(P, 구동)–회전(R, 수동) 관절로 구성되어 고정 삼각형과 이동 삼각형을 잇습니다. Grübler 공식([[book-modern-robotics-ch02]])을 적용하면 링크 수 $N=8$(지면 1 + 이동 플랫폼 1 + 다리당 링크 2 × 3), 관절 수 $J=9$(모두 1-DoF)이므로 평면 자유도는 $m(N-1-J) + \sum f_i = 3(8-1-9)+9 = 3$입니다.

#### Step 1: 벡터 폐쇄 루프(Vector Loop-Closure) 방정식 수립
고정 프레임 $\{s\}$에서 이동 프레임 $\{b\}$의 원점 위치를 $p = (p_x, p_y)^\top$, 회전각을 $\phi$라 하면 $T_{sb} \in SE(2)$의 회전 행렬은 다음과 같습니다.

$$R_{sb} = \begin{bmatrix} \cos\phi & -\sin\phi \\ \sin\phi & \cos\phi \end{bmatrix}$$

$i \in \{1, 2, 3\}$번째 다리에서 고정 조인트 $A_i$부터 이동 조인트 $B_i$로 향하는 벡터 $d_i$는 기하학적으로 $d_i = p + b_i - a_i$입니다. 여기서 $b_i = (b_{ix}, b_{iy})^\top$는 $\{b\}$ 프레임 기준 상수이므로, 모든 항을 $\{s\}$ 좌표계로 통일하기 위해 $R_{sb}$를 곱합니다.

$$\begin{bmatrix} d_{ix} \\ d_{iy} \end{bmatrix} = \begin{bmatrix} p_x \\ p_y \end{bmatrix} + R_{sb} \begin{bmatrix} b_{ix} \\ b_{iy} \end{bmatrix} - \begin{bmatrix} a_{ix} \\ a_{iy} \end{bmatrix}, \quad i = 1, 2, 3$$

#### Step 2: 역기구학(IK) 유도 — 닫힌 형태(Closed-Form)의 즉각적 해
각 직동 관절의 길이 $s_i$는 벡터 $d_i$의 유클리드 노름이므로 $s_i^2 = d_{ix}^2 + d_{iy}^2$를 전개하면 다음을 얻습니다.

$$s_i^2 = (p_x + b_{ix}\cos\phi - b_{iy}\sin\phi - a_{ix})^2 + (p_y + b_{ix}\sin\phi + b_{iy}\cos\phi - a_{iy})^2, \quad i=1,2,3$$

- **역기구학(IK)**: $(p_x, p_y, \phi)$가 주어지면 우변에 대입해 양의 제곱근 $s_i = \sqrt{d_{ix}^2 + d_{iy}^2} > 0$를 즉시 유일하게 계산합니다.
- **순기구학(FK)의 난이도와 최대 6개 해**: 반대로 $(s_1, s_2, s_3)$가 주어졌을 때 미지수 $(p_x, p_y, \phi)$를 푸는 문제는 비선형 연립방정식입니다.
  1. $s_2^2 - s_1^2$과 $s_3^2 - s_1^2$을 계산하면 이차항 $p_x^2 + p_y^2$이 정확히 소거되어, $(p_x, p_y)$가 $\cos\phi, \sin\phi$의 선형 함수로 표현됩니다.
  2. 이 선형식을 다시 $s_1^2$ 방정식에 대입하고 **탄젠트 반각 치환(Tangent Half-Angle Substitution)**을 적용합니다.

$$t = \tan\frac{\phi}{2}, \qquad \sin\phi = \frac{2t}{1+t^2}, \qquad \cos\phi = \frac{1-t^2}{1+t^2}$$

  3. 분모 $(1+t^2)$를 정리하면 최종적으로 변수 $t$에 대한 **단일 6차 다항식(6th-order polynomial)**으로 귀결됩니다. 따라서 $3 \times \text{RPR}$ 메커니즘의 순기구학은 **최대 6개의 실수 해(Assembly Modes)**를 가질 수 있습니다(수학적 실근이 물리적 관절 한계나 링크 간섭 없이 조립 가능한지는 별도 검증 필요).

- **극한·특이 형상 직관**: 세 다리가 모두 동일하고 가능한 가장 짧은 길이로 대칭 수축한 형상에서 다리를 동시에 늘리면, 플랫폼은 시계 방향 또는 반시계 방향 어느 쪽으로도 회전할 수 있고(혹은 기구가 압궤됨) 예측이 불가능합니다. 이는 동일한 다리 길이 $s_1=s_2=s_3$에 대해 대칭인 두 FK 해가 만나는 **특이점**입니다.

---

### 4.2 6-DoF Stewart-Gough 플랫폼 ($6 \times \text{SPS}$): 역기구학 및 미분 기구학·정역학

**Stewart-Gough 플랫폼**은 $3 \times \text{RPR}$의 3차원 공간 확장으로, 고정 베이스와 이동 플랫폼을 6개의 구면(S, 수동)–직동(P, 구동)–구면(S, 수동) 다리로 연결한 6-DoF 공간 병렬 로봇입니다. (실제로는 각 SPS 다리가 자신의 축을 중심으로 자유롭게 자전하는 1개의 국소 내부 자유도를 가지므로 전체 자유도는 6 + 6 = 12이지만, 이동 플랫폼의 강체 운동 자유도는 정확히 6입니다. 제작 시에는 하단 S를 2-DoF 유니버설 조인트 U로 바꾼 $6 \times \text{UPS}$로 자전을 막습니다.)

#### Step 1: 정확한 역기구학 (Exact IK) 및 순기구학 (40 실근 문제)
교재(Lynch & Park, Sec. 7.1.2)의 표기 규약을 따릅니다(고정 베이스 조인트 $A_i$의 $\{s\}$ 좌표가 $a_i \in \mathbb{R}^3$, 이동 플랫폼 조인트 $B_i$의 $\{b\}$ 좌표가 $b_i \in \mathbb{R}^3$입니다. 일부 문헌에서는 $a_i$와 $b_i$의 역할을 반대로 표기하기도 하므로 좌표계 귀속을 반드시 먼저 확인해야 합니다).

이동 플랫폼의 자세 $T_{sb} = (R, p) \in SE(3)$가 주어지면, 이동 조인트 $B_i$의 $\{s\}$ 좌표계 위치는 $r_i = p + R b_i$이며 다리 벡터 $d_i \in \mathbb{R}^3$는 다음과 같습니다.

$$d_i = r_i - a_i = p + R b_i - a_i, \quad i = 1, \dots, 6$$

따라서 각 다리의 길이 $s_i$는 다음 닫힌 형태로 즉시 계산됩니다.

$$s_i = \Vert p + R b_i - a_i \Vert, \qquad s_i^2 = d_i^\top d_i = (p + R b_i - a_i)^\top (p + R b_i - a_i)$$

- **순기구학(FK)의 복잡성**: 반대로 6개의 다리 길이 $s = (s_1, \dots, s_6)^\top$로부터 $(p, R)$을 구하려면 6개의 거리 제약식 $s_i^2 = d_i^\top d_i$과 회전 행렬의 직교성 제약 $R^\top R = I$ (독립 식 6개, $\det R = +1$)을 합쳐 **미지수 12개($p \in \mathbb{R}^3, R \in \mathbb{R}^{3\times 3}$)에 대한 12개의 비선형 대수 방정식**을 풀어야 합니다. 1990년대 대수기하학의 유명 난제였던 일반 6-6 Stewart-Gough 플랫폼의 최대 실근 개수는 Raghavan & Roth(1993)에 의해 **최대 40개**임이 증명되었으며, Husty(1996)가 이를 40차 일변수 다항식으로 환원하는 알고리즘을 제시했습니다.

#### Step 2: 미분 기구학 유도 방법 A — 다리 길이의 직접 시간 미분
역기구학 관계식 $s_i^2 = d_i^\top d_i$의 양변을 시간 $t$에 대해 미분하여 **역기구학 자코비안** $J_s^{-1}$을 직접 유도합니다.

1. 좌우변을 미분하면 $2 s_i \dot{s}_i = 2 d_i^\top \dot{d}_i$입니다. 양변을 $2s_i$로 나누고 다리 방향 단위 벡터 $\hat{n}_i = d_i / s_i$를 도입하면, 다리 신장 속도는 이동 조인트 속도의 다리 축 방향 정사영이 됩니다.

$$\dot{s}_i = \hat{n}_i^\top \dot{d}_i$$

2. 상수 벡터 $a_i, b_i$의 시간 미분은 $0$이고, 공간 각속도 정의 $\dot{R} = [\omega_s] R$([[book-modern-robotics-ch03]])을 사용하면 $\dot{d}_i$는 다음과 같습니다.

$$\dot{d}_i = \dot{p} + \dot{R} b_i = \dot{p} + [\omega_s] R b_i$$

따라서 다리 속도 공식의 첫 번째 핵심 형태를 얻습니다.

$$\dot{s}_i = \hat{n}_i^\top \left( \dot{p} + [\omega_s] R b_i \right)$$

3. 이제 이를 이동 플랫폼의 **공간 트위스트(Spatial Twist)** $\mathcal{V}_s = (\omega_s, v_s)^\top$로 깔끔하게 표현합니다. Ch. 3의 정의 $\dot{T}_{sb} T_{sb}^{-1} = [\mathcal{V}_s]$에서 선속도 성분은 $v_s = \dot{p} - [\omega_s] p$이므로 $\dot{p} = v_s + [\omega_s] p$를 대입합니다.

$$\dot{d}_i = v_s + [\omega_s] p + [\omega_s] R b_i = v_s + [\omega_s](p + R b_i) = v_s + \omega_s \times r_i$$

4. 이를 $\dot{s}_i = \hat{n}_i^\top \dot{d}_i$에 대입하고 스칼라 삼중곱 항등식 $\hat{n}_i \cdot (\omega_s \times r_i) = (r_i \times \hat{n}_i) \cdot \omega_s$를 적용합니다.

$$\dot{s}_i = \hat{n}_i^\top v_s + (r_i \times \hat{n}_i)^\top \omega_s$$

5. 여기서 결정적인 기하학적 단순화가 일어납니다! $r_i = a_i + s_i \hat{n}_i$이고 자기 자신과의 외적 $\hat{n}_i \times \hat{n}_i = 0$이므로, 이동 조인트 위치 $r_i$를 상수인 베이스 조인트 위치 $a_i$로 대체할 수 있습니다.

$$r_i \times \hat{n}_i = (a_i + s_i \hat{n}_i) \times \hat{n}_i = a_i \times \hat{n}_i = -\hat{n}_i \times a_i$$

6. 따라서 $i = 1, \dots, 6$을 행으로 쌓으면 공간 트위스트에서 다리 속도로 가는 **역기구학 자코비안 $J_s^{-1}$**이 단번에 닫힌 형태로 도출됩니다!

$$\dot{s} = J_s^{-1} \mathcal{V}_s, \qquad J_s^{-1} = \begin{bmatrix} (a_1 \times \hat{n}_1)^\top & \hat{n}_1^\top \\ \vdots & \vdots \\ (a_6 \times \hat{n}_6)^\top & \hat{n}_6^\top \end{bmatrix} \in \mathbb{R}^{6 \times 6}$$

#### Step 3: 미분 기구학 유도 방법 B — 정역학 및 일률 보존 (Lynch & Park Sec. 7.2.1)
Lynch & Park는 미분 대신 **정역학(Statics)**과 **일률 보존(Conservation of Power)**을 이용해 위와 정확히 동일한 $J_s^{-1}$을 놀라울 만큼 우아하게 유도합니다.

1. 각 다리의 양 끝이 수동 구면 조인트(S)이므로 다리는 모멘트를 전달하지 못하고 오직 다리 축 $\hat{n}_i$ 방향의 순수 선형 힘만 전달합니다. $i$번째 직동 구동기가 가하는 힘의 크기를 $f_i$ (교재 표기 $\tau_i$)라 하면, 이동 플랫폼에 작용하는 힘 벡터는 $f_{\text{vec}, i} = \hat{n}_i f_i$입니다.
2. 이 힘이 $\{s\}$ 원점에 대해 만드는 모멘트 $m_i$는 작용점 $r_i$를 쓰든, 같은 작용선(Line of Action) 위의 고정 베이스 조인트 $q_i = a_i$를 쓰든 동일합니다.

$$m_i = r_i \times (\hat{n}_i f_i) = (a_i + s_i \hat{n}_i) \times (\hat{n}_i f_i) = (a_i \times \hat{n}_i) f_i = (-\hat{n}_i \times a_i) f_i$$

3. 6개 다리가 이동 플랫폼에 가하는 합 공간 렌치 $\mathcal{F}_s = (m_s, f_s)^\top$는 각 다리의 단위 스크류 렌치(Plücker Line Coordinates)의 선형 결합입니다.

$$\mathcal{F}_s = \sum_{i=1}^{6} \begin{bmatrix} a_i \times \hat{n}_i \\ \hat{n}_i \end{bmatrix} f_i = \underbrace{\begin{bmatrix} a_1 \times \hat{n}_1 & \cdots & a_6 \times \hat{n}_6 \\ \hat{n}_1 & \cdots & \hat{n}_6 \end{bmatrix}}_{J_s^{-\top}} f$$

여기서 $f = [f_1, \dots, f_6]^\top \in \mathbb{R}^6$는 각 다리 구동기의 힘 벡터입니다.
4. 이제 마찰 없는 이상적 기구의 **일률 보존(가상일의 원리)**을 적용합니다. 구동기들이 한 일률 $f^\top \dot{s}$는 이동 플랫폼의 공간 렌치가 한 일률 $\mathcal{F}_s^\top \mathcal{V}_s$와 같아야 합니다.

$$f^\top \dot{s} = \mathcal{F}_s^\top \mathcal{V}_s = \left( J_s^{-\top} f \right)^\top \mathcal{V}_s = f^\top \left( J_s^{-1} \mathcal{V}_s \right)$$

임의의 구동력 $f \in \mathbb{R}^6$에 대해 성립해야 하므로 다음 두 쌍대 관계가 동시에 확립됩니다.

$$\dot{s} = J_s^{-1} \mathcal{V}_s \quad \Longleftrightarrow \quad \mathcal{F}_s = J_s^{-\top} f \quad \left(\text{즉, } f = J_s^\top \mathcal{F}_s\right)$$

- **물리적·기하학적 의미**: $J_s^{-\top}$의 각 열 $\begin{bmatrix} a_i \times \hat{n}_i \\ \hat{n}_i \end{bmatrix}$은 피치 $h=0$인 순수 힘 스크류(Plücker 직선 좌표)입니다. 만약 6개 다리의 작용선이 공간에서 선형 종속이 되면(예: 모든 다리가 한 평면에 있거나 한 점을 통과하거나 동일한 선형 복합체에 속함) $\det(J_s^{-1}) = 0$이 되어, **6개의 다리 힘으로 지탱할 수 없는 외력 방향**이 생기고 동시에 **다리를 고정($\dot{s}=0$)해도 플랫폼이 순간적으로 헛도는 구동기 특이점**에 빠집니다!

---

### 4.3 일반 병렬 메커니즘의 루프 폐쇄 제약과 제약 자코비안

Stewart-Gough 플랫폼처럼 다리가 직선 SPS가 아니라 임의의 개방 연쇄로 이루어진 **일반 병렬 메커니즘**에서는 정역학만으로 자코비안을 바로 뽑기 어렵습니다. 이때는 **루프 폐쇄 제약 방정식**을 미분하여 수동 관절 속도를 소거하는 체계적 절차를 사용합니다.

#### Step 1: 다중 다리(Multi-Leg) 루프 폐쇄 제약식
고정 플랫폼과 이동 플랫폼을 $k$개의 개방 연쇄 다리(예: 교재 Fig. 7.4의 3개 다리, 각 관절 벡터 $\theta \in \mathbb{R}^m, \phi \in \mathbb{R}^n, \psi \in \mathbb{R}^p$)로 연결했다고 합시다. 각 다리의 순기구학을 PoE 공식([[book-modern-robotics-ch04]])으로 쓰면 다음과 같습니다.

$$T_1(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_m]\theta_m} M_1, \quad T_2(\phi) = e^{[\mathcal{P}_1]\phi_1}\cdots e^{[\mathcal{P}_n]\phi_n} M_2, \quad T_3(\psi) = e^{[\mathcal{Q}_1]\psi_1}\cdots e^{[\mathcal{Q}_p]\psi_p} M_3$$

모든 다리의 끝단이 동일한 이동 플랫폼 $T_{sb}$에 부착되어 있으므로 루프 폐쇄 조건은 $T_{sb} = T_1(\theta) = T_2(\phi) = T_3(\psi)$이며, $T_{sb}$를 소거하면 두 개의 $SE(3)$ 등식 제약을 얻습니다.

$$T_1(\theta) = T_2(\phi), \qquad T_2(\phi) = T_3(\psi)$$

$SE(3)$ 등식 하나당 독립 스칼라 제약은 6개(회전 3 + 위치 3)이므로, 총 독립 제약 수는 $12$개이고 기구의 자유도는 $d = m + n + p - 12$입니다(교재 예시 $m=n=p=5 \implies d = 3$).

#### Step 2: 트위스트 등식과 일반 미분 제약식 $H_a \dot{q}_a + H_p \dot{q}_p = 0$
제약 $T_1(\theta) = T_2(\phi) = T_3(\psi)$가 모든 시각에 성립하므로 양변을 시간 미분하여 공간 트위스트 항등식으로 바꿉니다.

$$\dot{T}_1 T_1^{-1} = \dot{T}_2 T_2^{-1}, \qquad \dot{T}_2 T_2^{-1} = \dot{T}_3 T_3^{-1}$$

각 다리의 개방 연쇄 공간 자코비안 $J_1(\theta), J_2(\phi), J_3(\psi)$를 이용하면 $\mathcal{V}_s = J_1\dot{\theta} = J_2\dot{\phi} = J_3\dot{\psi}$이므로 다음 선형 동차 연립방정식을 얻습니다.

$$\begin{bmatrix} J_1(\theta) & -J_2(\phi) & 0 \\ 0 & -J_2(\phi) & J_3(\psi) \end{bmatrix} \begin{bmatrix} \dot{\theta} \\ \dot{\phi} \\ \dot{\psi} \end{bmatrix} = 0$$

보다 일반적으로, 임의의 폐쇄 연쇄에서 독립 루프 폐쇄 제약이 $g(\theta_a, \theta_p) = 0$ (여기서 $g: \mathbb{R}^{a+p} \to \mathbb{R}^p$, 능동 관절 $q_a = \theta_a \in \mathbb{R}^a$, 수동 관절 $q_p = \theta_p \in \mathbb{R}^p$)로 주어질 때, 연쇄 법칙(Chain Rule)으로 시간 미분하면 다음과 같은 **제약 자코비안(Constraint Jacobian)** 형태를 얻습니다.

$$\frac{\partial g}{\partial \theta_a} \dot{\theta}_a + \frac{\partial g}{\partial \theta_p} \dot{\theta}_p = 0 \quad \Longleftrightarrow \quad H(q)\dot{q} = \begin{bmatrix} H_a(q) & H_p(q) \end{bmatrix} \begin{bmatrix} \dot{q}_a \\ \dot{q}_p \end{bmatrix} = 0$$

- **차원 확인**: 전체 관절 $q \in \mathbb{R}^{a+p}$, 독립 제약 수 $=$ 수동 관절 수 $= p$ (정확 구동 $a = d$ 가정), 따라서 $H_a \in \mathbb{R}^{p \times a}$, $H_p \in \mathbb{R}^{p \times p}$ (정방 행렬!), $H \in \mathbb{R}^{p \times (a+p)}$.

#### Step 3: 수동 관절 속도 소거 및 능동 순기구학 자코비안 $J_a(q)$ 구성
정방 행렬 $H_p(q) \in \mathbb{R}^{p \times p}$가 가역($\det H_p \neq 0$)이라면, 수동 관절 속도는 능동 관절 속도로 유일하게 결정됩니다.

$$\dot{q}_p = -H_p^{-1}(q) H_a(q) \dot{q}_a$$

이제 3-다리 예시($q_a = (\theta_1, \phi_1, \psi_1)^\top$, $q_p \in \mathbb{R}^{12}$)에서 다리 1의 수동 관절들 $\dot{\theta}_2, \dots, \dot{\theta}_5$에 해당하는 행을 $-H_p^{-1} H_a$에서 추출하여 $\dot{\theta}_k = g_k^\top(q) \dot{q}_a$ ($k=2,\dots,5$)라 쓰고, $e_1^\top = [1, 0, 0]$을 사용하면 다리 1의 순기구학 식 $\mathcal{V}_s = J_1(\theta)\dot{\theta}$에 대입해 최종 **능동 순기구학 자코비안 $J_a(q) \in \mathbb{R}^{6 \times 3}$**을 얻습니다.

$$\mathcal{V}_s = J_1(\theta) \begin{bmatrix} e_1^\top \\ g_2^\top(q) \\ g_3^\top(q) \\ g_4^\top(q) \\ g_5^\top(q) \end{bmatrix} \dot{q}_a = J_a(q) \dot{q}_a$$

다리 2나 다리 3의 자코비안을 사용해 조립해도 수학적으로 완전히 동일한 $J_a(q)$가 산출됩니다.

---

### 4.4 폐쇄 연쇄의 3가지 특이점 (Three Types of Closed-Chain Singularities)

개방 연쇄에서는 $J(\theta)$의 랭크 감소만 확인하면 모든 특이점이 포착됩니다. 그러나 폐쇄 연쇄에서는 제약식 $H(q)\dot{q} = [H_a \; H_p][\dot{q}_a^\top \; \dot{q}_p^\top]^\top = 0$과 말단 매핑 $J_a(q)$가 계층적으로 얽혀 있어 **세 가지 서로 다른 물리적 특이점**이 존재합니다(Park & Kim, 1999 분류 체계).

#### 1) 형상 공간 특이점 (Configuration-Space Singularity)
- **수학적 조건**: 전체 제약 자코비안의 랭크가 떨어지는 형상입니다.

$$\text{rank}\, H(q) = \text{rank}\, \begin{bmatrix} H_a(q) & H_p(q) \end{bmatrix} < p$$

(예: 평면 5절 링크의 루프 제약 $f(\theta_1,\dots,\theta_4) = 0 \in \mathbb{R}^2$에서 $\text{rank}\,\frac{\partial f}{\partial \theta}(\theta) < 2$인 형상, 즉 모든 링크가 일직선으로 펼쳐지거나 접혀서 정렬된 상태.)
- **기하학적·물리적 의미**: 형상 공간 다양체(C-space Manifold) 자체가 매끄러운 다양체(Smooth Manifold) 조건을 깨고 **자기 교차(Self-Intersection)**하거나 **분기점(Bifurcation Point)**을 형성합니다. 평면 4절 링크($L_1=L_2=4, L_3=L_4=2$)의 1차원 C-space 곡선에서 분기점에 도달하면, 기구는 여러 갈래의 브랜치 중 어느 쪽으로도 갈 수 있게 되어 운동 경로가 비결정적이 됩니다.
- **불변성(Invariance)**: 어느 관절에 모터를 달았는지(구동기 선택)나 말단 프레임을 어디에 붙였는지와 **완전히 무관**하며, 오직 링크 길이와 연결 토폴로지 자체의 내재적 성질입니다.
- **포함 관계**: $\text{rank}\,[H_a \; H_p] < p$이면 그 부분행렬인 $H_p$ 역시 반드시 $\text{rank}\,H_p < p$가 됩니다. 즉, **형상 공간 특이점은 가능한 모든 구동기 배치 조합에 대한 구동기 특이점들의 교집합**입니다.

#### 2) 구동기 특이점 (Actuator Singularity)
- **수학적 조건**: 수동 관절에 대한 제약 자코비안 정방 행렬 $H_p(q) \in \mathbb{R}^{p \times p}$가 특이(Singular)가 되는 형상입니다.

$$\text{rank}\, H_p(q) < p \quad (\Longleftrightarrow \det H_p(q) = 0)$$

- **물리적 의미 (제어권 상실 & 비구속 운동)**:
  - 정상 형상에서는 모든 구동 관절을 고정($\dot{q}_a = 0$)하면 $H_p \dot{q}_p = 0$의 해가 $\dot{q}_p = 0$뿐이므로 기구가 완전히 **단단한 강체 구조물(Rigid Structure)**이 됩니다.
  - 그러나 $\text{rank}\, H_p < p$이면 $\ker(H_p) \neq \{0\}$이므로, **모든 구동기에 브레이크를 걸어 잠가도($\dot{q}_a = 0$) 영이 아닌 수동 관절 속도 $\dot{q}_p \in \ker(H_p)$가 순간적으로 허용**됩니다! 즉, 구동기가 기구를 제어하거나 외력을 버틸 힘(Control Authority)을 잃습니다.
- **비퇴화(Nondegenerate) vs 퇴화(Degenerate) 구동기 특이점** (평면 5절 링크, 지면 인접 두 관절 구동 예시):
  - **비퇴화 구동기 특이점**: 가운데 두 수동 링크가 일직선으로 펴진 형상. 두 구동 관절을 바깥으로 돌리면 기구가 찢어지려 하고, 안쪽으로 돌리면 링크가 압궤되거나 중앙 관절이 위/아래 중 예측 불가능한 방향으로 좌굴(Buckling)합니다. 즉, 구동 관절들을 독립적으로 움직일 수 없습니다.
  - **퇴화 구동기 특이점**: 두 구동 링크가 서로 겹쳐 중앙 링크들이 한 점으로 접힌 형상. 구동 관절을 완전히 잠가도 내부 수동 링크들이 유한하게 빙글빙글 자유 회전합니다(유한 자기운동, Finite Self-Motion). 비퇴화와 퇴화의 엄밀한 구분에는 제약 함수의 2차 도함수(Hessian, Morse 이론) 정보가 필요합니다.
- **해소 방법**: 구동기 특이점은 **어느 관절을 구동하느냐에 의존**합니다. 따라서 모터를 다른 수동 관절로 재배치하거나, 추가 구동기를 다는 **잉여 구동(Redundant Actuation)**을 도입하면 $H_p$의 행/열 구조가 바뀌어 해당 특이점을 제거할 수 있습니다.

#### 3) 말단 장치 특이점 (End-Effector Singularity)
- **수학적 조건**: 구동기 특이점이 아닌 형상($\det H_p \neq 0$)에서 임의의 유효한 구동 관절 집합 $q_a$에 대해 순기구학 $T_{sb} = f(q_a)$의 자코비안 $J_a(q)$가 랭크를 잃는 형상입니다.

$$\text{rank}\, J_a(q) < \min(6, a) \quad (\text{평면 위치 태스크의 경우 } < 2)$$

- **물리적 의미**: 개방 연쇄의 기구학적 특이점([[book-modern-robotics-ch05]])과 완전히 동일한 현상입니다. 예컨대 평면 5절 링크에서 오른쪽 다리와 말단 오프셋 링크가 일직선으로 정렬되면, 말단은 그 직선 방향의 속도 성분을 절대 만들어낼 수 없습니다.
- **의존성**: 구동기 위치 선택과는 **무관**하지만, **말단 프레임 $\{b\}$를 링크 위 어디에 부착하느냐**에 직접 의존합니다.

| 특이점 유형 | 수학적 판별식 | 구동기 배치 의존 | 말단 프레임 의존 | 물리적 현상 |
| :--- | :--- | :---: | :---: | :--- |
| **C-space 특이점** | $\text{rank}\, H(q) < p$ | 아니오 | 아니오 | C-space 다양체 분기 / 자기교차 (기구 본질) |
| **구동기 특이점** | $\text{rank}\, H_p(q) < p$ | **예** | 아니오 | 구동기 잠금 시에도 순간 자유 운동 / 좌굴 / 제어권 상실 |
| **말단 특이점** | $\text{rank}\, J_a(q)$ 감소 | 아니오 | **예** | 특정 방향의 말단 트위스트(자유도) 생성 불가 |

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. Stewart-Gough 플랫폼의 정역학 모멘트 식에서 왜 이동 조인트 위치 $r_i$를 고정 베이스 조인트 위치 $a_i$로 바꿔도 수식이 정확히 같은가?**
> - *생각해볼 점*: 실제 힘이 이동 플랫폼에 작용하는 물리적 지점은 분명히 움직이는 상단 구면 조인트 $r_i = p + R b_i$입니다. 그런데 왜 $m_i = r_i \times f_i$ 대신 상수 벡터 $a_i$를 쓴 $m_i = a_i \times f_i$가 성립하며, 이 성질이 깨지는 기계적 조건은 무엇일까요?
> - *핵심 힌트 및 해설*: 다리 벡터 $d_i = r_i - a_i = s_i \hat{n}_i$는 힘 벡터 $f_i = \hat{n}_i \tau_i$와 정확히 평행합니다. 따라서 $r_i \times f_i = (a_i + s_i \hat{n}_i) \times (\hat{n}_i \tau_i) = a_i \times (\hat{n}_i \tau_i) + s_i \tau_i (\hat{n}_i \times \hat{n}_i) = a_i \times f_i$가 항등적으로 성립합니다(강체에 작용하는 순수 힘은 **작용선(Line of Action) 위의 어느 점**으로 옮겨도 렌치가 불변인 스크류 이론의 기본 성질!). 만약 구면 조인트에 큰 마찰이 있거나 구면 조인트 대신 모멘트를 전달하는 고정 접합(Weld)으로 바뀌면, 다리에 횡방향 전단력과 굽힘 모멘트가 발생해 $f_i \nparallel d_i$가 되므로 이 단순화는 즉시 깨집니다.

> **고민 2. Stewart-Gough 플랫폼의 $J_s^{-1}$가 특이($\det J_s^{-1} = 0$)가 될 때, 이는 3대 특이점 중 어디에 해당하는가?**
> - *생각해볼 점*: 개방 연쇄에서 $\det J = 0$이면 말단이 특정 방향으로 움직이지 못합니다(자유도 손실). 반면 Stewart-Gough 플랫폼에서 $\dot{s} = J_s^{-1} \mathcal{V}_s$의 행렬 $J_s^{-1}$가 랭크를 잃으면, $\dot{s} = 0$일 때 어떤 $\mathcal{V}_s$가 존재하게 되나요?
> - *핵심 힌트 및 해설*: $J_s^{-1}$가 특이이면 $\ker(J_s^{-1}) \neq \{0\}$이므로, 모든 직동 구동기를 잠가 다리 길이를 고정($\dot{s} = 0$)했는데도 $J_s^{-1}\mathcal{V}_s = 0$을 만족하는 **영이 아닌 플랫폼 트위스트 $\mathcal{V}_s \neq 0$**가 존재합니다! 반대로 정역학 $\mathcal{F}_s = J_s^{-\top} f$의 관점에서는 $\mathcal{F}_s$가 $J_s^{-\top}$의 열공간(Column Space) 밖에 놓이는 외력 방향(예: $\mathcal{V}_s$ 방향)을 구동기 힘 $f$로 전혀 지탱하지 못해 플랫폼이 무너집니다. 즉, $\det J_s^{-1} = 0$은 개방 연쇄와 정확히 **쌍대(Dual)**인 **구동기 특이점(Actuator Singularity)**입니다! (예: 정육각형 상·하판이 정확히 $60^\circ$ 비틀린 Hunt 특이 형상에서 모든 다리가 수직축 모멘트를 전혀 못 버티며 플랫폼이 헛돕니다.)

> **고민 3. 왜 6축 힘-토크 센서로 Stewart-Gough 구조를 쓰면 $J_s^{-\top}$의 조건수(Condition Number)가 센서 정밀도를 결정하는가?**
> - *생각해볼 점*: 6개 다리의 로드셀이 측정한 힘 벡터 $f \in \mathbb{R}^6$에 센서 노이즈 $\delta f$가 섞여 있을 때, 추정된 외력 렌치 $\mathcal{F}_s = J_s^{-\top} f$의 오차는 어떻게 증폭되나요?
> - *핵심 힌트 및 해설*: $\delta \mathcal{F}_s = J_s^{-\top} \delta f$이고 역으로 특정 외력에 대한 로드셀 신호 감도는 $f = J_s^\top \mathcal{F}_s$입니다. 만약 플랫폼이 구동기 특이점 근처에 있어 $J_s^{-\top}$의 최소 특이값 $\sigma_{\min}$이 매우 작으면, $\sigma_{\min}$ 방향의 외력이 작용해도 로드셀이 거의 감지하지 못하거나(또는 반대로 작은 외력에도 다리에 막대한 내부 하중이 걸려 로드셀이 포화됨) 오차가 크게 왜곡됩니다. 따라서 힘-토크 센서 설계에서는 6개 다리의 배치 각도($a_i, b_i$)를 조정해 $J_s^{-\top}$가 등방적(Isotropic, 조건수 $\kappa \approx 1$)이 되도록 최적화합니다.

> **고민 4. 일반 병렬 메커니즘에서 "구동기 특이점"을 피하기 위해 모터를 하나 더 다는 잉여 구동(Redundant Actuation)은 제약 방정식을 어떻게 바꾸는가?**
> - *생각해볼 점*: 자유도가 $d$인 기구에 구동 관절을 $a = d + 1$개 두고 수동 관절을 $p - 1$개로 줄이면, 행렬 $H_p(q)$의 차원은 어떻게 변하며 $\dot{q}_p$의 가해 조건은 어떻게 달라질까요?
> - *핵심 힌트 및 해설*: 독립 제약 식 수는 여전히 $r = n - d$개이지만, 수동 관절 수가 $p' = r - 1$로 줄어들어 $H_p \in \mathbb{R}^{r \times (r-1)}$는 세로로 긴 **과결정(Tall) 행렬**이 됩니다! 이제 수동 관절을 잠금($\dot{q}_a = 0$) 상태에서 고정하려면 $H_p$가 정방 가역일 필요 없이 **열 풀랭크(Full Column Rank, $\text{rank}\, H_p = r - 1$)**만 만족하면 됩니다. 즉, 여러 개의 $(r-1)\times(r-1)$ 부분행렬식 중 단 하나만 0이 아니어도 특이점이 회피되므로 구동기 특이점 영역이 극적으로 줄어듭니다(단, 대가로 $H_a \dot{q}_a$가 $\text{col}(H_p)$ 안에 놓이도록 구동기들을 협조 제어하지 않으면 내부 응력(Internal Force/Preload)이 발생하며, 이는 백래시 제거에 역으로 활용되기도 합니다).

> **고민 5. 평면 4절 링크에서 $L_1 = L_2 = 4, L_3 = L_4 = 2$일 때 C-space 특이점이 발생하는 기하학적 조건은 무엇인가?**
> - *생각해볼 점*: 네 링크가 모두 한 직선 위에 놓이는(접히거나 펴지는) 형상이 가능한 링크 길이 조건은 무엇일까요? (Grashof 조건과 연결해보세요.)
> - *핵심 힌트 및 해설*: 네 링크가 일직선으로 정렬되려면 적절한 부호 조합 $\pm L_1 \pm L_2 \pm L_3 \pm L_4 = 0$이 성립해야 합니다. $L_1=4, L_2=4, L_3=2, L_4=2$에서는 $L_1 - L_2 + L_3 - L_4 = 0$과 $L_1 + L_3 - L_2 - L_4 = 0$이 성립하는 **변화점 기구(Change-Point Mechanism)**이므로 네 링크가 정확히 일직선으로 겹치는 형상이 존재하며, 바로 그 지점에서 C-space 곡선이 교차하는 분기점(Bifurcation Point)이 생깁니다. 링크 길이를 살짝만 바꾸어 어떤 부호 조합도 0이 되지 않게 하면 C-space 특이점은 사라지고 곡선이 부드러운 분리된 루프(들)로 쪼개집니다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **다중 접촉 보행 로봇(4족 · 휴머노이드)과 폐쇄 루프**: 양발이 동시에 지면에 닿은 휴머노이드의 이중 지지기(Double Support)나 4족 로봇의 스탠스(Stance) 상태는 **지면–다리1–몸통–다리2–지면**으로 이어지는 거대한 폐쇄 연쇄(병렬 메커니즘)입니다! [[book-modern-robotics-ch08]]의 **구속 동역학(Constrained Dynamics)**과 [[paper-2019-hwangbo-legged-rl]] 및 현대 **전신 제어(WBC)**의 접촉 제약 $J_c \dot{q} = 0$은 본 챕터의 제약 자코비안 $H(q)\dot{q} = 0$과 수학적으로 정확히 동일한 구조를 갖습니다.
- **양팔 협조 조작(Dual-Arm Cooperative Manipulation)**: 두 로봇 팔이 하나의 무거운 강체 물체를 양쪽에서 잡으면 폐쇄 루프가 형성되며, 잉여 구동(Redundant Actuation)으로 인한 내부 파지력(Internal Grasp Force)과 물체 운동을 분리하는 원리가 바로 $J_s^{-\top}$의 영공간(Nullspace) 해석에서 나옵니다.
- **제어기 설계와의 연결**: 폐쇄 연쇄의 정역학 $\mathcal{F}_s = J_s^{-\top} f$와 말단 자코비안 $J_a(q)$는 [[book-modern-robotics-ch11]]의 힘 제어(Force Control) 및 하이브리드 위치-힘 제어로 직접 확장됩니다.

---

## 7. 핵심 정리 체크리스트
- [ ] 개방 연쇄와 병렬 폐쇄 연쇄에서 FK와 IK의 난이도가 뒤바뀌는 **쌍대성**을 구체적 예시($3 \times \text{RPR}$ 6실근, 6-6 Stewart-Gough 40실근)와 함께 설명할 수 있다.
- [ ] Stewart-Gough 플랫폼의 역기구학 $s_i = \Vert p + R b_i - a_i \Vert$를 직접 시간 미분하는 방법과 정역학·일률 보존으로 유도하는 방법 두 가지 모두로 $\dot{s} = J_s^{-1}\mathcal{V}_s$와 $\mathcal{F}_s = J_s^{-\top} f$를 도출할 수 있다.
- [ ] 일반 병렬 메커니즘의 루프 폐쇄 제약식 $H_a \dot{q}_a + H_p \dot{q}_p = 0$으로부터 수동 관절 속도를 소거하고 능동 순기구학 자코비안 $J_a(q)$를 조립할 수 있다.
- [ ] **C-space 특이점($\text{rank}\,H < p$)**, **구동기 특이점($\text{rank}\,H_p < p$, 비퇴화 vs 퇴화)**, **말단 특이점($\text{rank}\,J_a$ 감소)**의 수학적 조건, 물리적 현상, 그리고 구동기 배치·말단 프레임 의존성 차이를 명확히 구별할 수 있다.
