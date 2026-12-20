---
id: "paper-2025-dai-hetero-mrta"
type: "paper"
title: "Heterogeneous Multi-robot Task Allocation and Scheduling via Reinforcement Learning"
authors: ["Weiheng Dai", "Utkarsh Rai", "Jimmy Chiun", "Yuhong Cao", "Guillaume Adrien Sartoretti"]
year: 2025
venue: "IEEE RA-L"
venue_tier: "SCIE"
doi: "10.1109/LRA.2025.3534682"
url: "https://doi.org/10.1109/LRA.2025.3534682"
pdf_path: "library/papers/2025_dai_heterogeneous_multi_robot_task_allocation_scheduling_rl.pdf"
method: ["multi-agent-theory", "rl", "planning"]
platform: ["mobile", "uav", "general"]
system_scale: ["multi-heterogeneous"]
task: ["coordination", "navigation"]
keywords: ["MRTA", "ST-MR-TA", "RL", "MARL", "MHA", "CFM", "POMO", "MILP", "AWAR"]
summary: "서로 다른 능력 벡터(Trait)를 지닌 이종 멀티로봇 팀이 긴밀한 협업(Tight Cooperation)이 요구되는 공간 분산 작업을 수행하는 ST-MR-TA 문제에서, 양방향 Cross-Attention 인코더-디코더와 학습 시 교착 회피 메커니즘(CFM), POMO 기반 REINFORCE로 실시간 분산 정책(HeteroMRTA)을 학습해 최대 150대 로봇·500개 작업까지 Zero-shot 일반화를 입증한 IEEE RA-L 2025 논문입니다."
relations:
  - target: "book-modern-robotics-ch10-motion-planning"
    type: "textbook_foundation"
    label: "단일 계획 → 이종 스케줄링"
  - target: "paper-2019-ames-cbf-theory"
    type: "compares_with"
    label: "상위 할당 vs 하위 안전제어"
---

## 1. 한 줄 핵심 요약
> 서로 다른 능력 벡터(Trait Vector)를 지닌 **이종 멀티로봇 시스템(Heterogeneous MRS)**이 모든 필수 연합(Coalition) 로봇이 현장에 도착해야만 작업을 개시할 수 있는 **긴밀한 협업(Tight Cooperation) ST-MR-TA** 문제를 풀 때, 기존 중앙집중식 혼합 정수 계획법(MIP/MILP)은 조합 폭발과 교착 상태(Deadlock)로 인해 대규모 문제에서 수 시간 내에도 실행 가능한 해를 찾지 못합니다. 본 논문(Dai et al., IEEE RA-L 2025, **HeteroMRTA**)은 작업·로봇 그래프의 양방향 **Self/Cross-Attention 인코더-디코더**로 모든 이종 에이전트가 공유하는 분산 반응형 정책을 학습하고, 학습 단계에서만 **제약 플래시포워드 메커니즘(CFM)**과 **POMO 기반 자가 비교 REINFORCE**($\beta=10$ 롤아웃)를 결합해 교착을 원천 억제합니다. 소규모 MA-AT 환경($k_n \in [9,25], k_m \in [15,50]$)에서만 학습한 단일 정책이 재학습 없이 **최대 150대 로봇·500개 작업 규모**와 SA-BT/SA-AT 문제로 Zero-shot 일반화되며, Gurobi 기반 최신 MILP 솔버(CTAS-D) 대비 **100배 이상 빠른 계산 속도**와 동등 이상의 Makespan 및 100% 성공률을 달성합니다.

## 2. 대표 블록다이어그램 (HeteroMRTA Attention Encoder-Decoder & CFM-RL 루프)
<div class="diagram-card">
  <svg viewBox="0 0 860 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dai 2025 HeteroMRTA 양방향 Cross-Attention 인코더-디코더 및 CFM 강화학습 구조">
    <defs>
      <marker id="arr-dark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706" />
      </marker>
    </defs>

    <!-- Column 1: Observation Inputs -->
    <rect x="14" y="18" width="172" height="94" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="100" y="40" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">로봇 그래프 관측 N_i^t</text>
    <text x="100" y="58" text-anchor="middle" font-size="10.5" fill="#047857">크기: k_n × (k_b + 6)</text>
    <text x="100" y="75" text-anchor="middle" font-size="10" fill="#334155">Trait c_aj · 잔여/이동/대기 d</text>
    <text x="100" y="92" text-anchor="middle" font-size="10" fill="#334155">상대좌표 Δ(x,y) · 상태 e_j</text>

    <rect x="14" y="132" width="172" height="94" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="100" y="154" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a8a">작업+기지 관측 T_i^t</text>
    <text x="100" y="172" text-anchor="middle" font-size="10.5" fill="#1d4ed8">크기: (k_m+1) × (5+2k_b)</text>
    <text x="100" y="189" text-anchor="middle" font-size="10" fill="#334155">잔여요구 q̄_mj · 원요구 q_mj</text>
    <text x="100" y="206" text-anchor="middle" font-size="10" fill="#334155">상대좌표 · t_mj · d_mj · f_j</text>

    <!-- Column 2: Self-Attention Encoders -->
    <rect x="214" y="14" width="178" height="216" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="1.8" stroke-dasharray="5 3"/>
    <text x="303" y="34" text-anchor="middle" font-size="11.5" font-weight="800" fill="#334155">1) Self-Attention Encoder</text>

    <rect x="226" y="44" width="154" height="72" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.8"/>
    <text x="303" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">Agent Encoder</text>
    <text x="303" y="81" text-anchor="middle" font-size="10" fill="#475569">Linear(d=128) → MHA(h_N,h_N)</text>
    <text x="303" y="99" text-anchor="middle" font-size="10" font-weight="700" fill="#047857">출력: h'_N, Glimpse h̄_N</text>

    <rect x="226" y="138" width="154" height="72" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="303" y="158" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">Task Encoder</text>
    <text x="303" y="175" text-anchor="middle" font-size="10" fill="#475569">Linear(d=128) → MHA(h_T,h_T)</text>
    <text x="303" y="193" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8">출력: h'_T, Glimpse h̄_T</text>

    <!-- Column 3: Bidirectional Cross-Attention -->
    <rect x="418" y="14" width="176" height="216" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="506" y="34" text-anchor="middle" font-size="11.5" font-weight="800" fill="#4c1d95">2) Cross-Attention</text>

    <rect x="430" y="46" width="152" height="68" rx="8" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.6"/>
    <text x="506" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b21b6">Agent-Task Encoder</text>
    <text x="506" y="84" text-anchor="middle" font-size="10" fill="#475569">h'_NT = MHA(h'_N, h'_T)</text>
    <text x="506" y="100" text-anchor="middle" font-size="9.5" fill="#6d28d9">Q: 로봇 / K,V: 작업</text>

    <rect x="430" y="140" width="152" height="68" rx="8" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.6"/>
    <text x="506" y="160" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b21b6">Task-Agent Encoder</text>
    <text x="506" y="178" text-anchor="middle" font-size="10" fill="#475569">h'_TN = MHA(h'_T, h'_N)</text>
    <text x="506" y="194" text-anchor="middle" font-size="9.5" fill="#6d28d9">Q: 작업 / K,V: 로봇</text>

    <!-- Column 4: Decentralized Agent Decoder -->
    <rect x="622" y="14" width="224" height="216" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
    <text x="734" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">3) Decentralized Decoder</text>

    <rect x="634" y="44" width="200" height="44" rx="7" fill="#ffffff" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="734" y="62" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">상태 융합 (Decision Agent i)</text>
    <text x="734" y="78" text-anchor="middle" font-size="9.8" fill="#475569">h_ai = MLP([h'_NT(i), h̄_N, h̄_T])</text>

    <rect x="634" y="98" width="200" height="52" rx="7" fill="#ffffff" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="734" y="116" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">2-Layer Masked Cross-MHA</text>
    <text x="734" y="132" text-anchor="middle" font-size="9.8" fill="#475569">h'_ai = MHA(h_ai, h'_TN | M_i^t)</text>
    <text x="734" y="144" text-anchor="middle" font-size="9.2" fill="#b45309">Ability Mask M_i^t (불가 작업 -∞)</text>

    <rect x="634" y="160" width="200" height="56" rx="7" fill="#fef3c7" stroke="#d97706" stroke-width="1.6"/>
    <text x="734" y="178" text-anchor="middle" font-size="11" font-weight="800" fill="#92400e">Pointer Policy Layer</text>
    <text x="734" y="194" text-anchor="middle" font-size="10" fill="#78350f">p_θ(τ_t = j | o_i^t) = Softmax(u_ij)</text>
    <text x="734" y="209" text-anchor="middle" font-size="9.5" fill="#78350f">추론: RL(g.) / RL(s.10) · 기지(0) 포함</text>

    <!-- Bottom Strip: Training-only CFM & POMO-REINFORCE -->
    <rect x="14" y="252" width="406" height="84" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
    <text x="217" y="273" text-anchor="middle" font-size="12" font-weight="800" fill="#991b1b">학습 전용 교착 방지: Constrained Flashforward (CFM)</text>
    <text x="217" y="292" text-anchor="middle" font-size="10.2" fill="#7f1d1d">① Max-Task-Number 상한 (과도한 병렬 분산 억제)</text>
    <text x="217" y="308" text-anchor="middle" font-size="10.2" fill="#7f1d1d">② Ability Mask M_i^t (추론 시에도 유일하게 유지)</text>
    <text x="217" y="324" text-anchor="middle" font-size="10.2" fill="#7f1d1d">③ Flashforward 순서 탐색 (미래 스텝 관측 후 원 시점 소급 실행)</text>

    <rect x="442" y="252" width="404" height="84" rx="10" fill="#eef2ff" stroke="#4f46e5" stroke-width="1.8"/>
    <text x="644" y="273" text-anchor="middle" font-size="12" font-weight="800" fill="#312e81">학습 업데이트: POMO-Inspired REINFORCE (β = 10)</text>
    <text x="644" y="292" text-anchor="middle" font-size="10.2" fill="#3730a3">희소 종료 보상: R(Φ) = −T (Makespan) − W (AWAR, η=10)</text>
    <text x="644" y="308" text-anchor="middle" font-size="10.2" fill="#3730a3">동일 인스턴스 β회 롤아웃 평균 기준선: adv_i = R(Φ)_i − (1/β)Σ R(Φ)_l</text>
    <text x="644" y="324" text-anchor="middle" font-size="10.2" fill="#3730a3">정책 경사: ∇_θ L = −E [ adv · ∇_θ log p_θ(Φ | o^t) ] (Adam, lr=1e-5)</text>

    <!-- Arrows -->
    <line x1="186" y1="68" x2="226" y2="78" stroke="#059669" stroke-width="2" marker-end="url(#arr-dark)"/>
    <line x1="186" y1="176" x2="226" y2="174" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-blue)"/>
    <!-- Cross connections -->
    <line x1="380" y1="78" x2="430" y2="78" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr-purple)"/>
    <line x1="380" y1="174" x2="430" y2="174" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr-purple)"/>
    <line x1="380" y1="90" x2="430" y2="162" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="4 2" marker-end="url(#arr-purple)"/>
    <line x1="380" y1="162" x2="430" y2="90" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="4 2" marker-end="url(#arr-purple)"/>
    <!-- Cross to Decoder -->
    <line x1="582" y1="74" x2="634" y2="66" stroke="#d97706" stroke-width="2" marker-end="url(#arr-amber)"/>
    <line x1="582" y1="174" x2="634" y2="124" stroke="#d97706" stroke-width="2" marker-end="url(#arr-amber)"/>
    <line x1="582" y1="186" x2="634" y2="186" stroke="#d97706" stroke-width="1.6" stroke-dasharray="4 2" marker-end="url(#arr-amber)"/>
    <!-- Feedback from Decoder to Training boxes -->
    <path d="M 734 230 L 734 252" fill="none" stroke="#4f46e5" stroke-width="1.8" marker-end="url(#arr-dark)"/>
    <path d="M 420 294 L 442 294" fill="none" stroke="#dc2626" stroke-width="1.8" marker-end="url(#arr-dark)"/>
  </svg>
  <p class="diagram-caption">그림 1. Dai et al. (IEEE RA-L 2025) HeteroMRTA 전체 아키텍처 — Self-Attention, 양방향 Cross-Attention, Ability Mask 기반 분산 디코더, 그리고 학습 전용 CFM 및 POMO-REINFORCE 루프</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 기법의 한계와 본 논문의 초점
