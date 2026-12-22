---
id: "book-rl-sutton-ch14"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 14"
title: "Ch. 14 강화학습 응용 사례 (Applications & Case Studies: TD-Gammon · Acrobot · Elevator · Job-Shop)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general", "manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "locomotion"]
keywords: ["TD-Gammon", "Samuel's Checkers", "Acrobot", "Underactuated Control", "Elevator Dispatching", "SMDP", "Dynamic Channel Allocation", "Job-Shop Scheduling", "Afterstates", "Tile Coding"]
summary: "TD-Gammon, Samuel의 체커, 저구동 로봇 Acrobot, 엘리베이터 배차, 동적 채널 할당, NASA Job-Shop 스케줄링 등 6대 고전 응용 사례를 통해 상태 표현, Afterstate, SMDP, 함수 근사, 탐색 결합의 실전 설계 원리를 수식과 함께 분석한다."
relations:
  - target: "book-rl-sutton-ch09"
    type: "applies"
    label: "함수 근사 실전 적용"
---

## 1. 챕터 핵심 요약

> 이론적 수렴 보장이 성립하지 않는 대규모·연속·비선형 실세계 문제에서 강화학습을 성공시키려면 알고리즘 선택만큼이나 **문제 정식화(MDP/SMDP, Afterstate), 특징 표현(Feature Representation), 보상 설계, 그리고 탐색(Search)과의 결합**이 결정적이다. 이 챕터는 **TD-Gammon**(비선형 신경망 $\text{TD}(\lambda)$ + 자가 대국 + 2~3-ply 탐색), **Samuel의 체커**(보상 앵커링 부재의 교훈), **Acrobot**(4차원 연속 저구동 로봇의 Tile Coding + $\text{SARSA}(\lambda)$ + 낙관적 초기화), **엘리베이터 배차**와 **동적 채널 할당**(연속시간 **SMDP** 정식화 및 가변 할인율 $e^{-\beta(t_2-t_1)}$), 그리고 **NASA Job-Shop 스케줄링**(계획 공간(Plan-Space)에서의 RL + 경험 재현)을 통해 실전 강화학습 엔지니어링의 핵심 원리를 집대성한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 880 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 14 강화학습 실전 응용 사례 6대 축 비교 다이어그램">
    <defs>
      <marker id="arrow-ch14" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Center Core: RL Engineering Pipeline -->
    <rect x="20" y="16" width="840" height="58" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>
    <text x="440" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">실전 강화학습 설계 4대 핵심 축 (RL Engineering Pipeline)</text>
    <text x="440" y="59" text-anchor="middle" font-size="11.5" fill="#334155">① MDP / SMDP / Plan-Space 정식화  →  ② 특징·Afterstate 표현  →  ③ 함수 근사 + TD(λ)/Q-learning  →  ④ 의사결정 시점 탐색</text>

    <!-- Row 1: 3 Cases -->
    <rect x="20" y="96" width="265" height="92" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.6"/>
    <text x="152" y="117" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">1. TD-Gammon (14.1)</text>
    <text x="152" y="136" text-anchor="middle" font-size="11" fill="#064e3b">MLP(198→80→1) + 비선형 TD(λ)</text>
    <text x="152" y="153" text-anchor="middle" font-size="10.5" fill="#334155">Self-Play + Afterstate 평가</text>
    <text x="152" y="170" text-anchor="middle" font-size="10.5" fill="#334155">2~3-ply 선택적 탐색 → 세계 최고수준</text>

    <rect x="307" y="96" width="265" height="92" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="1.6"/>
    <text x="439" y="117" text-anchor="middle" font-size="12.5" font-weight="700" fill="#991b1b">2. Samuel's Checkers (14.2)</text>
    <text x="439" y="136" text-anchor="middle" font-size="11" fill="#7f1d1d">Minimax + Rote / Generalization</text>
    <text x="439" y="153" text-anchor="middle" font-size="10.5" fill="#334155">실제 1수 + 가상 탐색 백업의 원형</text>
    <text x="439" y="170" text-anchor="middle" font-size="10.5" fill="#b91c1c">교훈: 보상/종단 고정 부재 시 붕괴 가능</text>

    <rect x="595" y="96" width="265" height="92" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>
    <text x="727" y="117" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e40af">3. Acrobot Swing-Up (14.3)</text>
    <text x="727" y="136" text-anchor="middle" font-size="11" fill="#1e3a8a">2-링크 저구동 로봇 (4D 연속 상태)</text>
    <text x="727" y="153" text-anchor="middle" font-size="10.5" fill="#334155">48 Tilings + SARSA(λ=0.9, Replacing)</text>
    <text x="727" y="170" text-anchor="middle" font-size="10.5" fill="#334155">ε=0 탐욕 정책 + 낙관적 초기화(w_0=0)</text>

    <!-- Row 2: 3 Cases -->
    <rect x="20" y="204" width="265" height="92" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="1.6"/>
    <text x="152" y="225" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400e">4. Elevator Dispatching (14.4)</text>
    <text x="152" y="244" text-anchor="middle" font-size="11" fill="#78350f">10^22 상태 · SMDP Q-Learning</text>
    <text x="152" y="261" text-anchor="middle" font-size="10.5" fill="#334155">가변 할인 e^(−β(t_2−t_1)) + 47D 특징</text>
    <text x="152" y="278" text-anchor="middle" font-size="10.5" fill="#334155">분산(RL1) vs 공유망(RL2) 멀티카 학습</text>

    <rect x="307" y="204" width="265" height="92" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.6"/>
    <text x="439" y="225" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">5. Dynamic Channel Alloc. (14.5)</text>
    <text x="439" y="244" text-anchor="middle" font-size="11" fill="#4c1d95">70^49 구성 · SMDP 선형 TD(0)</text>
    <text x="439" y="261" text-anchor="middle" font-size="10.5" fill="#334155">Afterstate(채널 배치) 가치 근사</text>
    <text x="439" y="278" text-anchor="middle" font-size="10.5" fill="#334155">Availability + Packing 특징 → 실시간성</text>

    <rect x="595" y="204" width="265" height="92" rx="10" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.6"/>
    <text x="727" y="225" text-anchor="middle" font-size="12.5" font-weight="700" fill="#075985">6. NASA Job-Shop (14.6)</text>
    <text x="727" y="244" text-anchor="middle" font-size="11" fill="#0c4a6e">Plan-Space RL (상태 = 전체 스케줄)</text>
    <text x="727" y="261" text-anchor="middle" font-size="10.5" fill="#334155">행동 = Repair 연산자 · 보상 = −RDF</text>
    <text x="727" y="278" text-anchor="middle" font-size="10.5" fill="#334155">역방향 TD(λ) + TDNN + Experience Replay</text>
  </svg>
  <p class="diagram-caption">그림 1. Sutton &amp; Barto Ch. 14의 6대 응용 사례별 문제 정식화, 특징 표현, 학습 알고리즘, 실전 기법 비교.</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 "알고리즘"보다 "정식화와 표현"이 실전 성패를 가르는가?
