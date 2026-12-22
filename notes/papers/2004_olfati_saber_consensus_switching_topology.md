---
id: "paper-2004-olfati-saber-consensus"
type: "paper"
title: "Consensus Problems in Networks of Agents With Switching Topology and Time-Delays"
authors: ["Reza Olfati-Saber", "Richard M. Murray"]
year: 2004
venue: "IEEE T-AC"
venue_tier: "SCIE-Top"
doi: "10.1109/TAC.2004.834113"
url: "https://doi.org/10.1109/TAC.2004.834113"
pdf_path: "library/papers/2004_olfati_saber_consensus_switching_topology.pdf"
method: ["multi-agent-theory", "control-nonlinear"]
platform: ["general", "mobile", "uav"]
system_scale: ["multi-homogeneous"]
task: ["coordination", "foundation"]
keywords: ["Consensus", "Graph Laplacian", "Balanced Digraph", "Switching Topology", "Time-Delay", "Fiedler Eigenvalue", "Common Lyapunov Function"]
summary: "방향 그래프(Digraph), 스위칭 토폴로지, 통신 지연이 있는 멀티에이전트 네트워크에서 선형 평균 합의(Average-Consensus)의 필요충분조건(Balanced Digraph), 거울 그래프 Fiedler 고유값 기반 수렴 속도, 공통 리아푸노프 함수 및 최대 허용 지연 한계 τ* = π/(2λ_n)를 확립한 분산 합의 이론의 기념비적 논문."
relations:
  - target: "paper-2025-dai-hetero-mrta"
    type: "compares_with"
    label: "동종 분산 합의 제어 vs. 이종 다중로봇 작업 할당"
  - target: "paper-2019-ames-cbf-theory"
    type: "compares_with"
    label: "분산 합의 제어와 제어 배리어 함수(CBF) 기반 안전성 결합"
---

## 1. 한 줄 핵심 요약
> 본 논문은 다수의 동적 에이전트(적분기 모델 $\dot{x}_i = u_i$)가 **방향성 통신 그래프(Directed Graph, Digraph)**, 링크 생성·단절이 일어나는 **스위칭 토폴로지(Switching Topology)**, 그리고 **통신 시간 지연(Time-Delays)**이 존재하는 환경에서 분산 프로토콜만으로 초기 상태의 산술 평균($\mathrm{Ave}(x(0))$)에 합의(Average-Consensus)하기 위한 엄밀한 필요충분조건을 규명한다. 핵심적으로 (1) 강연결 방향 그래프에서 평균 합의가 성립할 필요충분조건은 그래프가 **균형 그래프(Balanced Digraph, $\mathbf{1}^\top L = \mathbf{0}$)**임과 동치이며, (2) 불일치 벡터 $\delta = x - \alpha \mathbf{1}$에 대한 2차 에너지 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$가 임의의 스위칭 신호 하에서도 **공통 리아푸노프 함수(Common Lyapunov Function)**로 작동해 거울 그래프(Mirror Graph)의 Fiedler 고유값 $\lambda_2(\hat{G})$ 속도로 지수 수렴함을 증명한다. 또한 (3) 무방향 고정 그래프에서 균일 시간 지연 $\tau$가 있을 때 안정성 한계가 정확히 $\tau^* = \frac{\pi}{2\lambda_{\max}(L)}$임을 나이퀴스트(Nyquist) 판별법으로 유도하여, **수렴 성능($\lambda_2$)과 지연 강인성($1/\lambda_n$)·통신 비용 사이의 근본적 트레이드오프**를 정식화한다.

---

