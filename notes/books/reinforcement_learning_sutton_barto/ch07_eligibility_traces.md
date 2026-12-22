---
id: "book-rl-sutton-ch07"
type: "book_chapter"
book_title: "Reinforcement Learning: An Introduction (2nd Edition)"
chapter: "Ch. 7"
title: "Ch. 7 자격 흔적 (Eligibility Traces: n-Step TD · Forward/Backward TD(λ) · SARSA(λ) · Watkins's Q(λ))"
authors: ["Richard S. Sutton", "Andrew G. Barto"]
year: 2018
venue: "The MIT Press"
venue_tier: "Book"
pdf_path: "library/books/sutton_barto_2018_reinforcement_learning_2ed.pdf"
method: ["rl"]
platform: ["general"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Eligibility Traces", "n-Step TD", "TD(λ)", "Forward View", "Backward View", "Dutch Traces", "True Online TD(λ)", "SARSA(λ)", "Watkins's Q(λ)"]
summary: "1-step TD와 Monte Carlo를 연속적으로 통합하는 n-step 리턴, λ-리턴(Forward View) 및 자격 흔적 기반 TD(λ)(Backward View)의 등가성, 그리고 제어 알고리즘 SARSA(λ)와 Watkins's Q(λ)를 수식으로 유도하고 검증한다."
relations:
  - target: "book-rl-sutton-ch06"
    type: "extends"
    label: "TD(0) ↔ MC 연속 통합"
---

## 1. 챕터 핵심 요약

> **자격 흔적(Eligibility Traces)**은 1-스텝 시간차 학습($\text{TD}(0)$)과 에피소드 종료까지 기다리는 몬테카를로($\text{MC}$) 방법 사이의 연속 스펙트럼을 단일 하이퍼파라미터 $\lambda \in [0, 1]$로 통합하는 강화학습의 핵심 메커니즘이다. 이론적 관점(**Forward View**)에서는 모든 $n$-스텝 리턴을 지수 가중 평균한 $\lambda$-리턴($L_t$)을 목표로 삼고, 구현 관점(**Backward View**)에서는 각 상태·행동에 최근 방문 이력을 기록하는 자격 흔적 $E_t(s)$를 두어 매 스텝 발생하는 TD 오차 $\delta_t$를 과거 상태들에 인과적(Causal)·점진적(Incremental)으로 역전파한다. 이 구조는 오프라인에서 정확히 동치이며, Dutch Trace를 도입한 **True Online $\text{TD}(\lambda)$**는 온라인에서도 실시간 $\lambda$-리턴과 매 스텝 정확히 일치함을 보이며, 이후 $\text{SARSA}(\lambda)$, Watkins's $Q(\lambda)$, 그리고 현대 정책 경사의 **GAE(Generalized Advantage Estimation)**로 직결된다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 7 자격 흔적 Forward View 및 Backward View 통합 다이어그램">
    <defs>
      <marker id="arrow-ch07" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch07-accent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
    </defs>

    <!-- Top Band: Forward View -->
    <rect x="20" y="18" width="820" height="108" rx="12" fill="#f0fdf4" stroke="#10b981" stroke-width="1.8"/>
    <text x="38" y="42" font-size="13" font-weight="700" fill="#065f46">Forward View (이론적 관점 — 미래 보상 조합, 비인과적)</text>

    <rect x="40" y="56" width="165" height="54" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="122" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">1-Step TD(0)</text>
    <text x="122" y="97" text-anchor="middle" font-size="11" fill="#334155">λ = 0 (높은 편향, 낮은 분산)</text>

    <rect x="255" y="56" width="335" height="54" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="422" y="78" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">n-Step Returns → λ-Return (L_t)</text>
    <text x="422" y="97" text-anchor="middle" font-size="11" fill="#064e3b">L_t = (1−λ) Σ λ^(n−1) G_t^(t+n)</text>

    <rect x="640" y="56" width="180" height="54" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="730" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">Monte Carlo (MC)</text>
    <text x="730" y="97" text-anchor="middle" font-size="11" fill="#334155">λ = 1 (편향 0, 높은 분산)</text>

    <line x1="205" y1="83" x2="251" y2="83" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch07-accent)"/>
    <line x1="590" y1="83" x2="636" y2="83" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch07-accent)"/>

    <!-- Equivalence Connector -->
    <line x1="422" y1="126" x2="422" y2="162" stroke="#334155" stroke-width="2" stroke-dasharray="4 3" marker-start="url(#arrow-ch07)" marker-end="url(#arrow-ch07)"/>
    <rect x="275" y="133" width="295" height="22" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>
    <text x="422" y="148" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">오프라인 정확 동치 · True Online TD(λ) 매 스텝 동치</text>

    <!-- Bottom Band: Backward View -->
    <rect x="20" y="166" width="820" height="118" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
    <text x="38" y="190" font-size="13" font-weight="700" fill="#1e40af">Backward View (구현 관점 — 매 스텝 인과적·점진적 갱신)</text>

    <rect x="40" y="206" width="180" height="62" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
    <text x="130" y="229" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">TD Error (δ_t)</text>
    <text x="130" y="248" text-anchor="middle" font-size="11" fill="#334155">R_{t+1} + γV(S_{t+1}) − V(S_t)</text>

    <rect x="260" y="206" width="215" height="62" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
    <text x="367" y="227" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Eligibility Trace E_t(s)</text>
    <text x="367" y="245" text-anchor="middle" font-size="10.5" fill="#334155">Accumulating / Replacing / Dutch</text>
    <text x="367" y="260" text-anchor="middle" font-size="10.5" fill="#475569">감쇠율: γλ per step</text>

    <rect x="515" y="206" width="145" height="62" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="587" y="229" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">가치 갱신</text>
    <text x="587" y="248" text-anchor="middle" font-size="11" fill="#1e3a8a">ΔV_t(s) = α δ_t E_t(s)</text>

    <rect x="695" y="206" width="130" height="62" rx="8" fill="#ffffff" stroke="#6366f1" stroke-width="1.5"/>
    <text x="760" y="227" text-anchor="middle" font-size="11.5" font-weight="700" fill="#3730a3">제어 확장</text>
    <text x="760" y="245" text-anchor="middle" font-size="10.5" fill="#334155">SARSA(λ) (On)</text>
    <text x="760" y="260" text-anchor="middle" font-size="10.5" fill="#334155">Watkins's Q(λ) (Off)</text>

    <line x1="220" y1="237" x2="256" y2="237" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch07)"/>
    <line x1="475" y1="237" x2="511" y2="237" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch07)"/>
    <line x1="660" y1="237" x2="691" y2="237" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch07)"/>
  </svg>
  <p class="diagram-caption">그림 1. 자격 흔적의 Forward View($n$-스텝 리턴·$\lambda$-리턴)와 Backward View($\delta_t \cdot E_t(s)$)의 대응 및 제어 알고리즘 확장 구조.</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 1-Step TD와 Monte Carlo 사이의 중간 영역이 필요한가?