앞선 챕터의 테이블 기반 알고리즘은 상태 공간이 유한하고 작을 때 수렴이 증명되지만, 실제 공학 문제는 다음과 같은 벽에 부딪힌다.
- **초대규모·연속 상태 공간**: 엘리베이터 배차는 $10^{22}$개 이상, 49-셀 70-채널 이동통신은 $70^{49}$개의 상태를 가지며, Acrobot은 4차원 연속 물리 공간에 놓여 있다. 고전 동적 계획법(DP)은 1마이크로초당 1상태를 백업해도 1회 스윕에 1,000년 이상 걸린다.
- **연속시간 비동기 이벤트**: 엘리베이터 정차 결정이나 전화 통화 도착·종료는 고정 주기 $\Delta t$가 아니라 임의 시각 $t_1, t_2$에 이벤트 기반으로 발생하므로 **반마르코프 결정 과정(SMDP)**이 필요하다.
- **도메인 지식의 영리한 주입**: 단순 무작위 탐색 대신 **Afterstate**(행동 직후 결정론적 중간 상태), 물리적 제약 조건(불필요한 행동 가지치기), 대칭성 활용(파라미터 공유), 그리고 의사결정 시점 탐색(Lookahead Search)을 결합해야 현실적인 계산 자원 내에서 인간 전문가나 최적화 솔버를 능가한다.

### 6대 응용 사례 핵심 스펙 비교표