## 2. 대표 블록다이어그램 (Distributed Consensus & Switching/Delay Architecture)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Olfati-Saber & Murray (2004) 분산 합의 및 스위칭/시간지연 구조 블록다이어그램">
    <defs>
      <marker id="arrow-olfati-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-olfati-slate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <marker id="arrow-olfati-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
      <marker id="arrow-olfati-emerald" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Background Zone: Multi-Agent Communication Graph -->
    <rect x="16" y="16" width="320" height="296" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,4"/>
    <text x="176" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#334155">통신 토폴로지 G(t) = (V, E(t), A(t))</text>

    <!-- Switching Signal Box -->
    <rect x="34" y="50" width="284" height="44" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
    <text x="176" y="69" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">스위칭 신호 s(t) ∈ I_Γ (Balanced &amp; SC Digraphs)</text>
    <text x="176" y="85" text-anchor="middle" font-size="11" fill="#b45309">링크 단절/생성 · 통신 지연 τ_ij (e^{-τ_ij s})</text>

    <!-- Agent Nodes in Graph -->
    <circle cx="96" cy="152" r="24" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="96" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Agent i</text>
    <text x="96" y="164" text-anchor="middle" font-size="10" fill="#1d4ed8">x_i(t)</text>

    <circle cx="256" cy="142" r="24" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="256" y="139" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Agent j</text>
    <text x="256" y="154" text-anchor="middle" font-size="10" fill="#1d4ed8">x_j(t)</text>

    <circle cx="176" cy="248" r="24" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="176" y="245" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Agent k</text>
    <text x="176" y="260" text-anchor="middle" font-size="10" fill="#1d4ed8">x_k(t)</text>

    <!-- Directed edges -->
    <line x1="120" y1="146" x2="229" y2="142" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-olfati-blue)"/>
    <text x="176" y="136" text-anchor="middle" font-size="10" font-weight="600" fill="#1d4ed8">a_ij, τ_ij</text>
    <line x1="242" y1="162" x2="193" y2="227" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-olfati-blue)"/>
    <line x1="158" y1="230" x2="112" y2="174" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-olfati-blue)"/>
    <text x="176" y="298" text-anchor="middle" font-size="11" fill="#475569">이웃 집합 N_i = {v_j : (v_i, v_j) ∈ E}</text>

    <!-- Arrow from Graph to Distributed Protocol -->
    <line x1="336" y1="138" x2="378" y2="138" stroke="#475569" stroke-width="2" marker-end="url(#arrow-olfati-slate)"/>

    <!-- Distributed Protocol Block -->
    <rect x="382" y="76" width="224" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="494" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">분산 합의 프로토콜 (Protocol A1 / A2)</text>
    <text x="494" y="124" text-anchor="middle" font-size="11.5" fill="#1e40af">무지연: u_i = Σ_{j∈N_i} a_ij (x_j - x_i)</text>
    <text x="494" y="146" text-anchor="middle" font-size="11.5" fill="#1e40af">지연: u_i = Σ a_ij [x_j(t-τ) - x_i(t-τ)]</text>
    <line x1="400" y1="160" x2="588" y2="160" stroke="#bfdbfe" stroke-width="1"/>
    <text x="494" y="179" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">네트워크 동역학: ẋ = -L_k x</text>

    <!-- Arrow to Disagreement & Convergence -->
    <line x1="606" y1="138" x2="646" y2="138" stroke="#059669" stroke-width="2" marker-end="url(#arrow-olfati-emerald)"/>

    <!-- Disagreement Decomposition & Stability Block -->
    <rect x="650" y="34" width="194" height="120" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="747" y="56" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">상태 분해 및 공통 리아푸노프</text>
    <text x="747" y="78" text-anchor="middle" font-size="11.5" fill="#047857">x(t) = α·1 + δ(t)</text>
    <text x="747" y="98" text-anchor="middle" font-size="11" fill="#047857">α = Ave(x(0)) 불변 (1ᵀL = 0)</text>
    <text x="747" y="118" text-anchor="middle" font-size="11" fill="#047857">V(δ) = ½‖δ‖², V̇ ≤ -2λ₂(Ĝ)V</text>
    <text x="747" y="138" text-anchor="middle" font-size="11" font-weight="700" fill="#065f46">‖δ(t)‖ ≤ ‖δ(0)‖ e^{-κ* t}</text>

    <!-- Time-Delay Analysis Block -->
    <rect x="650" y="174" width="194" height="114" rx="10" fill="#fff7ed" stroke="#d97706" stroke-width="2"/>
    <text x="747" y="196" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">시간 지연 안정성 한계</text>
    <text x="747" y="218" text-anchor="middle" font-size="11" fill="#c2410c">G_τ(s) = (sI + e^{-τs}L)^{-1}</text>
    <text x="747" y="238" text-anchor="middle" font-size="11" fill="#c2410c">Nyquist: Γ(s) = e^{-τs}/s</text>
    <text x="747" y="258" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">안정 조건: τ &lt; τ* = π / (2λ_n)</text>
    <text x="747" y="276" text-anchor="middle" font-size="10.5" fill="#9a3412">τ = τ* 시 ω = λ_n 주기 진동</text>

    <!-- Arrow from Protocol to Delay Analysis -->
    <path d="M 606 168 L 626 168 L 626 230 L 646 230" fill="none" stroke="#d97706" stroke-width="1.8" marker-end="url(#arrow-olfati-amber)"/>

    <!-- Feedback Arrow from Disagreement back to Graph -->
    <path d="M 494 198 L 494 276 L 340 276" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arrow-olfati-slate)"/>
    <text x="418" y="266" text-anchor="middle" font-size="11" fill="#475569">상태 업데이트 x_i(t) 피드백</text>
  </svg>
  <p class="diagram-caption">그림 1. Olfati-Saber &amp; Murray (2004)의 분산 합의 네트워크 동역학, 스위칭 토폴로지 공통 리아푸노프 수렴 및 시간 지연 안정성 분석 구조</p>
</div>

---

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 연구 동기 및 기존 연구의 한계
멀티에이전트 시스템(MAS)—UAV 편대 비행, 분산 센서 융합, 위성 군집 자세 정렬, 플로킹(Flocking)—에서는 중앙 제어기 없이 각 에이전트가 **이웃(Neighbors)과의 국소 정보 교환**만으로 공통의 의사결정 값(Group Decision Value)에 도달하는 **합의 문제(Consensus Problem)**가 핵심이다.