Gerkey와 Matarić의 **MRTA** 분류 체계에 따르면, 본 논문은 가장 난도가 높은 **ST-MR-TA** (Single-Task robots, Multi-Robot tasks, Time-Extended Assignment) 범주의 **이종 멀티로봇 시스템(MRS)** 협업 스케줄링 문제를 다룹니다.

- **긴밀한 협업(Tight Cooperation) 제약**: 작업은 하위 작업으로 분해될 수 없으며, 요구 능력 벡터를 충족하는 로봇 연합(Coalition)이 **모두 현장에 도착해야만 작업을 개시**할 수 있습니다. 먼저 도착한 로봇은 나머지 연합원이 도착할 때까지 유휴 대기(Idle Waiting)해야 하며, 작업 수행 시간 내내 현장에 머물러야 합니다.
- **교차 스케줄 의존성(Cross-Schedule Dependency)과 교착(Deadlock)**: 한 에이전트의 작업 선택과 도착 시각이 다른 모든 에이전트의 대기 시간 및 후속 스케줄에 연쇄적으로 결합됩니다. 특히 학습 초기나 대규모 문제에서는 로봇들이 서로 다른 미완료 작업에 과도하게 분산되어 **모든 로봇이 서로의 합류를 기다리며 영원히 진행되지 않는 교착 상태(Deadlock)**에 빠지는 치명적 문제가 발생합니다.
- **기존 방법론의 한계**:
  - **MIP/MILP** 기반 정밀 솔버(예: CTAS-D): 중앙집중식 일괄 최적화에 의존하며, 규모가 커지면 지수적 계산 복잡도와 교착 가능성 때문에 수 시간 내에도 실행 가능한 해(Feasible Solution)를 못 찾는 경우가 빈번합니다.
  - **메타휴리스틱(ACO 기반 SAS/TACO, PSO 등)**: 주로 소규모 연합이나 이진 요구 조건(BT)에 한정되며, 교착 복구(Backtracking) 비용이 크고 대규모 실시간 재계획에 부적합합니다.
  - **기존 딥러닝/GAT 스케줄러**: 단일 로봇 작업에 국한되거나, 동종(Homogeneous) 팀만 다루거나, 대규모 전문가 시연 데이터(모방학습, IL)를 필요로 합니다.

> **중요 검증 메모 (원문 범위 확인)**: 본 IEEE RA-L 2025 원문은 작업 간 **명시적 선후 제약 그래프(DAG Precedence Constraints)나 시간창(Time Windows)은 포함하지 않고**, 연합 구성과 도착 동기화로 발생하는 **교차 스케줄 의존성(Cross-Schedule Dependencies)** 최소화에 집중합니다(원문 Section III & VI에서 선후 제약·시간창은 향후 확장 과제로 명시).

### 3.2 핵심 기호 표 (Notation Table)

| 기호 (원문) | 차원 / 정의역 | 물리적 · 수학적 의미 |
| :--- | :--- | :--- |
| $\mathcal{S} = \{s_1, \dots, s_{k_s}\}$ | $\lvert \mathcal{S} \rvert = k_s$ | 이종 로봇 **종(Species)** 집합 (같은 종 내 로봇은 능력과 기지가 동일) |
| $\mathcal{N} = \{a_1, \dots, a_{k_n}\}$ | $k_n = \sum_{i=1}^{k_s} n_{s_i}$ | 전체 에이전트(로봇) 집합 ($n_{s_i}$: 종 $s_i$에 속한 로봇 수) |
| $\mathcal{P} = \{p_{s_1}, \dots, p_{s_{k_s}}\}$ | $\lvert \mathcal{P} \rvert = k_s$ | 각 종별 출발·복귀 **기지(Species Depot)** 집합 |
| $\mathcal{M} = \{m_1, \dots, m_{k_m}\}$ | $\lvert \mathcal{M} \rvert = k_m$ | 2D 영역 $[0, 1]^2 \subset \mathbb{R}^2$에 공간 분산된 **작업(Task)** 집합 |
| $k_b \in \mathbb{Z}_+$ | 스칼라 (실험: $k_b = 5$) | 고유 **능력(Skill / Trait)** 차원 수 |
| $\mathbf{c}_{a_j} = \mathbf{c}_{s_i}$ | $\mathbb{N}^{k_b}$ (실험: $\{0, 1\}^{k_b}$) | 로봇 $a_j \in s_i$의 능력 벡터 $[c_1^j, \dots, c_{k_b}^j]$ |
| $L \subseteq \mathcal{N},\; \mathbf{c}_L$ | $\mathbf{c}_L = \sum_{a \in L} \mathbf{c}_a \in \mathbb{N}^{k_b}$ | 특정 작업에 배정된 로봇 **연합(Coalition)**과 원소별 합 능력 벡터 |
| $\mathbf{q}_{m_j},\; \bar{\mathbf{q}}_{m_j}^t$ | $\mathbb{Z}_{\ge 0}^{k_b}$ (실험: $\{0, 1, 2\}^{k_b}$) | 작업 $m_j$의 초기 요구 능력 벡터 및 시점 $t$의 **잔여 요구 능력** ($\mathbf{q}_{m_j} - \mathbf{c}_L^t$) |
| $t_{m_j} \in \mathbb{R}_+,\; d_{m_j}$ | 스칼라 (실험: $t_{m_j} \in [0, 5]$) | 작업 $m_j$의 수행 소요 시간 및 관찰 에이전트로부터의 예상 이동 시간 |
| $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ | $\mathcal{V} = \mathcal{P} \cup \mathcal{M}$ | 작업·기지 완전 그래프 (간선 가중치: 유클리드 거리) |
| $\mathcal{G}_A = (\mathcal{N}, \mathcal{E}_A)$ | $\lvert \mathcal{N} \rvert = k_n$ | 전체 에이전트의 현재 작업 상태를 나타내는 에이전트 그래프 |
| $\Phi = \{\varphi_{a_1}, \dots, \varphi_{a_{k_n}}\}$ | 경로 집합 | 전체 해: 각 로봇의 기지 출발→작업 순회→기지 복귀 경로 $\varphi_{a_i} = (v_s, v_{i_1}, \dots, v_s)$ |
| $T,\; W,\; w_i,\; \eta$ | $\mathbb{R}_+$ ($\eta = 10$) | 전체 완료 시간(**Makespan** $T$), 평균 낭비 능력 비율(**AWAR** $W$), 작업별 낭비율 $w_i$, 미완료 페널티 $\eta$ |
| $o_i^t = \{\mathcal{T}_i^t, \mathcal{N}_i^t, \mathcal{M}_i^t\}$ | $k_g = 5+2k_b,\; k_a = k_b+6$ | 시점 $t$에서 로봇 $a_i$의 관측 (작업 행렬, 로봇 행렬, 이진 결정 마스크) |
| $\beta,\; \gamma$ | $\beta = 10$ | POMO-REINFORCE 동일 인스턴스 반복 롤아웃 수 $\beta$, 난이도 지표(작업 대 에이전트 비 $\gamma$) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 이종 ST-MR-TA 긴밀 협업 문제의 조합 최적화 정식화