| 응용 사례 | 상태/행동 구조 | 함수 근사기 | 학습 알고리즘 | 핵심 설계 기법 |
| :--- | :--- | :--- | :--- | :--- |
| **TD-Gammon** | 보드(198D) / ~20수 (분기계수 ~400) | MLP (40~160 은닉) | 비선형 경사 $\text{TD}(\lambda)$ | 자가 대국, Afterstate, 2~3-ply 탐색 |
| **Samuel's Checkers** | 체커 보드 / 합법 수 | 선형 다항식 → Signature Table | Minimax 백업 기반 TD 원형 | Alpha-Beta 가지치기, 수 깊이 감쇠 |
| **Acrobot** | $(\theta_1, \dot{\theta}_1, \theta_2, \dot{\theta}_2) \in \mathbb{R}^4$ / $\tau \in \{-1,0,+1\}$ | 선형 Tile Coding (48 Tilings) | $\text{SARSA}(\lambda=0.9)$, Replacing | $\varepsilon=0$ 탐욕 + 낙관적 초기화($\mathbf{w}_0=\mathbf{0}$) |
| **Elevator Dispatch** | $10^{22}$+ (47D 특징) / 정차 여부(2개) | MLP (47→20→2) | SMDP 1-step Q-learning | 가변 할인 $e^{-\beta(t_2-t_1)}$, RL1 vs RL2 |
| **Dynamic Channel** | $70^{49}$ 구성 / 채널 할당·재배치 | 선형 (Availability + Packing) | SMDP 선형 $\text{TD}(0)$ | Afterstate 가치 평가, 온라인 고속 추론 |
| **NASA Job-Shop** | 전체 스케줄(Plan-Space) / ~20 Repair | MLP (20→40→8) / TDNN | 역방향 $\text{TD}(\lambda)$ + 1-step Lookahead | RDF 보상, 경험 재현(Replay), 루프 방지 |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 TD-Gammon: 비선형 $\text{TD}(\lambda)$, Afterstate, 그리고 자가 대국 (Section 14.1)

백개먼(Backgammon)은 주사위 확률 때문에 유효 분기 계수(Branching Factor)가 약 400에 달해 체스형 심층 탐색만으로는 공략하기 어렵다. Tesauro는 상태(보드 배치) $s$에서의 승리 확률 $\hat{v}(s, \mathbf{w}) \in (0, 1)$을 다층 신경망(MLP, 시그모이드 출력)으로 근사하였다.

- **보상 및 할인율**: 게임 종료 시 승리하면 $+1$, 그 외 모든 스텝에서 $R_t = 0$, 할인율 $\gamma = 1$.
- **입력 인코딩 (198 유닛)**: 24개 포인트 $\times$ 흑/백 $\times$ 4유닛(말 1개, 2개, 3개 이상, $(n-3)/2$) = 192유닛 + Bar 위 말 수($n/2$, 2유닛) + 보드 밖 말 수($n/15$, 2유닛) + 차례 표시(2유닛). 모든 입력을 $[0, 1]$ 범위로 정규화했다.
- **비선형 경사 $\text{TD}(\lambda)$ 갱신식 (Eq. 14.1)**:

$$\mathbf{e}_t = \gamma\lambda \mathbf{e}_{t-1} + \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t), \qquad \mathbf{e}_0 = \mathbf{0}$$

$$\mathbf{w}_{t+1} = \mathbf{w}_t + \alpha \Big[ R_{t+1} + \gamma \hat{v}(S_{t+1}, \mathbf{w}_t) - \hat{v}(S_t, \mathbf{w}_t) \Big] \mathbf{e}_t$$

여기서 $\nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w}_t)$는 역전파(Backpropagation)로 계산된다. 중간 스텝에서는 $R_{t+1}=0, \gamma=1$이므로 TD 오차가 단순히 $\hat{v}(S_{t+1}, \mathbf{w}_t) - \hat{v}(S_t, \mathbf{w}_t)$가 된다.
- **Afterstate 기반 행동 선택**: 현재 주사위 눈에 대해 가능한 ~20개 수의 결과 보드(Afterstate)를 모두 신경망에 통과시켜 최고 가치의 수를 선택한다. 이후 TD-Gammon 2.0/3.0은 학습 규칙은 그대로 둔 채 의사결정 시점에만 2~3-ply 선택적 기대 미니맥스(Expectiminimax) 탐색을 결합해 세계 챔피언 수준에 도달했다.

