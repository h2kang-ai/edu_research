---
id: "book-rl-sutton-ch02"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 2"
title: "Ch. 2 다중 팔 밴딧 (Multi-arm Bandits: Exploration-Exploitation · UCB · Gradient Bandits)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Multi-arm Bandit", "Exploration-Exploitation", "Epsilon-Greedy", "UCB", "Gradient Bandit", "Stochastic Approximation", "Contextual Bandit"]
summary: "상태 전이가 없는 비연관(Nonassociative) 환경인 n-팔 밴딧 문제를 통해 평가적 피드백과 탐험-활용 트레이드오프를 정식화하고, 점진적 표본 평균, 비정상 추적(지수 가중 평균), 낙관적 초기값, UCB, 그리고 확률적 경사 상승법 기반 Gradient Bandit을 수식으로 완전 유도한다."
relations:
  - target: "book-rl-sutton-ch01"
    type: "builds_on"
    label: "탐험-활용 트레이드오프 정식화"
---

## 1. 챕터 핵심 요약
> 이 챕터는 강화학습의 두 가지 난제(지연된 보상, 평가적 피드백) 중 **평가적 피드백(Evaluative Feedback)**과 **탐험-활용 딜레마(Exploration-Exploitation Dilemma)**를 순수하게 분리하여 분석하기 위해 상태가 하나뿐인 **다중 팔 밴딧($n$-Armed Bandit)** 문제를 도입한다. 표본 평균(Sample-Average)의 $O(1)$ 메모리 점진적 업데이트(Incremental Update)와 비정상(Nonstationary) 환경에서의 지수 가중 평균(Constant Step-Size)을 유도하고, $\varepsilon$-greedy, 낙관적 초기값(Optimistic Initial Values), 신뢰 상한(Upper-Confidence-Bound, UCB)을 비교한다. 마지막으로 가치 추정 대신 행동 선호도(Preference)를 직접 최적화하는 **Gradient Bandit** 알고리즘이 정확히 **확률적 경사 상승법(Stochastic Gradient Ascent)**임을 미분으로 증명하며, Ch. 3의 완전한 MDP로 넘어가는 징검다리로 문맥적 밴딧(Contextual Bandits)을 소개한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="다중 팔 밴딧 행동 선택 및 추정 업데이트 아키텍처">
    <defs>
      <marker id="arrow-ch02-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch02-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch02-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Action-Value Estimation Branch (Top) -->
    <rect x="24" y="22" width="250" height="122" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="149" y="46" text-anchor="middle" font-size="13.5" font-weight="700" fill="#065f46">Action-Value Estimation Q_t(a)</text>
    <text x="149" y="68" text-anchor="middle" font-size="11.5" fill="#047857">Q_{k+1} = Q_k + α [R_k - Q_k]</text>
    <text x="149" y="90" text-anchor="middle" font-size="11" fill="#065f46">• α = 1/k (Stationary Sample Avg)</text>
    <text x="149" y="108" text-anchor="middle" font-size="11" fill="#065f46">• α = const (Nonstationary Exp Avg)</text>
    <text x="149" y="126" text-anchor="middle" font-size="11" fill="#065f46">• Q_1(a) = +5 (Optimistic Init)</text>

    <!-- Action Selection Branch (Top-Middle) -->
    <rect x="316" y="22" width="250" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="441" y="46" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1d4ed8">Value-Based Action Selection</text>
    <text x="441" y="72" text-anchor="middle" font-size="11.5" fill="#1e40af">• Greedy: argmax_a Q_t(a)</text>
    <text x="441" y="94" text-anchor="middle" font-size="11.5" fill="#1e40af">• ε-Greedy: random w.p. ε</text>
    <text x="441" y="118" text-anchor="middle" font-size="11.5" fill="#1e40af">• UCB: argmax [Q_t(a) + c√(ln t / N_t(a))]</text>

    <!-- Preference-Based Branch (Bottom) -->
    <rect x="24" y="176" width="542" height="100" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="2"/>
    <text x="295" y="200" text-anchor="middle" font-size="13.5" font-weight="700" fill="#9d174d">Preference-Based: Gradient Bandit (Stochastic Gradient Ascent)</text>
    <text x="295" y="224" text-anchor="middle" font-size="11.5" fill="#be185d">Softmax Policy: π_t(a) = exp(H_t(a)) / Σ_b exp(H_t(b))</text>
    <text x="295" y="246" text-anchor="middle" font-size="11.5" fill="#be185d">Update: H_{t+1}(a) = H_t(a) + α (R_t - R̄_t)(I_{a=A_t} - π_t(a))</text>
    <text x="295" y="264" text-anchor="middle" font-size="11" fill="#831843">No value interpretation; Baseline R̄_t reduces variance without bias</text>

    <!-- Environment: n-Armed Bandit -->
    <rect x="634" y="84" width="202" height="132" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2.2"/>
    <text x="735" y="116" text-anchor="middle" font-size="14.5" font-weight="700" fill="#9a3412">n-Armed Bandit</text>
    <text x="735" y="140" text-anchor="middle" font-size="12" fill="#c2410c">True Value: q(a) = E[R_t | A_t=a]</text>
    <text x="735" y="164" text-anchor="middle" font-size="11.5" fill="#c2410c">Nonassociative (Single State)</text>
    <text x="735" y="186" text-anchor="middle" font-size="11.5" fill="#c2410c">Stochastic Reward R_t ~ p(r | a)</text>

    <!-- Arrows -->
    <line x1="274" y1="83" x2="312" y2="83" stroke="#059669" stroke-width="2" marker-end="url(#arrow-ch02-green)"/>
    <path d="M 566 83 L 600 83 L 600 130 L 630 130" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-ch02-blue)"/>
    <path d="M 566 226 L 600 226 L 600 170 L 630 170" fill="none" stroke="#db2777" stroke-width="2" marker-end="url(#arrow-ch02-main)"/>
    <text x="600" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">A_t</text>

    <!-- Feedback Loop -->
    <path d="M 735 216 L 735 308 L 149 308 L 149 280" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch02-main)"/>
    <path d="M 735 216 L 735 308 L 10 308 L 10 83 L 20 83" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow-ch02-main)"/>
    <text x="440" y="300" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">Evaluative Feedback: Scalar Reward R_t</text>
  </svg>
  <p class="diagram-caption">그림 1. 다중 팔 밴딧의 가치 추정 기반(ε-greedy, UCB) 및 선호도 기반(Gradient Bandit) 학습 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 평가적 피드백 vs 지시적 피드백