기존 연구들은 대부분 **무방향(Undirected)·고정(Fixed) 그래프**를 가정했기 때문에 다음과 같은 이론적 공백이 존재했다.
1. **방향성 정보 흐름(Digraph)**: 실제 센서/통신망은 단방향 링크를 포함하며, 방향 그래프의 라플라시안(Graph Laplacian) $L$은 비대칭 행렬이라 $x^\top L x$가 양반정치(PSD)임을 보장할 수 없고, 단순 연결성만으로는 평균 합의($\mathrm{Ave}(x(0))$)가 달성되지 않는다.
2. **스위칭 토폴로지(Switching Topology)**: 이동 로봇은 장애물이나 통신 반경으로 인해 링크가 수시로 끊기고 생성된다. 두 라플라시안 행렬 $L_{k_1}, L_{k_2}$는 일반적으로 **가환(Commute)하지 않으므로** 하이브리드 시스템 $\dot{x} = -L_{s(t)} x$의 안정성 보장이 비자명하다.
3. **통신 시간 지연(Time-Delays)**: 네트워크 전송 지연 $\tau$가 존재할 때 수렴이 깨지는 임계 지연 값과 그래프 스펙트럼(고유값) 사이의 정확한 관계가 밝혀져 있지 않았다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 정의 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $G = (\mathcal{V}, \mathcal{E}, \mathcal{A})$ | 가중 방향 그래프 | 노드 집합 $\mathcal{V}=\{v_1,\dots,v_n\}$, 방향 간선 $\mathcal{E}\subseteq \mathcal{V}\times\mathcal{V}$, 인접 행렬 $\mathcal{A}=[a_{ij}]$ ($a_{ii}=0$) |
| $N_i$ | $\{v_j \in \mathcal{V} : (v_i, v_j) \in \mathcal{E}\}$ | 노드 $v_i$가 정보를 수신하는 이웃 집합 |
| $\deg_{\text{out}}(v_i), \deg_{\text{in}}(v_i)$ | $\sum_{j=1}^n a_{ij},\; \sum_{j=1}^n a_{ji}$ | 노드 $v_i$의 외차수(Out-degree) 및 내차수(In-degree) |
| $\Delta, L = \mathcal{L}(G)$ | $\mathbb{R}^{n\times n}$ | 외차수 대각행렬 $\Delta = \mathrm{diag}(\deg_{\text{out}}(v_i))$ 및 그래프 라플라시안 $L = \Delta - \mathcal{A}$ |
| $x(t), u(t)$ | $\mathbb{R}^n$ | 전체 에이전트 상태 벡터 및 분산 제어 입력 벡터 ($\dot{x}_i = u_i$) |
| $\chi(a), \mathrm{Ave}(a)$ | $\mathbb{R}^n \to \mathbb{R}$ | 목표 합의 함수 및 산술 평균 $\mathrm{Ave}(x) = \frac{1}{n}\sum_{i=1}^n x_i = \frac{1}{n}\mathbf{1}^\top x$ |
| $\alpha, \delta(t)$ | $\mathbb{R},\; \mathbb{R}^n$ | 평균 상태 $\alpha = \mathrm{Ave}(x)$ 및 그룹 불일치 벡터(Disagreement Vector) $\delta = x - \alpha\mathbf{1}$ ($\mathbf{1}^\top \delta = 0$) |
| $\hat{G} = \mathcal{M}(G)$ | 무방향 거울 그래프 | $G$의 역간선 집합 $\tilde{\mathcal{E}}$를 합친 무방향 그래프, 인접 행렬 $\hat{a}_{ij} = \frac{a_{ij}+a_{ji}}{2}$ |
| $\lambda_2(\hat{G}), \lambda_n(L)$ | $\mathbb{R}_{>0}$ | 거울 그래프의 대수적 연결도(Fiedler 고유값) 및 라플라시안 최대 고유값 $\lambda_{\max}(L)$ |
| $s(t) \in \mathcal{I}_{\Gamma_n}$ | 스위칭 신호 | 강연결·균형 방향 그래프 집합 $\Gamma_n$ 중 시점 $t$의 활성 토폴로지 인덱스 |
| $\tau_{ij}, \tau$ | $\mathbb{R}_{>0}$ | 간선 $e_{ij}$의 통신 지연 시간 및 균일 통신 지연 |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 분산 합의 프로토콜과 네트워크 동역학
각 에이전트가 단일 적분기 동역학 $\dot{x}_i(t) = u_i(t)$ (이산시간의 경우 $x_i(k+1) = x_i(k) + \epsilon u_i(k)$)을 따를 때, 논문은 두 가지 선형 분산 합의 프로토콜을 정식화한다.

1. **무지연 프로토콜 (Protocol A1, 고정/스위칭 토폴로지)**:

$$
u_i(t) = \sum_{v_j \in N_i(t)} a_{ij}(t)\bigl(x_j(t) - x_i(t)\bigr)
$$

2. **시간 지연 프로토콜 (Protocol A2, 고정 토폴로지)**:

$$
u_i(t) = \sum_{v_j \in N_i} a_{ij}\bigl(x_j(t - \tau_{ij}) - x_i(t - \tau_{ij})\bigr)
$$

프로토콜 (A1)을 전체 벡터 형태로 쓰면, 각 행 $i$에 대해 $-\bigl(\sum_{k \neq i} a_{ik}\bigr) x_i + \sum_{j \neq i} a_{ij} x_j$이므로 그래프 라플라시안 $L = \Delta - \mathcal{A}$ ($l_{ii} = \sum_{k \neq i} a_{ik}$, $l_{ij} = -a_{ij}$ for $j \neq i$)를 이용해 다음 선형 시스템(스위칭 시 하이브리드 시스템)으로 정리된다.

$$
\dot{x}(t) = -L x(t) \quad (\text{고정}), \qquad \dot{x}(t) = -L_{k} x(t),\;\; k = s(t) \quad (\text{스위칭})
$$

> **무방향 그래프에서의 경사 하강 해석**: 무방향 그래프($a_{ij} = a_{ji}$)에서는 **라플라시안 퍼텐셜(Laplacian Potential)** $\Phi_G(x) = \frac{1}{2}\sum_{i,j=1}^n a_{ij}(x_j - x_i)^2 = x^\top L x$를 정의할 수 있으며, $\nabla \Phi_G(x) = 2Lx$이므로 프로토콜 (A1)은 정확히 경사 하강 시스템 $\dot{x} = -\frac{1}{2}\nabla \Phi_G(x)$가 된다. 그러나 **방향 그래프에서는 $L \neq L^\top$이므로 $\Phi_G(x) = x^\top L x$가 부호 부정(Sign-Indefinite)일 수 있어** 단순 경사 해석이 불가능하다. 예를 들어 $2$-노드 방향 그래프 $G_2$ ($a_{12}=1, a_{21}=0$)에서 $L = \begin{bmatrix} 1 & -1 \\ 0 & 0 \end{bmatrix}$이면 $\Phi_{G_2}(x) = x_1^2 - x_1 x_2$는 부호가 일정하지 않다.

### 4.2 방향 그래프에서 평균 합의의 필요충분조건: 균형 그래프 (Balanced Digraph)
정의상 $L$의 모든 행의 합은 $0$이므로 $\mathbf{1} = (1,\dots,1)^\top$은 항상 고유값 $\lambda_1 = 0$에 대응하는 **우측 고유벡터(Right Eigenvector)**($L\mathbf{1} = \mathbf{0}$)이다. 따라서 $\mathrm{rank}(L) \le n-1$이다.