### 4.2 Samuel의 체커: 보상 앵커링(Anchoring)의 수학적 필요성 (Section 14.2)

Samuel(1959)은 자가 대국에서 현재 차례 국면의 평가치를 "실제 1수 진행 후 다음 차례 국면에서 수행한 미니맥스 탐색의 백업 가치" 쪽으로 끌어당기는 TD 학습의 원형을 고안했다. 그러나 **명시적 보상 $R$과 종단 상태 고정값($V(S_T)=0$ 또는 승패값)을 생략**하고 대신 말 우위(Piece Advantage) 특징의 가중치만 고정하는 방식을 택했다.
- **자기 일관성(Self-Consistency)의 함정**: TD 오차 $\hat{v}(S_{t+1}) - \hat{v}(S_t) = 0$만 만족시키면 모든 상태에 상수 $\hat{v}(s) \equiv c$를 부여하는 **자명한 해(Trivial Solution)**도 완벽하게 자기 일관적이다! 나머지 가변 가중치들이 고정된 말 우위 항을 상쇄해 버리면 학습이 진행될수록 기력이 퇴보할 수 있으며, 실제 Samuel도 장시간 자가 대국 시 성능 저하를 관측했다. 이는 현대 RL에서 **보상 신호와 종단 경계 조건이 가치 함수를 참값에 묶어두는 앵커(Anchor) 역할**을 함을 보여주는 역사적 교훈이다.

### 4.3 Acrobot: 저구동 2-링크 로봇 동역학과 Tile Coding 제어 (Section 14.3)

Acrobot은 철봉 위 체조 선수처럼 1번 관절(어깨/손)은 구동기가 없는 수동 관절이고 2번 관절(허리)에만 이산 토크 $\tau \in \{-1, 0, +1\}$를 가할 수 있는 **저구동(Underactuated) 비선형 로봇**이다.

#### 오일러-라그랑주 운동 방정식 (Figure 14.5)
상태 벡터는 $\mathbf{x} = [\theta_1, \dot{\theta}_1, \theta_2, \dot{\theta}_2]^\top \in [0, 2\pi] \times [-4\pi, 4\pi] \times [0, 2\pi] \times [-9\pi, 9\pi]$이며, 1번 관절에 외력이 없으므로 결합 가속도 방정식에서 $\ddot{\theta}_1$을 소거해 $\ddot{\theta}_2$를 먼저 푼다.

$$d_1 = m_1 l_{c1}^2 + m_2(l_1^2 + l_{c2}^2 + 2 l_1 l_{c2} \cos\theta_2) + I_1 + I_2, \qquad d_2 = m_2(l_{c2}^2 + l_1 l_{c2} \cos\theta_2) + I_2$$

$$\phi_2 = m_2 l_{c2} g \cos(\theta_1 + \theta_2 - \tfrac{\pi}{2}), \qquad \phi_1 = -m_2 l_1 l_{c2} \dot{\theta}_2^2 \sin\theta_2 - 2 m_2 l_1 l_{c2} \dot{\theta}_2 \dot{\theta}_1 \sin\theta_2 + (m_1 l_{c1} + m_2 l_1) g \cos(\theta_1 - \tfrac{\pi}{2}) + \phi_2$$

$$\ddot{\theta}_2 = \left( m_2 l_{c2}^2 + I_2 - \frac{d_2^2}{d_1} \right)^{-1} \left( \tau + \frac{d_2}{d_1}\phi_1 - m_2 l_1 l_{c2} \dot{\theta}_1^2 \sin\theta_2 - \phi_2 \right), \qquad \ddot{\theta}_1 = -d_1^{-1}(d_2 \ddot{\theta}_2 + \phi_1)$$