- **지시적 피드백(Instructive Feedback, 지도학습)**: 에이전트가 무엇을 했든 상관없이 "정답은 $a^*$"라고 알려준다.
- **평가적 피드백(Evaluative Feedback, 강화학습)**: 에이전트가 실제로 선택한 행동 $A_t$에 대한 보상 $R_t$만 알려줄 뿐, 선택하지 않은 다른 행동들이 더 좋았는지 나빴는지는 알려주지 않는다. 따라서 **능동적 탐험(Active Exploration)**이 필수적이다.
- 제어공학에서는 이 딜레마를 시스템 식별(Identification)과 제어(Control)를 동시에 수행해야 하는 **이중 제어 문제(Dual Control Problem, Feldbaum 1965)**로 부른다.

### 3.2 주요 기호 및 정의 요약

| 기호 | 의미 | 수식 / 범위 |
| :--- | :--- | :--- |
| $n$ | 선택 가능한 행동(팔, Arm)의 개수 | $a \in \{1, \dots, n\}$ |
| $q(a)$ | 행동 $a$의 참 가치 (True Action Value) | $q(a) = \mathbb{E}[R_t \mid A_t = a]$ |
| $Q_t(a)$ | 시점 $t$에서의 행동 $a$의 추정 가치 | $Q_t(a) \approx q(a)$ |
| $N_t(a)$ | 시점 $t$ 이전까지 행동 $a$가 선택된 횟수 | $N_t(a) \in \mathbb{Z}_{\ge 0}$ |
| $\alpha, \alpha_k(a)$ | 스텝 크기(Step-Size Parameter) | $\alpha \in (0, 1]$ |
| $H_t(a)$ | 시점 $t$에서의 행동 $a$의 수치적 선호도 (Preference) | $H_t(a) \in \mathbb{R}$ |
| $\pi_t(a)$ | 시점 $t$에서 행동 $a$를 선택할 확률 | $\Pr\{A_t = a\} \in [0, 1]$, $\sum_a \pi_t(a) = 1$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 표본 평균(Sample-Average)과 점진적 구현(Incremental Implementation)
시점 $t$ 이전까지 행동 $a$가 $N_t(a)$번 선택되어 보상 $R_1, R_2, \dots, R_{N_t(a)}$를 얻었다면, 가장 자연스러운 추정치는 표본 평균이다.

