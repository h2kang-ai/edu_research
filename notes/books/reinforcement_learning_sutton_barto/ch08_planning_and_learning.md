---
id: "book-rl-sutton-ch08"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 8"
title: "Ch. 8 계획과 학습의 통합 (Planning & Learning: Dyna-Q · Prioritized Sweeping · Heuristic Search · MCTS)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl", "planning"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Model-Based RL", "Dyna-Q", "Dyna-Q+", "Prioritized Sweeping", "Full vs Sample Backups", "Trajectory Sampling", "Heuristic Search", "MCTS", "UCT"]
summary: "환경 모델을 이용한 계획(Planning)과 실제 경험 기반 학습(Direct RL)을 동일한 가치 백업 구조로 통합하는 Dyna 아키텍처, 변화하는 환경에 대응하는 Dyna-Q+, 우선순위 기반 역전파(Prioritized Sweeping), 전체 vs 표본 백업의 계산 효율 분석, 궤적 샘플링 및 의사결정 시점 탐색(Heuristic Search·MCTS)을 수식으로 분석한다."
relations:
  - target: "book-rl-sutton-ch06"
    type: "extends"
    label: "모델 프리 학습 + 모델 기반 계획"
---

## 1. 챕터 핵심 요약

> 전통적으로 분리되어 다루어지던 **모델 기반 계획(Planning, 예: DP·휴리스틱 탐색)**과 **모델 프리 학습(Direct RL, 예: TD·MC)**은 본질적으로 동일한 구조를 공유한다: 둘 다 **경험(Simulated vs Real Experience)에 백업(Backup) 연산을 적용해 가치 함수를 갱신하고 정책을 개선**한다. 이 챕터는 실제 경험으로 직접 가치를 갱신(Direct RL)하면서 동시에 환경 모델을 학습(Model-Learning)하고, 그 모델로 생성한 가상 경험에 동일한 Q-learning 백업을 반복 적용하는 **Dyna 아키텍처(Dyna-Q / Dyna-Q+)**를 제시한다. 나아가 가치 변화량이 큰 상태의 선행자(Predecessor)를 우선 갱신하는 **Prioritized Sweeping**, 분기 계수 $b$가 큰 대규모 확률 환경에서 **표본 백업(Sample Backup)이 전체 백업(Full Backup)보다 압도적으로 효율적**임을 보이는 오차 수렴 분석, **궤적 샘플링(Trajectory Sampling)**, 그리고 현재 상태 하류에 계산을 집중하는 **휴리스틱 탐색(Heuristic Search)**과 **MCTS(Monte Carlo Tree Search)**로 계획을 통합한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 880 315" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 8 Dyna 아키텍처 및 계획-학습 통합 다이어그램">
    <defs>
      <marker id="arrow-ch08" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch08-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch08-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Left: Direct RL -->
    <rect x="20" y="20" width="230" height="275" rx="12" fill="#f0fdf4" stroke="#10b981" stroke-width="1.6"/>
    <text x="135" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">Direct RL (모델 프리)</text>
    <rect x="40" y="68" width="190" height="58" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="135" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">실제 경험 (Real Exp.)</text>
    <text x="135" y="110" text-anchor="middle" font-size="11" fill="#334155">(S, A, R, S')</text>

    <rect x="40" y="160" width="190" height="58" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="135" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Q-Learning 백업</text>
    <text x="135" y="202" text-anchor="middle" font-size="10.5" fill="#064e3b">편향 없음 · 샘플 효율 낮음</text>

    <text x="135" y="255" text-anchor="middle" font-size="11" fill="#065f46">n = 0 planning steps</text>
    <text x="135" y="273" text-anchor="middle" font-size="10.5" fill="#475569">(= 순수 1-step Q-learning)</text>
    <line x1="135" y1="126" x2="135" y2="156" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch08-green)"/>

    <!-- Center: Shared Value / Policy & Environment -->
    <rect x="285" y="20" width="245" height="90" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>
    <text x="407" y="47" text-anchor="middle" font-size="13" font-weight="700" fill="#92400e">공유 가치·정책 (Q / π)</text>
    <text x="407" y="68" text-anchor="middle" font-size="11" fill="#78350f">학습과 계획의 "최종 공통 경로"</text>
    <text x="407" y="87" text-anchor="middle" font-size="10.5" fill="#78350f">ε-greedy / Heuristic Search / MCTS</text>

    <rect x="285" y="180" width="245" height="90" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>
    <text x="407" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">환경 (Environment)</text>
    <text x="407" y="230" text-anchor="middle" font-size="11" fill="#334155">실제 상호작용 (Acting)</text>
    <text x="407" y="249" text-anchor="middle" font-size="10.5" fill="#475569">비정상 변화(Blocking / Shortcut)</text>

    <!-- Arrows between Center and Left -->
    <line x1="360" y1="110" x2="360" y2="176" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch08)"/>
    <text x="348" y="148" text-anchor="end" font-size="10.5" font-weight="600" fill="#334155">행동 A</text>
    <line x1="285" y1="225" x2="234" y2="225" stroke="#059669" stroke-width="1.6"/>
    <line x1="230" y1="189" x2="281" y2="95" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch08-green)"/>

    <!-- Right: Model-Based Planning (Indirect RL) -->
    <rect x="565" y="20" width="295" height="275" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.6"/>
    <text x="712" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#1e40af">Indirect RL / Planning (모델 기반)</text>

    <rect x="588" y="65" width="250" height="58" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
    <text x="713" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">탐색 제어 (Search Control)</text>
    <text x="713" y="106" text-anchor="middle" font-size="10.5" fill="#334155">Uniform · Prioritized · Trajectory · MCTS</text>

    <rect x="588" y="146" width="250" height="58" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="713" y="169" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">환경 모델 (Model)</text>
    <text x="713" y="187" text-anchor="middle" font-size="10.5" fill="#1e3a8a">Distribution vs Sample · Dyna-Q+ 보너스</text>

    <rect x="588" y="226" width="250" height="52" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
    <text x="713" y="248" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">가상 경험 → n회 계획 백업</text>
    <text x="713" y="265" text-anchor="middle" font-size="10.5" fill="#334155">Full Backup vs Sample Backup</text>

    <!-- Arrows on Right -->
    <line x1="713" y1="123" x2="713" y2="142" stroke="#2563eb" stroke-width="1.6" marker-end="url(#arrow-ch08-blue)"/>
    <line x1="713" y1="204" x2="713" y2="222" stroke="#2563eb" stroke-width="1.6" marker-end="url(#arrow-ch08-blue)"/>
    <line x1="530" y1="225" x2="584" y2="180" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch08-blue)"/>
    <text x="548" y="224" font-size="10" font-weight="600" fill="#1e40af">모델 학습</text>
    <line x1="588" y1="248" x2="534" y2="85" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch08-blue)"/>
    <text x="545" y="148" font-size="10" font-weight="600" fill="#1e40af">계획 갱신</text>
  </svg>
  <p class="diagram-caption">그림 1. Dyna 아키텍처의 순환 구조: 실제 경험(Direct RL + 모델 학습)과 가상 경험(탐색 제어 + 계획 백업)이 동일한 가치 함수로 수렴한다.</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 모델 기반 계획과 모델 프리 학습을 통합해야 하는가?