원문 Section III의 **종-능력(Species-Traits) 모델**과 긴밀한 협업 규칙을 수학적 스케줄링 최적화 문제로 명시적으로 전개하면 다음과 같습니다. 각 작업 $m_j \in \mathcal{M}$에 배정되는 로봇 연합을 $L_j \subseteq \mathcal{N}$이라 하고, 로봇 $a_i$의 순차 방문 경로를 $\varphi_{a_i} = (v_0, v_1, \dots, v_{K_i}, v_0)$ ($v_0 = p_{s(a_i)} \in \mathcal{P}$, $v_r \in \mathcal{M}$)로 둡니다.

**1) 목적 함수 (Makespan 최소화)**

각 로봇 $a_i$가 기지 $p_{s(a_i)}$를 출발해 배정된 작업을 모두 수행하고 기지로 복귀할 때까지의 총 작업 시간을 $T_{a_i}$라 할 때, 전역 목적은 모든 로봇 중 최대 완료 시간(Makespan)을 최소화하는 것입니다.

$$\min_{\Phi = \{\varphi_{a_1}, \dots, \varphi_{a_{k_n}}\}} \; T(\Phi) = \max_{a_i \in \mathcal{N}} T_{a_i}$$

**2) 연합 능력 충족 제약 (Coalition Trait Satisfaction)**

작업 $m_j$를 개시하려면 배정된 연합 $L_j = \{a_i \in \mathcal{N} \mid m_j \in \varphi_{a_i}\}$의 능력 합이 작업 요구 벡터를 모든 능력 차원에서 원소별($\succeq$)로 충족해야 합니다.

$$\mathbf{c}_{L_j} = \sum_{a_i \in L_j} \mathbf{c}_{a_i} \succeq \mathbf{q}_{m_j}, \qquad \forall m_j \in \mathcal{M}$$

이는 실험 분류의 **가산형 작업(Additive Task, AT)** 조건이며, **이진형 작업(Binary Task, BT)**은 $q_{m_j}^{(r)} \in \{0, 1\}$이고 $\mathbf{c}_{a_i} \in \{0, 1\}^{k_b}$인 특수 경우로 자연스럽게 포함됩니다(즉, 필요한 각 능력을 최소 1대 이상 보유).

**3) 도착 시각 동기화 및 유휴 대기 제약 (Tight Cooperation & Arrival Synchronization)**

로봇 $a_i$가 작업 $m_j$에 도착하는 시각을 $t_{a_i, m_j}^{\text{arr}}$라 하면, 작업 $m_j$는 연합 $L_j$의 **가장 늦게 도착하는 로봇**이 도착한 시점에만 시작될 수 있으며, 모든 연합원은 수행 시간 $t_{m_j}$ 동안 동시에 현장에 머물러야 합니다.

$$s_{m_j} = \max_{a_i \in L_j} t_{a_i, m_j}^{\text{arr}}, \qquad f_{m_j} = s_{m_j} + t_{m_j}, \qquad \forall m_j \in \mathcal{M}$$

따라서 로봇 $a_i \in L_j$가 작업 $m_j$에서 낭비하는 **대기 시간(Waiting Time)**은 다음과 같이 결정됩니다.

$$w_{a_i, m_j}^{\text{wait}} = s_{m_j} - t_{a_i, m_j}^{\text{arr}} \ge 0$$

**4) 단일 작업 순차 전이 및 기지 복귀 제약 (ST-TA Route Conservation)**

로봇 $a_i$는 동시에 하나의 작업만 수행하므로(Single-Task, ST), 경로 $\varphi_{a_i}$ 상의 연속된 두 정점 $v_r \to v_{r+1}$ 사이의 이동 시각 관계는 등속 이동 속도 $v_{a_i}$ ($v = 0.2$)와 유클리드 거리로 결합됩니다.

$$t_{a_i, v_{r+1}}^{\text{arr}} = f_{v_r} + \frac{\Vert \mathbf{p}_{v_{r+1}} - \mathbf{p}_{v_r} \Vert_2}{v_{a_i}}, \qquad f_{v_0} = 0, \qquad T_{a_i} = t_{a_i, v_0}^{\text{arr}}$$

여기서 $\mathbf{p}_v = (x_v, y_v) \in [0, 1]^2$입니다.

**5) 교착 상태(Deadlock)의 수학적 발생 조건**

위 식에서 $s_{m_j}$는 연합원 전체의 도착 시각 최댓값에 의존하므로, 작업 집합 $\mathcal{M}_{\text{open}} \subseteq \mathcal{M}$에 대해 모든 로봇이 $\mathcal{M}_{\text{open}}$ 내의 작업들에 배정되어 대기 중이나 **어느 작업 $m_j \in \mathcal{M}_{\text{open}}$도 $\mathbf{c}_{L_j^{\text{assigned}}} \succeq \mathbf{q}_{m_j}$를 만족하지 못하면**, $\forall m_j \in \mathcal{M}_{\text{open}}$에 대해 $s_{m_j} = \infty$가 되어 전체 시스템이 영구 정지(Deadlock)합니다. 이 비선형 `max` 결합과 정수 연합 선택의 상호작용 때문에 MILP 정식화(예: CTAS-D)는 대규모 인스턴스에서 **NP-hard 지수 복잡도**를 보입니다.

---

### 4.2 사건 기반 분산 순차 의사결정(Sequential Decision-Making) 및 CFM 정식화

일괄 조합 최적화를 실시간 반응형 문제로 변환하기 위해, 본 논문은 **전역 통신(Global Communication) 하의 비동기 사건 기반 분산 순차 의사결정**으로 문제를 재정식화합니다.

#### Step 1: 비동기 의사결정 시점과 순차 조건부 선택 (Sequentially-Conditional Selection)
- 모든 로봇은 기지에서 출발하며, 현재 작업이 완료되는 **사건(Event)**이 발생할 때마다 다음 작업(또는 기지 복귀)을 독립적으로 선택합니다.
- 서로 다른 작업은 거의 동시에 끝나지 않으므로 서로 다른 작업의 연합들은 자연스럽게 **비동기(Asynchronous)**로 의사결정을 내립니다.
- 같은 작업을 함께 끝낸 연합 내 로봇들은 일반화 성능을 높이기 위해 **무작위 순서(Randomized Order)**로 한 명씩 의사결정을 내립니다. 한 로봇이 다음 작업을 선택하면 즉시 자신의 목표 위치와 해당 작업의 갱신된 잔여 요구량 $\bar{\mathbf{q}}_{m_j}^t$를 전역 브로드캐스트하므로, 다음 로봇은 앞선 선택들을 조건부로 반영해 연합을 형성·해체할 수 있습니다.

#### Step 2: 학습 안정화를 위한 제약 플래시포워드 메커니즘 (CFM)
환경 내 각 작업은 항상 4가지 상태 중 하나에 놓입니다: `empty`(배정/이동 로봇 없음), `open`(로봇이 배정되었으나 $\mathbf{c}_L^t \not\succeq \mathbf{q}_{m_j}$), `in-progress`(요구 충족되어 수행 중), `completed`(완료). 학습 초기 에이전트들은 병렬 처리를 과도하게 시도해 너무 많은 `empty` 작업을 동시에 `open` 상태로 만들어 교착에 빠지기 쉽습니다. 이를 해결하기 위해 원문은 학습 단계 전용 **CFM(Constrained Flashforward Mechanism)** 3요소를 도입합니다.