$$Q_t(a) = \frac{R_1 + R_2 + \dots + R_{N_t(a)}}{N_t(a)}$$

($N_t(a)=0$일 때는 기본값 $Q_1(a)=0$ 사용.) 대수의 법칙(Law of Large Numbers)에 의해 $N_t(a) \to \infty$이면 $Q_t(a) \to q(a)$로 수렴한다.
그러나 매 스텝 모든 과거 보상을 저장하고 합산하면 메모리와 계산량이 $O(t)$로 무한 증가한다. 이를 $O(1)$ 메모리와 $O(1)$ 연산으로 줄이기 위해, 단일 행동에 대해 첫 $k-1$개 보상의 평균을 $Q_k$라 두고 $k$번째 보상 $R_k$가 관측되었을 때의 새 평균 $Q_{k+1}$을 유도한다.

$$Q_{k+1} = \frac{1}{k} \sum_{i=1}^{k} R_i = \frac{1}{k} \left( R_k + \sum_{i=1}^{k-1} R_i \right)$$

정의에 의해 $\sum_{i=1}^{k-1} R_i = (k-1) Q_k$이므로 이를 대입하고 $Q_k - Q_k$를 더해 정리한다.

$$Q_{k+1} = \frac{1}{k} \left( R_k + (k-1) Q_k \right) = \frac{1}{k} \left( R_k + k Q_k - Q_k \right) = Q_k + \frac{1}{k} \left[ R_k - Q_k \right]$$

- **특수 경우 검증**: $k=1$일 때 $Q_2 = Q_1 + \frac{1}{1}(R_1 - Q_1) = R_1$이 되어 초기값 $Q_1$에 무관하게 정확히 성립한다.
- **강화학습의 보편적 갱신 형식**: 책 전체를 관통하는 점진적 추정 구조는 다음과 같다.

$$\text{NewEstimate} \leftarrow \text{OldEstimate} + \text{StepSize} \left[ \text{Target} - \text{OldEstimate} \right]$$

여기서 $\text{Target} - \text{OldEstimate}$는 추정 오차(Error)이며, 스텝 크기 $\alpha_k = \frac{1}{k}$만큼 목표치 방향으로 이동한다.

### 4.2 비정상(Nonstationary) 환경 추적과 지수 가중 평균
실제 강화학습 문제에서는 정책이 변하면서 유효 보상 분포가 시간에 따라 변하는 **비정상(Nonstationary)** 환경이 일반적이다. 이 경우 과거 보상에 동일한 가중치 $\frac{1}{k}$를 주는 대신, 최근 보상에 더 큰 가중치를 주기 위해 **상수 스텝 크기 $\alpha \in (0, 1]$**를 사용한다.