- **강연결성(Strong Connectivity)과 고유값 0의 단순성 (Theorem 1)**: $G$가 강연결(임의의 두 노드 사이에 방향 경로 존재)이면 $\mathrm{rank}(L) = n-1$이며 $\lambda_1 = 0$은 단순 고유값(Simple Eigenvalue)이다.
- **스펙트럼 위치 (Theorem 2, Gershgorin Disk)**: $L$의 $i$번째 행의 비대각 원소 절대값 합은 $\sum_{j \neq i} \lvert l_{ij}\rvert = \deg_{\text{out}}(v_i) = \Delta_{ii} = l_{ii}$이므로, Gershgorin 원판 정리(Gershgorin Disk Theorem)에 의해 $L$의 모든 고유값은 복소평면 우반면의 원판 $D(G) = \{z \in \mathbb{C} : \lvert z - d_{\max}(G)\rvert \le d_{\max}(G)\}$ 안에 놓인다($d_{\max} = \max_i \deg_{\text{out}}(v_i)$). 따라서 $-L$의 모든 비영 고유값은 엄밀히 음의 실수부($\mathrm{Re}(\lambda_k(-L)) < 0$, $k \ge 2$)를 가진다.

이제 강연결 방향 그래프에서 $\dot{x} = -Lx$의 극한값 $x^* = \lim_{t\to\infty} e^{-Lt} x(0)$을 유도하자. $-L$의 Jordan 분해 $-L = S J S^{-1}$에서 $\lambda_1 = 0$에 해당하는 첫 번째 블록만 $1$로 남고 나머지 $k \ge 2$ 블록은 $\mathrm{Re}(\lambda_k(-L)) < 0$에 의해 $t\to\infty$에서 $0$으로 소멸한다. $L w_r = 0$, $w_l^\top L = 0$, $w_l^\top w_r = 1$을 만족하는 우·좌 고유벡터 $w_r, w_l$에 대해(Theorem 3):

$$
R = \lim_{t\to\infty} \exp(-Lt) = w_r w_l^\top \in \mathbb{R}^{n\times n}
$$

여기서 $w_r = \frac{1}{\sqrt{n}}\mathbf{1}$로 정규화하면 극한 합의 상태는 다음과 같다.

$$
x^* = R x(0) = \frac{1}{\sqrt{n}}\bigl(w_l^\top x(0)\bigr)\mathbf{1}
$$

이 값이 모든 초기 상태 $x(0) \in \mathbb{R}^n$에 대해 정확히 산술 평균 $\mathrm{Ave}(x(0)) = \frac{1}{n}\mathbf{1}^\top x(0)$이 되기 위한 필요충분조건은 $\frac{1}{\sqrt{n}} w_l = \frac{1}{n}\mathbf{1}$, 즉 **$w_l = \frac{1}{\sqrt{n}}\mathbf{1} \iff \mathbf{1}^\top L = \mathbf{0}$**이다 (Theorem 5).

이제 $\mathbf{1}^\top L = \mathbf{0}$의 그래프 이론적 의미를 계산하자 (Theorem 6). 행렬 $L$의 $i$번째 열의 합은 다음과 같다.

$$
\sum_{j=1}^n l_{ji} = l_{ii} + \sum_{j \neq i} (-a_{ji}) = \deg_{\text{out}}(v_i) - \deg_{\text{in}}(v_i)
$$

따라서 모든 열의 합이 $0$ ($\mathbf{1}^\top L = \mathbf{0}$)인 것은 모든 노드에서 외차수와 내차수가 같은 **균형 그래프(Balanced Digraph)** 조건과 완벽히 동치이며, 이는 다시 입력 총합 보존 법칙 $\sum_{i=1}^n u_i = -\mathbf{1}^\top L x \equiv 0$과 동치이다.

$$
G\text{ is balanced }\bigl(\deg_{\text{out}}(v_i) = \deg_{\text{in}}(v_i),\;\forall i\bigr) \iff \mathbf{1}^\top L = \mathbf{0} \iff \sum_{i=1}^n u_i(t) \equiv 0 \iff \mathrm{Ave}(x(t)) \equiv \mathrm{Ave}(x(0))
$$

> **비균형 그래프 반례 및 일반화 (Corollary 2 & 3)**: 균형이 깨진 강연결 3-노드 그래프($\mathcal{E} = \{e_{12}, e_{23}, e_{31}, e_{13}\}$)는 합의에는 도달하지만 $x_i^* = \frac{x_1(0) + x_2(0) + 2x_3(0)}{4} \neq \mathrm{Ave}(x(0))$로 수렴한다. 일반적으로 비균형 그래프나 다중 속도 적분기($\gamma_i \dot{x}_i = u_i$)에서는 좌측 고유벡터 $\gamma$에 의한 가중 평균 $\alpha = \frac{\sum_i \gamma_i x_i(0)}{\sum_i \gamma_i}$로 수렴하며, 이는 항상 초기값들의 볼록 껍질(Convex Hull) 내부에 놓인다.

### 4.3 거울 그래프(Mirror Graph)와 불일치 동역학의 지수 수렴 속도
균형 그래프에서는 $\alpha = \mathrm{Ave}(x(t))$가 시간 불변량(Invariant)이므로 상태 벡터를 평균 성분과 직교하는 **그룹 불일치 벡터(Group Disagreement Vector)** $\delta(t)$로 분해할 수 있다.

$$
x(t) = \alpha \mathbf{1} + \delta(t), \qquad \mathbf{1}^\top \delta(t) = 0
$$

양변을 미분하고 $L\mathbf{1} = \mathbf{0}$을 적용하면 불일치 동역학은 $\dot{\delta} = -L\delta$를 따른다. 이제 방향 그래프 $G$에 대해 대칭 인접 행렬 $\hat{a}_{ij} = \hat{a}_{ji} = \frac{a_{ij} + a_{ji}}{2}$를 갖는 무방향 **거울 그래프(Mirror Graph)** $\hat{G} = \mathcal{M}(G)$를 정의하자.

