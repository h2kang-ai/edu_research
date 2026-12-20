---
id: "book-modern-robotics-ch10"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 10"
title: "Ch. 10 모션 계획 (Motion Planning: C-Space 장애물 · A* · RRT · PRM · 포텐셜 필드)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["planning"]
platform: ["general", "manipulator", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation", "manipulation"]
keywords: ["Motion Planning", "C-space Obstacle", "Minkowski Sum", "A* Search", "Admissible Heuristic", "RRT", "RRT*", "PRM", "Voronoi Bias", "Artificial Potential Field", "Navigation Function", "Trajectory Optimization"]
summary: "형상 공간 장애물(C_obs)과 민코프스키 합·구체 거리 하한, A* 최적성 증명(허용 휴리스틱), 샘플링 기반 RRT/RRT*(보로노이 편향·리와이어링) 및 PRM, 인공 포텐셜 필드와 Rimon-Koditschek 내비게이션 함수, 비선형 궤적 최적화와 평활화를 수식 중심으로 심층 전개"
relations:
  - target: "book-modern-robotics-ch02"
    type: "builds_on"
    label: "형상 공간 정의"
  - target: "book-modern-robotics-ch09"
    type: "builds_on"
    label: "경로 + 시간할당 결합"
---

## 1. 챕터 핵심 요약
> Ch. 9에서 주어진 경로에 시간 할당(Time Scaling)을 부여해 궤적을 만들었다면, **Ch. 10은 장애물과 운동학·동역학 제약을 만족하는 충돌 없는 경로/모션 자체를 찾는 모션 계획(Motion Planning)**을 다룬다. 작업 공간(Workspace)의 복잡한 로봇 형상 충돌 검사를 형상 공간(**C-space**)의 **점 로봇 문제**로 변환($\mathcal{C} = \mathcal{C}_{\text{free}} \cup \mathcal{C}_{\text{obs}}$)한 뒤, 완전성(Completeness)·최적성(Optimality)·차원 저주(Curse of Dimensionality)의 트레이드오프 속에서 4대 패러다임—**그래프/격자 탐색($A^*$, Dijkstra)**, **샘플링 기반 계획(RRT, RRT\*, PRM)**, **인공 포텐셜 필드 및 내비게이션 함수(Rimon–Koditschek)**, **비선형 궤적 최적화 및 평활화(Smoothing)**—의 수학적 구조와 수렴·최적성 보장을 체계적으로 도출한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 10 모션 계획 아키텍처 및 패러다임 비교도">
    <defs>
      <marker id="arr10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Left input: Problem formulation -->
    <rect x="18" y="24" width="200" height="282" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="2"/>
    <text x="118" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">모션 계획 정식화</text>
    <rect x="32" y="64" width="172" height="62" rx="7" fill="#eff6ff" stroke="#2563eb" stroke-width="1.4"/>
    <text x="118" y="84" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1e3a8a">C-Space 변환</text>
    <text x="118" y="102" text-anchor="middle" font-size="10.5" fill="#1e40af">C = C_free ∪ C_obs</text>
    <text x="118" y="118" text-anchor="middle" font-size="10" fill="#334155">d(A(q), B) &gt; 0 (GJK/구체)</text>

    <rect x="32" y="140" width="172" height="66" rx="7" fill="#fff7ed" stroke="#ea580c" stroke-width="1.4"/>
    <text x="118" y="160" text-anchor="middle" font-size="11.5" font-weight="600" fill="#9a3412">시스템 동역학 제약</text>
    <text x="118" y="178" text-anchor="middle" font-size="10.5" fill="#c2410c">ẋ = f(x, u), u ∈ U</text>
    <text x="118" y="194" text-anchor="middle" font-size="10" fill="#334155">m = n (완전) vs m &lt; n (비홀로노믹)</text>

    <rect x="32" y="220" width="172" height="72" rx="7" fill="#ecfdf5" stroke="#059669" stroke-width="1.4"/>
    <text x="118" y="240" text-anchor="middle" font-size="11.5" font-weight="600" fill="#065f46">목표 &amp; 비용</text>
    <text x="118" y="258" text-anchor="middle" font-size="10.5" fill="#047857">x(0)=x_start → x(T)∈X_goal</text>
    <text x="118" y="276" text-anchor="middle" font-size="10" fill="#334155">min ∫ L(x(t), u(t)) dt</text>

    <!-- Arrows to 4 Paradigms -->
    <line x1="218" y1="75" x2="262" y2="62" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="218" y1="135" x2="262" y2="132" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="218" y1="195" x2="262" y2="202" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="218" y1="255" x2="262" y2="272" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>

    <!-- Paradigm 1: Graph / Grid -->
    <rect x="266" y="24" width="370" height="62" rx="9" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="280" y="45" font-size="12.5" font-weight="700" fill="#1e3a8a">1. 그래프 · 격자 탐색 (Dijkstra / A* / Multi-Res)</text>
    <text x="280" y="64" font-size="10.8" fill="#334155">f(n) = g(n) + h(n), 허용성 h ≤ h* ⇒ 해상도 완전 &amp; 최적 (O(kⁿ) 저차원)</text>

    <!-- Paradigm 2: Sampling -->
    <rect x="266" y="96" width="370" height="66" rx="9" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="280" y="117" font-size="12.5" font-weight="700" fill="#065f46">2. 샘플링 기반 계획 (RRT · RRT* · PRM)</text>
    <text x="280" y="135" font-size="10.8" fill="#334155">보로노이 편향(고속 탐색) + Rewiring(점근 최적) / 다중 질의 로드맵</text>
    <text x="280" y="152" font-size="10.5" fill="#047857">확률적 완전성(Probabilistic Completeness) · 고차원 C-space 강점</text>

    <!-- Paradigm 3: Potential Fields -->
    <rect x="266" y="172" width="370" height="64" rx="9" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="280" y="193" font-size="12.5" font-weight="700" fill="#9a3412">3. 인공 포텐셜 필드 &amp; 내비게이션 함수</text>
    <text x="280" y="211" font-size="10.8" fill="#334155">F = −∇(U_att + U_rep), 실시간 반응형 제어 ↔ 국소 최솟값 한계</text>
    <text x="280" y="227" font-size="10.5" fill="#c2410c">Rimon–Koditschek Morse 함수: Sphere/Star World 단일 최솟값 보장</text>

    <!-- Paradigm 4: Nonlinear Optimization -->
    <rect x="266" y="246" width="370" height="60" rx="9" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="280" y="267" font-size="12.5" font-weight="700" fill="#5b21b6">4. 비선형 궤적 최적화 (SQP / Direct Collocation)</text>
    <text x="280" y="286" font-size="10.8" fill="#334155">q(t)·u(t) 유한 파라미터화, 동역학·충돌 제약 하 국소 최적 매끄러운 궤적</text>

    <!-- Arrows to Post-processing / Control -->
    <line x1="636" y1="62" x2="682" y2="120" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="636" y1="130" x2="682" y2="145" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="636" y1="204" x2="682" y2="180" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>
    <line x1="636" y1="274" x2="682" y2="215" stroke="#334155" stroke-width="1.7" marker-end="url(#arr10)"/>

    <!-- Right output: Smoothing + Time Scaling + Control -->
    <rect x="686" y="88" width="156" height="156" rx="10" fill="#fefce8" stroke="#ca8a04" stroke-width="2"/>
    <text x="764" y="114" text-anchor="middle" font-size="12.5" font-weight="700" fill="#854d0e">후처리 &amp; 실행</text>
    <text x="764" y="140" text-anchor="middle" font-size="11" fill="#334155">• 경로 평활화</text>
    <text x="764" y="156" text-anchor="middle" font-size="10" fill="#713f12">(Shortcut / min ∫u̇ᵀu̇dt)</text>
    <text x="764" y="182" text-anchor="middle" font-size="11" fill="#334155">• 시간 할당 (Ch. 9)</text>
    <text x="764" y="206" text-anchor="middle" font-size="11" fill="#334155">• 피드백 추종 (Ch. 11)</text>
    <text x="764" y="226" text-anchor="middle" font-size="10.5" font-weight="600" fill="#a16207">x_d(t), u_d(t) → Plant</text>
  </svg>
  <p class="diagram-caption">그림 1. C-space 장애물 정식화에서 4대 모션 계획 패러다임, 후처리(평활화·시간할당) 및 Ch. 11 피드백 제어로 이어지는 전체 파이프라인</p>
</div>

## 3. 개념적 동기 및 물리적 직관
일반적인 모션 계획 문제는 초기 상태 $x(0) = x_{\text{start}}$에서 목표 집합 $X_{\text{goal}}$까지, 시스템 동역학

$$\dot{x}(t) = f(x(t), u(t)) \iff x(T) = x(0) + \int_0^T f(x(t), u(t))\,dt$$

을 만족하고 모든 $t \in [0, T]$에 대해 $q(x(t)) \in \mathcal{C}_{\text{free}}$ 및 입력 제약 $u(t) \in \mathcal{U}$를 지키는 시간 $T$와 제어 입력 $u:[0, T] \to \mathcal{U}$를 찾는 문제다.

- **경로 계획(Path Planning) vs 모션 계획(Motion Planning)**: 경로 계획은 동역학과 시간을 무시하고 기하학적으로 충돌 없는 경로 $q(s), s \in [0, 1]$만 찾는 하위 문제(Piano Mover's Problem)이며, 이후 Ch. 9의 시간 할당을 붙여 궤적을 완성한다. 반면 모션 계획은 속도·가속도·비홀로노믹 구속($m < n$)을 처음부터 상태 공간 $\mathcal{X}$에서 직접 다룬다.
- **완전성(Completeness)의 3단계 계층**:
  1. **완전(Complete)**: 해가 있으면 유한 시간 내 반드시 찾고, 없으면 실패를 보고(예: 가시성 그래프). 고차원에서 계산 불가.
  2. **해상도 완전(Resolution Complete)**: 이산화 격자 해상도에서 해가 존재하면 반드시 찾음(예: 격자 $A^*$). 격자 점 수 $k^n$이 차원 $n$에 지수적으로 폭발.
  3. **확률적 완전(Probabilistically Complete)**: 샘플 수 $N \to \infty$일 때 해를 찾을 확률이 $1$로 수렴(예: RRT, RRT\*, PRM). 고차원 C-space의 사실상 표준.

| 기호 | 공간 / 차원 | 의미 |
| :--- | :---: | :--- |
| $q \in \mathcal{C}$ | $\mathbb{R}^n$ (또는 $\mathbb{T}^n, SE(3)$) | 로봇의 형상(Configuration) 및 형상 공간(C-space) |
| $\mathcal{C}_{\text{free}}, \mathcal{C}_{\text{obs}}$ | $\subset \mathcal{C}$ | 자유 형상 공간과 장애물 형상 공간 ($\mathcal{C} = \mathcal{C}_{\text{free}} \cup \mathcal{C}_{\text{obs}}$) |
| $x = (q, v) \in \mathcal{X}$ | $\mathbb{R}^{2n}$ (1차 시스템은 $\mathcal{C}$) | 동역학 상태 벡터(형상 + 속도) 및 자유 상태 공간 $\mathcal{X}_{\text{free}}$ |
| $d(\mathcal{A}(q), \mathcal{B})$ | $\mathbb{R}$ | 로봇 형상 $\mathcal{A}(q)$와 장애물 $\mathcal{B}$ 사이의 부호 거리(Signed Distance) |
| $g(n), h(n), f(n)$ | $\mathbb{R}_{\ge 0}$ | $A^*$의 누적 비용(`past_cost`), 휴리스틱 잔여 비용, 추정 총비용 |
| $U_{\text{att}}(q), U_{\text{rep}}(q)$ | $\mathbb{R}_{\ge 0}$ | 인공 포텐셜 필드의 인력(목표) 및 척력(장애물) 포텐셜 함수 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 C-Space 장애물 ($\mathcal{C}_{\text{obs}}$), 민코프스키 합, 부호 거리와 충돌 검사

#### C-Space 장애물의 집합론적 정의와 민코프스키 합(Minkowski Sum)
작업 공간(Workspace) $\mathcal{W} \subset \mathbb{R}^2$ 또는 $\mathbb{R}^3$에서 형상 $q$에 놓인 로봇이 차지하는 영역을 $\mathcal{A}(q) \subset \mathcal{W}$, 장애물 영역을 $\mathcal{B} \subset \mathcal{W}$라 하자. 이때 **C-space 장애물**은 로봇과 장애물이 단 한 점이라도 겹치는 모든 형상의 집합이다(관절 한계 위반 영역도 $\mathcal{C}_{\text{obs}}$에 포함).

$$\mathcal{C}_{\text{obs}} = \left\{q \in \mathcal{C} \;\middle|\; \mathcal{A}(q) \cap \mathcal{B} \ne \emptyset\right\}, \qquad \mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$$

로봇이 회전 없이 순수 병진만 수행하는 경우, 원점 기준 로봇 형상 $\mathcal{A}_0$에 대해 $\mathcal{A}(q) = \{a + q \mid a \in \mathcal{A}_0\}$이다. 이때 $\mathcal{A}(q) \cap \mathcal{B} \ne \emptyset$일 조건을 전개하면, 어떤 $a \in \mathcal{A}_0$와 $b \in \mathcal{B}$에 대해 $a + q = b \iff q = b - a = b + (-a)$가 성립한다. 따라서 순수 병진 로봇의 C-space 장애물은 정확히 **민코프스키 합(Minkowski Sum)**(또는 민코프스키 차)으로 표현된다.

$$\mathcal{C}_{\text{obs}} = \mathcal{B} \oplus (-\mathcal{A}_0) = \left\{b - a \;\middle|\; b \in \mathcal{B},\; a \in \mathcal{A}_0\right\}$$

- **특수 경우 검증**:
  - 반지름 $r$인 원형 모바일 로봇($\mathcal{A}_0 = -\mathcal{A}_0$): 장애물 $\mathcal{B}$의 경계를 바깥으로 반지름 $r$만큼 균일하게 팽창(Grow)시킨 영역이 $\mathcal{C}_{\text{obs}}$가 된다.
  - 다각형 병진 로봇: 기준점을 원점으로 둔 로봇을 원점 대칭($-\mathcal{A}_0$)시킨 뒤 장애물 경계를 따라 미끄러뜨린 궤적이 정확히 $\mathcal{C}_{\text{obs}}$다.
  - 회전이 포함된 평면 로봇($q = (x, y, \theta) \in \mathbb{R}^2 \times S^1$): 각 회전각 $\theta$마다 단면(Slice) $\mathcal{B} \oplus (-\mathcal{A}_0(\theta))$을 쌓아 올린 3차원 비볼록 형상이 되며, 6자유도 매니퓰레이터에서는 해석적 경계 표현 자체가 사실상 불가능하다.

#### 부호 거리 함수(Signed Distance)와 구체 근사(Sphere-Approximated) 보수적 충돌 검사
명시적으로 $\mathcal{C}_{\text{obs}}$를 구성하는 대신, 실무 계획기는 임의의 쿼리 $q$에 대해 **부호 거리 함수** $d(\mathcal{A}(q), \mathcal{B})$ (약기 $d(q, \mathcal{B})$)를 호출한다.
- $d(q, \mathcal{B}) > 0$: 비접촉(최소 유클리드 분리 거리)
- $d(q, \mathcal{B}) = 0$: 경계 접촉
- $d(q, \mathcal{B}) < 0$: 관통 깊이(Penetration Depth)

볼록 다면체 쌍의 정밀 거리는 **GJK(Gilbert–Johnson–Keerthi) 알고리즘**으로 민코프스키 차 $\mathcal{B} \oplus (-\mathcal{A}(q))$와 원점 간 거리를 고속 계산한다. 더 단순하고 빠른 보수적 하한(Conservative Lower Bound)으로, 로봇을 $k$개의 겹치는 구체(중심 $r_i(q)$, 반지름 $R_i$)의 합집합 $\mathcal{A}(q) \subseteq \bigcup_{i=1}^k S(r_i(q), R_i)$으로, 장애물을 $\ell$개의 구체(중심 $b_j$, 반지름 $B_j$)의 합집합 $\mathcal{B} \subseteq \bigcup_{j=1}^\ell S(b_j, B_j)$으로 외접(Over-approximate)하면, 실제 거리 $d_{\text{exact}}$는 구체 쌍 거리로 아래에서 유계된다.

$$d_{\text{sphere}}(q, \mathcal{B}) = \min_{i \in \{1,\dots,k\},\; j \in \{1,\dots,\ell\}} \left(\Vert r_i(q) - b_j \Vert_2 - R_i - B_j\right) \;\le\; d_{\text{exact}}(\mathcal{A}(q), \mathcal{B})$$

- **보수성(Conservativeness) 보장**: $d_{\text{sphere}}(q, \mathcal{B}) > 0$이면 반드시 $d_{\text{exact}} > 0$이므로 실제 충돌이 절대 발생하지 않는다(False Negative = 0). 또한 경로 세그먼트 $q(s)$의 연속 충돌 검사(Swept Volume)에서는 샘플 간격 $\Delta s$ 동안 로봇 위 점이 이동하는 최대 거리 $\delta$만큼 각 구체 반지름 $R_i$를 $R_i + \delta/2$로 팽창시켜 이산 샘플링만으로 연속 경로의 무충돌을 보장한다.

---

### 4.2 그래프 탐색: Dijkstra vs $A^*$와 허용 휴리스틱(Admissibility) 최적성 증명
자유 공간을 양의 간선 비용 $c(u, v) > 0$을 갖는 가중 유향 그래프 $G = (N, E)$로 표현했을 때, **$A^*$ 탐색**은 `OPEN`(우선순위 큐)에서 추정 총비용 $f(n)$이 가장 작은 노드를 매 반복마다 꺼내(`CLOSED`로 이동) 확장하는 최선 우선 탐색(Best-First Search)이다.

$$f(n) = g(n) + h(n) = \mathrm{past\_cost}(n) + h(n)$$

- $g(n)$: 시작 노드 $n_{\text{start}}$에서 현재까지 발견된 노드 $n$까지의 최소 누적 비용.
- $h(n) \ge 0$: 노드 $n$에서 목표 집합 $N_{\text{goal}}$까지의 추정 잔여 비용(Heuristic Cost-to-Go), 목표 노드에서는 $h(n_{\text{goal}}) = 0$.
- **특수 경우**:
  - $h(n) \equiv 0$: **Dijkstra 알고리즘**(최적성 보장, 모든 방향으로 동심원 확장하므로 느림).
  - $h(n) \equiv 0$ & 모든 간선 비용 동일($c=1$): **너비 우선 탐색(BFS)**.
  - 가중 휴리스틱 $\eta h(n)$ ($\eta > 1$): **Suboptimal / Weighted $A^*$** — 목표 쪽으로 강하게 편향되어 빠르지만 최적성 상실(해 비용은 최대 $\eta \cdot C^*$로 유계되며, $\eta$를 점진적으로 $1$로 줄이면 Anytime $A^*$가 된다).

#### 엄밀한 증명: 왜 허용성($h(n) \le h^*(n)$)이 첫 목표 확장 시 전역 최적 경로를 보장하는가?
**정리 (Optimality of $A^*$)**: 모든 간선 비용이 양수($c(u, v) > 0$)이고 휴리스틱이 **허용적(Admissible)**—즉 모든 노드 $n$에 대해 실제 최소 잔여 비용 $h^*(n)$을 과대평가하지 않음($0 \le h(n) \le h^*(n)$)—이면, $A^*$가 `OPEN`에서 목표 노드 $n_g \in N_{\text{goal}}$을 **처음으로 꺼내어 확장(Pop)하는 순간**, 그 경로의 비용 $g(n_g)$는 반드시 전역 최적 비용 $C^*$와 같다.

**단계별 귀류법(Proof by Contradiction)**:
1. 최적 경로 $P^* = (n_0 = n_{\text{start}}, n_1, \dots, n_k = n_g^*)$의 총비용을 $C^*$라 하자. 모순을 이끌기 위해, $A^*$가 비용이 더 큰 차선 목표 노드 $n_g$ ($g(n_g) > C^*$)를 먼저 `OPEN`에서 꺼냈다고 가정한다.
2. 목표 노드는 $h(n_g) = 0$이므로 꺼내는 시점에 $n_g$의 평가값은 $f(n_g) = g(n_g) + 0 = g(n_g) > C^*$이다.
3. 한편 $n_0 = n_{\text{start}}$은 이미 탐색이 시작되었고 최적 목표 $n_k$는 아직 꺼내지 않았으므로, 최적 경로 $P^*$ 위에는 **현재 `OPEN`에 들어 있는(또는 선행 노드들이 모두 `CLOSED`인) 최초의 미확장 노드 $n_m$**이 반드시 존재한다.
4. $n_m$의 앞선 경로 $(n_0, \dots, n_m)$은 최적 경로의 부분 경로이므로, `OPEN`에 저장된 $n_m$의 비용은 정확히 최적 누적 비용이다: $g(n_m) = g^*(n_m)$.
5. 이제 휴리스틱의 **허용성** $h(n_m) \le h^*(n_m)$을 적용하면 $n_m$의 평가값은 다음 부등식을 만족한다.

$$f(n_m) = g(n_m) + h(n_m) = g^*(n_m) + h(n_m) \le g^*(n_m) + h^*(n_m) = C^*$$

6. 2단계와 5단계를 결합하면 $f(n_m) \le C^* < g(n_g) = f(n_g)$를 얻는다.
7. 그런데 $A^*$는 `OPEN`에서 $f$ 값이 **최소**인 노드를 꺼내므로, $f(n_m) < f(n_g)$인 노드 $n_m$이 `OPEN`에 남아 있는 상태에서 $n_g$가 먼저 선택될 수 없다 — **모순!**
8. 따라서 $A^*$가 처음으로 목표 노드 $n_g$를 꺼낼 때 반드시 $g(n_g) = C^*$가 성립한다. $\blacksquare$

> **주의 (Graph Search와 일관성 Consistency)**: `CLOSED`에 들어간 노드를 다시 열지 않는 Algorithm 10.1의 그래프 탐색 형태에서 4단계($g(n_m) = g^*(n_m)$)가 엄밀히 보장되려면, 허용성보다 약간 강한 **일관성(Consistency / Triangle Inequality)** 조건 $h(u) \le c(u, v) + h(v)$가 필요하다(유클리드·맨해튼 거리는 삼각부등식을 만족하므로 자동으로 일관적이다).

#### 격자 기반 모션 계획과 동역학 격자(State-Space Lattice)의 복잡도 분석
- **일반 격자 및 다중 해상도**: $n$차원 C-space를 각 축 $k$개로 나누면 노드 수가 $k^n$이 된다($n=7, k=100 \implies 10^{14}$). 장애물 인접 셀만 $2^n$개로 재귀 분할하는 **Quadtree ($n=2$)** / **Octree ($n=3$)**로 절감할 수 있다. 4-연결 격자에서는 맨해튼 거리($L_1$), 8-연결(대각선 비용 $\sqrt{2}$)에서는 유클리드 거리($L_2$)가 허용 휴리스틱이 된다.
- **로봇 팔 동역학 상태공간 격자 (Sec. 10.4.2.2)**: 토크 한계로 정해지는 가용 가속도 집합 $\mathcal{A}(q, \dot{q})$를 이산 격자 $\sum_{i=1}^n c_i a_i \hat{e}_i$ ($c_i \in \mathbb{Z}$)와 교차해 시간 간격 $\Delta t$씩 적분하면, 초기 속도 $\dot{q}_1(0)=0$일 때 귀납적으로 모든 도달 가능 상태가 정확한 이산 격자 위에 갇힌다.

$$\dot{q}_1(k) = a_1 k_v \Delta t, \qquad q_1(k) = q_1(0) + \frac{1}{2} a_1 k_p (\Delta t)^2 \qquad (k_v, k_p \in \mathbb{Z})$$

그러나 제어 해상도를 $r$배 높이고($a_i \to a_i/r$) 시간 간격을 $\tau$배 줄이면 탐색 트리 크기가 **$r^{n\tau}$배**로 폭발하므로($n=3, r=2, \tau=4 \implies 2^{12}=4096$배), 고차원 시스템에서는 필연적으로 샘플링 기반 계획으로 넘어가게 된다.

---

### 4.3 샘플링 기반 계획: RRT, RRT\*, 그리고 PRM

#### RRT (Rapidly-exploring Random Tree)와 보로노이 편향(Voronoi Bias)
단일 질의(Single-Query) 트리 기반 알고리즘 RRT(Algorithm 10.3)는 매 반복마다:
1. 상태 공간 $\mathcal{X}$에서 균일 분포(약간의 목표 편향 포함)로 샘플 $x_{\text{samp}}$ 추출.
2. 현재 트리 $\mathcal{T}$에서 거리 함수 $\rho(x, x_{\text{samp}})$가 최소인 노드 $x_{\text{nearest}}$ 탐색(kd-tree 활용).
3. 국소 계획기(Local Planner)로 $x_{\text{nearest}}$에서 $x_{\text{samp}}$ 방향으로 스텝 크기 $d$만큼 전진한 $x_{\text{new}}$ 생성(운동학 제약이 있으면 이산 제어 집합 $\{u_1, \dots, u_M\}$을 $\Delta t$ 동안 순방향 적분 $\dot{x}=f(x,u)$하여 $x_{\text{samp}}$에 가장 가까워지는 무충돌 상태 선택 — **Kinodynamic RRT**).
4. 경로가 무충돌이면 $x_{\text{new}}$와 간선을 트리 $\mathcal{T}$에 추가.

- **왜 RRT는 무작위 보행 트리(Random Walk Tree)보다 압도적으로 빠르게 공간을 탐색하는가? — 보로노이 편향(Voronoi Bias)**:
  트리 $\mathcal{T}$의 각 노드 $v_i$는 상태 공간 $\mathcal{X}$를 **보로노이 셀(Voronoi Cell)** $V(v_i) = \{x \in \mathcal{X} \mid \rho(x, v_i) \le \rho(x, v_j),\; \forall j\}$로 분할한다. 균일 샘플 $x_{\text{samp}}$가 노드 $v_i$를 $x_{\text{nearest}}$로 선택할 확률은 정확히 **셀 부피 $\mathrm{Vol}(V(v_i))$에 비례**한다!
  - 이미 빽빽하게 탐색된 내부 노드의 보로노이 셀은 매우 작고, **미탐색 빈 공간 경계에 있는 외곽 노드의 보로노이 셀은 거대**하다.
  - 따라서 RRT는 별도의 지도 정보 없이도 자동으로 미탐색 거대 공간을 향해 가지를 뻗는 강한 **탐색 편향(Exploration Bias)**을 갖는다. 반면 노드를 무작위로 골라 무작위 이동하는 트리는 시작점 주위에만 뭉친다(Fig. 10.17).
- **양방향 RRT (Bidirectional RRT / RRT-Connect)**: $x_{\text{start}}$와 $x_{\text{goal}}$ 양쪽에서 두 트리를 번갈아 성장시켜 연결한다. 탐색 공간 부피를 크게 줄이며 단일 점 목표 $x_{\text{goal}}$에 정확히 도달할 수 있다(단, 동역학·비홀로노믹 시스템은 두 트리의 정확한 2점 경계값 연결이 어려워 근접 연결 후 Smoothing이 필요).

#### RRT\*의 점근적 최적성(Asymptotic Optimality)과 리와이어링(Rewiring) 조건
기본 RRT는 한번 연결된 간선을 절대 바꾸지 않으므로 샘플 수 $N \to \infty$에서도 최적 경로로 수렴하지 않는다(확률 $1$로 차선해에 머묾, Karaman & Frazzoli 2011). **RRT\***는 $x_{\text{new}}$를 추가할 때 반경 $r(N)$ 내의 이웃 집합 $X_{\text{near}} = \{x \in \mathcal{T} \mid \Vert x - x_{\text{new}} \Vert \le r(N)\}$에 대해 두 가지 지역 최적화 단계를 수행한다.

1. **최적 부모 선택 (Choose Parent)**: 단순한 $x_{\text{nearest}}$ 대신 시작점으로부터의 총비용을 최소화하는 무충돌 부모 $x_{\text{min}} \in X_{\text{near}}$을 선택한다.

$$x_{\text{min}} = \arg\min_{x \in X_{\text{near}},\; \text{free}(x, x_{\text{new}})} \left[\mathrm{Cost}(x) + c(x, x_{\text{new}})\right]$$

2. **이웃 리와이어링 (Rewire)**: 새로 추가된 $x_{\text{new}}$를 경유하는 것이 기존 경로보다 저렴한 모든 이웃 $x \in X_{\text{near}}$의 부모를 $x_{\text{new}}$로 교체한다.

$$\text{if } \mathrm{Cost}(x_{\text{new}}) + c(x_{\text{new}}, x) < \mathrm{Cost}(x) \text{ and } \mathrm{free}(x_{\text{new}}, x) \implies \mathrm{parent}(x) \leftarrow x_{\text{new}}$$

여기서 탐색 반경 $r(N)$은 $n$차원 공간에서 트리 크기가 커짐에 따라 다음과 같이 줄어든다(점근 최적성을 보장하는 임계 반경 스케일링).

$$r(N) = \min\left\{\gamma_{\text{RRT}^*} \left(\frac{\log N}{N}\right)^{1/n},\; \eta\right\}$$

이 반경 스케일링 덕분에 $N \to \infty$일 때 트리 비용은 거의 확실히(Almost Surely) 전역 최적 비용 $C^*$로 수렴하면서도, 노드당 평균 이웃 수가 $O(\log N)$으로 유지되어 계산 복잡도가 폭발하지 않는다.

#### PRM (Probabilistic Roadmap) — 다중 질의(Multi-Query) 계획
정적 환경에서 여러 번의 $(q_{\text{start}}, q_{\text{goal}})$ 질의를 풀어야 할 때 **PRM**은 두 단계로 작동한다(Algorithm 10.4):
1. **학습/구축 단계 (Offline Roadmap Construction)**: $\mathcal{C}_{\text{free}}$에서 $N$개 샘플 $q_i$를 추출하고, 각 샘플을 가장 가까운 $k$개 이웃 $\mathcal{N}(q_i)$과 무충돌 직선(또는 정확한 국소 계획기)으로 연결해 무방향 그래프 $\mathcal{R}$을 만든다.
2. **질의 단계 (Online Query)**: $q_{\text{start}}, q_{\text{goal}}$을 로드맵 $\mathcal{R}$의 인접 노드에 연결한 뒤 $A^*$로 최단 경로를 탐색한다.
- **적용 조건 및 좁은 통로(Narrow Passage) 문제**: 무방향 그래프 간선을 정확히 연결해야 하므로 정확한 2점 국소 계획기가 존재하는 기구학 문제에 주로 적합하다. 또한 균일 샘플링은 부피가 작은 좁은 통로에 샘플이 거의 떨어지지 않으므로, 장애물 경계 근처 샘플링(Obstacle-Based / Bridge-Test Sampling)으로 연결성을 개선한다.

---

### 4.4 인공 포텐셜 필드 (Artificial Potential Fields)와 내비게이션 함수

#### 인력 및 척력 포텐셜과 그래디언트 힘 유도
로봇에 가상의 위치에너지 $U(q) = U_{\text{att}}(q) + \sum_i U_{\text{rep}, i}(q)$를 부여하고, 음의 그래디언트 방향 힘 $F(q) = -\nabla U(q)$를 가해 실시간 반응형(Reactive)으로 목표에 도달하는 방식이다(교재 Ch. 10에서는 $P(q)$와 $U(q)$를 혼용 표기).

1. **목표 인력 포텐셜 (Attractive Potential)**: 이차 에너지 그릇(Bowl)으로 정의한다($K \succ 0$, 등방성일 때 $K = k_a I$).

$$U_{\text{att}}(q) = \frac{1}{2}(q - q_{\text{goal}})^\top K (q - q_{\text{goal}}) = \frac{1}{2} k_a \Vert q - q_{\text{goal}} \Vert^2$$

$$F_{\text{att}}(q) = -\nabla U_{\text{att}}(q) = -K(q - q_{\text{goal}}) = k_a (q_{\text{goal}} - q)$$

2. **장애물 척력 포텐셜 (Repulsive Potential)**: 영향 반경(Range of Influence) $d_0 > 0$ (교재 $d_{\text{range}}$) 바깥의 먼 장애물은 무시하고, $d(q) = d(q, \mathcal{B}) \le d_0$일 때 경계($d \to 0^+$)에서 무한대로 발산하도록 설계한다.

$$U_{\text{rep}}(q) = \begin{cases} \dfrac{1}{2} k_r \left(\dfrac{1}{d(q)} - \dfrac{1}{d_0}\right)^2 = \dfrac{k_r}{2} \left(\dfrac{d_0 - d(q)}{d_0 d(q)}\right)^2, & \text{if } d(q) \le d_0 \\ 0, & \text{if } d(q) > d_0 \end{cases}$$

연쇄 법칙(Chain Rule)을 적용해 척력 $F_{\text{rep}}(q) = -\nabla U_{\text{rep}}(q)$를 유도하면:

$$F_{\text{rep}}(q) = -k_r \left(\frac{1}{d(q)} - \frac{1}{d_0}\right) \left(-\frac{1}{d^2(q)}\right) \nabla d(q) = \begin{cases} k_r \left(\dfrac{1}{d(q)} - \dfrac{1}{d_0}\right) \dfrac{1}{d^2(q)} \nabla d(q), & \text{if } d(q) \le d_0 \\ 0, & \text{if } d(q) > d_0 \end{cases}$$

여기서 $\nabla d(q)$는 장애물에서 멀어지는 방향의 단위 법선 벡터다. 참고로 교재의 단순형 $P_B(q) = \frac{k}{2 d^2(q)}$는 위 식에서 $d_0 \to \infty$인 특수 경우이며, 이때 척력은 $F_B(q) = \frac{k}{d^3(q)}\nabla d(q)$가 된다.

3. **작업 공간 포텐셜의 일반화 힘 변환 (Workspace Potential, Sec. 10.6.3)**:
   고차원 로봇 팔에서 C-space 거리 $d(q, \mathcal{B})$를 직접 계산하기 어려우므로, 로봇 위 제어점(Control Point) $f_i(q) \in \mathbb{R}^3$과 장애물 경계점 $c_j \in \mathbb{R}^3$ 사이의 작업 공간 척력 $F'_{ij}(q) \in \mathbb{R}^3$을 계산한 뒤, **가상 일의 원리(Principle of Virtual Work)**와 자코비안 $J_i(q) = \frac{\partial f_i}{\partial q} \in \mathbb{R}^{3 \times n}$을 이용해 관절 토크(일반화 힘)로 사상한다.

$$F_{ij}(q) = J_i^\top(q) F'_{ij}(q) \in \mathbb{R}^n$$

4. **구동 제어 법칙과 비홀로노믹 투영**:
   - **2차 동역학(힘+감쇠)**: $u = F(q) - B\dot{q}$ ($B \succ 0$는 에너지를 소산시켜 진동 없이 정지하도록 보장; 만약 $B=0$이면 총에너지 $\frac{1}{2}\dot{q}^\top M\dot{q} + U(q)$가 보존되어 영원히 진동한다. ※ 교재 프리프린트 Eq. 10.4의 `+B\dot{q}`는 부호 오타로, 에너지 소산에는 음의 속도 피드백 `-B\dot{q}`가 필요하다).
   - **1차 기구학(속도 입력)**: $\dot{q} = F(q)$ — 관성이 없으므로 진동이 원천적으로 사라진다.
   - **바퀴형 로봇 비홀로노믹 투영 (Eq. 10.6.4)**: 구속 $A(q)\dot{q} = 0$이 존재하면 영공간 투영 행렬로 허용 방향 성분만 남긴다.

$$F_{\text{proj}}(q) = \left(I - A^\top(q)\bigl(A(q)A^\top(q)\bigr)^{-1} A(q)\right) F(q)$$

#### 국소 최솟값(Local Minima)의 발생 원인과 Rimon–Koditschek 내비게이션 함수
인력과 척력의 단순 합 $F(q) = F_{\text{att}}(q) + \sum_i F_{\text{rep}, i}(q)$는 목표가 아닌 지점($q \ne q_{\text{goal}}$)에서도 **인력과 척력이 정확히 상쇄($F(q)=0$)되고 헤시안 $\nabla^2 U(q) \succ 0$인 국소 최솟값(Local Minimum)**을 쉽게 만든다(예: U자형 오목 장애물, 두 장애물 사이 좁은 입구). 또한 목표가 장애물 영향 반경 $d_0$ 안에 있으면 목표 자체에서 $F_{\text{rep}}(q_{\text{goal}}) \ne 0$이 되어 최솟값이 목표에서 밀려난다(GNRON 문제).

이를 수학적으로 근본 해결한 개념이 **내비게이션 함수(Navigation Function)** $\varphi(q): \mathcal{C}_{\text{free}} \to [0, 1]$이다. $\varphi(q)$는 다음 4가지 조건을 만족해야 한다.
1. **매끄러움(Smoothness)**: $\mathcal{C}_{\text{free}}$에서 최소 $C^2$ 이상 미분 가능(헤시안 존재).
2. **경계 균일 최대값**: 모든 장애물 경계 $\partial \mathcal{C}_{\text{obs}}$에서 동일한 최댓값(예: $\varphi = 1$)을 가짐 → 경계에서 내부를 향하는 법선 그래디언트 보장.
3. **유일한 최솟값(Polar)**: $\mathcal{C}_{\text{free}}$ 전체에서 오직 $q_{\text{goal}}$만 극소점($\varphi(q_{\text{goal}}) = 0$).
4. **모스 함수(Morse Function)**: 모든 임계점($\nabla \varphi(q) = 0$)에서 헤시안 $\nabla^2 \varphi(q)$가 비특이(Full Rank). → 장애물 위상 때문에 불가피하게 생기는 안장점(Saddle Point)으로 수렴하는 초기 상태 집합의 측도(Measure)가 **0**이 되어, **거의 모든(Almost Every) 초기 상태에서 전역적으로 $q_{\text{goal}}$에 수렴**함이 보장된다!

**Rimon–Koditschek (1992) Sphere World 구성식**: 반지름 $R$인 구 내부에 반지름 $r_i$, 중심 $q_i$인 구형 장애물들이 있는 Sphere World에서 목표 거리 함수 $\gamma_d(q) = \Vert q - q_{\text{goal}} \Vert^2$와 장애물 곱 함수 $\beta(q) = (R^2 - \Vert q \Vert^2) \prod_{i=1}^M (\Vert q - q_i \Vert^2 - r_i^2)$를 조합해 다음과 같이 구성한다.

$$\varphi(q) = \frac{\gamma_d(q)}{\left(\gamma_d^\kappa(q) + \beta(q)\right)^{1/\kappa}} \in [0, 1]$$

매개변수 $\kappa > 0$를 충분히 크게 잡으면 모든 장애물 근처의 국소 최솟값이 안장점으로 밀려나 유일한 최솟값 $q_{\text{goal}}$만 남는다. 더 나아가 Rimon과 Koditschek은 **별 모양 장애물 세계(Star World)**를 미분동형사상(Diffeomorphism)으로 모델 Sphere World에 매핑함으로써, 임계점의 개수와 Morse 지수를 그대로 보존한 채 훨씬 일반적인 형상으로 확장할 수 있음을 보였다.

---

### 4.5 비선형 궤적 최적화와 경로 평활화 (Nonlinear Optimization & Smoothing)
모션 계획 전체를 비선형 최적화(NLP, 예: SQP) 문제로 직접 정식화할 수 있다(Eq. 10.6–10.12).

$$\min_{u(t),\, q(t),\, T} \; J\bigl(u(t), q(t), T\bigr)$$

$$\text{subject to} \quad \dot{x}(t) = f(x(t), u(t)),\quad u(t) \in \mathcal{U},\quad q(t) \in \mathcal{C}_{\text{free}},\quad x(0) = x_{\text{start}},\quad x(T) = x_{\text{goal}}$$

무한 차원 함수 $q(t), u(t)$를 유한 개 설계 변수(다항식, 스플라인, 푸리에 계수, 구간 상수 입력 등)로 이산화하는 3가지 대표 전략:
1. **궤적 $q(t)$만 파라미터화**: 역동역학으로 $u(t)$를 직접 계산. $m=n$ 완전 구동 로봇에만 적용 가능($m<n$ 불가).
2. **제어 $u(t)$만 파라미터화 (Single Shooting)**: 동역학을 순방향 적분해 $x(t)$ 계산. 변수 수는 적으나 초기 구간 계수 변화가 끝점 상태에 극도로 민감(비선형성 증폭).
3. **$(q(t), u(t))$ 동시 파라미터화 (Direct Collocation / Transcription)**: 변수와 등식 제약($\dot{x}_k = f(x_k, u_k)$)이 늘어나지만 희소(Sparse) 야코비안 구조를 가져 수치 안정성이 뛰어나고 현대 궤적 최적화의 주류다.

- **전역 계획 + 후처리 평활화 (Smoothing) 하이브리드 파이프라인**:
  비선형 최적화는 비볼록 충돌 제약 때문에 나쁜 초기값에서 국소해에 갇히기 쉽다. 반면 RRT/PRM은 전역 경로를 잘 찾지만 경로가 톱니처럼 거칠다(Jerky). 따라서 **샘플링 계획기로 전역 충돌 회피 초기 경로를 얻은 뒤**, 다음 두 방법으로 평활화한다:
  1. **비선형 최적화 평활화**: RRT 경로를 초기 추정치로 주고 최소 토크 변화율 비용 $J = \frac{1}{2}\int_0^T \dot{u}^\top(t)\dot{u}(t)\,dt$ 등을 최소화.
  2. **분할 및 재연결 (Subdivide and Reconnect / Shortcutting)**: 경로 위 두 점을 무작위 또는 재귀적으로 골라 국소 계획기로 무충돌 직선 연결이 가능하면 중간 우회 구간을 단축 치환.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. $A^*$에서 허용성($h(n) \le h^*(n)$)이 깨져 $h(n) > h^*(n)$이면 구체적으로 어떤 일이 벌어지는가? 또한 $h(n) = h^*(n)$일 때와 $h(n) = 0$일 때 탐색 노드 수는 어떻게 달라지는가?**
> - *생각해볼 점*: 위 최적성 증명의 5단계 부등식 $f(n_m) \le C^*$에서 $h(n_m) > h^*(n_m)$이라면 어떤 단계가 무너지는가?
> - *핵심 힌트 및 해설*: 만약 최적 경로 위 중간 노드 $n_m$의 휴리스틱이 과대평가되어 $g^*(n_m) + h(n_m) > g(n_g) > C^*$가 되면, `OPEN`에서 차선 목표 $n_g$가 $n_m$보다 먼저 선택되어 **최적이 아닌 경로를 반환하고 종료**한다. 반대로 $h_1(n) \le h_2(n) \le h^*(n)$인 두 허용 휴리스틱이 있으면, 더 큰 $h_2$가 $h_1$을 지배(Dominate)하여 확장 노드 수를 줄인다. 극단적으로 $h = h^*$이면 최적 경로 위 노드만 확장하고, $h = 0$이면 Dijkstra가 되어 모든 방향을 균일 탐색한다.

> **고민 2. RRT에서 왜 보로노이 편향(Voronoi Bias)이 "균일 샘플링"과 결합될 때만 빠르게 탐색하는가? 만약 목표 편향(Goal Bias)을 90%로 너무 크게 잡으면 어떤 부작용이 생기는가?**
> - *생각해볼 점*: 장애물이 목표 바로 앞을 막고 있는 환경(예: 버그 트랩, ㄷ자 벽)에서 $x_{\text{samp}} = x_{\text{goal}}$을 90% 확률로 뽑는 상황을 상상해보라.
> - *핵심 힌트 및 해설*: 목표 편향이 과도하면 샘플의 대부분이 목표 뒤편 벽 너머에 집중되어 트리가 벽 앞의 **단일 노드 $x_{\text{nearest}}$만 반복 선택**하게 되고, 벽을 돌아가는 옆 공간의 보로노이 셀이 샘플을 거의 받지 못해 탐색이 사실상 마비된다(일종의 포텐셜 필드 국소 최솟값과 동일한 정체). 그래서 실무에서는 목표 편향을 **5~10%** 정도로 작게 유지해 보로노이 편향의 전역 탐색 능력을 살린다.

> **고민 3. 비홀로노믹 자동차 로봇에서 RRT의 `x_nearest` 거리 함수로 단순 유클리드 거리 $\sqrt{\Delta x^2 + \Delta y^2 + w\Delta\theta^2}$를 쓰면 왜 탐색 성능이 급격히 떨어지는가?**
> - *생각해볼 점*: Fig. 10.18처럼 목표 자세 $x_{\text{samp}}$에서 옆으로 1m 떨어진 차와, 똑바로 뒤로 2m 떨어진 차 중 어느 쪽이 실제로 도달하기 쉬운가?
> - *핵심 힌트 및 해설*: 유클리드 거리는 **옆으로 1m 떨어진 차**를 더 가깝다고 판정하지만, 자동차는 횡방향 이동 구속($-\sin\theta\dot{x}+\cos\theta\dot{y}=0$) 때문에 옆으로 1m 가려면 복잡한 평행주차 기동이 필요하다. 반면 뒤로 2m 떨어진 차는 직진 한 번으로 도달한다. 이처럼 메트릭이 시스템의 국소 도달 가능성(Sub-Riemannian / Dubins / Reeds–Shepp 거리)과 어긋나면 RRT가 도달 불가능한 노드를 계속 확장하려 시도하며 시간을 낭비한다.

> **고민 4. 인공 포텐셜 필드에서 장애물 영향 반경 $d_0$ 안에 목표 $q_{\text{goal}}$이 놓이면 왜 로봇이 목표에 영원히 도달하지 못하는가(GNRON 문제)? 수식을 어떻게 수정하면 해결되는가?**
> - *생각해볼 점*: $q = q_{\text{goal}}$을 대입했을 때 $F_{\text{att}}(q_{\text{goal}})$과 $F_{\text{rep}}(q_{\text{goal}})$의 값을 각각 계산해보라.
> - *핵심 힌트 및 해설*: $q = q_{\text{goal}}$에서 $F_{\text{att}} = 0$이지만, $d(q_{\text{goal}}) < d_0$이면 $F_{\text{rep}}(q_{\text{goal}}) \ne 0$이므로 총 힘 $F(q_{\text{goal}}) \ne 0$이 되어 목표점이 평형점조차 되지 못한다(장애물 반대쪽으로 밀려난 지점에서 정지). 이를 해결하려면 Ge & Cui(2000)의 수정 척력 포텐셜처럼 목표 거리 인자 $\Vert q - q_{\text{goal}} \Vert^m$ ($m \ge 2$)을 척력 항에 곱해 $U_{\text{rep}}^{\text{mod}}(q) = \frac{1}{2}k_r\left(\frac{1}{d(q)} - \frac{1}{d_0}\right)^2 \Vert q - q_{\text{goal}} \Vert^m$로 정의하면, 목표에 접근할수록 척력이 자연스럽게 $0$으로 사라지면서 장애물 회피와 목표 도달을 동시에 달성한다.

> **고민 5. 직접 검증해보기 — Rimon–Koditschek 내비게이션 함수 $\varphi(q)$가 장애물 경계($\beta(q) \to 0$)와 목표($\gamma_d(q) \to 0$)에서 각각 어떤 값을 가지며, 왜 안장점(Saddle Point)은 절대 없앨 수 없는가?**
> - *생각해볼 점*: $\varphi(q) = \frac{\gamma_d}{(\gamma_d^\kappa + \beta)^{1/\kappa}}$에 $\beta=0$과 $\gamma_d=0$을 대입해보고, 2D 원형 장애물 앞쪽에서 시작해 목표(장애물 정반대편)로 향하는 대칭 경로를 상상해보라.
> - *핵심 힌트 및 해설*: $\gamma_d(q)=0$($q=q_{\text{goal}}$)이면 $\varphi(q_{\text{goal}})=0$이고, 장애물 경계 $\beta(q)=0$이면 $\varphi(q) = \gamma_d / (\gamma_d^\kappa)^{1/\kappa} = 1$로 모든 경계가 정확히 높이 $1$에 맞춰진다. 한편 구멍(장애물)이 $M$개 뚫린 공간에서 경계는 높고 목표만 낮은 매끄러운 함수를 만들면, 대수위상수학(Morse 부등식 / Poincaré–Hopf 정리)에 의해 장애물마다 **최소 1개의 안장점(Saddle Point)**이 필연적으로 존재한다(왼쪽으로 돌아갈지 오른쪽으로 돌아갈지 갈리는 분기점). 따라서 내비게이션 함수의 핵심 목표는 안장점을 없애는 것이 아니라, **모든 비목표 임계점이 국소 최솟값이 아닌 비퇴화 안장점이 되도록 보장**하는 것이다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 9 & Ch. 11과의 직렬 결합**: Ch. 10의 기하학적 경로 $q(s)$ → [[book-modern-robotics-ch09|Ch. 9 시간 할당]] $s(t)$ → [[book-modern-robotics-ch11|Ch. 11 피드백 제어]](Computed Torque / 임피던스)로 이어지는 고전 로보틱스 계획-제어 아키텍처를 완성한다.
- **[[book-modern-robotics-ch13|Ch. 13 바퀴형 모바일 로봇]] 계획**: 본 챕터의 RRT 국소 계획기와 격자 이산 제어 계획은 Ch. 13의 **Dubins / Reeds–Shepp 최단 곡선**과 결합해 비홀로노믹 자율주행 경로 계획의 핵심 엔진이 된다.
- **최신 안전 제어(CBF) 및 다중 로봇 계획(MRTA/TAMP)과의 연결**:
  - 인공 포텐셜 필드의 실시간 장애물 회피 철학은 현대 제어에서 **제어 배리어 함수(CBF-QP, [[paper-2019-ames-cbf-theory|Ames et al., 2019]])**로 수학적 엄밀성(전방 불변성)을 갖추며 진화했다.
  - 다중 에이전트 환경에서는 단일 로봇 C-space 계획이 작업 할당(**MRTA**, [[paper-2025-dai-hetero-mrta|Dai et al., 2025]]) 및 다중 에이전트 경로 탐색(MAPF/CBS)으로 확장된다.

## 7. 핵심 정리 체크리스트
- [ ] 병진 로봇의 C-space 장애물을 민코프스키 합 $\mathcal{B} \oplus (-\mathcal{A}_0)$으로 유도하고, 구체 근사 부호 거리 하한이 왜 보수적인지 설명할 수 있다.
- [ ] $A^*$에서 허용 휴리스틱($h(n) \le h^*(n)$)이 첫 목표 확장 시 전역 최적 경로를 보장함을 귀류법으로 증명할 수 있다.
- [ ] RRT의 보로노이 편향 메커니즘과, RRT\*의 최적 부모 선택·리와이어링 수식이 점근적 최적성을 만드는 원리를 설명할 수 있다.
- [ ] 유한 영향 반경 $d_0$를 갖는 척력 포텐셜의 그래디언트를 직접 미분하고, 작업 공간 척력을 자코비안 전치 $J_i^\top F'_{ij}$로 관절 토크에 매핑할 수 있다.
- [ ] 포텐셜 필드의 국소 최솟값 한계와 Rimon–Koditschek 내비게이션 함수의 4가지 Morse 조건을 비교 설명할 수 있다.