1. **최대 작업 수 전략 (Max-Task-Number Strategy)**: 현재 `open` 상태인 작업 수가 상한에 도달하면, 에이전트가 새로운 `empty` 작업을 여는 것을 금지하여 기존 `open` 작업의 연합 완성을 강제합니다.
2. **능력 마스크 (Ability Mask, $\mathcal{M}_i^t$)**: 로봇 $a_i$는 자신의 능력 벡터 $\mathbf{c}_{a_i}$가 해당 작업의 잔여 요구량 $\bar{\mathbf{q}}_{m_j}^t$를 **실제로 감소시킬 수 있는 작업만** 선택할 수 있습니다. 즉, 잔여 부족 능력 집합 $\mathcal{R}_j^t = \{r \in \{1,\dots,k_b\} \mid \bar{q}_{m_j, r}^t > 0\}$에 대해 다음 조건이 성립해야 합니다.

$$\mathcal{M}_{i, j}^t = \mathbb{I}\!\left(\, m_j \text{ is empty/open} \;\wedge\; \exists r \in \{1, \dots, k_b\} \text{ s.t. } \bar{q}_{m_j, r}^t > 0 \;\wedge\; c_r^i > 0 \,\right)$$

(예: 초음파 센서만 가진 로봇은 현재 카메라만 부족한 작업을 선택할 수 없습니다. 단, 모든 작업이 완료·진행 중이거나 기여할 작업이 없으면 기지 $j=0$으로 복귀할 수 있습니다.)

3. **플래시포워드 결정 순서 (Flashforward Decision Order)**: 위 1)·2) 제약 하에서 특정 로봇 $a_i$가 기존 `open` 작업 어디에도 기여할 수 없으면서 동시에 상한 때문에 새 `empty` 작업도 열 수 없는 막다른 상태에 놓일 수 있습니다.
   - 먼저 $a_i$의 결정을 현재 의사결정 스텝의 맨 끝으로 연기합니다. 그사이 같은 스텝의 다른 로봇들이 `open` 작업을 충족시키면 `open` 수가 줄어 $a_i$가 새 작업을 열 수 있게 됩니다.
   - 스텝 끝까지도 유효 행동이 없다면, $a_i$의 상태를 **동결(Freeze)**하고 **다음 의사결정 스텝(미래 시점)**으로 넘겨 다른 로봇들의 미래 선택을 관측한 뒤 재결정을 시도합니다.
   - 마침내 유효한 새 작업을 열 수 있게 되면, 대기 시간 손실을 막기 위해 그 최종 결정을 **원래 의사결정 시점으로 소급(Jump Back)하여 실행**합니다.
   - **핵심 효과**: (i) 교착을 피하는 유효한 의사결정 순열을 자동 탐색하고, (ii) 학습 중 다른 에이전트의 미래 행동을 간접 관측함으로써 **타 에이전트의 의도(Intent)를 예측**하도록 학습시킵니다. **추론(Inference) 시에는 1)과 3)을 모두 비활성화하고 오직 Ability Mask $\mathcal{M}_i^t$만 유지**하여 완전 분산 실시간 실행을 보장합니다.

#### Step 3: RL 관측·행동·보상 정식화 (원문 Eqs. 1–2)

**1) 관측 공간 (Observation Space)**

시점 $t$에서 의사결정 로봇 $a_i$의 관측은 $o_i^t = \{\mathcal{T}_i^t, \mathcal{N}_i^t, \mathcal{M}_i^t\}$입니다.

- **작업·기지 특징 행렬** $\mathcal{T}_i^t \in \mathbb{R}^{(k_m + 1) \times k_g}$, 여기서 $k_g = 5 + 2k_b$ ($k_b = 5$일 때 $k_g = 15$):

$$\mathcal{T}_{i, (j)}^t = \Big[\, \bar{\mathbf{q}}_{m_j}^t,\; \mathbf{q}_{m_j},\; x_{m_j} - x_{a_i},\; y_{m_j} - y_{a_i},\; t_{m_j},\; d_{m_j},\; f_j \,\Big] \in \mathbb{R}^{2k_b + 5}$$

차원 검증: $\bar{\mathbf{q}}_{m_j}^t \in \mathbb{R}^{k_b}$ (잔여 요구 능력), $\mathbf{q}_{m_j} \in \mathbb{R}^{k_b}$ (원 요구 능력), 상대 좌표 $(x_{m_j}-x_{a_i}, y_{m_j}-y_{a_i}) \in \mathbb{R}^2$, 수행 시간 $t_{m_j} \in \mathbb{R}$, 예상 이동 시간 $d_{m_j} \in \mathbb{R}$, 완료 플래그 $f_j \in \{0, 1\} \implies k_b + k_b + 2 + 1 + 1 + 1 = 5 + 2k_b$. 기지(Depot) 행에는 상대 좌표만 유지하고 나머지는 $0$으로 채웁니다.

- **에이전트 상태 행렬** $\mathcal{N}_i^t \in \mathbb{R}^{k_n \times k_a}$, 여기서 $k_a = k_b + 6$ ($k_b = 5$일 때 $k_a = 11$):

$$\mathcal{N}_{i, (j)}^t = \Big[\, \mathbf{c}_{a_j},\; \mathbf{d}_{a_j},\; x_{a_j} - x_{a_i},\; y_{a_j} - y_{a_i},\; e_j \,\Big] \in \mathbb{R}^{k_b + 6}$$

차원 검증: 능력 벡터 $\mathbf{c}_{a_j} \in \mathbb{R}^{k_b}$, 시간 벡터 $\mathbf{d}_{a_j} \in \mathbb{R}^{1 \times 3}$ (현재 작업 잔여 수행 시간, 다음 작업 도착까지 잔여 이동 시간, 도착 후 작업 개시까지의 대기 시간), 상대 좌표 $\in \mathbb{R}^2$, 현재 작업 상태 $e_j \in \{0\text{ (open)}, 1\text{ (in-progress)}\} \implies k_b + 3 + 2 + 1 = k_b + 6$.

**2) 행동 공간 (Action Space)**

파라미터 $\theta$를 공유하는 분산 정책 네트워크는 기지($0$)와 모든 작업($1, \dots, k_m$)에 대한 확률 분포를 출력합니다.

$$p_\theta(a \mid o_i^t) = p_\theta(\tau_t = j \mid o_i^t), \qquad j \in \{0, 1, \dots, k_m\}$$

완료·진행 중 작업 및 CFM/Ability Mask 위배 작업은 $\mathcal{M}_i^t$로 마스킹됩니다. 학습 시에는 확률적 샘플링을 수행하며, 추론 시에는 탐욕적 선택 `RL(g.)` ($\arg\max_j p_\theta$) 또는 10회 볼츠만(가중 무작위) 샘플링 중 최소 Makespan 해를 택하는 `RL(s.10)`을 사용합니다.

**3) 희소 종료 보상 및 AWAR (원문 Eqs. 1–2)**

에피소드 종료 시 전체 해 $\Phi$에 대해 Makespan $T$와 **평균 낭비 능력 비율(Average Wasted Ability Ratio, AWAR)** $W$를 결합한 희소 보상(Sparse Terminal Reward)을 부여합니다.

$$R(\Phi) = -T - W$$

$$W = \frac{1}{k_m} \sum_{j=1}^{k_m} w_j$$

$$w_j = \begin{cases} \dfrac{\sum_{r=1}^{k_b} \left\lvert c_{L_j}^{(r)} - q_{m_j}^{(r)} \right\rvert}{\sum_{r=1}^{k_b} q_{m_j}^{(r)}}, & \text{if } \mathbf{c}_{L_j} \succeq \mathbf{q}_{m_j}, \\[10pt] \eta, & \text{otherwise}, \end{cases}$$

여기서 $\eta = 10$은 교착 등으로 미완료된 작업에 부여하는 페널티로 $T$와 $W$의 스케일을 맞추는 역할을 하며, 학습 중 교착 종료 타임아웃은 $T_{\max} = 100$입니다.

> **수식 정밀 검증 메모**: 원문 Eq. (1)에는 합 기호 상한이 $W = \frac{1}{k_m} \sum_{i=1}^{k_n} w_i$로 인쇄되어 있으나, 바로 뒤 Eq. (2)의 $w_i$가 각 작업 $m_i$의 요구 능력 $q_{m_i}^{(j)}$에 대해 정의되고 $k_m$으로 평균을 취하므로 실제 의미는 전체 $k_m$개 작업에 대한 합 $\frac{1}{k_m}\sum_{j=1}^{k_m} w_j$입니다. 또한 $\mathbf{c}_{L_j} \succeq \mathbf{q}_{m_j}$일 때 $c_{L_j}^{(r)} \ge q_{m_j}^{(r)}$이므로 $\lvert c_{L_j}^{(r)} - q_{m_j}^{(r)} \rvert = c_{L_j}^{(r)} - q_{m_j}^{(r)}$는 **연합에 과잉 투입되어 다른 작업에 쓰이지 못한 잉여 능력의 총합**을 의미합니다.