- **모델 프리(Direct RL)의 장단점**: 환경 모델 설계 오차(Model Bias)에 자유롭고 단순하지만, 실제 환경 상호작용 1회당 오직 1개 상태-행동 쌍만 갱신하므로 **샘플 효율(Sample Efficiency)**이 낮다. 로봇 실물 실험처럼 상호작용 비용이 비싼 환경에서는 치명적이다.
- **모델 기반(Indirect RL / Planning)의 장단점**: 적은 실제 경험으로 모델을 학습한 뒤 내부 시뮬레이션으로 수십~수백 번 백업할 수 있어 샘플 효율이 매우 높지만, **모델이 틀렸을 때(Model Error)** 잘못된 정책을 과신하며 계산량이 크다.
- **통합의 핵심 통찰**: 상태공간 계획(State-Space Planning)과 강화학습은 모두 **가치 함수 추정 + 점진적 소단위 백업(Incremental Small Backups)**이라는 공통 엔진을 사용한다. 따라서 실제 경험과 가상 경험을 같은 백업 규칙에 흘려보내고, 매 스텝 남는 계산 시간을 점진적 계획에 할당하면 에이전트는 **항상 즉각 반응적(Reactive)이면서 동시에 숙고적(Deliberative)**으로 행동할 수 있다.