균형 그래프 $G$의 라플라시안 대칭 파트 $L_s = \frac{1}{2}(L + L^\top)$의 대각 원소를 확인하면 $\hat{\Delta}_{ii} = \sum_j \frac{a_{ij}+a_{ji}}{2} = \frac{1}{2}(\deg_{\text{out}}(v_i) + \deg_{\text{in}}(v_i)) = \deg_{\text{out}}(v_i) = \Delta_{ii}$가 성립한다. 따라서 **균형 그래프일 때에 한해 라플라시안 연산 $\mathcal{L}$과 대칭화 연산 $\mathrm{Sym}$이 가환(Commute)**한다 (Theorem 7):

$$
L_s = \frac{1}{2}(L + L^\top) = \Delta - \frac{\mathcal{A} + \mathcal{A}^\top}{2} = \hat{\Delta} - \hat{\mathcal{A}} = \mathcal{L}(\hat{G}) = \hat{L}
$$

이 항등식 덕분에 임의의 벡터 $\delta$에 대해 반대칭 성분 $\delta^\top \frac{L - L^\top}{2} \delta = 0$이 소거되므로 $\delta^\top L \delta = \delta^\top \hat{L} \delta \ge 0$이 성립한다. 이제 2차 불일치 함수 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$의 시간 미분을 계산하고, 무방향 그래프에 대한 Courant-Fischer 정리 $\min_{\mathbf{1}^\top \delta = 0, \delta \neq 0} \frac{\delta^\top \hat{L} \delta}{\Vert\delta\Vert^2} = \lambda_2(\hat{G})$를 적용하면(Theorem 8):

$$
\dot{V}(\delta) = -\delta^\top L \delta = -\delta^\top \hat{L} \delta \le -\lambda_2(\hat{G}) \Vert\delta\Vert^2 = -2\lambda_2(\hat{G}) V(\delta)
$$

양변에 Gronwall 부등식을 적용하면 불일치 벡터는 거울 그래프의 Fiedler 고유값 $\kappa = \lambda_2(\hat{G})$의 속도로 전역 지수 수렴(Globally Exponentially Convergent)한다.

$$
\Vert\delta(t)\Vert \le \Vert\delta(0)\Vert \exp\bigl(-\lambda_2(\hat{G}) t\bigr)
$$

### 4.4 스위칭 토폴로지에서의 공통 리아푸노프 함수 (Theorem 9)
이제 토폴로지가 강연결·균형 방향 그래프들의 유한 집합 $\Gamma_n = \{G : \mathrm{rank}(\mathcal{L}(G)) = n-1,\; \mathbf{1}^\top \mathcal{L}(G) = \mathbf{0}\}$ 위에서 임의의 스위칭 신호 $s(t)$에 따라 변하는 하이브리드 시스템 $\dot{x}(t) = -L_{s(t)} x(t)$를 고려하자.

결정적 통찰은 다음과 같다:
1. 모든 $G_k \in \Gamma_n$이 균형 그래프이므로 스위칭이 언제 일어나든 $\mathbf{1}^\top L_{s(t)} = \mathbf{0}$이 유지되어 $\alpha = \mathrm{Ave}(x(0))$가 **모든 스위칭 구간에 걸쳐 불변량**으로 보존된다.
2. 불일치 에너지 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$는 **그래프 토폴로지 $G_k$에 의존하지 않는 함수**이다.
3. 모든 $G_k \in \Gamma_n$에 대해 $\dot{V}(\delta) = -\delta^\top \mathcal{L}(\hat{G}_k)\delta \le -\lambda_2(\hat{G}_k)\Vert\delta\Vert^2 \le -\kappa^* \Vert\delta\Vert^2 = -2\kappa^* V(\delta)$가 성립한다. 여기서 유한 집합 $\Gamma_n$ 위의 최악 대수적 연결도는 다음과 같다.

$$
\kappa^* = \min_{G \in \Gamma_n} \lambda_2\bigl(\mathcal{L}(\hat{G})\bigr) > 0
$$

따라서 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$는 **임의의(Arbitrary) 스위칭 신호 $s(\cdot)$에 대한 유효한 공통 리아푸노프 함수(Common Lyapunov Function)**이며, $\Vert\delta(t)\Vert \le \Vert\delta(0)\Vert e^{-\kappa^* t}$로 전역 지수 평균 합의가 보장된다.

### 4.5 통신 시간 지연(Time-Delays)의 주파수 영역 안정성 한계 유도 (Theorem 10)
고정 무방향 연결 그래프 $G$에서 모든 링크에 균일 통신 지연 $\tau > 0$이 있는 프로토콜 (A2) $\dot{x}_i(t) = \sum_{j \in N_i} a_{ij}[x_j(t-\tau) - x_i(t-\tau)]$을 라플라스 변환하면 $sX(s) - x(0) = -e^{-\tau s} L X(s)$가 되어 MIMO 전달행렬 $G_\tau(s)$를 얻는다.

$$
X(s) = G_\tau(s) x(0), \qquad G_\tau(s) = \bigl(s I_n + e^{-\tau s} L\bigr)^{-1}
$$

무방향 그래프에서 지연이 있어도 $\sum_i u_i(t) \equiv 0$이므로 $\alpha = \mathrm{Ave}(x(0))$는 여전히 불변량이다. 시스템의 안정성은 $Z_\tau(s) = sI_n + e^{-\tau s}L$의 영점(즉 $G_\tau(s)$의 극점)이 $s=0$(고유벡터 $\mathbf{1}$ 방향)을 제외하고 모두 열린 좌반평면(Open LHP)에 놓일 조건과 동치이다. $L$의 고유쌍 $(\lambda_k, w_k)$ ($k=2,\dots,n$, $0 < \lambda_2 \le \dots \le \lambda_n$)에 대해 특성방정식은 다음과 같이 분리된다.