- **최소 시간 제어 정식화**: 목표 높이(끝단이 1번 관절 위로 링크 길이 $l_1$ 이상 상승)에 도달할 때까지 매 제어 스텝($4 \times 0.05\text{ s} = 0.2\text{ s}$)마다 보상 $R = -1$, 할인율 $\gamma = 1$을 부여한다. 따라서 최적 가치 $v^*(s)$는 최소 도달 스텝 수의 음수이다.
- **다차원 분해 Tile Coding + $\text{SARSA}(\lambda)$**: 4D 전체 격자 12개($6\times 7\times 6\times 7$) + 3D 부분 격자 12개 + 2D 부분 격자 12개 + 1D 스트라이프 12개 = 총 48개 Tiling(행동당 ~25,000 타일)을 사용해 저차원 일반화와 고차원 정밀도를 동시에 확보했다.
- **$\varepsilon = 0$ 탐욕 정책 + 낙관적 초기화**: 에너지 펌핑(Pumping) 제어는 긴 연속 행동이 맞아야 하므로 단 한 번의 무작위 탐험이 궤적 전체를 망친다. 대신 $\mathbf{w}_0 = \mathbf{0}$(모든 $Q(s,a)=0$)으로 시작하면 실제 보상이 매번 $-1$이므로 방문한 행동의 가치가 하락하면서 에이전트가 자연스럽게 미탐험 행동을 시도하게 된다($\alpha = 0.2/48, \lambda = 0.9$).

### 4.4 연속시간 SMDP 정식화: 엘리베이터 배차 & 동적 채널 할당 (Sections 14.4–14.5)

의사결정이 고정 스텝이 아니라 임의의 연속 시각 $t_1, t_2, \dots$에 발생하는 **반마르코프 결정 과정(Semi-Markov Decision Process, SMDP)**에서는 이산 할인 합 리턴이 지수 감쇠 적분 리턴으로 자연스럽게 일반화된다.

$$G_t = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1} \quad \Longrightarrow \quad G_t = \int_0^{\infty} e^{-\beta \tau} R_{t+\tau} \, d\tau, \qquad (\beta > 0)$$

시각 $t_1$에 상태 $S$에서 행동 $A$를 취하고, 다음 의사결정 시각 $t_2$에 상태 $S'$에 도달했을 때의 **SMDP Q-learning 백업**(Bradtke & Duff, 1995)을 유도하자. 전체 적분을 $[t_1, t_2]$와 $[t_2, \infty)$로 분할하고 두 번째 적분에서 변수 치환 $u = \tau - t_2$를 적용하면:

$$G_{t_1} = \int_{t_1}^{t_2} e^{-\beta(\tau - t_1)} R_\tau \, d\tau + e^{-\beta(t_2 - t_1)} \underbrace{\int_0^{\infty} e^{-\beta u} R_{t_2 + u} \, du}_{G_{t_2}}$$

따라서 비용 최소화 형태(엘리베이터의 대기시간 제곱합 최소화)의 SMDP Q-learning 갱신식은 다음과 같다.