$$Q_{k+1} = Q_k + \alpha \left[ R_k - Q_k \right] = \alpha R_k + (1 - \alpha) Q_k$$

이 점화식을 $Q_1$까지 재귀적으로 전개하자.

$$Q_{k+1} = \alpha R_k + (1 - \alpha) \left[ \alpha R_{k-1} + (1 - \alpha) Q_{k-1} \right]$$

$$Q_{k+1} = \alpha R_k + (1 - \alpha)\alpha R_{k-1} + (1 - \alpha)^2 Q_{k-1}$$

$$Q_{k+1} = (1 - \alpha)^k Q_1 + \sum_{i=1}^{k} \alpha (1 - \alpha)^{k-i} R_i$$

- **가중치 합 검증 (볼록 결합 확인)**: 등비급수 공식을 이용하면 모든 가중치의 합이 정확히 $1$임을 확인할 수 있다.

$$(1 - \alpha)^k + \sum_{i=1}^{k} \alpha (1 - \alpha)^{k-i} = (1 - \alpha)^k + \alpha \cdot \frac{1 - (1 - \alpha)^k}{1 - (1 - \alpha)} = (1 - \alpha)^k + 1 - (1 - \alpha)^k = 1$$

- **물리적 의미**: $i$번째 보상 $R_i$에 곱해지는 가중치 $\alpha(1-\alpha)^{k-i}$는 경과 스텝 수 $k-i$에 따라 **지수적으로 감쇠(Exponential Recency-Weighted Average)**한다.
- **특수 경우 검증**: $\alpha = 1$이면 $(1-\alpha)^0 = 1$ 관례에 따라 $Q_{k+1} = R_k$가 되어 오직 가장 마지막 보상만 기억한다.

#### 확률적 근사(Stochastic Approximation) 수렴 조건 (Robbins–Monro)
일반적인 시변 스텝 크기 수열 $\{\alpha_k(a)\}$에 대해 $Q_k(a)$가 확률 $1$로 참값 $q(a)$에 수렴하기 위한 충분조건은 다음과 같다.

$$\sum_{k=1}^{\infty} \alpha_k(a) = \infty \quad \text{and} \quad \sum_{k=1}^{\infty} \alpha_k^2(a) < \infty$$

- 첫째 조건($\sum \alpha_k = \infty$): 초기 편향이나 무작위 잡음을 극복할 만큼 스텝의 총합이 충분히 커야 한다.
- 둘째 조건($\sum \alpha_k^2 < \infty$): 스텝 크기가 충분히 빠르게 $0$으로 줄어 추정치가 진동하지 않고 수렴해야 한다.
- **비교**: $\alpha_k = \frac{1}{k}$는 조화급수 발산($\sum \frac{1}{k} = \infty$)과 바젤 문제 수렴($\sum \frac{1}{k^2} = \frac{\pi^2}{6} < \infty$)으로 두 조건을 모두 만족한다. 반면 상수 $\alpha$는 둘째 조건을 위반하므로 완전히 수렴하지 않고 최신 보상에 계속 반응한다—이는 비정상 환경에서 오히려 **원하는 성질**이다.

### 4.3 탐험 전략 비교: $\varepsilon$-Greedy, 낙관적 초기값, UCB

1. **$\varepsilon$-Greedy 행동 선택**:
   확률 $1-\varepsilon$로 탐욕적 행동 $A_t = \arg\max_a Q_t(a)$를 선택하고, 확률 $\varepsilon$로 모든 행동 중 무작위 균등 선택한다. 극한에서 모든 행동이 무한 번 선택되므로($N_t(a) \to \infty$) 최적 행동을 선택할 확률이 $1 - \varepsilon + \frac{\varepsilon}{n}$ 이상으로 수렴한다. 단점은 비탐욕 행동들의 불확실성이나 잠재력을 구분하지 않고 무차별적으로 선택한다는 점이다.