$$
Z_\tau(s) w_k = (s + e^{-\tau s} \lambda_k) w_k = 0 \iff 1 + \lambda_k \frac{e^{-\tau s}}{s} = 0 \iff \frac{1}{\lambda_k} + \Gamma(s) = 0, \quad \Gamma(s) = \frac{e^{-\tau s}}{s}
$$

지연 $\tau$를 $0$에서 점차 증가시킬 때 극점이 처음으로 허수축 $s = j\omega$ ($\omega > 0$)를 통과하는 임계 지연 $\tau^*$를 구하자. $j\omega + \lambda_k e^{-j\omega\tau} = 0$과 그 켤레복소수 $-j\omega + \lambda_k e^{j\omega\tau} = 0$을 서로 곱하면 다음을 얻는다.

$$
\omega^2 + \lambda_k^2 + j\omega\lambda_k(e^{j\omega\tau} - e^{-j\omega\tau}) = \omega^2 + \lambda_k^2 - 2\omega\lambda_k \sin(\omega\tau) = 0
$$

이를 완전제곱꼴로 변형하면 놀랍도록 깔끔한 비음수 항들의 합이 나타난다.

$$
(\omega - \lambda_k)^2 + 2\omega\lambda_k\bigl(1 - \sin(\omega\tau)\bigr) = 0
$$

$\omega > 0, \lambda_k > 0$이고 $1 - \sin(\omega\tau) \ge 0$이므로, 위 등식이 성립할 필요충분조건은 두 항이 동시에 $0$인 경우뿐이다.

$$
\omega = \lambda_k \quad \text{and} \quad \sin(\omega\tau) = 1 \implies \tau \lambda_k = 2l\pi + \frac{\pi}{2}\;\; (l = 0, 1, 2, \dots)
$$

모든 고유값 $k \ge 2$와 $l \ge 0$ 중 가장 먼저 허수축에 도달하는 최소 임계 지연은 **최대 고유값 $\lambda_n = \lambda_{\max}(L)$**에 의해 결정된다.

$$
\tau^* = \min_{k > 1} \frac{\pi}{2\lambda_k} = \frac{\pi}{2\lambda_n}
$$

따라서 $\tau \in (0, \tau^*)$일 때만 전역 점근 평균 합의가 성립하며, $\tau = \tau^*$에서는 $s = 0$과 $s = \pm j\lambda_n$에 허수축 극점이 생겨 주파수 $\omega = \lambda_n$으로 지속 진동($x_i^{ss}(t) = a_i + b_i \sin(\lambda_n t + \varphi_i)$)한다. 또한 Gershgorin 정리에 의해 $\lambda_n \le 2 d_{\max}(G)$이므로, 최대 차수만으로 표현되는 보수적 충분조건 $\tau \le \frac{\pi}{4 d_{\max}(G)}$가 도출된다.

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

| 정리 / 보조정리 | 핵심 가정 | 결론 | 증명 기법 및 논리 구조 |
| :--- | :--- | :--- | :--- |
| **Theorem 1** | 강연결 방향 그래프 $G$ | $\mathrm{rank}(L) = n - 1$ ($\lambda_1=0$은 단순 고유값) | **Max-Leader 귀납법**: $u=0$ 가정 하에 최댓값 노드 $v_{i^*}$ 정의 $\to$ $k$-hop 이웃 클러스터 $J^{(k)}$로 귀납 확장 $\to$ $J^{(n-1)}=\mathcal{V}$이므로 모든 노드 일치 |
| **Theorem 2 & Cor. 1** | 강연결 방향 그래프, 고정 토폴로지 | $L$의 고유값은 $D(G)$ 내부; Protocol (A1) 전역 점근 합의 | Gershgorin 원판 정리로 $-L$의 비영 고유값이 모두 Open LHP에 위치함을 증명 |
| **Theorem 3** | 강연결 방향 그래프 | $\lim_{t\to\infty} e^{-Lt} = w_r w_l^\top$ | Jordan 표준형 $S J S^{-1}$에서 $\lambda_1=0$ 블록만 생존하고 나머지 지수 소멸 |
| **Theorem 4, 5, 6** | 강연결 방향 그래프 | 평균 합의 달성 $\iff \mathbf{1}^\top L = \mathbf{0} \iff G$는 균형 그래프 | Theorem 3의 극한식에서 $\frac{1}{\sqrt{n}}w_l = \frac{1}{n}\mathbf{1}$ 유도 및 열합 $\sum_j l_{ji} = \deg_{\text{out}} - \deg_{\text{in}}$ 대수 항등식 |
| **Theorem 7 & 8** | 강연결·균형 방향 그래프 | $\frac{1}{2}(L+L^\top) = \mathcal{L}(\hat{G})$; $\Vert\delta(t)\Vert \le \Vert\delta(0)\Vert e^{-\lambda_2(\hat{G})t}$ | $V(\delta)=\frac{1}{2}\Vert\delta\Vert^2$ 미분 + 반대칭 소거 + Courant-Fischer 정리 |
| **Theorem 9** | 임의 스위칭 $s(t) \in \mathcal{I}_{\Gamma_n}$ (모두 강연결·균형) | 임의 스위칭 하 전역 지수 평균 합의 (속도 $\kappa^* = \min \lambda_2(\hat{G})$) | 토폴로지 독립적 공통 리아푸노프 함수 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$ + $\alpha$ 불변성 |
| **Theorem 10** | 고정 무방향 연결 그래프, 균일 지연 $\tau$ | 평균 합의 $\iff \tau \in (0, \frac{\pi}{2\lambda_n})$ | MIMO 전달함수 $G_\tau(s)$ 고유분해 + Nyquist 판별법 + 허수축 교차 완전제곱식 |