---

### 4.3 HeteroMRTA 양방향 Attention 정책 네트워크 수식 유도 (원문 Eqs. 3–6)

네트워크는 모든 이종 에이전트가 파라미터 $\theta$를 공유하는 **Encoder–Decoder** 구조를 취합니다.

#### Step 1: 게이트 유닛이 결합된 Multi-Head Attention 기본 블록 (Eqs. 3–6)
질의(Query) 입력 $h^q$와 키-값(Key-Value) 입력 $h^{k,v}$에 대해 학습 가능한 사영 행렬 $W^Q, W^K, W^V$로 $Q, K, V$를 생성합니다.

$$Q = W^Q h^q, \qquad K = W^K h^{k,v}, \qquad V = W^V h^{k,v}$$

$Z$개의 어텐션 헤드(실험: $Z = 8$, 임베딩 차원 $d = 128$) 각각에 대해 스케일드 닷-프로덕트 어텐션을 계산하고 결합(Concat)한 뒤 출력 사영 행렬 $W^O$를 곱합니다.

$$\alpha_z = \text{Attention}(Q_z, K_z, V_z) = \text{Softmax}\!\left( \frac{Q_z K_z^\top}{\sqrt{d_k}} \right) V_z, \qquad z = 1, \dots, Z$$

$$\text{MHA}(h^q, h^{k,v}) = \text{Concat}(\alpha_1, \alpha_2, \dots, \alpha_Z)\, W^O$$

(원문 Eq. 5는 스케일 인자를 $\sqrt{d}$로 표기하며, MHA 출력 뒤에는 Layer Normalization과 **GLU(Gated Linear Unit)** 기반 피드포워드 층이 후속하여 비선형 표현력을 높입니다.)

#### Step 2: 4-모듈 Encoder (Self-Attention + 양방향 Cross-Attention + Glimpse)
1. **선형 임베딩**: 작업 행렬 $\mathcal{T}_i^t$와 로봇 행렬 $\mathcal{N}_i^t$를 각각 $d = 128$ 차원 임베딩 $h_{\mathcal{T}} \in \mathbb{R}^{(k_m+1)\times d}$, $h_{\mathcal{N}} \in \mathbb{R}^{k_n \times d}$로 사영합니다.
2. **Task Self-Attention & Global Task Glimpse**: 모든 작업 간 공간적·요구량 의존성을 학습하고 평균 풀링으로 전역 작업 요약(Glimpse) $\bar{h}_{\mathcal{T}}$를 추출합니다.

$$h'_{\mathcal{T}} = \text{MHA}(h_{\mathcal{T}}, h_{\mathcal{T}}) \in \mathbb{R}^{(k_m+1) \times d}, \qquad \bar{h}_{\mathcal{T}} = \frac{1}{k_m + 1} \sum_{j=0}^{k_m} h'_{\mathcal{T}, (j)} \in \mathbb{R}^d$$

3. **Agent Self-Attention & Global Agent Glimpse**: 로봇 팀 전체의 상태로부터 협업 후보와 암묵적 의도를 인코딩하고 전역 에이전트 요약 $\bar{h}_{\mathcal{N}}$을 추출합니다.

$$h'_{\mathcal{N}} = \text{MHA}(h_{\mathcal{N}}, h_{\mathcal{N}}) \in \mathbb{R}^{k_n \times d}, \qquad \bar{h}_{\mathcal{N}} = \frac{1}{k_n} \sum_{j=1}^{k_n} h'_{\mathcal{N}, (j)} \in \mathbb{R}^d$$

4. **양방향 Cross-Attention Encoder**: 로봇 관점에서 작업과의 정합성($h'_{\mathcal{NT}}$)과 작업 관점에서 가용 로봇 연합과의 정합성($h'_{\mathcal{TN}}$)을 상호 교차 인코딩합니다.

$$h'_{\mathcal{NT}} = \text{MHA}(h'_{\mathcal{N}}, h'_{\mathcal{T}}) \in \mathbb{R}^{k_n \times d}, \qquad h'_{\mathcal{TN}} = \text{MHA}(h'_{\mathcal{T}}, h'_{\mathcal{N}}) \in \mathbb{R}^{(k_m+1) \times d}$$

#### Step 3: 분산 Agent Decoder 및 Masked Pointer 출력
1. **의사결정 에이전트 상태 융합**: Agent-Task 컨텍스트 $h'_{\mathcal{NT}}$에서 현재 의사결정 로봇 $i$의 $i$번째 행 $h'^{(i)}_{\mathcal{NT}}$를 추출하고, 두 전역 요약($\bar{h}_{\mathcal{N}}, \bar{h}_{\mathcal{T}}$)과 결합한 뒤 MLP(선형 층)로 $d$차원을 유지합니다.