2. **낙관적 초기값(Optimistic Initial Values)**:
   10-팔 테스트베드($q(a) \sim \mathcal{N}(0, 1)$)에서 초기값을 $Q_1(a) = +5$처럼 터무니없이 높게 설정하고 순수 탐욕($\varepsilon=0$)으로 행동한다. 어떤 팔을 당겨도 실제 보상이 $+5$보다 작아 "실망"하게 되어 추정치가 떨어지고, 자연스럽게 아직 덜 당긴 다른 팔들을 모두 시도하게 된다. 단, 초기 시점에만 작동하는 일회성 트릭이므로 **비정상 환경에는 부적합**하다.

3. **신뢰 상한 행동 선택(Upper-Confidence-Bound, UCB)**:
   단순 무작위 탐험 대신, 추정치와 **불확실성(분산)**을 함께 고려해 최적이 될 잠재력이 높은 행동을 결정론적으로 선택한다.

$$A_t = \arg\max_{a} \left[ Q_t(a) + c \sqrt{\frac{\ln t}{N_t(a)}} \right]$$

- **기호 및 의미**: $c > 0$은 탐험 정도(신뢰 수준)를 조절하는 상수이다. $N_t(a)=0$이면 분모가 $0$이므로 최우선 선택 대상이 된다.
- **동역학적 거동**: 행동 $a$를 선택할 때마다 $N_t(a)$가 증가해 불확실성 항이 감소한다. 반면 다른 행동을 선택하면 분자 $\ln t$가 천천히(로그 속도로) 증가해 언젠가는 모든 행동이 다시 선택되지만, 추정 가치가 낮거나 이미 많이 시도된 행동일수록 재선택 주기가 기하급수적으로 길어진다.
- **한계**: 10-팔 정상 테스트베드에서는 가장 우수한 성능을 보이지만, 비정상 환경이나 Ch. 9 이후의 대형 상태 공간/함수 근사(Function Approximation)로 확장하기가 $\varepsilon$-greedy보다 훨씬 어렵다.

### 4.4 Gradient Bandit 알고리즘과 확률적 경사 상승법 증명
가치 $Q_t(a)$를 추정하는 대신, 각 행동에 대한 수치적 **선호도(Preference) $H_t(a) \in \mathbb{R}$**를 학습하여 Softmax(Gibbs/Boltzmann) 분포로 행동을 확률적으로 선택한다.

$$\Pr\{A_t = a\} = \frac{e^{H_t(a)}}{\sum_{b=1}^{n} e^{H_t(b)}} = \pi_t(a)$$

선호도에는 보상 단위의 해석이 없으며 오직 **상대적 차이**만 중요하다(모든 $H_t(a)$에 상수 $1000$을 더해도 $\pi_t(a)$는 불변).
매 스텝 행동 $A_t$를 선택하고 보상 $R_t$를 받은 뒤, 기준선(Baseline) $\bar{R}_t$ (시점 $t$까지의 전체 평균 보상)를 이용해 다음과 같이 갱신한다.

$$H_{t+1}(A_t) = H_t(A_t) + \alpha \left( R_t - \bar{R}_t \right) \left( 1 - \pi_t(A_t) \right)$$

$$H_{t+1}(a) = H_t(a) - \alpha \left( R_t - \bar{R}_t \right) \pi_t(a), \quad \forall a \neq A_t$$

#### 단계별 증명: 이 갱신식이 정확한 확률적 경사 상승법(Stochastic Gradient Ascent)임을 보이기
성능 지표인 기대 보상 $\mathbb{E}[R_t] = \sum_b \pi_t(b) q(b)$를 최대화하는 정확한 경사 상승법은 다음과 같다.

$$H_{t+1}(a) = H_t(a) + \alpha \frac{\partial \mathbb{E}[R_t]}{\partial H_t(a)}$$

