---
id: "book-rl-sutton-ch05"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 5"
title: "Ch. 5 몬테카를로 방법 (Monte Carlo Methods: Model-Free Prediction/Control · Importance Sampling)"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Monte Carlo", "Model-Free RL", "Exploring Starts", "On-Policy", "Off-Policy", "Importance Sampling", "Weighted Importance Sampling"]
summary: "환경 동역학 모델 없이 에피소드의 완전한 표본 반환값(Sample Return) 평균만으로 가치 함수와 최적 정책을 학습하는 몬테카를로(MC) 방법—First/Every-Visit 예측, ε-소프트 온폴리시 제어 정리 증명, 오프폴리시 중요도 샘플링(Ordinary vs Weighted IS)의 분산 분석과 점진적 구현을 단계별로 유도한다."
relations:
  - target: "book-rl-sutton-ch04"
    type: "extends"
    label: "모델 기반 DP → 모델 프리 MC"
---

## 1. 챕터 핵심 요약
> **몬테카를로(Monte Carlo, MC) 방법**은 환경의 전이 확률 모델 $p(s', r \mid s, a)$을 전혀 알지 못해도, 실제 또는 시뮬레이션 경험에서 얻은 **완전한 에피소드의 표본 반환값(Sample Return) $G_t$를 평균**하여 가치 함수와 최적 정책을 학습하는 최초의 **모델 프리(Model-Free)** 학습법이다. DP와 달리 다른 상태의 추정치에 의존하지 않는 **비부트스트래핑(No Bootstrapping)** 구조를 가지므로 각 상태의 추정이 독립적이며 마르코프 성질 위반에도 덜 취약하다. 이 챕터는 모델이 없을 때 상태 가치 대신 행동 가치 $q_\pi(s, a)$를 추정해야 하는 이유, 탐험을 유지하는 **온폴리시($\varepsilon$-soft) 제어의 정책 개선 증명**, 그리고 행동 정책 $\mu$의 데이터로 목표 정책 $\pi$를 평가·제어하는 **오프폴리시 중요도 샘플링(Importance Sampling, IS)**의 분산 폭발과 가중(Weighted) IS 점진적 구현을 수식으로 완전 정립한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="몬테카를로 모델 프리 예측·제어 및 중요도 샘플링 구조">
    <defs>
      <marker id="arrow-ch05-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
      </marker>
      <marker id="arrow-ch05-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-ch05-pink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#db2777"/>
      </marker>
    </defs>

    <!-- Left: Full Episode Sampling -->
    <rect x="20" y="24" width="218" height="280" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="129" y="50" text-anchor="middle" font-size="13.5" font-weight="700" fill="#9a3412">Model-Free Experience</text>
    <text x="129" y="72" text-anchor="middle" font-size="11.5" fill="#c2410c">Complete Episode (No Bootstrap)</text>

    <!-- Trajectory chain -->
    <circle cx="129" cy="104" r="10" fill="#ffffff" stroke="#ea580c" stroke-width="2"/>
    <text x="158" y="108" font-size="11" fill="#9a3412">S_t, A_t</text>
    <line x1="129" y1="114" x2="129" y2="144" stroke="#ea580c" stroke-width="1.8"/>
    <circle cx="129" cy="150" r="5" fill="#ea580c"/>
    <text x="166" y="154" font-size="11" fill="#9a3412">R_{t+1}</text>
    <line x1="129" y1="155" x2="129" y2="185" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="3,2"/>
    <circle cx="129" cy="195" r="10" fill="#ffffff" stroke="#ea580c" stroke-width="2"/>
    <text x="164" y="199" font-size="11" fill="#9a3412">S_{T-1}</text>
    <line x1="129" y1="205" x2="129" y2="235" stroke="#ea580c" stroke-width="1.8"/>
    <rect x="119" y="238" width="20" height="20" fill="#9a3412"/>
    <text x="172" y="252" font-size="11" font-weight="700" fill="#9a3412">Terminal T</text>
    <text x="129" y="286" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">G_t = Σ γ^k R_{t+k+1}</text>

    <!-- Top-Right: On-Policy MC Control -->
    <rect x="282" y="24" width="558" height="126" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="561" y="48" text-anchor="middle" font-size="13.5" font-weight="700" fill="#065f46">On-Policy MC Control (Behavior = Target = π)</text>
    <rect x="302" y="64" width="246" height="68" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="425" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">1. MC ES (Exploring Starts)</text>
    <text x="425" y="108" text-anchor="middle" font-size="11" fill="#047857">Random (S_0, A_0), Greedy π(s)=argmax Q</text>
    <text x="425" y="123" text-anchor="middle" font-size="10.5" fill="#047857">Simulators only (unrealistic in real world)</text>

    <rect x="574" y="64" width="246" height="68" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="697" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">2. ε-Soft On-Policy MC</text>
    <text x="697" y="108" text-anchor="middle" font-size="11" fill="#047857">π(a|s) ≥ ε/|A(s)|, ε-greedy improvement</text>
    <text x="697" y="123" text-anchor="middle" font-size="10.5" fill="#047857">Optimal among ε-soft policies (ṽ_*)</text>

    <!-- Bottom-Right: Off-Policy MC via Importance Sampling -->
    <rect x="282" y="174" width="558" height="130" rx="12" fill="#fdf2f8" stroke="#db2777" stroke-width="2"/>
    <text x="561" y="198" text-anchor="middle" font-size="13.5" font-weight="700" fill="#9d174d">Off-Policy MC via Importance Sampling (Behavior μ ≠ Target π)</text>
    <text x="561" y="220" text-anchor="middle" font-size="11.5" fill="#be185d">IS Ratio: ρ_t^T = Π_{k=t}^{T-1} [ π(A_k | S_k) / μ(A_k | S_k) ]  (MDP dynamics cancel!)</text>

    <rect x="302" y="234" width="246" height="56" rx="8" fill="#ffffff" stroke="#db2777" stroke-width="1.5"/>
    <text x="425" y="255" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9d174d">Ordinary IS: Σ ρ G / |T(s)|</text>
    <text x="425" y="275" text-anchor="middle" font-size="10.5" fill="#be185d">Unbiased, but unbounded/infinite variance</text>

    <rect x="574" y="234" width="246" height="56" rx="8" fill="#ffffff" stroke="#db2777" stroke-width="1.5"/>
    <text x="697" y="255" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9d174d">Weighted IS: Σ ρ G / Σ ρ</text>
    <text x="697" y="275" text-anchor="middle" font-size="10.5" fill="#be185d">Biased (→ 0), bounded variance, preferred</text>

    <!-- Arrows -->
    <path d="M 238 118 L 278 88" fill="none" stroke="#059669" stroke-width="2.2" marker-end="url(#arrow-ch05-green)"/>
    <path d="M 238 208 L 278 238" fill="none" stroke="#db2777" stroke-width="2.2" marker-end="url(#arrow-ch05-pink)"/>
  </svg>
  <p class="diagram-caption">그림 1. 모델 프리 몬테카를로(MC) 방법의 완전 에피소드 백업, 온폴리시(ε-soft) 제어, 그리고 오프폴리시 중요도 샘플링 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 DP 대비 몬테카를로 방법의 4대 장점
1. **완전한 모델 프리(Model-Free) 학습**: 환경 동역학 $p(s', r \mid s, a)$ 없이 실제 상호작용 경험만으로 최적 정책을 학습한다.
2. **시뮬레이션(Sample) 모델 활용**: 블랙잭(Example 5.1)처럼 규칙을 다 알아도 명시적 전이 확률표를 계산하기는 매우 번거롭고 오류가 나기 쉬운 반면, 시뮬레이터로 표본 에피소드를 생성하는 것은 극히 쉽다.
3. **상태별 독립 추정 (국소 집중 가능)**: MC는 부트스트래핑을 하지 않으므로 **단일 상태 $s$의 가치를 추정하는 계산량이 전체 상태 수 $\lvert \mathcal{S} \rvert$와 완전히 무관**하다(Example 5.2 비눗방울 디리클레 문제에서 무작위 보행으로 특정 한 점의 높이만 계산).
4. **비마르코프(Non-Markov) 환경에 대한 강인성**: 후속 상태의 추정치에 의존하지 않고 실제 반환값만 평균하므로 마르코프 성질이 깨진 환경에서도 DP/TD보다 덜 손상된다.

### 3.2 First-Visit MC vs Every-Visit MC 및 기호 요약

| 개념 / 기호 | 의미 | 특징 |
| :--- | :--- | :--- |
| First-Visit MC | 각 에피소드에서 상태 $s$의 **첫 방문** 이후 반환값만 평균 | i.i.d. 표본 → 비편향(Unbiased), 표준오차 $O(1/\sqrt{n})$ |
| Every-Visit MC | 각 에피소드에서 상태 $s$의 **모든 방문** 이후 반환값을 평균 | 점근적으로 $v_\pi(s)$ 수렴, 함수 근사·적격 흔적(Ch. 7, 9)과 자연스럽게 결합 |
| $\pi, \mu$ | 목표 정책(Target Policy) / 행동 정책(Behavior Policy) | On-Policy는 $\pi = \mu$, Off-Policy는 $\pi \neq \mu$ |
| $\rho_t^T$ | 시점 $t$부터 종료 $T$까지의 중요도 샘플링 비율 | $\prod_{k=t}^{T-1} \frac{\pi(A_k \mid S_k)}{\mu(A_k \mid S_k)}$ |
| $C_n, W_n$ | 가중 중요도 샘플링의 누적 가중치 합 / 현재 궤적 가중치 | $C_n = \sum_{k=1}^{n} W_k$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 모델 프리 제어와 행동 가치 $q_\pi(s, a)$, 그리고 탐험의 딜레마
DP에서는 $v_\pi$만 알아도 1-스텝 선행 탐색으로 정책 개선이 가능했지만, 모델이 없는 MC에서는 상태 가치만으로 어떤 행동이 좋은지 알 수 없다. 따라서 **행동 가치 $q_\pi(s, a)$를 직접 추정**하여 모델 없이 탐욕 정책 $\pi(s) = \arg\max_a Q(s, a)$를 구성한다.
- **문제점**: 결정론적 정책 $\pi$를 따르면 각 상태에서 오직 하나의 행동만 경험하므로 나머지 행동의 $Q(s, a)$는 영원히 갱신되지 않는다.
- **해결책 1 (Exploring Starts, MC ES)**: 모든 에피소드의 시작 상태-행동 쌍 $(S_0, A_0)$을 모든 쌍에 양의 확률이 가도록 무작위 선택한다. 시뮬레이터(예: 블랙잭)에서는 가능하지만 실세계 로봇에는 적용 불가.

### 4.2 온폴리시(On-Policy) $\varepsilon$-소프트 MC 제어의 정책 개선 증명
탐험 시작(ES) 가정을 제거하기 위해, 모든 상태와 행동에 대해 $\pi(a \mid s) \ge \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}$를 만족하는 **$\varepsilon$-소프트($\varepsilon$-soft) 정책** 집합만 고려하고, 정책 개선 단계에서 순수 탐욕 대신 **$\varepsilon$-탐욕($\varepsilon$-greedy) 정책**으로 갱신한다.

$$\pi'(a \mid s) = \begin{cases} 1 - \varepsilon + \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}, & a = \arg\max_{a'} q_\pi(s, a') \\ \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}, & \text{otherwise} \end{cases}$$

#### 증명: 임의의 $\varepsilon$-소프트 정책 $\pi$에 대해 $\varepsilon$-탐욕 정책 $\pi'$는 항상 개선된다 (Eq. 5.2)
임의의 상태 $s \in \mathcal{S}$에서 정책 개선 정리의 조건 $q_\pi(s, \pi'(s)) \ge v_\pi(s)$을 확인하자.

$$q_\pi(s, \pi'(s)) = \sum_{a} \pi'(a \mid s) q_\pi(s, a) = \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert} \sum_{a} q_\pi(s, a) + (1 - \varepsilon) \max_{a} q_\pi(s, a)$$

여기서 임의의 $\varepsilon$-소프트 정책 $\pi$는 $\pi(a \mid s) \ge \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}$이므로, $w(a) = \frac{\pi(a \mid s) - \varepsilon / \lvert \mathcal{A}(s) \rvert}{1 - \varepsilon}$는 음이 아니고 총합이 $\sum_a w(a) = \frac{1 - \varepsilon}{1 - \varepsilon} = 1$인 **확률 가중치**이다. 최댓값은 임의의 가중 평균보다 크거나 같으므로 다음 부등식이 성립한다.

$$q_\pi(s, \pi'(s)) \ge \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert} \sum_{a} q_\pi(s, a) + (1 - \varepsilon) \sum_{a} \frac{\pi(a \mid s) - \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}}{1 - \varepsilon} q_\pi(s, a)$$

$$(1-\varepsilon)\text{가 약분되고 } \frac{\varepsilon}{\lvert \mathcal{A}(s) \rvert}\sum_a q_\pi(s,a)\text{가 상쇄되므로:}$$

$$q_\pi(s, \pi'(s)) \ge \sum_{a} \pi(a \mid s) q_\pi(s, a) = v_\pi(s) \quad \blacksquare$$

- **최적성 해석**: 등호가 성립하여 개선이 멈추면, $v_\pi$는 "확률 $\varepsilon$로 행동을 무작위 재선택하는 변형 환경"의 유일한 최적 가치 함수 $\tilde{v}_*$의 벨만 최적 방정식을 만족한다. 즉, $\pi$는 **모든 $\varepsilon$-소프트 정책 중 최적 정책**이다.

### 4.3 오프폴리시(Off-Policy) 예측과 중요도 샘플링(Importance Sampling)
탐험을 수행하는 **행동 정책(Behavior Policy) $\mu$**로부터 생성된 에피소드만으로, 우리가 진정으로 학습하려는 결정론적 **목표 정책(Target Policy) $\pi$**의 가치를 추정하고자 한다. 이를 위해 **피복 가정(Coverage Assumption)**: $\pi(a \mid s) > 0 \implies \mu(a \mid s) > 0$이 필수적이다.

#### Step 1. 중요도 샘플링 비율(Importance-Sampling Ratio) 유도 (Eq. 5.3)
상태 $S_t$에서 시작하여 궤적 $A_t, S_{t+1}, A_{t+1}, \dots, S_T$가 정책 $\pi$ 하에서 발생할 확률은 $\prod_{k=t}^{T-1} \pi(A_k \mid S_k) p(S_{k+1} \mid S_k, A_k)$이다. 따라서 목표 정책과 행동 정책 하의 궤적 확률 비는 다음과 같다.

$$\rho_t^T = \frac{\prod_{k=t}^{T-1} \pi(A_k \mid S_k) \, p(S_{k+1} \mid S_k, A_k)}{\prod_{k=t}^{T-1} \mu(A_k \mid S_k) \, p(S_{k+1} \mid S_k, A_k)} = \prod_{k=t}^{T-1} \frac{\pi(A_k \mid S_k)}{\mu(A_k \mid S_k)}$$

- **핵심 통찰**: 미지의 환경 전이 확률 $p(S_{k+1} \mid S_k, A_k)$가 분자와 분모에서 **완벽히 약분**된다! 따라서 $\rho_t^T$는 환경 모델 없이 오직 두 정책 $\pi, \mu$만으로 계산 가능하다.

#### Step 2. 일반(Ordinary) IS vs 가중(Weighted) IS 비교 (Eq. 5.4, 5.5)
상태 $s$의 방문 시점 집합을 $\mathcal{T}(s)$, 각 시점 $t$ 이후의 종료 시점을 $T(t)$라 하자.

**1. 일반 중요도 샘플링 (Ordinary IS)**

$$V(s) = \frac{\sum_{t \in \mathcal{T}(s)} \rho_t^{T(t)} G_t}{\lvert \mathcal{T}(s) \rvert}$$

**2. 가중 중요도 샘플링 (Weighted IS)**

$$V(s) = \frac{\sum_{t \in \mathcal{T}(s)} \rho_t^{T(t)} G_t}{\sum_{t \in \mathcal{T}(s)} \rho_t^{T(t)}}$$

| 비교 항목 | 일반 중요도 샘플링 (Ordinary IS) | 가중 중요도 샘플링 (Weighted IS) |
| :--- | :--- | :--- |
| 편향 (Bias) | **비편향 (Unbiased)**: $\mathbb{E}[\rho G] = v_\pi(s)$ | 유한 표본에서 **편향 존재** (초기 $v_\mu(s)$로 치우침), $n \to \infty$ 시 편향 $0$ |
| 분산 (Variance) | **유계 아님 (무한대 가능)** | **항상 유계** (단일 반환값 최대 가중치 $= 1$), $n \to \infty$ 시 분산 $\to 0$ |
| 실용성 | 루프가 있는 MDP에서 발산·불안정 | 실전에서 압도적으로 낮은 MSE, 표준 선택 |

#### Step 3. 일반 IS의 무한 분산(Infinite Variance) 증명 (Example 5.5)
단일 비종료 상태 $s$, 행동 `{back, end}`, 목표 정책 $\pi(\text{back} \mid s)=1$, 행동 정책 $\mu(\text{back} \mid s)=0.5$를 고려하자. `back`은 확률 $0.9$로 $s$에 머물고, 확률 $0.1$로 보상 $+1$을 주며 종료한다($v_\pi(s)=1$).
`end`로 끝나는 에피소드는 $\rho=0$이므로 무시하고, 길이 $k+1$ ($k \ge 0$)인 `back` 전용 에피소드의 발생 확률은 $\left(\frac{1}{2} \cdot 0.9\right)^k \left(\frac{1}{2} \cdot 0.1\right)$, 비율은 $\rho = 2^{k+1}$, 반환값 $G_0 = 1$이다. 따라서 2차 모멘트는 다음과 같이 발산한다.

$$\mathbb{E}_\mu \left[ \left( \rho_0^T G_0 \right)^2 \right] = \sum_{k=0}^{\infty} \left( \frac{0.9}{2} \right)^k \left( \frac{0.1}{2} \right) \left( 2^{k+1} \right)^2 = 0.2 \sum_{k=0}^{\infty} (0.9 \times 2)^k = 0.2 \sum_{k=0}^{\infty} 1.8^k = \infty$$

평균은 $1$로 유한하지만 분산 $\text{Var}[\rho G] = \mathbb{E}[(\rho G)^2] - 1^2 = \infty$이므로 수백만 에피소드 후에도 일반 IS 추정치는 $1$로 수렴하지 않고 요동친다.

### 4.4 가중 중요도 샘플링의 점진적 구현 유도 (Eq. 5.6 → Eq. 5.7, Exercise 5.8)
반환값 수열 $G_1, \dots, G_n$과 가중치 $W_1, \dots, W_n$에 대해 누적 가중치 $C_n = \sum_{k=1}^{n} W_k$라 두고, $V_{n+1} = \frac{\sum_{k=1}^{n} W_k G_k}{C_n}$을 $V_n = \frac{\sum_{k=1}^{n-1} W_k G_k}{C_{n-1}}$로 표현하자.

$$V_{n+1} = \frac{1}{C_n} \left( W_n G_n + \sum_{k=1}^{n-1} W_k G_k \right) = \frac{1}{C_n} \left( W_n G_n + C_{n-1} V_n \right)$$

$C_{n-1} = C_n - W_n$을 대입하여 정리한다.

$$V_{n+1} = \frac{1}{C_n} \left( W_n G_n + (C_n - W_n) V_n \right) = V_n + \frac{W_n}{C_n} \left[ G_n - V_n \right]$$

- **특수 경우 검증**: On-Policy($\pi = \mu$)일 때는 모든 $W_k = 1$, $C_n = n$이므로 정확히 Ch. 2의 표본 평균 점진적 갱신식 $V_{n+1} = V_n + \frac{1}{n}[G_n - V_n]$으로 환원된다.
- **오프폴리시 MC 제어의 한계 (Tail-Only Learning)**: Figure 5.10에서 에피소드를 뒤에서부터 역순($t = T-1, \dots, 0$)으로 순회할 때, 결정론적 목표 정책 $\pi(S_t) \neq A_t$인 비탐욕 행동이 한 번이라도 나오면 $W = 0$이 되어 루프를 탈출(`ExitForLoop`)한다. 즉, **마지막 탐험 행동 이후의 꼬리(Tail) 구간에서만 학습**하므로 긴 에피소드 앞부분의 학습이 매우 느리다.

### 4.5 할인 인식(Discounting-Aware) 절단 중요도 샘플링 (Section 5.8)
에피소드 길이가 $100$이고 $\gamma=0$이라면 실제 반환값은 $G_0 = R_1$뿐인데도 기존 IS는 100개 비율의 곱을 모두 곱해 불필요한 분산을 폭증시킨다.
할인율 $\gamma \in [0, 1)$을 매 스텝 확률 $1-\gamma$로 부분 종료되는 과정으로 해석하면, 전체 반환값 $G_t$를 비할인 부분 반환값(Flat Partial Return) $\bar{G}_t^h = \sum_{k=t+1}^{h} R_k$의 가중합으로 정확히 분해할 수 있다.

$$G_t = \gamma^{T-t-1} \bar{G}_t^T + (1 - \gamma) \sum_{h=t+1}^{T-1} \gamma^{h-t-1} \bar{G}_t^h$$

이제 각 수평선 $h$의 부분 반환값 $\bar{G}_t^h$에는 시점 $h$까지만 곱한 절단 비율 $\rho_t^h = \prod_{k=t}^{h-1} \frac{\pi(A_k \mid S_k)}{\mu(A_k \mid S_k)}$만 적용함으로써(Eq. 5.8, 5.9), 이후 불필요한 비율 곱으로 인한 분산 폭발을 극적으로 억제할 수 있다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 블랙잭 오프폴리시 가중 IS 학습 곡선(Figure 5.7)에서 에러가 처음에 감소하지 않고 오히려 증가했다가 감소하는 이유는 무엇인가? (Exercise 5.5)**
> - *생각해볼 점*: 초기값 $V(s)=0$이고 참값은 $v_\pi(s) \approx -0.27726$이다. 행동 정책 $\mu$ 하에서 첫 번째로 $\rho > 0$인 에피소드가 발생했을 때, 가중 IS의 추정치는 얼마가 되는가?
> - *핵심 힌트 및 해설*: 초기 추정치 $V=0$은 참값 $-0.277$과 제곱 오차가 약 $0.077$로 매우 작다! 그러나 $\rho > 0$인 첫 번째 유효 에피소드가 관측되면 가중 IS의 분자·분모에서 $\rho$가 약분되어 추정치가 즉시 단일 반환값 $+1$ 또는 $-1$로 튀어버린다(제곱 오차가 $(1 - (-0.277))^2 \approx 1.63$ 또는 $(-1 - (-0.277))^2 \approx 0.52$로 급등). 이후 에피소드가 누적되면서 표본 평균이 $-0.277$에 수렴함에 따라 MSE가 다시 감소한다.

> **고민 2. 무한 분산 예제(Example 5.5)에서 First-Visit MC 대신 Every-Visit MC로 일반 IS를 수행하면 분산은 여전히 무한대인가? (Exercise 5.6)**
> - *생각해볼 점*: 길이 $k+1$인 에피소드에서 상태 $s$는 $k+1$번 방문되며, 첫 방문의 가중치 $\rho_0^T = 2^{k+1}$가 여전히 합에 포함된다.
> - *핵심 힌트 및 해설*: 그렇다, 여전히 **무한대**이다. Every-Visit MC에서도 첫 번째 방문 시점 $t=0$에 대응하는 항 $\rho_0^T G_0 = 2^{k+1}$이 그대로 포함되며, 나머지 방문 항들($2^k, 2^{k-1}, \dots, 2$)도 모두 양수이므로 제곱 기댓값은 First-Visit보다 오히려 더 커져 $0.2 \sum 1.8^k = \infty$로 발산한다.

> **고민 3. 행동 가치 $Q(s, a)$에 대한 오프폴리시 가중 IS 추정식(Exercise 5.4)에서 중요도 샘플링 비율 $\rho$의 시작 인덱스는 $k=t$인가, $k=t+1$인가?**
> - *생각해볼 점*: $q_\pi(s, a) = \mathbb{E}_\pi[G_t \mid S_t=s, A_t=a]$는 이미 상태 $S_t=s$에서 행동 $A_t=a$를 취한 **조건부 기댓값**이다!
> - *핵심 힌트 및 해설*: $A_t=a$는 이미 조건으로 주어졌으므로 시점 $t$의 행동 선택 확률 비 $\frac{\pi(A_t \mid S_t)}{\mu(A_t \mid S_t)}$는 곱하지 않고, **다음 스텝 $k = t+1$부터** 종료 시점 $T(t)-1$까지의 곱 $\rho_{t+1}^{T(t)} = \prod_{k=t+1}^{T(t)-1} \frac{\pi(A_k \mid S_k)}{\mu(A_k \mid S_k)}$을 사용해야 한다! Figure 5.9 및 5.10 의사코드에서 `Q(S_t, A_t)`를 **먼저 갱신한 뒤**에야 `W ← W * π(A_t|S_t) / μ(A_t|S_t)`를 곱하는 이유가 바로 이 때문이다.

> **고민 4. 왜 MC ES(Figure 5.4)의 수렴성은 아직 완전히 증명되지 않은 미해결 난제로 남아 있는가?**
> - *생각해볼 점*: MC ES는 에피소드가 끝날 때마다 정책을 즉시 바꾸면서, 과거 정책들로 수집한 반환값과 새 정책으로 수집한 반환값을 **동일한 가중치($1/n$)로 단순 평균**한다.
> - *핵심 힌트 및 해설*: 정책이 계속 바뀌므로 반환값 분포가 **비정상(Nonstationary)**이다. 그럼에도 모든 반환값을 단순 평균하면, 초기의 나쁜 정책이 만든 반환값이 $Q(s,a)$에 오래 남아 정책을 진동시킬 가능성을 일반적인 MDP에서 완전히 배제하기 어렵다. Tsitsiklis(2002)는 모든 $(s,a)$가 동일한 비율로 방문되는 특수 가정 하에서만 수렴을 증명했다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 6 (Temporal-Difference Learning)**: MC의 치명적 단점인 (1) 에피소드 종료까지 대기해야 하는 지연, (2) 연속 태스크 적용 불가, (3) 오프폴리시 Tail-Only 학습 문제를 **부트스트래핑(Bootstrapping)** 결합을 통해 단번에 해결한다.
- **Ch. 7 ($n$-step Bootstrapping & $\text{TD}(\lambda)$)**: MC($n=\infty$, 비편향·고분산)와 $\text{TD}(0)$($n=1$, 편향·저분산) 사이의 연속적 스펙트럼을 통합한다.
- **현대 심층 RL 및 오프라인 RL**: 중요도 샘플링 비율 $\frac{\pi(a \mid s)}{\mu(a \mid s)}$는 현대 정책 최적화 알고리즘인 **TRPO / PPO의 Clipped Surrogate Objective**, **IMPALA의 V-trace**, 그리고 오프라인 RL(Offline RL)의 오프폴리시 평가(OPE)의 핵심 수학적 도구로 직결된다.

## 7. 핵심 정리 체크리스트
- [ ] DP 대비 MC의 4가지 장점(모델 프리, 시뮬레이션 활용, 상태별 독립 추정, 비마르코프 강인성)과 에피소딕 제약을 설명할 수 있다.
- [ ] $\varepsilon$-소프트 정책에 대한 $\varepsilon$-탐욕 정책 개선 정리(Eq. 5.2)를 직접 증명할 수 있다.
- [ ] 중요도 샘플링 비율 $\rho_t^T$에서 환경 전이 확률 $p(s' \mid s, a)$가 약분되는 이유와, 일반 IS vs 가중 IS의 편향-분산 트레이드오프(무한 분산 예제 포함)를 수식으로 설명할 수 있다.
- [ ] 가중 평균의 점진적 갱신식 $V_{n+1} = V_n + \frac{W_n}{C_n}[G_n - V_n]$을 유도하고, 행동 가치 추정 시 $W$가 $t+1$부터 곱해지는 이유를 설명할 수 있다.