$$h_{a_i} = \text{MLP}\!\left( \text{Concat}\!\left( h'^{(i)}_{\mathcal{NT}},\; \bar{h}_{\mathcal{N}},\; \bar{h}_{\mathcal{T}} \right) \right) \in \mathbb{R}^d$$

2. **2층 Masked Cross-Attention 강화**: 융합된 에이전트 상태 $h_{a_i}$가 이진 마스크 $\mathcal{M}_i^t$ 하에서 Task-Agent 컨텍스트 $h'_{\mathcal{TN}}$에 2개 층의 MHA로 주의를 기울여 결정 표현 $h'_{a_i}$를 생성합니다.

$$h'_{a_i} = \text{MHA}\!\left( h_{a_i},\; h'_{\mathcal{TN}} \mid \mathcal{M}_i^t \right)$$

3. **Pointer 정책 층 (Masked Attention Logits)**: 최종 표현 $h'_{a_i}$를 질의로, 각 작업(및 기지)의 $h'_{\mathcal{TN}, (j)}$를 키로 사용하여 포인터 로짓(Attention Score) $u_{i,j}$를 계산하고, 마스크 $\mathcal{M}_{i,j}^t = 0$인 불가능 작업에 $-\infty$를 부여한 뒤 Softmax로 선택 확률을 산출합니다.

$$u_{i,j} = \begin{cases} \dfrac{(W_p^Q h'_{a_i})(W_p^K h'_{\mathcal{TN}, (j)})^\top}{\sqrt{d}}, & \text{if } \mathcal{M}_{i,j}^t = 1, \\[8pt] -\infty, & \text{if } \mathcal{M}_{i,j}^t = 0, \end{cases}$$

$$p_\theta(\tau_t = j \mid o_i^t) = \frac{\exp(u_{i,j})}{\sum_{l:\, \mathcal{M}_{i,l}^t = 1} \exp(u_{i,l})}$$

---

### 4.4 POMO 기반 자가 비교 REINFORCE 학습 정식화 (원문 Eqs. 7–8)

조합 최적화 문제에서는 보상이 에피소드 끝에서 한 번만 주어지는 **희소 공동 보상(Sparse Joint Reward)** $R(\Phi) = -T - W$이므로, 가치 함수 크리틱(Critic) $V_\phi(s)$를 따로 추정하는 Actor-Critic / PPO 계열(GAE 등)은 크리틱 근사 오차가 크고 학습이 불안정해지기 쉽습니다. 본 논문은 **POMO(Policy Optimization with Multiple Optima)**에서 영감을 얻어 **크리틱 없는 자가 비교(Self-Comparison) REINFORCE**를 채택합니다.

- **다중 롤아웃 기준선(Baseline) 구성**: 기존 POMO가 TSP에서 서로 다른 첫 번째 도시를 강제 선택하는 것과 달리, HeteroMRTA는 **동일한 문제 인스턴스에 대해 확률적 정책 $p_\theta$로 에피소드를 $\beta$회 독립 실행**합니다(실험: $\beta = 10$).
- **이점(Advantage) 계산 (원문 Eq. 7)**: 각 롤아웃 $i \in \{1, \dots, \beta\}$의 수익 $R(\Phi)_i$에서 동일 인스턴스의 평균 수익을 뺀 상대 이점을 계산합니다.

$$\text{adv}_i = R(\Phi)_i - \frac{1}{\beta} \sum_{l=1}^{\beta} R(\Phi)_l$$

- **정책 경사 손실 함수 (원문 Eq. 8)**:

$$\nabla_\theta L = -\mathbb{E}_{p_\theta(\Phi)}\!\left[ \text{adv} \cdot \nabla_\theta \log p_\theta(\Phi \mid o^t) \right]$$

여기서 전체 궤적 로그 확률은 연쇄 법칙에 의해 모든 의사결정 시점과 에이전트의 로그 확률 합 $\log p_\theta(\Phi \mid o^t) = \sum_{t, a} \log p_\theta(\tau_t \mid o_a^t)$로 분해됩니다.

**기준선 비편향성(Unbiasedness) 검증**: 각 롤아웃 $i$에 대해 나머지 롤아웃의 평균 $b_{-i}$(또는 고정 인스턴스 조건부 상수 기준선 $b$)는 $\Phi_i$와 독립이거나 상수 이동이므로, 확률 분포의 정규화 조건 $\sum_\Phi p_\theta(\Phi) = 1$을 미분하면 다음이 성립합니다.

$$\mathbb{E}_{p_\theta(\Phi)}\!\left[ b \cdot \nabla_\theta \log p_\theta(\Phi) \right] = b \sum_{\Phi} p_\theta(\Phi) \frac{\nabla_\theta p_\theta(\Phi)}{p_\theta(\Phi)} = b \,\nabla_\theta \sum_{\Phi} p_\theta(\Phi) = b \,\nabla_\theta (1) = \mathbf{0}$$

따라서 동일 인스턴스 평균 기준선은 정책 경사의 **기댓값을 왜곡하지 않으면서 분산을 획기적으로 낮추며**, $\beta = 10$으로 설정하면 일부 롤아웃이 교착(Deadlock)으로 저품질 보상을 받더라도 평균 대비 우수한 비-교착 궤적에 강한 양(+)의 이점이 부여되어 안정적으로 수렴합니다.

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

본 논문은 형식적 리아푸노프 증명 대신 **아키텍처의 대칭성(Symmetry), 제약 만족 메커니즘, 그리고 계산 복잡도 분석**을 통해 Zero-shot 일반화와 실시간성을 검증합니다.

### 5.1 순열 동변성·불변성 및 이동 불변성에 의한 Zero-Shot 확장성
고정 크기 MLP와 달리 HeteroMRTA의 모든 연산(노드별 선형 사영, Self/Cross-Attention, 평균 풀링 Glimpse, Pointer 내적)은 입력 집합 크기 $(k_n, k_m)$에 무관한 가중치 행렬($W^Q, W^K, W^V, W^O \in \mathbb{R}^{d\times d}$)만 사용합니다.

1. **작업 순열 동변성 (Task Permutation Equivariance)**: 작업 행렬의 행 순서를 임의의 치환 행렬 $\Pi_{\mathcal{T}}$로 섞어 $\Pi_{\mathcal{T}} \mathcal{T}_i^t$를 입력하면, Attention 행렬 곱의 성질에 의해 $h'_{\mathcal{T}}, h'_{\mathcal{TN}}$의 행도 $\Pi_{\mathcal{T}}$로 치환되고 평균 풀링 $\bar{h}_{\mathcal{T}}$는 불변이므로 출력 확률 분포 역시 정확히 $\Pi_{\mathcal{T}} p_\theta(\cdot \mid o_i^t)$로 대응됩니다.
2. **동료 에이전트 순열 불변성 (Teammate Permutation Invariance)**: 다른 에이전트들의 행 순서를 $\Pi_{\mathcal{N}}$으로 치환해도 Self-Attention과 Cross-Attention, 평균 풀링 $\bar{h}_{\mathcal{N}}$은 집합 연산이므로 의사결정 에이전트 $i$의 출력 정책 $p_\theta(\cdot \mid o_i^t)$은 완전히 불변입니다.
3. **공간 이동 불변성 (Translation Invariance)**: $\mathcal{T}_i^t$와 $\mathcal{N}_i^t$의 모든 위치 특징이 절대 좌표가 아닌 **상대 좌표** $(x_j - x_{a_i}, y_j - y_{a_i})$로 인코딩되므로, 작업 공간 전체의 평행 이동에 정책이 불변합니다.
4. **능력 차원 유연성**: 입력 차원에서 고정되는 유일한 파라미터는 고유 능력 수 $k_b = 5$이며, $k_b < 5$인 시나리오(예: $k_b = 3$)는 미사용 차원에 **Zero-Padding**을 적용해 추가 튜닝 없이 즉시 처리할 수 있습니다.

이 구조적 대칭성 덕분에 $(k_n \in [9,25], k_m \in [15,50])$에서 학습한 단일 모델이 **150대 로봇·500개 작업**까지 재학습 없이 Zero-shot 확장됩니다.

### 5.2 하드 제약 만족(Ability Mask)과 교착 회피(CFM)의 구분 검증
- **100% 보장되는 하드 제약**: 추론 시에도 유지되는 Ability Mask $\mathcal{M}_i^t$는 완료·진행 중 작업 및 잔여 요구 능력을 전혀 줄이지 못하는 작업의 로짓을 $-\infty$로 차단합니다. 따라서 정책 출력 확률 $p_\theta(\tau_t = j \mid o_i^t) = 0$이 수학적으로 보장되어 **무의미한 작업 방문이나 이미 완료된 작업 재방문이 0%로 원천 봉쇄**됩니다.
- **교착 회피에 대한 정밀 검증**: 추론 시에는 완전 분산 실행을 위해 CFM의 Max-Task-Number 상한과 Flashforward가 비활성화됩니다. 따라서 Ability Mask만으로는 이론적으로 100% 교착 불가능이 수학적 항등식으로 강제되지는 않습니다(실제로 Table II의 가장 까다로운 SA-AT $k_n=15, k_m=20$에서 단일 탐욕 디코딩 `RL(g.)`의 성공률은 **91%**입니다). 그러나 학습 중 CFM으로 타 에이전트 의도 예측과 비-분산(Non-scattering) 협업 패턴을 내재화한 덕분에, **`RL(g.)`는 MA-AT·SA-BT·대규모 테스트 전 구간에서 100% 성공률**을 기록하며, 10회 볼츠만 샘플링을 결합한 **`RL(s.10)`은 논문의 모든 테스트 벤치마크에서 100.0% 무교착 성공률**을 달성합니다.

### 5.3 계산 복잡도 분석 (Polynomial Attention vs. Exponential MILP)
원문 Section V.C.3의 분석에 따라, 에이전트 수 $k_n$, 작업 수 $k_m$, 고정 임베딩 차원 $d$에 대해 의사결정 1스텝당 네트워크 순전파 복잡도를 모듈별로 분해하면 다음과 같습니다.

- Task Self-Attention $\text{MHA}(h_{\mathcal{T}}, h_{\mathcal{T}})$: $\mathcal{O}\!\left((k_m + 1)^2 d\right) = \mathcal{O}(k_m^2 d)$
- Agent Self-Attention $\text{MHA}(h_{\mathcal{N}}, h_{\mathcal{N}})$: $\mathcal{O}(k_n^2 d)$
- 양방향 Cross-Attention $\text{MHA}(h'_{\mathcal{N}}, h'_{\mathcal{T}}),\; \text{MHA}(h'_{\mathcal{T}}, h'_{\mathcal{N}})$: $\mathcal{O}(k_n k_m d)$
- Decoder Masked Attention & Pointer Layer (단일 질의 $1 \times (k_m+1)$): $\mathcal{O}(k_m d)$

따라서 상수 $d$를 제외하면 **의사결정 1회당 지배적 시간 복잡도**는 다항 시간입니다.

$$\mathcal{T}_{\text{step}} = \mathcal{O}\!\left( k_n^2 + k_m^2 + k_m k_n \right)$$

반면 Gurobi 기반 MILP 솔버인 CTAS-D는 종 흐름(Species Flow) 정수화 및 경로·도착 동기화 조합 탐색으로 인해 $(k_n, k_m)$에 대해 **지수적(Exponential) 최악 시간 복잡도**를 갖습니다. 이로 인해 HeteroMRTA는 Python으로 구현되었음에도 C++ 기반 CTAS-D보다 **최소 2자릿수(100배 이상)**, ACO 휴리스틱(SAS/TACO)보다 **최소 10배 이상** 빠르게 해를 생성합니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)

- **핵심 가정 (Assumptions)**:
  1. **전역 통신 및 최신 상태 관측**: 각 에이전트는 의사결정 직전 모든 동료의 브로드캐스트(선택 작업, 위치, 잔여 시간)를 수신해 지연 없이 관측 행렬 $\mathcal{N}_i^t, \mathcal{T}_i^t$를 구성할 수 있다고 가정합니다.
  2. **결정론적 기구학 및 사전 정보**: 학습 환경에서 모든 로봇의 이동 속도는 상수($v = 0.2$)이며, 작업 위치·요구 능력·수행 시간 $t_{m_j}$가 사전에 알려져 있습니다.
  3. **고정 상한 능력 차원**: 학습된 정책은 최대 $k_b = 5$종의 고유 능력까지 처리 가능합니다($k_b < 5$는 Zero-padding 가능하나 $k_b > 5$는 재학습 필요).
- **이론적·구현적 한계 (Limitations)**:
  1. **선후 제약(DAG) 및 시간창(Time Window) 미포함**: 현재 버전은 작업 간 우선순위 그래프나 마감 시한 제약을 직접 다루지 않습니다(Section VI에서 향후 과제로 제시).
  2. **실환경 통신 지연 및 동역학 간극**: 실제 로봇 배치 시 통신 지연으로 인한 구식(Outdated) 정보 문제나 로봇 간 물리적 충돌 회피는 별도의 주기적 재계획(Interval-based Decision-making) 및 하위 안전 제어 계층이 보완해야 합니다.
  3. **단일 탐욕 추론의 극소수 교착 가능성**: 추론 시 CFM 상한을 제거하므로 극도로 빡빡한 SA-AT 조합($k_n=15, k_m=20$)에서는 `RL(g.)`가 9% 교착을 보일 수 있으며, 완전 무교착을 위해 `RL(s.10)` 다중 샘플링이 권장됩니다.