### 주요 기호 및 개념 정의

| 기호 | 정의 및 의미 | 도메인 / 비고 |
| :--- | :--- | :--- |
| $\hat{p}(s', r \mid s, a)$ | 분포 모델(Distribution Model): 모든 가능한 다음 상태·보상의 결합 확률 | $\sum_{s',r} \hat{p} = 1$ |
| $\text{Model}(s, a)$ | 표본 모델(Sample Model): $(s, a)$ 입력 시 $(R, S')$ 표본 1개 반환 | 시뮬레이터·테이블 |
| $n$ | 실제 환경 1스텝당 수행하는 내부 계획 백업 횟수 | $n \in \mathbb{Z}_{\ge 0}$ |
| $\tau(s, a)$ | 상태-행동 쌍 $(s, a)$가 실제 환경에서 마지막 시도된 이후 경과 스텝 수 | $\mathbb{Z}_{\ge 0}$ (Dyna-Q+) |
| $\kappa$ | Dyna-Q+의 탐험 보너스 가중치(작은 양수) | $\kappa > 0$ |
| $P, \theta$ | Prioritized Sweeping의 TD 오차 우선순위 $P = \lvert \delta \rvert$ 및 임계치 $\theta$ | $P, \theta \ge 0$ |
| $b$ | 분기 계수(Branching Factor): $\hat{p}(s' \mid s, a) > 0$인 다음 상태의 수 | $b \in \mathbb{Z}_{\ge 1}$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 분포 모델 vs 표본 모델과 Dyna-Q 아키텍처 (Sections 8.1–8.2)

환경 모델은 모든 전이 확률을 제공하는 **분포 모델(Distribution Model)**과 단일 표본만 생성하는 **표본 모델(Sample Model)**로 나뉜다. 주사위 12개 합의 분포를 닫힌 식으로 구하는 것보다 주사위 12개를 굴려 표본을 얻는 것이 훨씬 쉽듯, 실세계에서는 표본 모델이 훨씬 얻기 쉽다.

#### Dyna-Q의 3단계 통합 루프 (매 실제 스텝 $t$)
1. **Direct RL (실제 경험 1회 백업)**:

$$Q(S, A) \leftarrow Q(S, A) + \alpha \left[ R + \gamma \max_{a'} Q(S', a') - Q(S, A) \right]$$

2. **Model-Learning (모델 갱신, 결정론적 테이블 모델 예시)**:

$$\text{Model}(S, A) \leftarrow (R, S')$$

3. **Planning (탐색 제어 + $n$회 가상 백업)**: 이전에 방문한 상태 $S_{\text{sim}}$과 그 상태에서 시도한 행동 $A_{\text{sim}}$을 무작위 추출해 $(R_{\text{sim}}, S'_{\text{sim}}) \leftarrow \text{Model}(S_{\text{sim}}, A_{\text{sim}})$을 얻고 동일한 Q-learning 백업을 $n$회 반복한다.

- **Dyna Maze (Example 8.1) 결과**: $n=0$(순수 Q-learning)은 목표에 도달할 때마다 에피소드당 경로 1스텝씩만 역전파되어 최적 수렴에 약 25에피소드가 걸리지만, $n=50$ Dyna-Q는 첫 번째 목표 도달 직후 두 번째 에피소드 도중에 모델 내부 백업으로 출발점까지 가치를 전파해 단 3에피소드 만에 최적 정책에 수렴한다.

### 4.2 모델 오류와 비정상 환경: Dyna-Q+의 탐험 보너스 (Section 8.3)

환경이 변하거나 모델이 부정확할 때 두 가지 상반된 상황이 발생한다.
1. **낙관적 모델 오류 (Blocking Maze, Example 8.2)**: 기존 최단 경로가 막히면, 에이전트는 모델이 좋다고 믿는 경로를 시도하다가 즉시 벽에 부딪혀 모델 오류를 스스로 발견하고 교정한다.
2. **비관적 모델 오류 (Shortcut Maze, Example 8.3)**: 새로운 지름길이 열려 환경이 더 좋아졌을 때, 기존 모델은 그 방향이 막혔다고 기록하고 있으므로 계획을 많이 할수록 오히려 지름길을 탐색하지 않아 영원히 차선 경로에 갇힌다.

#### Dyna-Q+의 시간 경과 기반 탐험 보너스
각 상태-행동 쌍 $(s, a)$가 실제 환경에서 시도되지 않은 경과 시간 $\tau(s, a)$를 기록하고, **계획 백업 단계의 가상 보상**에만 보너스를 더한다.

$$R_{\text{sim}}^{+}(s, a) = R_{\text{sim}}(s, a) + \kappa \sqrt{\tau(s, a)}$$

- **중요한 설계 메커니즘**: 보너스를 단순히 현재 상태의 행동 선택에만 더하지 않고 **계획 백업(가치 함수 전파)에 포함**시키므로, 멀리 떨어진 오래된 미방문 상태의 보너스 가치가 현재 상태까지 역전파되어 에이전트가 **다단계 경로를 계획해 직접 확인하러 가는 "계산적 호기심(Computational Curiosity)"**이 창발한다. 또한 한 번도 시도하지 않은 행동도 초기 모델(제자리 전이, 보상 0)로 계획 대상에 포함시킨다.

### 4.3 Prioritized Sweeping: 역방향 우선순위 전파 (Section 8.4)

Dyna-Q의 균일 무작위 탐색 제어는 가치가 0인 수많은 무관한 상태-행동 쌍에 백업을 낭비한다. 목표 지점이나 보상 변화가 발생한 직후 **가치 변화가 클 것으로 예측되는 쌍**에 우선순위를 부여해 역방향으로 전파하는 알고리즘이 **Prioritized Sweeping**이다.

1. 실제 전이 $(S, A, R, S')$ 관측 후 우선순위(TD 오차 크기) 계산:

$$P = \left| R + \gamma \max_{a'} Q(S', a') - Q(S, A) \right|$$

2. $P > \theta$이면 $(S, A)$를 우선순위 큐(`PQueue`)에 우선순위 $P$로 삽입한다.
3. `PQueue`에서 최상위 $(S, A)$를 꺼내 백업한 뒤, 모델상 $S$로 전이하는 **모든 선행 쌍(Predecessors)** $(\bar{S}, \bar{A})$에 대해 예상 변화량 $\bar{P}$를 계산하여 $\bar{P} > \theta$이면 큐에 삽입한다.

$$\bar{P} = \left| \bar{R} + \gamma \max_{a'} Q(S, a') - Q(\bar{S}, \bar{A}) \right|$$

- **성능 및 한계**: 미로 해상도가 커질수록(최대 6,016 상태) Dyna-Q 대비 백업 횟수를 **5~10배 이상 단축**하며, 14,400-상태 막대 기동(Rod Maneuvering, Example 8.5) 문제도 해결한다. 단, 선행자 집합 $\{\bar{S}, \bar{A}\}$를 명시적으로 역추적해야 하므로 연속 상태·함수 근사 환경으로의 직접 확장은 어렵다는 한계가 있다.

### 4.4 전체 백업(Full) vs 표본 백업(Sample)의 계산 효율 분석 (Section 8.5)

1-스텝 백업은 ① 상태 vs 행동 가치, ② 정책 평가($v_\pi, q_\pi$) vs 최적($v_*, q_*$), ③ 전체(Full) vs 표본(Sample)의 3개 이진 축으로 8가지(실질 7가지 알고리즘)로 분류된다.

$$Q_{\text{full}}(s, a) \leftarrow \sum_{s', r} \hat{p}(s', r \mid s, a) \left[ r + \gamma \max_{a'} Q(s', a') \right] \quad \text{(연산량 } \propto b \text{)}$$

$$Q_{\text{sample}}(s, a) \leftarrow Q(s, a) + \alpha \left[ R + \gamma \max_{a'} Q(S', a') - Q(s, a) \right] \quad \text{(연산량 } \propto 1 \text{)}$$

#### 분기 계수 $b$에 따른 RMS 오차 감소율 유도 (Figure 8.13)
$b$개의 다음 상태가 모두 동일 확률 $1/b$로 발생하고, 다음 상태 가치는 참값이며, 초기 추정 오차 분산이 $\sigma^2$라고 하자. 표본 평균($\alpha = 1/t$)으로 $t$회 표본 백업을 수행할 때(복원 추출 가정), 표본 평균의 RMS 오차는 다음과 같이 감소한다(비복원/유한 모집단 보정 포함 형태인 Sutton & Barto 공식):

$$\text{RMS Error}(t) = \sqrt{\frac{b - 1}{b \, t}}$$

- **놀라운 정량적 통찰**: 전체 백업 1회는 $b$번의 $\max_{a'} Q(s', a')$ 평가가 끝날 때까지 오차가 1에 머물다가 $t=b$에서 0으로 떨어진다. 반면 $b = 10,000$일 때 표본 백업은 단 $t = 100$회(전체 백업 1회 비용의 **1%**)만으로 오차가 $\sqrt{1/100} = 0.1$로 **90% 이상 급감**한다! 따라서 $b$가 크고 상태 수가 방대한 문제에서는 소수 상태에 전체 백업을 쓰는 것보다, 같은 계산량으로 수많은 상태에 소수의 표본 백업을 수행하는 것이 부트스트래핑 연쇄 효과까지 더해져 압도적으로 유리하다.

### 4.5 궤적 샘플링(Trajectory Sampling)과 의사결정 시점 계획 (Sections 8.6–8.8)

#### (1) 궤적 샘플링 (Trajectory Sampling, Section 8.6)
균일 스윕 대신 **현재 정책의 온폴리시 분포(On-Policy Distribution)**를 따라 모델에서 궤적을 시뮬레이션하며 만나는 상태만 백업한다.
- **트레이드오프 (Figure 8.14)**: 상태 수가 많고($10,000$ 상태) 분기 계수 $b$가 작을수록, 궤적 샘플링은 초기 학습 속도가 균일 스윕보다 압도적으로 빠르다(관련 없는 대다수 상태를 무시하고 출발점 하류에 집중). 단, 아주 긴 장기 시점에는 이미 수렴한 빈출 상태만 반복 방문해 수렴 꼬리가 약간 느려질 수 있다.

#### (2) 휴리스틱 탐색 (Heuristic Search, Section 8.7)
현재 직면한 상태 $S_t$에서 출발하는 탐색 트리를 깊이 $k$까지 전개하고, 리프(Leaf) 노드에 근사 가치 함수 $\hat{v}$를 적용해 루트까지 max-백업을 올려 최선 행동을 선택한 뒤 **탐색 트리를 폐기**하는 **의사결정 시점 계획(Decision-Time Planning)**이다.
- 깊이 $k$ 탐색은 근사 가치 함수의 오차 영향을 $\gamma^k$배로 감쇠시키며, Figure 8.15처럼 휴리스틱 탐색의 깊은 백업 역시 **현재 상태 하류에 집중된 일련의 1-스텝 백업 순서**로 분해해 해석할 수 있다.

#### (3) 몬테카를로 트리 탐색 (MCTS, Section 8.8)
*(참고: 본 교재 2판 초안 PDF에서는 Section 8.8 제목만 배치되어 있으며, 최종 2판 기준 MCTS의 표준 정식화를 함께 정리한다.)*
MCTS는 **궤적 샘플링(Rollout)**과 **의사결정 시점 트리 탐색**을 결합한 대표적 알고리즘으로, 매 시뮬레이션마다 다음 4단계를 반복한다.
1. **선택(Selection)**: 루트 $S_t$에서 시작해 트리 내부에서 **트리 정책(Tree Policy)** — 대표적으로 **UCT(Upper Confidence Bounds for Trees)** — 으로 리프 노드까지 내려간다.

$$a^* = \arg\max_{a \in \mathcal{A}(s)} \left[ Q(s, a) + c \sqrt{\frac{\ln N(s)}{N(s, a)}} \right]$$

2. **확장(Expansion)**: 리프 노드에서 미탐색 행동을 하나 이상 선택해 새 자식 노드를 트리에 추가한다.
3. **시뮬레이션(Simulation / Rollout)**: 새 노드부터 에피소드 종료(또는 일정 깊이)까지 빠른 기본 정책(Rollout Policy)으로 몬테카를로 표본 궤적을 굴려 리턴 $G$를 얻는다.
4. **백업(Backup)**: 얻은 리턴 $G$를 경로 상의 모든 트리 노드에 역전파해 방문 횟수 $N(s, a) \leftarrow N(s, a) + 1$과 평균 가치 $Q(s, a)$를 갱신한다. 시간 예산 소진 시 루트에서 최다 방문(또는 최고 가치) 행동을 실행한다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. Dyna-Q+에서 탐험 보너스 $\kappa\sqrt{\tau}$를 계획 백업(가치 함수)에 넣는 것과, 행동 선택($\arg\max_a [Q(S, a) + \kappa\sqrt{\tau(S, a)}]$)에만 넣는 것의 결정적 차이는 무엇인가? (Exercise 8.4)**
> - *생각해볼 점*: 지름길이 현재 상태로부터 5스텝 떨어진 곳에 생겼다면, 두 방식 중 어느 쪽이 그 지름길을 찾아갈 수 있는가?
> - *핵심 힌트 및 해설*: 행동 선택에만 보너스를 더하면 **현재 상태에 인접한 1-스텝 행동의 $\tau$만 고려**하므로, 몇 스텝 멀리 떨어진 미방문 영역으로 가기 위해 의도적으로 우회하는 계획을 세울 수 없다. 반면 Dyna-Q+처럼 보너스를 모델의 가상 보상에 넣어 백업하면, 벨만 방정식을 통해 멀리 있는 높은 $\tau$의 가치가 현재 상태까지 다단계로 전파되므로 에이전트가 체계적으로 탐험 경로를 계획한다.

> **고민 2. Section 8.5의 전체 vs 표본 백업 비교에서 전이 확률 분포가 균일($1/b$)하지 않고 극도로 치우쳐(Skewed) 있다면, 표본 백업의 우위는 더 강해지는가 약해지는가? (Exercise 8.5)**
> - *생각해볼 점*: $b=1000$개 다음 상태 중 2개 상태가 확률 0.99를 차지하고 나머지 998개가 합쳐서 0.01을 차지하는 상황을 생각해보자.
> - *핵심 힌트 및 해설*: 표본 백업의 우위가 **훨씬 더 강해진다**. 전체 백업은 확률이 $10^{-5}$에 불과한 998개 상태를 모두 계산하느라 여전히 $O(b)$ 비용을 지불하는 반면, 표본 백업은 실제 전이 확률 분포대로 샘플링하므로 단 몇 번의 표본만으로 확률 0.99를 차지하는 핵심 2개 상태를 즉시 포착해 오차를 거의 0으로 줄인다.

> **고민 3. 왜 Prioritized Sweeping은 연속 상태·신경망 함수 근사 환경에 그대로 적용하기 어려운가?**
> - *생각해볼 점*: 알고리즘 8.9의 핵심 줄인 `for all S_bar, A_bar predicted to lead to S`가 연속 공간에서 무엇을 의미하는지 생각해보자.
> - *핵심 힌트 및 해설*: 테이블 환경에서는 유한한 선행 상태 목록을 역인덱스로 저장할 수 있다. 그러나 연속 상태에서는 특정 상태 $S$로 도달 가능한 선행 상태가 무한 개이며, 함수 근사에서는 1개 상태의 가중치 갱신이 일반화(Generalization)를 통해 공간 전체의 가치에 영향을 미치므로 "영향받은 상태"를 열거할 수 없다. 대신 현대 Deep RL에서는 역모델 대신 TD 오차 크기 $|\delta_i|$로 과거 전이를 샘플링하는 **Prioritized Experience Replay (PER, Schaul et al., 2016)** 형태로 이 아이디어가 계승되었다.

> **고민 4. 배경 계획(Background Planning, Dyna)과 의사결정 시점 계획(Decision-Time Planning, Heuristic Search / MCTS)은 언제 각각 유리한가?**
> - *생각해볼 점*: 제어 주기가 1ms인 드론 자세 제어와, 수당 10초의 사고 시간이 주어지는 바둑/체스, 그리고 모델 예측 제어(MPC)를 비교해보자.
> - *핵심 힌트 및 해설*: **배경 계획(Dyna)**은 정책/가치 함수를 미리 학습해두므로 추론 시 반응 속도가 즉각적(고주파 로봇 제어에 유리)이며, 반복 방문하는 상태 공간에서 계산을 재사용한다. 반면 **의사결정 시점 계획(MCTS / MPC)**은 상태 공간이 너무 커서 전역 가치 함수를 완벽히 저장할 수 없을 때, 현재 상태 하류에만 계산과 메모리를 집중해 훨씬 높은 국소 정확도를 달성한다. 가장 강력한 시스템(AlphaZero, MuZero, TD-MPC2)은 둘을 결합한다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Prioritized Experience Replay (PER, Schaul et al., 2016)**: Ch. 8.4의 Prioritized Sweeping을 모델 프리 경험 리플레이 버퍼로 옮겨 TD 오차 비례 샘플링으로 DQN 성능을 대폭 향상시켰다.
- **AlphaGo / AlphaZero / MuZero (Silver et al., 2016–2020)**: Ch. 8.8의 MCTS(UCT/PUCT)와 Ch. 9/11의 신경망 가치·정책 함수, 그리고 학습된 잠재 동역학 모델(Dyna 개념)을 통합한 현대 모델 기반 RL의 정점이다.
- **MPC(Model Predictive Control) 및 로보틱스**: 제어공학의 MPC는 연속 상태·연속 행동 공간에서의 유한 지평선 의사결정 시점 계획(Section 8.7)에 해당하며, 최근 **TD-MPC / TD-MPC2**는 학습된 터미널 가치 함수 $\hat{Q}$와 잠재 모델 MPC를 결합해 Ch. 8의 통합 철학을 로보틱스 연속 제어로 구현했다.

## 7. 핵심 정리 체크리스트
- [ ] 분포 모델(Distribution Model)과 표본 모델(Sample Model)의 차이를 예시와 함께 설명할 수 있다.
- [ ] Dyna-Q의 Direct RL, Model-Learning, Planning 3단계 루프를 의사코드 수준으로 작성하고, $n$ 증가가 샘플 효율에 미치는 영향을 설명할 수 있다.
- [ ] Blocking Maze와 Shortcut Maze의 차이, 그리고 Dyna-Q+의 $\kappa\sqrt{\tau}$ 보너스가 계획 백업에 들어가야 하는 이유를 설명할 수 있다.
- [ ] 분기 계수 $b$에 따른 전체 백업 vs 표본 백업의 오차 감소식 $\sqrt{\frac{b-1}{bt}}$의 의미를 해석할 수 있다.
- [ ] 배경 계획(Dyna / Prioritized Sweeping / Trajectory Sampling)과 의사결정 시점 계획(Heuristic Search / MCTS 4단계 및 UCT 수식)의 장단점과 통합 원리를 설명할 수 있다.