**Step 1. 기준선(Baseline) $X_t$의 자유로운 삽입**
확률의 총합은 항상 $1$이므로 $\sum_b \pi_t(b) = 1 \implies \sum_b \frac{\partial \pi_t(b)}{\partial H_t(a)} = 0$이다. 따라서 $b$에 무관한 임의의 스칼라 $X_t$를 빼도 기울기는 변하지 않는다.

$$\frac{\partial \mathbb{E}[R_t]}{\partial H_t(a)} = \sum_b q(b) \frac{\partial \pi_t(b)}{\partial H_t(a)} = \sum_b \left( q(b) - X_t \right) \frac{\partial \pi_t(b)}{\partial H_t(a)}$$

**Step 2. 기댓값(Expectation) 형태로 변환 (Log-Derivative / Score Function Trick)**
각 항에 $\frac{\pi_t(b)}{\pi_t(b)}$를 곱해 확률 변수 $A_t \sim \pi_t$에 대한 기댓값으로 바꾼다.

$$\frac{\partial \mathbb{E}[R_t]}{\partial H_t(a)} = \sum_b \pi_t(b) \left( q(b) - X_t \right) \frac{\partial \pi_t(b) / \partial H_t(a)}{\pi_t(b)} = \mathbb{E} \left[ \left( q(A_t) - X_t \right) \frac{\partial \pi_t(A_t) / \partial H_t(a)}{\pi_t(A_t)} \right]$$

여기서 $X_t = \bar{R}_t$로 두고, 조건부 기댓값 $\mathbb{E}[R_t \mid A_t] = q(A_t)$를 이용해 $q(A_t)$를 관측 샘플 $R_t$로 치환할 수 있다.

$$\frac{\partial \mathbb{E}[R_t]}{\partial H_t(a)} = \mathbb{E} \left[ \left( R_t - \bar{R}_t \right) \frac{\partial \pi_t(A_t) / \partial H_t(a)}{\pi_t(A_t)} \right]$$

**Step 3. Softmax 함수의 편미분 (몫의 미분법, Quotient Rule)**
지시 함수 $\mathbb{I}_{a=b}$ ($a=b$이면 $1$, 아니면 $0$)를 사용하여 $\frac{\partial \pi_t(b)}{\partial H_t(a)}$를 계산한다.

$$\frac{\partial \pi_t(b)}{\partial H_t(a)} = \frac{\partial}{\partial H_t(a)} \left( \frac{e^{H_t(b)}}{\sum_{c=1}^{n} e^{H_t(c)}} \right) = \frac{\mathbb{I}_{a=b} e^{H_t(a)} \sum_{c=1}^{n} e^{H_t(c)} - e^{H_t(b)} e^{H_t(a)}}{\left( \sum_{c=1}^{n} e^{H_t(c)} \right)^2}$$

분자를 두 항으로 분리하면 정확히 Softmax 확률의 곱으로 정리된다.

$$\frac{\partial \pi_t(b)}{\partial H_t(a)} = \mathbb{I}_{a=b} \frac{e^{H_t(b)}}{\sum_c e^{H_t(c)}} - \frac{e^{H_t(b)}}{\sum_c e^{H_t(c)}} \cdot \frac{e^{H_t(a)}}{\sum_c e^{H_t(c)}} = \pi_t(b) \left( \mathbb{I}_{a=b} - \pi_t(a) \right)$$

**Step 4. 대입 및 최종 알고리즘 도출**
Step 3의 결과를 Step 2에 대입하면 분모·분자의 $\pi_t(A_t)$가 약분된다.

$$\frac{\partial \mathbb{E}[R_t]}{\partial H_t(a)} = \mathbb{E} \left[ \left( R_t - \bar{R}_t \right) \left( \mathbb{I}_{a=A_t} - \pi_t(a) \right) \right]$$

이 기댓값의 단일 스텝 샘플을 경사 상승법에 대입하면 정확히 Gradient Bandit 갱신식과 일치한다.