---

## 7. 실험 검증, 비교 분석 및 실무 포인트

### 7.1 학습 설정 및 테스트 벤치마크 구성
- **학습 환경 (Section V.A)**: **MA-AT(다중 능력 에이전트 + 가산형 작업) 시나리오에서만 단독 학습**. 매 에피소드마다 $k_m \in [15, 50]$, 종 수 $k_s \in [3, 5]$, 종당 로봇 수 $n_{s_i} \in [3, 5]$ ($k_n \in [9, 25]$)를 $[0,1]^2$에 균일 무작위 생성. $k_b = 5$, $t_{m_j} \in [0, 5]$, 작업 요구량 $\in \{0,1,2\}^5$, 에이전트 능력 $\in \{0,1\}^5$, $v = 0.2$, $T_{\max} = 100$. Adam 옵티마이저(초기 학습률 $r = 10^{-5}$, 2000 에피소드마다 $0.98$ 감쇠), $\beta = 10$, $\eta = 10$.
- **테스트 시나리오 3종 (각 50개 미관측 인스턴스, 재학습 없음)**:
  - **SA-BT**: 단일 능력(One-hot) 에이전트 + 이진 요구 작업 (소규모 연합)
  - **SA-AT**: 단일 능력 에이전트 + 가산 요구 작업 (**가장 복잡한 협업, ACO 계열 SAS/TACO 풀이 불가**)
  - **MA-AT**: 다중 능력 에이전트 + 가산 요구 작업 (잉여 능력 AWAR 최소화 중요)
- **비교 베이스라인**: `CTAS-D`(Gurobi MILP, C++, 시간 제한 600s/1800s/3600s), `SAS`·`TACO`(ACO 기반 메타휴리스틱, BT 전용), `Greedy`(동일 제약 하 최단거리 기여 가능 작업 선택).

### 7.2 핵심 정량 비교 결과 (원문 Table II & Table III)

> 참고: 원문은 실행 가능 해를 찾은 인스턴스만으로 평균 Makespan·AWT·AWAR을 산출하므로, 성공률이 낮은 CTAS-D는 쉬운 인스턴스만 평균에 포함되어 유리하게 집계되는 조건임에도 HeteroMRTA가 탁월한 우위를 보입니다.

**표 1. 중·소규모 3대 시나리오 핵심 성능 비교 (원문 Table II 발췌, 50개 인스턴스 평균)**

| 구성 $(k_n, k_s, k_m, k_b)$ | 방법 | SA-BT 성공률 / Makespan / 시간 | SA-AT 성공률 / Makespan / 시간 | MA-AT 성공률 / Makespan / AWAR / 시간 |
| :--- | :--- | :---: | :---: | :---: |
| $(9, 3, 20, 3)$ | CTAS-D (MILP) | 100% / **23.66** / 600s | 40% / **47.17** / 600s | 28% / **42.24** / **1.842** / 600s |
| $(9, 3, 20, 3)$ | SAS (ACO) | 100% / 27.41 / 25.6s | N/A | N/A |
| $(9, 3, 20, 3)$ | Greedy | 100% / 32.74 / **0.11s** | 100% / 64.45 / **0.07s** | 100% / 64.53 / 2.116 / **0.08s** |
| $(9, 3, 20, 3)$ | RL(g.) | 100% / 29.00 / 0.43s | **100%** / 54.74 / 0.34s | **100%** / 54.07 / 2.007 / 0.36s |
| $(9, 3, 20, 3)$ | RL(s.10) | 100% / 27.14 / 5.89s | **100%** / 50.65 / 3.37s | **100%** / 49.34 / 1.994 / 3.57s |
| $(15, 5, 20, 5)$ | CTAS-D (MILP) | 100% / **23.67** / 600s | 34% / 58.67 / 1800s | 36% / 35.92 / **1.855** / 1800s |
| $(15, 5, 20, 5)$ | RL(g.) | 100% / 28.74 / 0.62s | 91% / 62.99 / 1.16s | **100%** / 38.50 / 1.942 / 0.86s |
| $(15, 5, 20, 5)$ | RL(s.10) | 100% / 27.19 / 5.89s | **100%** / **57.45** / 11.06s | **100%** / **35.91** / 1.919 / 8.40s |
| $(25, 5, 50, 5)$ | CTAS-D (MILP) | 4% / — / 3600s | **0%** / — / 3600s | **0%** / — / — / 3600s |
| $(25, 5, 50, 5)$ | Greedy | 100% / 43.96 / **0.40s** | 100% / 91.66 / **0.67s** | 100% / 63.21 / 2.080 / **0.53s** |
| $(25, 5, 50, 5)$ | RL(g.) | **100%** / 37.00 / 1.52s | **100%** / 75.95 / 2.22s | **100%** / 50.16 / 1.911 / 1.63s |
| $(25, 5, 50, 5)$ | RL(s.10) | **100%** / **35.48** / 13.45s | **100%** / **70.52** / 22.18s | **100%** / **46.98** / **1.894** / 16.34s |
| $(50, 5, 50, 5)$ | CTAS-D (MILP) | 96% / **18.65** / 3600s | **0%** / — / 3600s | 14% / 39.76 / 2.042 / 3600s |
| $(50, 5, 50, 5)$ | Greedy | 100% / 27.15 / **0.74s** | 100% / 46.27 / **1.19s** | 100% / 35.17 / 2.110 / **0.98s** |
| $(50, 5, 50, 5)$ | RL(g.) | **100%** / 24.23 / 2.03s | **100%** / 39.43 / 3.08s | **100%** / 29.62 / 1.917 / 2.34s |
| $(50, 5, 50, 5)$ | RL(s.10) | **100%** / 22.87 / 19.14s | **100%** / **37.66** / 29.80s | **100%** / **27.98** / **1.914** / 23.43s |

**표 2. 초대규모 MA-AT Zero-Shot 일반화 결과 (원문 Table III, MILP/ACO 풀이 불가 영역)**

| 초대규모 테스트 구성 | 방법 | 성공률 | Makespan (평균 ± 표준편차) | AWT (평균 ± 표준편차) | 계산 시간 (s) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| $k_m = 200,\; k_n = 50,\; k_s = 5$ | Greedy | 100% | $114.98 \pm 24.95$ | $54.08 \pm 12.53$ | 9.94 |
| $k_m = 200,\; k_n = 50,\; k_s = 5$ | RL(g.) | 100% | $82.70 \pm 21.28$ | $36.56 \pm 9.73$ | **7.32** |
| $k_m = 200,\; k_n = 50,\; k_s = 5$ | RL(s.10) | 100% | **81.21 ± 20.66** | **36.11 ± 9.40** | 75.2 |
| $k_m = 500,\; k_n = 150,\; k_s = 10$ | Greedy | 100% | $86.78 \pm 9.51$ | $11.59 \pm 2.79$ | 62.6 |
| $k_m = 500,\; k_n = 150,\; k_s = 10$ | RL(g.) | 100% | $56.73 \pm 8.69$ | **8.69 ± 4.54** | **55.4** |
| $k_m = 500,\; k_n = 150,\; k_s = 10$ | RL(s.10) | 100% | **56.09 ± 8.80** | $8.93 \pm 4.55$ | 560.2 |
| $k_m = 500,\; k_n = 150,\; k_s = 5$ | Greedy | 100% | $97.74 \pm 20.01$ | **14.08 ± 4.79** | 109.62 |
| $k_m = 500,\; k_n = 150,\; k_s = 5$ | RL(g.) | 100% | $67.35 \pm 16.75$ | $15.67 \pm 10.82$ | **54.6** |
| $k_m = 500,\; k_n = 150,\; k_s = 5$ | RL(s.10) | 100% | **66.20 ± 16.48** | $15.66 \pm 10.78$ | 560.5 |

### 7.3 주요 분석 및 실물 드론 검증
- **최적성 격차 vs. 수렴 속도(Time-to-Quality)**:
  - 가장 단순한 SA-BT에서도 CTAS-D 정밀해 대비 최악의 경우에도 **23% 미만 최적성 격차**를 유지하면서 100배 이상 빠릅니다.
  - MA-AT ($k_n=25, k_s=5$) 수렴 속도 사례 연구에서 `RL(g.)`는 **1.6초**, `RL(s.10)`은 **16초** 만에 달성하는 Makespan에 CTAS-D가 도달하려면 20개 작업에서 **180초**, 30개 작업에서 **9,500초(약 2.6시간)**가 소요되었습니다.
  - 작업 대 로봇 비율이 높은 $(k_n=25, k_m=50)$에서 CTAS-D는 1시간(3600s) 제한 내 SA-AT·MA-AT 성공률이 **0%**로 붕괴하지만, HeteroMRTA는 **1.6~22초** 만에 100% 성공합니다.