### 가정이 위배될 때 수식상 깨지는 지점
1. **균형 조건($\mathbf{1}^\top L = \mathbf{0}$) 위배 시**: 스위칭 토폴로지에서 $G_k$ 중 하나라도 비균형이면 $\alpha(t) = \mathrm{Ave}(x(t))$가 더 이상 불변량이 아니므로 $\dot{\delta} = -L_k \delta$ 분해 자체가 성립하지 않으며, $L_s$가 유효한 라플라시안이 아니어서 $\delta^\top L_k \delta \ge 0$ 부등식도 깨진다.
2. **스위칭 중 강연결성 상실 시**: 어떤 구간에서 그래프가 단절되면 $\lambda_2(\hat{G}_k) = 0$이 되어 $\dot{V}(\delta) \le 0$만 보장되며, 엄밀한 감소를 위해서는 유한 시간 구간 합집합이 연결(Jointly Connected, Jadbabaie et al. 2003 / Moreau 2005)이라는 추가 조건이 필요하다.
3. **시간 지연이 최대 고유값 조건 위반 시($\tau \ge \frac{\pi}{2\lambda_n}$)**: $s = \pm j\lambda_n$에서 극점이 우반평면으로 넘어가며, 고차수 노드(큰 $d_{\max}$)가 존재할수록 $\lambda_n$이 커져 시스템이 작은 지연에도 즉시 발산한다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
- **단일 적분기 동역학 가정**: 에이전트를 $\dot{x}_i = u_i$로 단순화하여 실제 로봇의 이중 적분기($\ddot{q}_i = u_i$), 비홀로노믹 제약, 구동기 포화(Saturation) 등은 후속 연구(Ren & Beard 2008, Flocking 등)에서 별도 확장이 필요하다.
- **매 순간 강연결·균형 그래프 가정 (Theorem 9)**: 스위칭 토폴로지 분석에서 매 시점 활성 그래프 $G_k$ 자체가 강연결이고 균형이어야 하므로, 간헐적 통신 단절(Intermittent Connectivity)이나 비균형 방향 스위칭에 대해서는 다소 보수적이다.
- **시간 지연 분석의 고정·무방향·균일 지연 한정 (Theorem 10)**: 불균일 지연($\tau_{ij} \neq \tau_{kl}$), 비대칭 방향 그래프, 스위칭 토폴로지와 시간 지연의 동시 결합은 본 논문의 해석적 폐형식($\tau^* = \frac{\pi}{2\lambda_n}$) 범위를 벗어난다.
- **성능 vs. 강인성 vs. 통신 비용 트레이드오프**: 간선을 늘리면 $\lambda_2$가 커져 수렴이 빨라지지만, 동시에 통신 비용 $C = \lvert\mathcal{E}\rvert$와 $\lambda_n$이 커져 허용 지연 $\tau^* = \frac{\pi}{2\lambda_n}$이 줄어든다. 반대로 가중치를 $k < 1$로 축소하면 $\tau^*$는 $1/k$배 늘어나지만 수렴 속도 $\lambda_2$도 $k$배 느려진다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

본 논문은 이론 중심 논문으로, $n = 10$개 노드로 구성된 4종의 강연결·균형 방향 그래프($G_a, G_b, G_c, G_d$, 간선 밀도가 점진적으로 증가)를 대상으로 수치 시뮬레이션을 수행해 이론을 검증했다.

### 7.1 핵심 정량 시뮬레이션 결과

| 실험 시나리오 | 토폴로지 / 지연 설정 | 대수적 연결도 $\lambda_2(\hat{G})$ 또는 임계치 | 정량 관찰 결과 |
| :--- | :--- | :--- | :--- |
| **고정 토폴로지 수렴 속도 비교** (Fig. 6) | $G_a$ (10-노드 방향 사이클) | $\lambda_2(\hat{G}_a) = 0.191$ | 가장 큰 오버슈트 및 가장 느린 정착 시간 |
| **고정 토폴로지 수렴 속도 비교** (Fig. 6) | $G_b$ (간선 추가 균형 방향 그래프) | $\lambda_2(\hat{G}_b) = 0.205$ | $G_a$ 대비 불일치 $\Vert\delta\Vert^2$ 감쇠 가속 |
| **고정 토폴로지 수렴 속도 비교** (Fig. 6) | $G_c$ (간선 추가 균형 방향 그래프) | $\lambda_2(\hat{G}_c) = 0.213$ | 수렴 속도 추가 향상 |
| **고정 토폴로지 수렴 속도 비교** (Fig. 6) | $G_d$ (가장 조밀한 균형 방향 그래프) | $\lambda_2(\hat{G}_d) = 0.255$ | 가장 빠른 지수 수렴 확인 |
| **스위칭 토폴로지** (Fig. 5) | 유한 오토마타 $G_b \to G_c \to G_d \to G_a$ ($T=1\text{ s}$ 주기 스위칭) | $\kappa^* = 0.191$ | $\Vert\delta(t)\Vert^2$가 스위칭 시점에서도 **단조 감소**하며 $\mathrm{Ave}(x(0))=0$으로 지수 수렴 |
| **시간 지연 안정성 한계** (Fig. 7) | 무방향 그래프 $G_e$ (2차 Padé 근사) | $\tau_{\max} = \frac{\pi}{2\lambda_{\max}(G_e)} = 0.269\text{ s}$ | $\tau = 0,\; 0.134\text{ s}\,(0.5\tau_{\max}),\; 0.188\text{ s}\,(0.7\tau_{\max})$에서 수렴; $\tau = 0.269\text{ s}$에서 **동기 주기 진동** 발생 |