$$H_{t+1}(a) = H_t(a) + \alpha \left( R_t - \bar{R}_t \right) \left( \mathbb{I}_{a=A_t} - \pi_t(a) \right), \quad \forall a$$

- **기준선 $\bar{R}_t$의 역할**: 기댓값(편향, Bias)에는 아무런 영향을 주지 않지만, 보상이 전체적으로 $+4$만큼 이동(Shift)된 환경에서 **업데이트의 분산(Variance)을 극적으로 줄여** 수렴 속도를 크게 높인다.

### 4.5 연관 탐색(Associative Search / Contextual Bandits)
매 스텝 주어지는 상황(Context/Color)에 따라 최적 팔이 달라지는 문제를 **연관 탐색(Contextual Bandits)**이라 한다. 이는 **상황→행동 정책을 학습**한다는 점에서 완전한 RL과 같지만, 행동이 **다음 상황(Next State)에는 영향을 주지 않고 즉각적 보상만 바꾼다**는 점에서 여전히 밴딧에 머무른다. 행동이 다음 상태까지 바꿀 때 비로소 Ch. 3의 완전한 MDP가 된다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. UCB($c=2$) 성능 곡선(Figure 2.3)에서 정확히 11번째 스텝에 뚜렷한 스파이크(Spike)가 나타나는 이유는 무엇인가?**
> - *생각해볼 점*: 10-팔 테스트베드에서 $t=1, \dots, 10$ 동안 UCB는 어떤 행동을 선택하며, $t=11$과 $t=12$에서는 무엇이 일어나는가?
> - *핵심 힌트 및 해설*: 처음 $10$스텝 동안은 $N_t(a)=0$인 팔이 존재하므로 $10$개의 팔을 정확히 한 번씩 모두 시도한다. 따라서 $t=11$ 시점에는 모든 팔의 $N_{11}(a)=1$이 되어 불확실성 항 $c\sqrt{\ln 11 / 1}$이 모든 팔에서 동일해진다! 즉, **$t=11$에서는 순수 탐욕(Greedy)하게 첫 10번 중 가장 높은 보상을 준 팔을 선택**하므로 평균 보상이 급등한다. 그러나 $t=12$가 되면 방금 뽑은 팔의 분모가 $N_{12}(a)=2$로 커져 불확실성 항이 $\frac{1}{\sqrt{2}}$배로 급감하고($c=2$로 크므로), 아직 $N=1$인 다른 팔의 보너스가 압도하여 다시 탐험으로 돌아가면서 보상이 뚝 떨어진다.

> **고민 2. 낙관적 초기값(Figure 2.2)의 초반 곡선에서 2000개 태스크 평균임에도 진동(Oscillation)과 스파이크가 발생하는 이유는? (Exercise 2.5)**
> - *생각해볼 점*: $Q_1(a)=+5$, $\alpha=0.1$일 때 처음 10스텝과 11번째 스텝에서 각 팔의 추정치 $Q_t(a)$는 대략 얼마인가?
> - *핵심 힌트 및 해설*: 처음 10스텝 동안 모든 팔을 한 번씩 시도하면 $Q(a) \approx 0.9 \times 5 + 0.1 \times R \approx 4.5 + 0.1 R$이 된다. 따라서 11번째 스텝에는 가장 운이 좋았던 팔(최적 팔일 확률이 높음)이 선택되어 **최적 행동 비율이 급등**한다. 하지만 그 팔이 또다시 $+5$보다 작은 보상을 받아 $Q \approx 4.05$로 떨어지면, 12~20번째 스텝에서는 여전히 $\approx 4.5$에 머물러 있는 나머지 열등한 팔들을 다시 한 바퀴 순회하게 되어 최적 행동 비율이 급락하는 주기적 진동이 생긴다.