- **1-Step $\text{TD}(0)$의 한계**: 다음 한 스텝의 보상 $R_{t+1}$과 추정치 $V_t(S_{t+1})$만 사용해 부트스트래핑(Bootstrapping)하므로 분산은 작지만, 초기 가치 추정 오차에 의한 **편향(Bias)**이 크고 지연 보상(Delayed Reward)이 에피소드 앞단까지 역전파되는 데 여러 에피소드가 걸린다.
- **Monte Carlo(MC)의 한계**: 에피소드 종료($T$)까지 기다려 완전 리턴 $G_t$를 쓰므로 불편(Unbiased)하지만, 경로 내 모든 확률적 전이·행동 잡음이 누적되어 **분산(Variance)**이 크고 연속 태스크(Continuing Task)나 온라인 실시간 제어에 적용하기 어렵다.
- **시간적 신용 할당(Temporal Credit Assignment)**: 제어·로보틱스 문제에서 현재 발생한 오차(또는 보상)에 대해 "최근에 방문한 상태일수록, 그리고 자주 방문한 상태일수록" 더 큰 책임을 부여하는 **단기 기억 흔적(Eligibility Trace)**을 두면, 에피소드 종료를 기다리지 않고도 지연 보상을 여러 스텝 앞으로 즉시 전파할 수 있으며 부분 관측(Non-Markov) 환경에서도 부트스트래핑 왜곡을 완화할 수 있다.