### 7.2 실무 구현 및 네트워크 설계 포인트
- **이산시간 구현 시 스텝 크기 $\epsilon$ 제약**: 연속시간 프로토콜을 이산시간 $x(k+1) = P_\epsilon x(k)$ ($P_\epsilon = I - \epsilon L$, Perron 행렬)로 구현할 때 $P_\epsilon$가 비음수 확률행렬(Stochastic Matrix)이 되려면 반드시 $\epsilon \in (0, 1/d_{\max})$를 지켜야 한다.
- **지연이 큰 네트워크에서의 게인 스케일링**: 통신 지연 $\tau$가 클 때 안정성을 확보하려면 간선 가중치 전체를 $k < \frac{\pi}{2\tau\lambda_n}$로 낮추어 대역폭을 줄이는 것이 안전하지만, 수렴 속도가 $k$배 느려지는 트레이드오프를 감수해야 한다.
- **최적 토폴로지 설계**: 고정된 통신 비용 $C$ 제약 하에 $\lambda_2$를 최대화하고 $\lambda_n$을 억제하는 그래프 가중치 설계는 반정부호 계획법(SDP) 문제로 정식화할 수 있다 (Xiao & Boyd 2004).

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 무방향 그래프가 아닌 일반 방향 그래프에서 $G$가 강연결이지만 **균형(Balanced)이 아닐 때**, 프로토콜 (A1)은 발산하는가 아니면 수렴하는가? 수렴한다면 어떤 값으로 수렴하는가?
> - *해설*: 발산하지 않고 여전히 전역 점근 합의에 도달한다(Corollary 1). 강연결성만으로 $\lambda_1 = 0$이 단순 고유값이고 나머지 고유값이 모두 좌반평면에 있기 때문이다. 다만 수렴값은 산술 평균 $\mathrm{Ave}(x(0))$이 아니라 $L$의 정규화된 좌측 고유벡터 $w_l$에 의한 가중 평균 $\frac{\sum_i w_{l,i} x_i(0)}{\sum_i w_{l,i}}$이 된다(Corollary 2).

> **고민 2.** 왜 스위칭 토폴로지 안정성 분석에서 $V(\delta) = \frac{1}{2}\delta^\top L_k \delta$ 대신 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$를 리아푸노프 함수로 선택했는가?
> - *해설*: 만약 $L_k$에 의존하는 함수를 쓰면 스위칭 시점 $t_m$마다 $V$가 불연속적으로 점프(증가)할 수 있어 전체 하이브리드 시스템의 안정성을 보장하기 어렵다(특히 $L_{k_1} L_{k_2} \neq L_{k_2} L_{k_1}$). 반면 $V(\delta) = \frac{1}{2}\Vert\delta\Vert^2$는 토폴로지 $k$에 무관하고, 모든 균형 그래프에서 $\alpha$가 불변이므로 단일 공통 리아푸노프 함수로 임의 스위칭에 대해 단조 감소를 즉시 보장한다.

> **고민 3.** 시간 지연 프로토콜 (A2)에서 $u_i(t) = \sum_{j \in N_i} a_{ij}[x_j(t-\tau) - x_i(t-\tau)]$처럼 **자기 자신의 상태 $x_i$에도 지연 $\tau$를 동일하게 적용**한 이유는 무엇인가? 만약 $x_j(t-\tau) - x_i(t)$로 바꾸면 어떻게 되는가?
> - *해설*: 자기 상태 $x_i$에도 $\tau$를 적용해야 무방향 그래프에서 $\sum_i u_i(t) \equiv 0$이 유지되어 $\mathrm{Ave}(x(t))$가 정확히 보존되고 전달함수가 $(sI + e^{-\tau s}L)^{-1}$로 깔끔히 인수분해된다. 반면 자기 상태에 지연을 넣지 않은 $x_j(t-\tau) - x_i(t)$ 형태는 $\sum_i u_i(t) \neq 0$이 되어 평균 불변성이 깨지지만, 대신 대각 감쇠항 $-d_i x_i(t)$가 즉각 작용하여 임의의 큰 지연에도 합의(비평균)가 안정적으로 유지되는 흥미로운 대비를 보인다.

> **고민 4.** 완전 그래프(Complete Graph, $K_n$)는 $\lambda_2 = n$으로 수렴 속도가 가장 빠르지만, 통신 지연 $\tau > 0$이 있는 실제 로봇 군집에서는 오히려 위험할 수 있다. 그 이유를 수식으로 설명하라.
> - *해설*: $K_n$은 모든 비영 고유값이 $\lambda_2 = \dots = \lambda_n = n$이므로 최대 허용 지연이 $\tau^* = \frac{\pi}{2n}$으로 에이전트 수 $n$에 반비례해 급격히 줄어든다. 따라서 대규모 군집에서 모든 에이전트가 단위 가중치로 전결합(All-to-All) 통신하면 아주 작은 네트워크 지연에도 동기 진동 및 발산이 발생하므로, 차수 정규화($1/d_i$ 스케일링)가 필수적이다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론적 기반**: 대수적 그래프 이론(Fiedler 1973, Godsil & Royle 2001), 행렬 이론(Horn & Johnson 1985), Vicsek 모델의 합의 증명(Jadbabaie et al. 2003), 편대 제어 정보 흐름(Fax & Murray 2004).
- **직접적 후속 및 확장 흐름**:
  - **약화된 연결 조건**: Ren & Beard (2005)는 매 순간 강연결이 아니라 주기적으로 spanning tree를 포함하는 스위칭 방향 그래프에서도 합의가 성립함을 증명했다.
  - **2차·고차 동역학 및 플로킹**: Olfati-Saber (2006)의 Flocking 알고리즘 및 Ren & Atkins (2007)의 2차 적분기 편대 합의 제어로 확장되었다.
  - **안전제어 및 현대 멀티로봇 협업과의 연결**: 분산 합의 제어에 제어 배리어 함수([Ames et al., 2019](file:///home/robot/projects/edu_ws/notes/papers/2019_ames_cbf_theory.md))를 결합해 충돌 회피와 연결성 유지를 동시 보장하는 Safe Consensus 연구로 이어졌으며, 상위 의사결정 계층의 이종 다중로봇 작업 할당([Dai et al., 2025](file:///home/robot/projects/edu_ws/notes/papers/2025_dai_hetero_mrta.md))과 함께 멀티에이전트 로보틱스의 양대 축을 이룬다.