- **디코딩·다양성 비교 관찰 (원문 내 비교 실험)**:
  - **Greedy vs. Boltzmann 10-Rollout (`RL(g.)` vs. `RL(s.10)`)**: 10배의 병렬·반복 비용으로 SA-AT $(15,20)$의 성공률을 91%→100%로 끌어올리고 Makespan을 평균 2~8% 추가 단축합니다.
  - **초대규모에서 `RL(g.)`가 Python Greedy보다 빠른 이유**: Table III의 $(k_m=500, k_n=150, k_s=5)$에서 `RL(g.)`는 **54.6초**로 Greedy(**109.62초**)의 절반 시간 만에 Makespan을 **31% 단축**합니다(97.74 → 67.35). 더 적은 대기·교체 단계와 벡터화된 텐서 추론 덕분입니다.
  - **종 다양성($k_s=10$ vs. $k_s=5$)**: 동일 $(k_m=500, k_n=150)$에서 종이 10개로 다양할수록 AWT와 Makespan이 모두 크게 감소합니다(66.20 → 56.09). *(참고: 8페이지 RA-L 논문 분량상 CFM/Cross-Attention/AWAR 개별 제거 정량 Ablation 표는 별도 수록되지 않고 본문에서 설계 근거와 정성적 역할이 분석됩니다.)*
- **실물 로봇 검증 (Section V.D, Fig. 3)**:
  - 실내 수색·구조 모의 환경에서 **STAR 시스템**을 활용해 **Crazyflie 드론 6대**를 고도(High/Low Altitude)가 다른 **2개 종(Species)**으로 구분하고, 공간 분산된 **6개 콘(작업)**에 대해 동적 연합 형성·해체 및 기지 복귀를 성공적으로 실증했습니다.
- **실무 구현 포인트**: 공식 코드(`github.com/marmotlab/HeteroMRTA`) 활용 시, 실제 로봇의 이종 능력(페이로드, 배터리, 센서 정밀도 등)을 $[0, 1]$ 범위로 정규화하여 Trait 벡터에 매핑하면 동일한 학습 가중치를 재사용할 수 있습니다. 또한 실환경 통신 지연에 대응하려면 사건 완료 시점 외에 **주기적 구간 재계획(Interval-based Replanning)**을 병행하는 것이 권장됩니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 보상 함수 $R(\Phi) = -T - W$에서 Makespan $T$만 최소화하지 않고 왜 평균 낭비 능력 비율 **AWAR**($W$) 항을 추가했을까요? 만약 $W$를 제거하고 $R(\Phi) = -T$로만 학습하면 MA-AT 환경에서 어떤 병리가 발생할까요?
> - *해설*: MA-AT 환경에서는 다중 능력(Multi-skill)을 가진 "만능형" 로봇이 단일 능력만 남은 작업에 합류해도 작업 개시 조건 $\mathbf{c}_L \succeq \mathbf{q}_{m_j}$ 자체는 충족됩니다. $W$ 페널티가 없으면 에이전트들이 능력을 과잉 투입(Over-staffing)하여 당장의 작업을 빨리 끝내려 하다가, 정작 그 잉여 능력이 꼭 필요한 다른 작업에서 연합이 지연되거나 교착에 빠집니다. 원문 실험에서도 CTAS-D가 다능력 로봇에 과도하게 의존하다가 대형 MA-AT에서 0% 성공률로 붕괴하는 반면, $W$로 정규화된 HeteroMRTA는 능력이 딱 맞는 효율적 연합을 동적으로 구성해 낮은 AWAR과 100% 성공률을 동시에 달성합니다.

> **고민 2.** CFM의 3번째 요소인 **Flashforward**는 학습 중 다른 에이전트의 "미래 선택"을 보고 결정을 내린 뒤 원래 시점으로 소급 실행합니다. 그렇다면 추론(Inference) 시에는 미래를 볼 수 없는데도 왜 학습된 정책이 분산 실행에서 교착을 피할 수 있을까요?
> - *해설*: Flashforward는 네트워크 입력 차원을 바꾸는 것이 아니라 **학습 궤적 분포와 의사결정 순열을 교착 없는 영역으로 유도**하는 역할을 합니다. 동결되었던 에이전트는 미래 시점의 갱신된 관측 $o_i^{t'}$에서 동료들이 어느 작업으로 수렴하는지 확인하며 보상을 받기 때문에, Self/Cross-Attention 인코더($h'_{\mathcal{N}}, h'_{\mathcal{NT}}$)가 동료들의 현재 위치·능력·잔여 시간만으로 **동료들의 향후 선택 의도를 암묵적으로 추론**하도록 가중치가 형성됩니다. 따라서 추론 시 Flashforward를 꺼도 동일한 네트워크가 과도한 병렬 분산을 스스로 자제합니다.

> **고민 3.** 원문은 왜 PPO + GAE 같은 Actor-Critic 대신 **동일 인스턴스 $\beta=10$회 롤아웃 기반 POMO-REINFORCE**를 선택했을까요? 또한 원문 Eq. (7)에서 롤아웃 $i$의 이점에 자기 자신 $R(\Phi)_i$가 평균에 포함되어 있는데, 이것이 경사 추정량에 미치는 영향은 무엇일까요?
> - *해설*: MRTA의 보상은 전체 스케줄 $\Phi$가 끝난 뒤에야 결정되는 희소 공동 보상이고, 상태 공간 크기 $(k_n, k_m)$가 매 에피소드 가변적이어서 가치 함수 크리틱 $V_\phi(s)$의 근사 오차가 매우 큽니다. 반면 동일 인스턴스를 $\beta$번 롤아웃해 평균을 빼는 자가 비교 기준선은 크리틱 없이도 인스턴스 난이도 편차를 정확히 상쇄합니다. 한편 $\frac{1}{\beta}\sum_{l=1}^{\beta} R(\Phi)_l$에 자기 자신 $R(\Phi)_i$가 포함되면 $\text{adv}_i = \frac{\beta - 1}{\beta}\left(R(\Phi)_i - \frac{1}{\beta-1}\sum_{l\neq i} R(\Phi)_l\right)$와 정확히 같아지므로, Leave-one-out 비편향 기준선 대비 단순한 양의 상수 스케일 $\frac{\beta-1}{\beta} = 0.9$만 곱해질 뿐 **완전히 비편향(Unbiased)**입니다.

> **고민 4.** 만약 본 논문의 HeteroMRTA를 확장하여 작업 간 **선후 제약(DAG Precedence Constraints, $(m_u, m_v) \in \mathcal{E}_{\text{prec}}$)**을 지원하려 한다면, 아키텍처의 어느 두 곳을 수정해야 할까요?
> - *해설*: 첫째, **Action Mask $\mathcal{M}_i^t$**에 선행 작업 완료 조건($\forall u \in \text{Pred}(m_j),\; f_u = 1$)을 논리곱으로 추가하면 선후 위반을 100% 하드 제약으로 차단할 수 있습니다. 둘째, 단순 마스킹만으로는 선행 작업이 병목(Critical Path)인지 정책이 미리 알지 못해 근시안적 선택을 하므로, **Task Self-Attention**에 DAG 인접/거리 행렬 기반의 어텐션 바이어스(또는 그래프 마스크)나 선행·후행 잔여 경로 길이(Critical Path Length) 특징을 $\mathcal{T}_i^t$에 추가해야 장기 스케줄링 최적성을 확보할 수 있습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **교과서 기반 (단일 모션 계획 → 이종 멀티로봇 스케줄링)**: [[book-modern-robotics-ch10-motion-planning]]이 다루는 단일 로봇 형상 공간(C-space) 경로 계획에서 한 계층 올라가, 복수의 이종 에이전트가 시간 축 위에서 동적 연합을 구성·해체하며 임무 전체의 Makespan을 최적화하는 상위 작업 할당·스케줄링(MRTA/TAMP) 문제를 학습 기반으로 해결합니다.
- **하위 안전제어 계층과의 결합**: 본 논문의 HeteroMRTA는 추상화된 등속 이동 모델 위에서 실시간 작업·연합 스케줄을 생성합니다. 실제 물리 드론·지상로봇 군집에서 장애물 회피, 로봇 간 충돌 방지, 동역학·배터리 안전 제약을 수학적으로 보장하려면 [[paper-2019-ames-cbf-theory]]의 제어 배리어 함수(CBF) 기반 안전 필터(ASIF)를 하위 제어 계층에 결합하는 계층적 멀티로봇 아키텍처로 통합할 수 있습니다.
- **후속 발전 방향**: 원문 Section VI에서 제시한 대로, 본 Attention-CFM 프레임워크에 시간창(Time Window), DAG 선후 의존성, 확률적 작업 시간 불확실성 및 간헐적 통신 환경에서의 부분 관측(POMDP) 대응을 통합하는 방향으로 연구가 확장되고 있습니다.