### 주요 기호 및 공간 정의

| 기호 | 정의 및 의미 | 도메인 / 차원 |
| :--- | :--- | :--- |
| $G_t^{t+n}(c)$ | 수평선(Horizon) $h = t+n$, 보정항 $c$를 갖는 일반 $n$-스텝 리턴 | $\mathbb{R}$ |
| $L_t$ | 모든 $n$-스텝 리턴의 지수 가중 평균인 $\lambda$-리턴(Forward View 목표) | $\mathbb{R}$ |
| $\lambda$ | 흔적 감쇠 파라미터(Trace-Decay Parameter); $\lambda=0$은 $\text{TD}(0)$, $\lambda=1$은 $\text{MC}$ | $[0, 1]$ |
| $E_t(s), E_t(s, a)$ | 시점 $t$에서 상태 $s$ 또는 상태-행동 쌍 $(s, a)$의 자격 흔적 | $\mathbb{R}_+$ |
| $\delta_t$ | 시점 $t$의 1-스텝 시간차 오차(TD Error) | $\mathbb{R}$ |
| $I_{xy}$ | 지시 함수(Identity-Indicator): $x = y$이면 $1$, 아니면 $0$ | $\{0, 1\}$ |
| $\alpha, \gamma$ | 학습률(Step-Size) 및 할인율(Discount Factor) | $\alpha \in (0, 1], \gamma \in [0, 1]$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 $n$-스텝 TD 예측과 오차 감소 성질 (Error Reduction Property)

정책 $\pi$ 하에서 생성된 궤적 $S_t, R_{t+1}, S_{t+1}, \dots, R_T, S_T$를 고려하자. 완전 리턴 $G_t$를 $n$스텝에서 절단하고 나머지 꼬리 합 $\gamma^n R_{t+n+1} + \cdots + \gamma^{T-t-1} R_T$를 시점 $t+n$의 가치 추정치 $V_t(S_{t+n})$로 치환하면 **일반 $n$-스텝 리턴**을 얻는다.

$$G_t^{t+n}(c) \doteq R_{t+1} + \gamma R_{t+2} + \cdots + \gamma^{n-1} R_{t+n} + \gamma^n c, \quad h = t+n \ge t+1$$

여기서 $h \ge T$(에피소드 종료 이후)이면 $G_t^h(c) = G_t$로 정의한다. 가치 함수 $V_t$를 보정항 $c = V_t(S_{t+n})$으로 대입한 $n$-스텝 백업 증분(Increment)은 다음과 같다.

$$\Delta_t(S_t) = \alpha \left[ G_t^{t+n}\big(V_t(S_{t+n})\big) - V_t(S_t) \right], \qquad \Delta_t(s) = 0 \;\; (\forall s \neq S_t)$$

- **온라인(On-line) 갱신**: $V_{t+1}(s) = V_t(s) + \Delta_t(s)$ (매 스텝 즉시 반영).
- **오프라인(Off-line) 갱신**: 에피소드 중 $V$를 고정하고 종료 시점 $T$에 $V_T(s) = V_{T-1}(s) + \sum_{t=0}^{T-1} \Delta_t(s)$로 일괄 반영.

#### 오차 감소 성질(Error Reduction Property, Eq. 7.5) 단계별 유도
임의의 추정 가치 함수 $v: \mathcal{S} \to \mathbb{R}$에 대해 $n$-스텝 리턴의 기댓값과 참 가치 $v_\pi(s)$의 차이를 전개하자. 참 가치 $v_\pi$는 벨만 기댓값 방정식을 $n$번 재귀 전개한 항등식을 만족한다.

$$v_\pi(s) = \mathbb{E}_\pi \left[ R_{t+1} + \gamma R_{t+2} + \cdots + \gamma^{n-1} R_{t+n} + \gamma^n v_\pi(S_{t+n}) \;\middle|\; S_t = s \right]$$

따라서 $n$-스텝 리턴 기댓값과의 차이를 취하면 앞의 $n$개 보상 항이 정확히 소거된다.

$$\mathbb{E}_\pi \left[ G_t^{t+n}\big(v(S_{t+n})\big) \;\middle|\; S_t = s \right] - v_\pi(s) = \gamma^n \, \mathbb{E}_\pi \left[ v(S_{t+n}) - v_\pi(S_{t+n}) \;\middle|\; S_t = s \right]$$