$$Q(S, A) \leftarrow Q(S, A) + \alpha \left[ \int_{t_1}^{t_2} e^{-\beta(\tau - t_1)} R_\tau \, d\tau + e^{-\beta(t_2 - t_1)} \min_{a} Q(S', a) - Q(S, A) \right]$$

- **핵심 해석**: 고정 할인율 $\gamma$가 이벤트 간격 $\Delta t = t_2 - t_1$에 의존하는 **가변 할인율 $e^{-\beta(t_2 - t_1)}$**로 바뀐다.
- **엘리베이터 배차 (Crites & Barto, 1996)**: 4대 엘리베이터·10층 건물에서 물리 규칙으로 행동을 "접근 중인 층에 정차할지 말지(2개)"로 축소하고, 다른 엘리베이터의 위치·속도를 10층 위에 "발자국(Footprint)"으로 투영한 47차원 특징으로 MLP를 학습시켰다. 각 엘리베이터가 독립 네트워크를 쓰는 **RL1**보다 4대의 경험을 단일 네트워크에 공유하는 **RL2**가 훨씬 빠르게 학습하면서도 산업계 휴리스틱(SECTOR)과 온라인 최적화(ESA)를 모든 지표에서 능가했다.
- **동적 채널 할당 (Singh & Bertsekas, 1997)**: 49-셀 70-채널 망에서 즉시 보상 $R_t$를 동시 통화 수로 두고, 통화 도착/종료 직후의 결정론적 채널 배치인 **Afterstate**의 가치를 선형 함수(각 셀의 Availability + 4-셀 반경 내 채널 Packing 특징)로 근사해 SMDP $\text{TD}(0)$로 학습했다. 결과적으로 최고 휴리스틱(BDCL)보다 낮은 호 차단률(Blocking Probability)을 달성하면서, 온라인 계산량이 막대한 MAXAVAIL과 달리 실시간 실행이 가능했다.

### 4.5 NASA Job-Shop 스케줄링: Plan-Space RL (Section 14.6)

Zhang & Dietterich(1995, 1996)는 NASA 우주왕복선 탑재체 처리 문제(SSPP)에서 스케줄을 순차적으로 조립하는 대신, **상태 $S$를 "완전한 스케줄 전체(Plan-Space)"로, 행동 $A$를 "제약 위반을 수정하는 Repair 연산자(Reassign-Pool / Move)"로 정의**하는 혁신적 정식화를 도입했다.
- **인스턴스 독립 보상 설계 (RDF)**: 작업 규모가 다른 문제들 사이에서 스케줄 길이를 공정하게 비교하기 위해 초기 임계 경로 스케줄 $S_0$의 자원 초과 할당량을 정규화한 **자원 팽창 계수(Resource Dilation Factor, RDF)**를 정의했다. $N$번의 수리(Repair) 끝에 충돌 없는 스케줄 $S_f$에 도달하면 총 리턴은 다음과 같다.

$$G_0 = -\text{RDF}(S_f) - 0.001 (N - 1)$$

이 식은 "추가 수리 1회가 최종 RDF를 $0.001$ 이상 줄일 수 있을 때만 추가 수리를 수행하라"는 정확하고 명시적인 트레이드오프를 인코딩한다.
- **실전 기법**: 에피소드 종료 후 역방향 $\text{TD}(\lambda)$ 적용, Lin(1992)의 **경험 재현(Experience Replay)**(매 4에피소드마다 최고 성능 에피소드 재학습), 대규모 분기에서 표본만 보는 Random Sample Greedy Search, 그리고 가변 길이 스케줄 블록을 스캔하는 **TDNN(Time-Delay Neural Network)**을 결합해 NASA의 기존 시뮬레이티드 어닐링 기반 Iterative Repair보다 훨씬 적은 수리 횟수로 짧은 스케줄을 찾아냈다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 왜 TD-Gammon과 동적 채널 할당에서는 행동 가치 $Q(s, a)$ 대신 Afterstate 가치 $V(s_{\text{after}})$를 학습하는 것이 압도적으로 유리한가?**
> - *생각해볼 점*: 서로 다른 $(s_1, a_1)$과 $(s_2, a_2)$가 동일한 보드 배치(또는 동일한 채널 할당 구성)에 도달할 때, $Q(s, a)$와 $V(s_{\text{after}})$의 학습 효율 차이는 무엇인가?
> - *핵심 힌트 및 해설*: 행동의 즉각적 결과(말 이동, 채널 배정)는 결정론적이고 모델이 완벽히 알려져 있는 반면, 그 뒤의 환경 반응(상대 주사위, 다음 통화 도착)이 확률적이다. Afterstate 가치를 쓰면 **동일한 중간 상태에 도달하는 모든 $(s, a)$ 쌍이 하나의 가치 추정치를 공유**하므로 표본 효율이 극대화되며, 출력 차원도 $|\mathcal{A}|$개 대신 스칼라 1개로 줄어든다.

> **고민 2. Acrobot에서 왜 $\varepsilon$-greedy($\varepsilon > 0$) 대신 $\varepsilon = 0$ + 낙관적 초기화를 택했는가?**
> - *생각해볼 점*: 에너지 펌핑처럼 수십 스텝의 정밀한 위상 동기가 필요한 제어 문제에서 매 스텝 확률 $\varepsilon$로 무작위 토크를 넣으면 어떤 일이 벌어지는가?
> - *핵심 힌트 및 해설*: 75스텝 성공 궤적에서 $\varepsilon = 0.05$만 되어도 무작위 행동이 한 번도 끼어들지 않을 확률은 $(0.95)^{75} \approx 2.1\%$에 불과하다. 펌핑 도중 반대로 토크를 주면 축적한 역학적 에너지가 즉시 소실되어 학습이 정체된다. 반면 $R = -1$ 문제에서 $Q_0 = 0$으로 초기화하면, 아직 시도하지 않은 행동의 가치가 항상 방문한 행동보다 높게 유지되어 **실패할 때만 자연스럽게 새로운 궤적을 탐색**하는 결정론적·체계적 탐험이 이루어진다.

> **고민 3. 엘리베이터 배차의 SMDP Q-learning에서 만약 고정 할인율 $\gamma$를 잘못 사용하면 어떤 물리적 왜곡이 생기는가?**
> - *생각해볼 점*: 1초 만에 다음 결정이 필요한 상황과 30초 뒤에 다음 결정이 필요한 상황을 동일한 $\gamma$로 할인하면 정책은 어떻게 편향되는가?
> - *핵심 힌트 및 해설*: 고정 $\gamma$를 쓰면 의사결정 간격 $\Delta t$가 길수록 미래 비용이 덜 할인되어야 함에도 똑같이 할인되므로, 에이전트가 의사결정을 지연시켜 시간 경과에 따른 대기시간 제곱 비용을 과소평가하거나 왜곡하게 된다. $e^{-\beta(t_2 - t_1)}$을 사용하면 연속시간 적분 목적함수 $\int_0^\infty e^{-\beta\tau} R_{t+\tau} d\tau$와 수학적으로 정확히 일치한다.

> **고민 4. Job-Shop 스케줄링의 경험 재현(Experience Replay)과 TD-Gammon의 자가 대국+탐색은 현대 심층 RL(DQN, AlphaZero)과 어떻게 연결되는가?**
> - *생각해볼 점*: 1990년대 사례들에 이미 현대 Deep RL의 어떤 핵심 컴포넌트들이 등장했는가?
> - *핵심 힌트 및 해설*: TD-Gammon의 **신경망 가치 함수 + 자가 대국 + 의사결정 시점 트리 탐색** 구조는 20여 년 뒤 **AlphaGo / AlphaZero**(신경망 + Self-Play + MCTS)로 직결되었고, Zhang & Dietterich가 Lin(1992)으로부터 차용한 **Experience Replay**는 Mnih et al.(2015)의 **DQN**에서 비선형 신경망 학습의 상관관계를 깨고 샘플 효율을 끌어올리는 핵심 장치가 되었다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 15 (Prospects)**: 이 챕터의 사례들이 보여준 "연속시간 SMDP", "상태 추정(부분 관측 엘리베이터 승객 수)", "시간적 추상화(Options)", "함수 근사 + 탐색 통합"은 Ch. 15에서 제시하는 강화학습의 미래 연구 과제로 그대로 이어진다.
- **현대 로보틱스 제어(Sim-to-Real / 저구동 제어)**: Acrobot에서 드러난 저구동 시스템의 에너지 펌핑, 보상 설계, 연속 상태 근사 문제는 현대 4족 보행(RMA)·휴머노이드 전신 제어 RL의 직접적인 출발점이다.
- **조합 최적화 RL(Neural Combinatorial Optimization)**: NASA Job-Shop의 Plan-Space RL과 상태-불변 정규화 보상(RDF) 아이디어는 오늘날 GNN/Transformer 기반 MRTA(다중 로봇 작업 할당) 및 차량 경로 문제(VRP, POMO) RL 연구의 원형이다.

## 7. 핵심 정리 체크리스트
- [ ] TD-Gammon의 비선형 $\text{TD}(\lambda)$ 갱신식, 198차원 보드 인코딩, Afterstate 활용 및 2~3-ply 탐색의 역할을 설명할 수 있다.
- [ ] Samuel의 체커에서 보상과 종단 상태 고정값이 빠졌을 때 발생할 수 있는 "자기 일관적 상수 해" 문제를 수식으로 설명할 수 있다.
- [ ] Acrobot의 저구동 동역학 특성과 48개 다차원 Tile Coding, $\varepsilon=0$ + 낙관적 초기화 조합의 이유를 설명할 수 있다.
- [ ] 연속시간 SMDP의 적분 리턴으로부터 가변 할인율 $e^{-\beta(t_2-t_1)}$이 포함된 SMDP Q-learning 갱신식을 유도할 수 있다.
- [ ] Job-Shop 스케줄링의 Plan-Space 정식화와 RDF 기반 보상 함수의 트레이드오프 계수($-0.001$)의 의미를 해석할 수 있다.