> **고민 3. Gradient Bandit에서 기준선 $\bar{R}_t$를 $0$으로 고정하면($E[q(a)]=+4$ 환경) 왜 성능이 급격히 저하되는가?**
> - *생각해볼 점*: 증명에서 $X_t=0$이어도 기댓값은 여전히 정확한 기울기(Unbiased)인데, 왜 실제 학습은 망가지는가?
> - *핵심 힌트 및 해설*: $q(a) \approx +4$인데 기준선이 $0$이면, **최악의 팔을 선택해도 $R_t > 0$**이 되어 그 팔의 선호도 $H_t(A_t)$가 일단 증가한다. 비록 기댓값은 정확하지만 매 스텝의 업데이트 크기 $\alpha R_t$의 분산이 매우 커져, 초반에 우연히 선택된 열등한 팔의 확률 $\pi_t(a)$가 $1$에 가깝게 포화(Saturation)되면서 탐험이 조기에 중단된다.

> **고민 4. 비정상 환경에서 일반 시변 스텝 크기 $\alpha_k$를 쓸 때 $Q_{k+1}$의 가중치 전개식은 어떻게 변하는가? (Exercise 2.3)**
> - *생각해볼 점*: $Q_{k+1} = (1-\alpha_k)Q_k + \alpha_k R_k$를 재귀 전개하여 $R_i$에 붙는 가중치를 구해보라.
> - *핵심 힌트 및 해설*: $Q_{k+1} = Q_1 \prod_{j=1}^{k} (1-\alpha_j) + \sum_{i=1}^{k} \alpha_i R_i \prod_{j=i+1}^{k} (1-\alpha_j)$이다. 여기서 $\alpha_j = \alpha$ (상수)이면 $(1-\alpha)^{k-i}$로, $\alpha_j = \frac{1}{j}$이면 $\prod_{j=i+1}^k \frac{j-1}{j} = \frac{i}{k}$가 되어 $\alpha_i \cdot \frac{i}{k} = \frac{1}{k}$ (균등 표본 평균)로 정확히 환원된다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 3 (Finite MDPs)**: 문맥적 밴딧(Contextual Bandits)에 상태 전이 $p(s' \mid s, a)$가 결합되면 완전한 MDP가 된다.
- **Ch. 5 & Ch. 6 (MC / TD Control)**: $\varepsilon$-greedy 탐험과 점진적 업데이트 $Q \leftarrow Q + \alpha[\text{Target} - Q]$는 SARSA와 Q-Learning의 핵심 구성요소로 그대로 계승된다.
- **Ch. 13 (Policy Gradient Methods)**: Gradient Bandit의 Softmax 미분 및 Baseline 분산 감소 트릭은 그대로 **REINFORCE** 알고리즘과 **Actor-Critic**의 Advantage Function $A(s,a) = Q(s,a) - V(s)$로 일반화된다.
- **현대 응용**: UCB 원리는 AlphaGo/MuZero의 **PUCT(Monte Carlo Tree Search)** 탐험 보너스로 확장되었으며, Contextual Bandits는 온라인 추천 시스템·광고 배치·임상시험 설계의 표준 프레임워크다.

## 7. 핵심 정리 체크리스트
- [ ] 표본 평균 $Q_t(a)$에서 $O(1)$ 점진적 갱신식 $Q_{k+1} = Q_k + \frac{1}{k}[R_k - Q_k]$을 직접 유도할 수 있다.
- [ ] 상수 스텝 크기 $\alpha$가 지수 가중 이동 평균을 형성함을 증명하고, Robbins–Monro 수렴 조건과의 관계를 설명할 수 있다.
- [ ] $\varepsilon$-greedy, 낙관적 초기값, UCB의 탐험 메커니즘과 정상/비정상 환경에서의 장단점을 비교할 수 있다.
- [ ] Gradient Bandit이 기준선 $\bar{R}_t$에 무관하게 편향 없는 확률적 경사 상승법임을 Softmax 몫의 미분법까지 포함해 완전 유도할 수 있다.