양변에 절댓값을 씌우고 젠센 부등식(삼각 부등식)과 최댓값 노름 $\Vert \cdot \Vert_\infty$를 적용하면 다음 축소 사상(Contraction) 성질을 얻는다.

$$\max_{s \in \mathcal{S}} \left| \mathbb{E}_\pi \left[ G_t^{t+n}\big(v(S_{t+n})\big) \;\middle|\; S_t = s \right] - v_\pi(s) \right| \le \gamma^n \max_{s' \in \mathcal{S}} \left| v(s') - v_\pi(s') \right|$$

- **물리적·수학적 의미**: $\gamma < 1$일 때 $n$-스텝 백업 연산자는 최악 상태 오차(Worst-State Error)를 최소 $\gamma^n$배 이하로 수축시킨다. $n$이 클수록 1회 기대 백업의 수축률은 강해지지만(편향 감소), 표본 경로 1개에 대한 분산은 증가한다. 19-상태 랜덤 워크(Example 7.1)에서도 $n=1$이나 $n=\infty$보다 중간 $n$($n \approx 4 \sim 8$)이 가장 낮은 RMS 오차를 달성한다.

### 4.2 Forward View: 복합 백업과 $\lambda$-리턴 ($L_t$)

임의의 $n$-스텝 리턴들을 양의 가중치 $w_n \ge 0$ ($\sum_{n=1}^\infty w_n = 1$)로 볼록 결합한 **복합 백업(Complex Backup)** 역시 동일한 오차 감소 성질을 보존한다. $\text{TD}(\lambda)$의 Forward View는 가중치를 기하급수적으로 감쇠하는 $w_n = (1-\lambda)\lambda^{n-1}$로 선택한다.

$$L_t \doteq (1 - \lambda) \sum_{n=1}^{\infty} \lambda^{n-1} G_t^{t+n}\big(V_t(S_{t+n})\big)$$

유한 에피소드(종료 시점 $T$)에서는 $n \ge T - t$인 모든 항이 $G_t^{t+n} = G_t$로 동일하므로, 기하급수 합 공식 $(1-\lambda)\sum_{n=T-t}^{\infty} \lambda^{n-1} = \lambda^{T-t-1}$을 적용해 꼬리 항을 분리할 수 있다.

$$L_t = (1 - \lambda) \sum_{n=1}^{T-t-1} \lambda^{n-1} G_t^{t+n}\big(V_t(S_{t+n})\big) + \lambda^{T-t-1} G_t$$

#### 극한 검증 및 시간 상수
- **$\lambda \to 0$**: 첫 항 $n=1$의 가중치 $(1-\lambda)\lambda^0 = 1$만 남고 나머지 항은 0이 되어 $L_t = G_t^{t+1}(V_t(S_{t+1}))$, 즉 **$\text{TD}(0)$**로 환원된다.
- **$\lambda \to 1$**: 앞의 합 $(1-\lambda)\sum \cdots \to 0$이 되고 마지막 항 $\lambda^{T-t-1} G_t \to G_t$만 남아 **Constant-$\alpha$ Monte Carlo**로 환원된다.
- **반감기(Half-life, Exercise 7.4)**: 가중치가 초기값 $(1-\lambda)$의 절반으로 떨어지는 스텝 수 $\tau_\lambda$는 $\lambda^{\tau_\lambda} = 1/2$로부터 $\tau_\lambda = -\frac{\ln 2}{\ln \lambda}$로 주어진다(예: $\lambda=0.9 \implies \tau_\lambda \approx 6.58$ 스텝).

### 4.3 Backward View: 자격 흔적과 세 가지 흔적 변형

Forward View의 $\lambda$-리턴 $L_t$는 시점 $t$에서 미래의 보상 $R_{t+2}, \dots, R_T$를 알아야 하므로 **비인과적(Acausal)**이어서 온라인 구현이 불가능하다. Backward View는 각 상태 $s$에 스칼라 기억 변수 $E_t(s) \ge 0$를 도입하여 매 스텝 인과적으로 갱신한다.

시점 $t$에서 상태 $S_t$를 방문하고 보상 $R_{t+1}$과 다음 상태 $S_{t+1}$을 관측했을 때:

1. **1-스텝 TD 오차 계산**:

$$\delta_t = R_{t+1} + \gamma V_t(S_{t+1}) - V_t(S_t)$$

2. **자격 흔적 갱신** (비방문 상태는 모두 $E_t(s) = \gamma\lambda E_{t-1}(s)$로 감쇠, 방문 상태 $S_t$는 세 가지 변형 중 선택):

$$E_t(S_t) = \begin{cases} \gamma\lambda E_{t-1}(S_t) + 1 & \text{(Accumulating Trace, 누적 흔적)} \\ 1 & \text{(Replacing Trace, 치환 흔적)} \\ (1 - \alpha)\gamma\lambda E_{t-1}(S_t) + 1 & \text{(Dutch Trace, 더치 흔적)} \end{cases}$$

3. **전체 상태 가치 동시 갱신**:

$$\Delta V_t(s) = \alpha \delta_t E_t(s), \qquad \forall s \in \mathcal{S}$$

- **세 가지 흔적의 관계**: Dutch Trace에서 $\alpha \to 0$이면 Accumulating Trace로, $\alpha = 1$이면 Replacing Trace로 연속 보간된다. Accumulating Trace는 동일 상태를 짧은 주기로 반복 방문할 때 $E_t(s) > 1$로 폭주해 큰 $\alpha, \lambda$에서 발산할 수 있으나, Replacing Trace와 Dutch Trace는 이를 억제하며 특히 Dutch Trace는 선형 함수 근사에서도 일반화가 뛰어나다.

### 4.4 Forward View와 Backward View의 등가성 증명 (핵심 유도)

#### (1) 오프라인 정확 동치성 유도
오프라인 갱신에서는 에피소드 동안 $V_t(s) = V(s)$가 상수이다. 먼저 $n$-스텝 리턴 오차 $G_t^{t+n}(V(S_{t+n})) - V(S_t)$를 망원 합(Telescoping Sum)으로 전개해 TD 오차 $\delta_k = R_{k+1} + \gamma V(S_{k+1}) - V(S_k)$의 선형 결합으로 표현한다.

$$G_t^{t+n}\big(V(S_{t+n})\big) - V(S_t) = \sum_{k=t}^{t+n-1} \gamma^{k-t} \big(R_{k+1} + \gamma V(S_{k+1}) - V(S_k)\big) = \sum_{k=t}^{t+n-1} \gamma^{k-t} \delta_k$$

이 항등식을 $\lambda$-리턴 오차 $L_t - V(S_t)$에 대입하고 이중 합의 순서를 교환한다(유한 에피소드에서 $t \le k \le T-1$, $\sum_{n=k-t+1}^{\infty} (1-\lambda)\lambda^{n-1} = \lambda^{k-t}$).

$$L_t - V(S_t) = (1-\lambda) \sum_{n=1}^{\infty} \lambda^{n-1} \sum_{k=t}^{\min(t+n, T)-1} \gamma^{k-t} \delta_k = \sum_{k=t}^{T-1} (\gamma\lambda)^{k-t} \delta_k$$

이제 한 에피소드 동안 특정 상태 $s$에 누적되는 Forward View 총 갱신량을 계산하고, 다시 $t$와 $k$의 합 순서를 바꾼다.

$$\sum_{t=0}^{T-1} \Delta_t^{\text{fwd}}(s) = \alpha \sum_{t=0}^{T-1} I_{s S_t} \sum_{k=t}^{T-1} (\gamma\lambda)^{k-t} \delta_k = \alpha \sum_{k=0}^{T-1} \delta_k \underbrace{\sum_{t=0}^{k} (\gamma\lambda)^{k-t} I_{s S_t}}_{E_k(s) \text{ (Accumulating Trace)}} = \sum_{k=0}^{T-1} \alpha \delta_k E_k(s)$$

우변은 정확히 Accumulating Trace를 쓰는 오프라인 Backward View $\text{TD}(\lambda)$의 총 갱신량과 일치한다!

#### (2) 온라인 매 스텝 정확 동치: True Online $\text{TD}(\lambda)$ (van Seijen & Sutton, 2014)
온라인 갱신에서는 매 스텝 $V_t$가 바뀌므로 일반 $\text{TD}(\lambda)$는 $\lambda$-리턴과 작은 $\alpha$에서만 근사 동치이다. 이를 매 스텝 **정확히** 일치시키려면 Dutch Trace $E_t(s) = (1-\alpha)\gamma\lambda E_{t-1}(s) + I_{s S_t}$와 함께 이전 스텝의 가치 변화 보정항 $\Delta_t^{\text{val}} = V_t(S_t) - V_{t-1}(S_t)$를 추가한 **True Online $\text{TD}(\lambda)$**를 사용한다.

$$V_{t+1}(s) = V_t(s) + \alpha \Big[\delta_t + V_t(S_t) - V_{t-1}(S_t)\Big] E_t(s) - \alpha I_{s S_t} \Big[V_t(S_t) - V_{t-1}(S_t)\Big]$$

- **특수 경우 검증 ($\lambda = 1$)**: True Online $\text{TD}(1)$은 에피소드 도중 매 스텝 온라인으로 가치를 갱신하면서도, 에피소드가 끝나는 시점의 최종 가치 함수가 **Constant-$\alpha$ Monte Carlo와 정확히 일치**하는 유일한 알고리즘이다.

### 4.5 제어로의 확장: $\text{SARSA}(\lambda)$와 Watkins's $Q(\lambda)$

#### (1) On-Policy 제어: $\text{SARSA}(\lambda)$
상태 가치 $V_t(s)$를 행동 가치 $Q_t(s, a)$로, 상태 흔적 $E_t(s)$를 상태-행동 흔적 $E_t(s, a)$로 치환한다.

$$\delta_t = R_{t+1} + \gamma Q_t(S_{t+1}, A_{t+1}) - Q_t(S_t, A_t)$$

$$Q_{t+1}(s, a) = Q_t(s, a) + \alpha \delta_t E_t(s, a), \qquad \forall s \in \mathcal{S}, \; a \in \mathcal{A}(s)$$

여기서 $E_t(s, a)$는 Accumulating / Dutch / Replacing 중 하나를 따르며(실무·함수근사에서는 Dutch Trace 권장), Gridworld(Example 7.2)에서 볼 수 있듯 1-step SARSA가 목표 직전 단 1개 행동만 강화하는 반면 $\text{SARSA}(\lambda)$는 단일 에피소드만으로 경로 전체의 행동 가치를 $(\gamma\lambda)^k$ 비율로 즉시 강화한다.

#### (2) Off-Policy 제어: Watkins's $Q(\lambda)$와 한계
Q-learning은 행동 정책(예: $\varepsilon$-greedy)을 따르면서 탐욕적 목표 정책 $\pi^*(s) = \arg\max_a Q(s, a)$의 가치를 학습한다. 만약 시점 $t+n$에서 **탐험적(비탐욕적) 행동** $A_{t+n} \neq \arg\max_a Q(S_{t+n}, a)$를 선택하면, $n$-스텝 이후의 보상은 더 이상 탐욕적 정책의 궤적이 아니므로 백업 수평선을 그 지점에서 절단해야 한다.

$$\delta_t = R_{t+1} + \gamma \max_{a'} Q_t(S_{t+1}, a') - Q_t(S_t, A_t)$$

$$E_t(s, a) = \begin{cases} \gamma\lambda E_{t-1}(s, a) + I_{s S_t} I_{a A_t} & \text{if } Q_{t-1}(S_t, A_t) = \max_a Q_{t-1}(S_t, a) \\ I_{s S_t} I_{a A_t} & \text{otherwise (탐험 시 과거 흔적 일괄 0 절단)} \end{cases}$$

- **Watkins's $Q(\lambda)$의 구조적 한계 (Section 7.7)**:
  1. **이진 절단(Binary Cutoff)**: 목표 정책과 행동 정책의 확률 차이를 연속적으로 반영하지 못하고 탐험 순간 모든 흔적을 0으로 날려버려, 탐험률 $\varepsilon$이 큰 학습 초기에 1-step Q-learning과 다를 바 없어진다.
  2. **부트스트래핑과 Off-Policy의 혼동**: $\lambda = 1$로 설정해도 탐험이 발생하면 흔적이 끊기며 즉시 부트스트래핑이 일어나므로, 순수 MC($\lambda=1$)가 되지 못한다. 이를 근본적으로 분리하려면 **중요도 샘플링(Importance Sampling)** 비율 $\rho_t = \frac{\pi(A_t \mid S_t)}{b(A_t \mid S_t)}$을 흔적에 곱해야 한다.

#### (3) 가변 $\lambda$ (Variable $\lambda$, Section 7.9)
$\lambda$를 상수가 아니라 상태나 시점의 함수 $\lambda_t = \lambda(S_t)$로 일반화하면:

$$G_t^\lambda = \sum_{n=1}^{\infty} G_t^{(n)} (1 - \lambda_{t+n}) \prod_{i=t+1}^{t+n-1} \lambda_i, \qquad E_t(s) = \gamma\lambda_t E_{t-1}(s) + I_{s S_t}$$

신뢰도가 높은 상태에서는 $\lambda(s) \approx 0$으로 두어 즉시 부트스트래핑하고, 추정 불확실성이 큰 상태에서는 $\lambda(s) \approx 1$로 두어 건너뛰는(Skip-over) 유연한 시간적 신용 할당이 가능하다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 오프라인 동치성 유도에서 왜 "오프라인(에피소드 중 $V$ 고정)" 가정이 결정적인가?**
> - *생각해볼 점*: 만약 온라인 갱신처럼 매 스텝 $V_t$가 바뀐다면, 망원 합 $G_t^{t+n}(V_t(S_{t+n})) - V_t(S_t) = \sum_{k=t}^{t+n-1} \gamma^{k-t}\delta_k$에서 어떤 항이 깨지는가?
> - *핵심 힌트 및 해설*: 온라인에서 $\delta_k = R_{k+1} + \gamma V_k(S_{k+1}) - V_k(S_k)$와 $\delta_{k+1} = R_{k+2} + \gamma V_{k+1}(S_{k+2}) - V_{k+1}(S_{k+1})$를 더하면, $\gamma V_k(S_{k+1})$과 $-\gamma V_{k+1}(S_{k+1})$의 첨자가 달라 **정확히 소거되지 않고 잔여항 $\gamma [V_k(S_{k+1}) - V_{k+1}(S_{k+1})]$이 살아남는다**. True Online $\text{TD}(\lambda)$의 추가 보정항 $V_t(S_t) - V_{t-1}(S_t)$와 Dutch Trace의 $(1-\alpha)$ 계수는 바로 이 잔여항을 정확히 상쇄하기 위해 유도된 것이다.

> **고민 2. Accumulating Trace와 Replacing Trace는 어떤 상태 전이 패턴에서 극명한 차이를 보이는가?**
> - *생각해볼 점*: 에이전트가 특정 상태 $s^*$를 루프(Loop) 형태로 $m$번 연속 재방문한 뒤 큰 음의 TD 오차를 겪는 상황을 상상해보자.
> - *핵심 힌트 및 해설*: Accumulating Trace는 $E_t(s^*) = 1 + \gamma\lambda + (\gamma\lambda)^2 + \cdots + (\gamma\lambda)^{m-1} \to \frac{1}{1-\gamma\lambda}$까지 커진다. 만약 $\gamma\lambda = 0.95$이면 흔적이 최대 20까지 증폭되어, 유효 학습률 $\alpha E_t(s^*) = 20\alpha$가 1을 초과하면서 가치 추정치가 진동·발산한다. 반면 Replacing Trace는 $E_t(s^*) \le 1$로 유계(Bounded)되어 안정적이며, Dutch Trace는 $E_t(s^*) \le \frac{1}{1-(1-\alpha)\gamma\lambda}$로 $\alpha$가 클수록 자동으로 상한을 낮춰 안정성을 확보한다.

> **고민 3. $\text{TD}(1)$이 고전적 몬테카를로(MC)보다 실용적으로 우월한 두 가지 결정적 상황은?**
> - *생각해볼 점*: $\lambda=1$일 때 오프라인 $\text{TD}(1)$과 Constant-$\alpha$ MC는 동일하다. 그런데도 굳이 $\text{TD}(1)$을 쓰는 이유는 무엇인가?
> - *핵심 힌트 및 해설*: 첫째, **연속 태스크(Continuing Task, $T=\infty$)**에서는 에피소드가 끝나지 않으므로 고전 MC는 아예 적용할 수 없지만, $\gamma < 1$인 온라인 $\text{TD}(1)$은 매 스텝 정상 작동한다. 둘째, **긴 에피소드 내 실시간 제어**에서 나쁜 행동을 했을 때 MC는 에피소드 종료까지 아무것도 못 배우지만, 온라인 $\text{TD}(1)$은 현재까지 진행 중인 불완전 에피소드로부터 즉시 학습해 같은 에피소드 안에서 행동을 교정할 수 있다.

> **고민 4. 계산 복잡도: 자격 흔적은 테이블 크기 $|\mathcal{S}|$만큼 매 스텝 연산해야 하는가?**
> - *생각해볼 점*: 상태 공간이 $10^6$개라면 `For all s ∈ S` 루프가 병목이 되지 않는가?
> - *핵심 힌트 및 해설*: 최근 방문하지 않은 대부분 상태의 $E_t(s)$는 0이거나 임계치 $\epsilon$ 이하이다. 활성 흔적 리스트(Active Trace List)만 유지해 $E_t(s) > \epsilon$인 소수 상태만 갱신하면 연산량은 유효 지평선 $O(\frac{1}{1-\gamma\lambda})$으로 줄어든다. 나아가 Ch. 9의 함수 근사(신경망 등)에서는 상태 수가 아닌 파라미터 벡터 $\mathbf{w} \in \mathbb{R}^d$와 같은 크기의 흔적 벡터 $\mathbf{e}_t \in \mathbb{R}^d$ 하나만 유지하면 되므로 1-step 대비 메모리·연산량이 약 2배로 고정된다.

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 9 (On-Policy Function Approximation)**: 테이블 기반 흔적 $E_t(s)$가 미분 가능한 가치 함수 $\hat{v}(S_t, \mathbf{w})$의 경사도 누적 벡터 $\mathbf{e}_t = \gamma\lambda \mathbf{e}_{t-1} + \nabla_{\mathbf{w}} \hat{v}(S_t, \mathbf{w})$로 일반화되며, True Online $\text{TD}(\lambda)$의 선형 함수 근사 버전이 엄밀하게 전개된다.
- **Ch. 11 (Actor-Critic) & 현대 심층 강화학습(PPO / TRPO)**: Schulman et al. (2016)의 **GAE(Generalized Advantage Estimation)** $\hat{A}_t^{\text{GAE}(\gamma,\lambda)} = \sum_{l=0}^{\infty} (\gamma\lambda)^l \delta_{t+l}^V$는 정확히 이 챕터의 $\lambda$-리턴 오차 $L_t - V(S_t)$를 정책 경사 이점 함수로 옮겨 놓은 것이다.
- **Ch. 14 (Applications)**: TD-Gammon과 Acrobot 스윙업 제어 모두 자격 흔적($\lambda \approx 0.7 \sim 0.9$)을 사용해 긴 시퀀스의 지연 보상을 빠르게 역전파함으로써 성공을 거두었다.

## 7. 핵심 정리 체크리스트
- [ ] $n$-스텝 리턴의 오차 감소 성질(Error Reduction Property)을 벨만 방정식 전개로 직접 유도할 수 있다.
- [ ] $\lambda$-리턴 $L_t$에서 $\lambda=0$과 $\lambda=1$ 극한이 각각 $\text{TD}(0)$와 Constant-$\alpha$ MC로 환원됨을 보일 수 있다.
- [ ] 망원 합과 합 순서 교환을 통해 오프라인 Forward View($\lambda$-리턴)와 Backward View($\text{TD}(\lambda)$)의 정확 동치성을 증명할 수 있다.
- [ ] Accumulating, Replacing, Dutch Trace의 수식 차이와 온라인 안정성(True Online $\text{TD}(\lambda)$ 포함)을 비교 설명할 수 있다.
- [ ] $\text{SARSA}(\lambda)$와 Watkins's $Q(\lambda)$의 흔적 처리 차이, 그리고 Watkins's $Q(\lambda)$가 탐험 시 흔적을 절단하는 이유와 한계를 설명할 수 있다.
