---
id: "book-modern-robotics-ch06"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 6"
title: "Ch. 6 역기구학 (Inverse Kinematics: 해석해 · Newton-Raphson 수치해 · 여유 자유도)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "planning"]
platform: ["general", "manipulator", "humanoid"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["IK", "Jacobian", "Newton-Raphson", "Pseudoinverse", "DLS", "Null-Space", "SE(3)"]
summary: "평면 2R 및 구형 손목 6R PUMA 로봇의 해석적 역기구학(기구학적 분리, 최대 8해)부터, 리 군 SE(3) 위에서의 Newton-Raphson 수치 역기구학(Moore-Penrose 의사역행렬·SVD·DLS), 그리고 여유 자유도 로봇의 속도 역기구학과 영공간 사영·가중 의사역행렬까지 단계별로 유도하고 검증한다."
relations:
  - target: "book-modern-robotics-ch05"
    type: "builds_on"
    label: "자코비안 역변환"
---

## 1. 챕터 핵심 요약

> 4장의 순기구학(FK)이 관절 변수 $\theta \in \mathbb{R}^n$로부터 유일한 말단 포즈 $T(\theta) \in SE(3)$를 계산하는 정방향 문제였다면, 6장의 **역기구학(Inverse Kinematics, IK)**은 반대로 목표 말단 포즈 $T_{sd} \in SE(3)$를 달성하는 관절 변수 $\theta$를 찾는 역문제이다. 역기구학은 목표가 작업공간 밖에 있으면 해가 없고, 내부에 있어도 다수의 이산 해(6R PUMA 최대 8개, 일반 6R 최대 16개) 또는 무한히 많은 해(여유 자유도 $n > 6$)를 갖는 **비선형·비일치(Ill-Posed)** 문제이다. 본 장은 먼저 **평면 2R**과 **구형 손목(Spherical Wrist)을 갖는 6R PUMA형 로봇**의 기구학적 분리(Kinematic Decoupling)를 통한 닫힌 형태 해석해를 유도하고, 일반 기구 구조를 위해 5장의 자코비안 $J(\theta)$와 행렬 로그 $\log(\cdot)$를 결합한 **리 군 $SE(3)$ 기반 Newton-Raphson 수치 역기구학**과 **Moore-Penrose 의사역행렬($J^\dagger$)**, 특이점 근방 안정화를 위한 **감쇠 최소제곱법(DLS)**, 그리고 여유 자유도 로봇의 **역속도 기구학 및 영공간 사영(Null-Space Projection)·가중 의사역행렬($J_W^\dagger$)**까지 완벽히 정립한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 900 355" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 6 해석적 역기구학, SE(3) Newton-Raphson 수치 역기구학, 역속도 기구학 및 영공간 사영 구조">
    <defs>
      <marker id="arrow-ch06" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch06-emerald" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-ch06-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch06-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed"/>
      </marker>
    </defs>

    <!-- Target Pose Input -->
    <rect x="16" y="76" width="142" height="84" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="87" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">목표 말단 포즈</text>
    <text x="87" y="125" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e293b">T_sd ∈ SE(3)</text>
    <text x="87" y="145" text-anchor="middle" font-size="11" fill="#475569">(or 목표 트위스트 V_d)</text>

    <!-- Branch 1: Analytic IK -->
    <rect x="206" y="14" width="676" height="86" rx="11" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="224" y="36" font-size="12.5" font-weight="700" fill="#065f46">① 해석적 역기구학 (Analytic IK — 특수 기구 구조: 2R, 6R PUMA, Stanford)</text>

    <rect x="224" y="46" width="196" height="44" rx="7" fill="#ffffff" stroke="#10b981" stroke-width="1.3"/>
    <text x="322" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">손목 중심 위치 p_w 분리</text>
    <text x="322" y="81" text-anchor="middle" font-size="11" fill="#065f46">코사인 법칙 → (θ₁, θ₂, θ₃) [최대 4해]</text>

    <rect x="454" y="46" width="214" height="44" rx="7" fill="#ffffff" stroke="#10b981" stroke-width="1.3"/>
    <text x="561" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">손목 자세 R₃₆ = R₀₃ᵀ R₀₆</text>
    <text x="561" y="81" text-anchor="middle" font-size="11" fill="#065f46">ZYZ 오일러 각 → (θ₄, θ₅, θ₆) [×2해]</text>

    <rect x="702" y="46" width="164" height="44" rx="7" fill="#d1fae5" stroke="#059669" stroke-width="1.4"/>
    <text x="784" y="64" text-anchor="middle" font-size="11.5" font-weight="700" fill="#064e3b">닫힌 형태 전역 해</text>
    <text x="784" y="81" text-anchor="middle" font-size="11" fill="#065f46">PUMA ≤ 8해 (일반 6R ≤ 16해)</text>

    <path d="M 420 68 L 450 68" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch06-emerald)"/>
    <path d="M 668 68 L 698 68" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch06-emerald)"/>

    <!-- Branch 2: Numerical SE(3) Newton-Raphson IK Loop -->
    <rect x="206" y="116" width="676" height="122" rx="11" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="224" y="138" font-size="12.5" font-weight="700" fill="#1e3a8a">② 리 군 SE(3) Newton-Raphson 수치 역기구학 (일반 개방 연쇄: Body / Space 반복 루프)</text>

    <rect x="224" y="149" width="194" height="52" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.3"/>
    <text x="321" y="169" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">SE(3) 오차 트위스트 계산</text>
    <text x="321" y="188" text-anchor="middle" font-size="11" fill="#1e40af">[V_b] = log(T_sb(θⁱ)⁻¹ T_sd)</text>

    <rect x="448" y="149" width="212" height="52" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.3"/>
    <text x="554" y="169" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">의사역행렬 / DLS 갱신</text>
    <text x="554" y="188" text-anchor="middle" font-size="11" fill="#1e40af">Δθ = J_b†(θⁱ) V_b  (특이점: DLS)</text>

    <rect x="690" y="149" width="176" height="52" rx="7" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
    <text x="778" y="169" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">수렴 판정 (‖ω_b‖, ‖v_b‖)</text>
    <text x="778" y="188" text-anchor="middle" font-size="11" fill="#1e40af">θⁱ⁺¹ = θⁱ + Δθ  (&lt; ε_ω, ε_v)</text>

    <path d="M 418 175 L 444 175" fill="none" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch06-blue)"/>
    <path d="M 660 175 L 686 175" fill="none" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch06-blue)"/>

    <!-- Feedback loop arrow inside Numerical IK -->
    <path d="M 778 201 L 778 224 L 321 224 L 321 205" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#arrow-ch06-blue)"/>
    <text x="554" y="219" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">미수렴 시 순기구학 T_sb(θⁱ⁺¹) 및 J_b(θⁱ⁺¹) 재평가 (초기 추정치 θ⁰ 의존)</text>

    <!-- Branch 3: Inverse Velocity Kinematics & Redundancy Resolution -->
    <rect x="206" y="254" width="676" height="86" rx="11" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="224" y="276" font-size="12.5" font-weight="700" fill="#5b21b6">③ 역속도 기구학 &amp; 여유 자유도 해소 (Inverse Velocity Kinematics, n &gt; m)</text>

    <rect x="224" y="286" width="296" height="44" rx="7" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.3"/>
    <text x="372" y="304" text-anchor="middle" font-size="11.5" font-weight="700" fill="#6d28d9">영공간 직교 사영 일반해 (Null-Space Projection)</text>
    <text x="372" y="321" text-anchor="middle" font-size="11" fill="#5b21b6">θ̇ = J†(θ) V_d + (I − J†J) θ̇₀,   J(I − J†J) = 0</text>

    <rect x="546" y="286" width="320" height="44" rx="7" fill="#ede9fe" stroke="#7c3aed" stroke-width="1.4"/>
    <text x="706" y="304" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4c1d95">가중 의사역행렬 J_W† &amp; 2차 태스크 최적화</text>
    <text x="706" y="321" text-anchor="middle" font-size="11" fill="#5b21b6">W = M(θ) 운동에너지 최소화 · 관절한계/장애물 회피</text>

    <path d="M 520 308 L 542 308" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-ch06-purple)"/>

    <!-- Input Routing Arrows -->
    <path d="M 158 98 L 182 98 L 182 57 L 202 57" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-ch06-emerald)"/>
    <path d="M 158 118 L 182 118 L 182 175 L 202 175" fill="none" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-ch06-blue)"/>
    <path d="M 158 138 L 182 138 L 182 297 L 202 297" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-ch06-purple)"/>
  </svg>
  <p class="diagram-caption">그림 1. 역기구학(IK)의 세 축: (1) 구형 손목 기반 해석적 분리, (2) 리 군 $SE(3)$ 위에서의 Newton-Raphson 수치 반복 및 DLS 안정화, (3) 여유 자유도 로봇의 역속도 기구학 및 영공간·가중 최적화</p>
</div>

## 3. 개념적 동기 및 물리적 직관

로봇에게 실제 작업(예: 테이블 위 컵 잡기, 용접 궤적 추종, 휴머노이드 발 착지)을 지시할 때 인간과 플래너는 관절 각도 $\theta$가 아니라 작업 공간의 목표 포즈 $T_{sd} \in SE(3)$를 지정한다. 그러나 실제 모터는 관절 각도 $\theta$와 속도 $\dot{\theta}$로 구동되므로, $T(\theta) = T_{sd}$를 만족하는 관절 해 $\theta$를 역으로 구하는 **역기구학(IK)**이 로봇 제어와 계획의 필수 관문이 된다.

순기구학 $T(\theta)$와 달리 역기구학이 본질적으로 까다로운 이유는 세 가지다.
1. **비선형성(Nonlinearity)**: $T(\theta)$는 삼각함수와 행렬 지수의 중첩 곱이므로 일반적인 $n$자유도 로봇에 대해 대수적 닫힌 형태(Closed-Form) 공식이 존재하지 않는다.
2. **해의 비존재성 및 다중성(Existence & Multiplicity)**: 목표 포즈가 작업공간(Workspace) 외부에 있으면 해가 없고, 내부에 있더라도 동일한 말단 포즈를 만드는 여러 자세(팔꿈치 위/아래, 왼손/오른손형, 손목 반전 등)가 공존한다. 자유도 $n$이 작업공간 차원 $m$보다 크면($n > m$, **기구학적 여유 자유도, Kinematic Redundancy**) 해가 연속적인 다양체(무한 해)를 이룬다.
3. **다양체 구조($SE(3)$)와 특이점**: 3차원 자세 오차는 벡터 뺄셈 $T_{sd} - T_{sb}$로 정의할 수 없으며, 특이점 근방에서는 자코비안 $J(\theta)$의 최소 특이값 $\sigma_{\min} \to 0$이 되어 단순 역행렬을 취하면 관절 갱신량이 무한대로 발산한다.

### 주요 기호 및 공간 정의 요약

| 기호 | 공간 / 차원 | 물리적 의미 및 정의 |
| :--- | :--- | :--- |
| $\theta, \; \theta^i$ | $\mathbb{R}^n$ | 관절 변수 벡터 및 Newton-Raphson $i$번째 반복 추정치 |
| $T_{sd}, \; X$ | $SE(3)$ | 목표 말단 포즈 (고정 좌표계 `{s}`에서 본 목표 `{d}`) |
| $T_{sb}(\theta^i)$ | $SE(3)$ | 현재 추정치 $\theta^i$에서의 순기구학 말단 포즈 |
| $T_{bd}(\theta^i)$ | $SE(3)$ | 바디 기준 상대 오차 변환, $T_{bd} = T_{sb}^{-1}(\theta^i) T_{sd}$ |
| $p_w = (p_x, p_y, p_z)^\top$ | $\mathbb{R}^3$ | 구형 손목 중심(Wrist Center) 위치 벡터 |
| $R_{36} = R_{03}^\top R_{06}$ | $SO(3)$ | 팔꿈치 프레임 `{3}`에서 본 말단 `{6}`의 상대 회전 행렬 |
| $\mathcal{V}_b = (\omega_b, v_b)^\top$ | $\mathbb{R}^6$ | 오차 바디 트위스트, $[\mathcal{V}_b] = \log\left(T_{sb}^{-1}(\theta^i)T_{sd}\right) \in \mathfrak{se}(3)$ |
| $\mathcal{V}_s = (\omega_s, v_s)^\top$ | $\mathbb{R}^6$ | 오차 공간 트위스트, $\mathcal{V}_s = [\text{Ad}_{T_{sb}(\theta^i)}]\mathcal{V}_b$ |
| $J^\dagger(\theta)$ | $\mathbb{R}^{n \times m}$ | 자코비안 $J(\theta) \in \mathbb{R}^{m \times n}$의 Moore-Penrose 의사역행렬 |
| $J_{\text{DLS}}^\dagger(\theta)$ | $\mathbb{R}^{n \times m}$ | 감쇠 계수 $\lambda > 0$를 적용한 감쇠 최소제곱(DLS) 역행렬 |
| $I_n - J^\dagger J$ | $\mathbb{R}^{n \times n}$ | 자코비안 영공간 $\operatorname{Null}(J)$ 위로의 직교 사영 행렬 |
| $J_W^\dagger$ | $\mathbb{R}^{n \times m}$ | 대칭 양정치 가중 행렬 $W \succ 0$에 대한 가중 의사역행렬 |
| $\epsilon_\omega, \; \epsilon_v$ | $\mathbb{R}_{>0}$ | 수치 IK 종료 조건: $\Vert \omega \Vert < \epsilon_\omega$, $\Vert v \Vert < \epsilon_v$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 해석적 역기구학 (Analytic IK): 평면 2R 로봇팔과 경계 특이점

가장 단순한 개방 연쇄인 링크 길이 $L_1, L_2$의 평면 2R 로봇팔을 통해 다중 해와 작업공간 경계 특이점의 기하학을 정식화하자. 순기구학은 다음과 같다.

$$x = L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2), \qquad y = L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2)$$

**Step 1: 제2코사인 법칙(Law of Cosines)으로 내각 $\beta, \alpha$ 유도**

베이스 원점 $(0, 0)$, 팔꿈치 관절, 말단 점 $(x, y)$가 이루는 삼각형의 세 변 길이는 $L_1$, $L_2$, $r = \sqrt{x^2 + y^2}$이다. 링크 1과 링크 2 사이의 삼각형 내각을 $\beta \in [0, \pi]$라 하면 코사인 법칙으로부터 다음이 성립한다.

$$x^2 + y^2 = L_1^2 + L_2^2 - 2 L_1 L_2 \cos\beta \implies \beta = \cos^{-1}\!\left(\frac{L_1^2 + L_2^2 - x^2 - y^2}{2 L_1 L_2}\right)$$

마찬가지로 원점-말단 직선과 링크 1 사이의 삼각형 내각 $\alpha \in [0, \pi]$도 코사인 법칙으로 구한다.

$$L_2^2 = L_1^2 + (x^2 + y^2) - 2 L_1 \sqrt{x^2 + y^2}\cos\alpha \implies \alpha = \cos^{-1}\!\left(\frac{x^2 + y^2 + L_1^2 - L_2^2}{2 L_1 \sqrt{x^2 + y^2}}\right)$$

원점에서 말단 $(x, y)$를 향하는 방위각은 2인수 아크탄젠트로 사분면 모호성 없이 구한다.

$$\gamma = \operatorname{atan2}(y, x)$$

**Step 2: 두 가지 분기 해 — 오른팔형(Elbow-Down) vs 왼팔형(Elbow-Up)**

외각 관계 $\theta_2 = \pm(\pi - \beta)$와 $\theta_1 = \gamma \mp \alpha$로부터 작업공간 내부의 임의의 점 $(x, y)$에 대해 정확히 **2개의 해석해**가 도출된다.

- **오른팔형 / 팔꿈치 아래 (Righty / Elbow-Down)**:

$$\theta_1 = \gamma - \alpha, \qquad \theta_2 = \pi - \beta$$

- **왼팔형 / 팔꿈치 위 (Lefty / Elbow-Up)**:

$$\theta_1 = \gamma + \alpha, \qquad \theta_2 = \beta - \pi$$

**Step 3: 동치인 $\operatorname{atan2}$ 공식 및 수치적 장점**

$\cos\theta_2 = \cos(\pi - \beta) = -\cos\beta$를 이용하면 다음과 같이 `acos`의 0 근방 민감도를 피하는 $\operatorname{atan2}$ 형식으로도 바로 쓸 수 있다(후술할 PUMA 6R과 동일한 형태).

$$D = \cos\theta_2 = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2 L_1 L_2}, \qquad \theta_2 = \operatorname{atan2}\!\left(\pm\sqrt{1 - D^2},\; D\right)$$

$$\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}\!\left(L_2 \sin\theta_2,\; L_1 + L_2 \cos\theta_2\right)$$

- **작업공간 및 경계 특이점 분석**: 실수 해가 존재할 필요충분조건은 $\lvert D \rvert \le 1$, 즉 도넛(Annulus) 영역이다.

$$\lvert L_1 - L_2 \rvert \le \sqrt{x^2 + y^2} \le L_1 + L_2$$

  - **작업공간 외부** ($r > L_1 + L_2$ 또는 $r < \lvert L_1 - L_2 \rvert$): $\lvert D \rvert > 1$로 해가 **0개**다.
  - **작업공간 경계** ($r = L_1 + L_2$ 또는 $r = \lvert L_1 - L_2 \rvert$): $D = \pm 1 \implies \theta_2 = 0$ 또는 $\pi$로 두 분기가 하나로 합쳐지며 해가 **1개**가 된다. 이때 5장에서 보았듯 $\det J = L_1 L_2 \sin\theta_2 = 0$이 되어 **기구학적 특이점(팔꿈치 특이점)**과 정확히 일치한다!
  - **특수 극한 ($L_1 = L_2$, 원점 $x=y=0$)**: $\theta_2 = \pi$이면 $\theta_1$이 임의의 값이어도 말단이 원점에 놓여 **무한히 많은 해**가 발생한다.

### 4.2 6R PUMA형 로봇팔의 기구학적 분리 (Kinematic Decoupling)

일반 6R 개방 연쇄의 순기구학 $T(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_6]\theta_6}M = X$는 6개의 비선형 삼각함수가 복잡하게 얽혀 있다. 그러나 산업용 로봇의 표준인 **PUMA형 6R 매니퓰레이터**는 **뒤쪽 3개 관절축(4, 5, 6번)이 한 점(손목 중심, Wrist Center $p_w$)에서 직교 교차하는 구형 손목(Spherical Wrist)**을 갖도록 설계되어 있다. 이 기하 구조 덕분에 6자유도 역기구학 문제가 두 개의 독립적인 3자유도 부분문제로 완전히 분리(**Kinematic Decoupling**)된다!

- **핵심 불변성**: 관절 4, 5, 6이 회전해도 그 축들의 교점인 손목 중심 $p_w$의 위치는 전혀 변하지 않는다. 따라서 **$p_w$의 위치는 오직 앞쪽 3개 관절 $(\theta_1, \theta_2, \theta_3)$만에 의해 결정**된다.
- 목표 말단 포즈 $T_{06} = \begin{bmatrix} R_{06} & p_{06} \\ 0 & 1 \end{bmatrix}$이 주어지고 손목 중심에서 말단 원점까지의 오프셋이 말단 $\hat{z}_6$축 방향으로 $d_6$라면(영점 손목 기준 $d_6 = 0$이면 $p_w = p_{06}$), 손목 중심의 고정 좌표계 위치는 즉시 확정된다.

$$p_w = p_{06} - d_6 R_{06}\hat{z}_6 = \begin{bmatrix} p_x \\ p_y \\ p_z \end{bmatrix} \in \mathbb{R}^3$$

#### 1단계: 역위치 기구학 (Inverse Position Kinematics) — $(\theta_1, \theta_2, \theta_3)$ 유도

Lynch & Park(Section 6.1.1)의 PUMA형 6R 기구 설정을 따른다: 영점 자세에서 관절 1축은 $\hat{z}_0$, 관절 2·3축은 서로 평행하게 $-\hat{y}_0$ 방향이며 링크 길이는 $a_2, a_3$, 어깨 수평 오프셋(Shoulder Offset)은 $d_1$이다.

- **관절 1 ($\theta_1$) 유도**:
  1. **어깨 오프셋이 없는 경우 ($d_1 = 0$)**: $p_w$를 $\hat{x}_0$-$\hat{y}_0$ 평면에 투영하면 두 가지 방향(정방향 및 $180^\circ$ 뒤집기)이 가능하다.

$$\theta_1 = \operatorname{atan2}(p_y, p_x) \qquad \text{또는} \qquad \theta_1 = \operatorname{atan2}(p_y, p_x) + \pi$$

     ($p_x = p_y = 0$이면 손목 중심이 관절 1축 바로 위에 놓여 $\theta_1$이 임의의 값을 갖는 **어깨 특이점(Shoulder Singularity)**이 발생한다.)
  2. **어깨 오프셋이 있는 경우 ($d_1 \neq 0$)**: $\hat{x}_0$-$\hat{y}_0$ 평면에서 팔 방향 단위벡터 $\hat{u} = (\cos\theta_1, \sin\theta_1)^\top$과 오프셋 방향 $\hat{u}_\perp = (-\sin\theta_1, \cos\theta_1)^\top$에 대해 $p_w$의 수평 투영은 $r = \sqrt{p_x^2 + p_y^2}$, $\phi = \operatorname{atan2}(p_y, p_x)$라 둘 때 다음 직교 조건을 만족한다.

$$-p_x \sin\theta_1 + p_y \cos\theta_1 = d_1 \implies r \sin(\phi - \theta_1) = d_1$$

     $\alpha = \operatorname{atan2}\!\left(d_1,\; \sqrt{r^2 - d_1^2}\right)$라 두면 $\sin(\phi - \theta_1) = d_1/r$의 두 해 $\phi - \theta_1 = \alpha$와 $\phi - \theta_1 = \pi - \alpha$로부터 **오른팔형(Righty)**과 **왼팔형(Lefty)**의 두 해가 도출된다(단, $r \ge \lvert d_1 \rvert$인 경우).

$$\theta_1 = \phi - \operatorname{atan2}\!\left(d_1,\; \pm\sqrt{p_x^2 + p_y^2 - d_1^2}\right) = \begin{cases} \phi - \alpha & (\text{Righty}) \\ \phi + \alpha - \pi & (\text{Lefty}) \end{cases}$$

- **관절 2, 3 ($\theta_2, \theta_3$) 유도 — 평면 2R로의 환원**:
  $\theta_1$이 결정되면 관절 2와 3은 어깨를 지나는 수직 평면(수평 거리 $\sqrt{r^2 - d_1^2} = \sqrt{p_x^2 + p_y^2 - d_1^2}$, 수직 높이 $p_z$) 내의 **평면 2R 로봇팔**로 완전히 환원된다. 앞 절의 코사인 법칙을 그대로 적용하면 다음과 같다.

$$D = \cos\theta_3 = \frac{p_x^2 + p_y^2 + p_z^2 - d_1^2 - a_2^2 - a_3^2}{2 a_2 a_3}$$

$$\theta_3 = \operatorname{atan2}\!\left(\pm\sqrt{1 - D^2},\; D\right)$$

$$\theta_2 = \operatorname{atan2}\!\left(p_z,\; \sqrt{p_x^2 + p_y^2 - d_1^2}\right) - \operatorname{atan2}\!\left(a_3 \sin\theta_3,\; a_2 + a_3 \cos\theta_3\right)$$

  (왼팔형 분기에서는 팔이 반대쪽으로 꺾이므로 수평 성분의 부호가 반전되어 대칭인 팔꿈치 위/아래 쌍을 얻는다.) 결과적으로 역위치 기구학은 **오른팔/왼팔(2) $\times$ 팔꿈치 위/아래(2) = 최대 4개의 해**를 제공한다.

#### 2단계: 역자세 기구학 (Inverse Orientation Kinematics) — $(\theta_4, \theta_5, \theta_6)$ 유도

$(\theta_1, \theta_2, \theta_3)$가 확정되면 전체 순기구학의 앞 3개 항은 이미 아는 행렬이므로 양변 왼쪽에 역변환을 곱해 뒤 3개 관절만 고립시킬 수 있다.

- **PoE 형식 (교재 식 6.2)**:

$$e^{[\mathcal{S}_4]\theta_4} e^{[\mathcal{S}_5]\theta_5} e^{[\mathcal{S}_6]\theta_6} = e^{-[\mathcal{S}_3]\theta_3} e^{-[\mathcal{S}_2]\theta_2} e^{-[\mathcal{S}_1]\theta_1} X M^{-1}$$

- **회전 행렬 분리 형식 ($SO(3)$)**: 앞 3개 관절이 결정하는 링크 3의 회전 행렬을 $R_{03}(\theta_1, \theta_2, \theta_3) \in SO(3)$라 하면, 구형 손목이 만들어내야 할 상대 회전 행렬 $R_{36}$은 다음과 같이 즉시 계산된다.

$$R_{36} = R_{03}^\top(\theta_1, \theta_2, \theta_3)\, R_{06} = \begin{bmatrix} r_{11} & r_{12} & r_{13} \\ r_{21} & r_{22} & r_{23} \\ r_{31} & r_{32} & r_{33} \end{bmatrix} \in SO(3)$$

표준 구형 손목(축 4: $\hat{z}$, 축 5: $\hat{y}$, 축 6: $\hat{z}$의 **ZYZ 오일러 각** 구조; 교재 예제의 $\hat{z}$-$\hat{y}$-$\hat{x}$ 직교 손목은 ZYX 오일러 각으로 동일하게 분해됨)에 대해 $R_{36} = \operatorname{Rot}(\hat{z}, \theta_4)\operatorname{Rot}(\hat{y}, \theta_5)\operatorname{Rot}(\hat{z}, \theta_6)$를 전개하면 다음과 같다.

$$R_{36} = \begin{bmatrix} c_4 c_5 c_6 - s_4 s_6 & -c_4 c_5 s_6 - s_4 c_6 & c_4 s_5 \\ s_4 c_5 c_6 + c_4 s_6 & -s_4 c_5 s_6 + c_4 c_6 & s_4 s_5 \\ -s_5 c_6 & s_5 s_6 & c_5 \end{bmatrix}$$

$r_{33} = \cos\theta_5$와 3열·3행 원소를 비교하면 **손목 비반전(No-Flip, $\sin\theta_5 > 0$)과 반전(Flip, $\sin\theta_5 < 0$)의 2가지 해**가 닫힌 형태로 얻어진다(단, $\sin\theta_5 \neq 0$).

- **해 1 ($\sin\theta_5 > 0$)**:

$$\theta_5 = \operatorname{atan2}\!\left(\sqrt{r_{13}^2 + r_{23}^2},\; r_{33}\right), \qquad \theta_4 = \operatorname{atan2}(r_{23}, r_{13}), \qquad \theta_6 = \operatorname{atan2}(r_{32}, -r_{31})$$

- **해 2 ($\sin\theta_5 < 0$, 손목 반전)**:

$$\theta_5' = -\theta_5, \qquad \theta_4' = \theta_4 + \pi, \qquad \theta_6' = \theta_6 + \pi$$

- **손목 특이점 (Wrist Singularity)**: $\theta_5 = 0$ 또는 $\pi$($r_{33} = \pm 1$)이면 관절 4축과 6축이 일직선(Collinear)이 되어 오직 $\theta_4 \pm \theta_6$의 합(또는 차)만 결정되고 무한히 많은 해가 존재한다.

#### 3단계: 기구 구조별 최대 해의 개수 비교

| 로봇 기구 구조 | 해석해 가능 여부 | 일반적 최대 해의 개수 | 비고 및 핵심 기법 |
| :--- | :---: | :---: | :--- |
| 평면 2R 개방 연쇄 | 가능 | **2** | 코사인 법칙 (Elbow-Up / Elbow-Down) |
| **6R PUMA형** (구형 손목) | 가능 | **8** ($2 \times 2 \times 2$) | Righty/Lefty $\times$ Elbow Up/Down $\times$ Wrist Flip/No-Flip |
| **Stanford형** (RRP + 3R 구형 손목) | 가능 | **4** ($2 \times 2$) | 팔꿈치 R관절을 직동 P관절로 대체 (Elbow 분기 소멸) |
| **일반 6R 개방 연쇄** (임의 축 배치) | 16차 다항식 / 수치해 | **16** | Lee & Liang (1988), Raghavan & Roth (1993) 증명; 특수축 조합은 Paden-Kahan 부분문제 활용 |
| 여유 자유도 로봇 ($n > 6$) | 무한 해 | **$\infty$** | 영공간 최적화 또는 수치 IK 필수 |

### 4.3 유클리드 공간의 Newton-Raphson 방법과 Moore-Penrose 의사역행렬 ($J^\dagger$)

구형 손목이 없거나 7자유도 이상인 일반 로봇에는 해석해가 존재하지 않으므로, 현재 추정치 $\theta^i$에서 순기구학 $f(\theta)$를 1차 선형화해 반복적으로 근을 찾는 **Newton-Raphson 수치 역기구학**을 사용한다.

#### 1) 1차원 및 다차원 유클리드 Newton-Raphson 유도

먼저 1차원 스칼라 방정식 $g(\theta) = x_d - f(\theta) = 0$을 생각하자. 현재 추정치 $\theta^i$ 근방에서 1차 테일러 전개(Taylor Expansion)를 수행한다.

$$x_d = f(\theta^i) + \left.\frac{\partial f}{\partial \theta}\right|_{\theta^i} \Delta\theta + \mathcal{O}\!\left((\Delta\theta)^2\right)$$

고차항을 무시하고 $\Delta\theta$에 대해 풀면 1차원 갱신 법칙 $\theta^{i+1} = \theta^i + \left(\frac{\partial f}{\partial \theta}(\theta^i)\right)^{-1}(x_d - f(\theta^i))$을 얻는다.

이제 다차원 매핑 $f: \mathbb{R}^n \to \mathbb{R}^m$으로 확장하면 1차 테일러 전개는 5장의 자코비안 $J(\theta^i) = \left.\frac{\partial f}{\partial \theta}\right|_{\theta^i} \in \mathbb{R}^{m \times n}$을 통해 선형 연립방정식이 된다.

$$x_d = f(\theta^i) + J(\theta^i)\,\Delta\theta + \mathcal{O}\!\left(\Vert \Delta\theta \Vert^2\right) \implies J(\theta^i)\,\Delta\theta = \Delta x, \qquad \Delta x \triangleq x_d - f(\theta^i)$$

$m = n$이고 $J(\theta^i)$가 가역이면 $\Delta\theta = J^{-1}(\theta^i)\Delta x$이지만, 일반적인 로봇은 $n \neq m$이거나 특이점 근방일 수 있으므로 **Moore-Penrose 의사역행렬(Pseudoinverse) $J^\dagger(\theta^i)$**를 도입한다.

$$\Delta\theta = J^\dagger(\theta^i)\,\left(x_d - f(\theta^i)\right), \qquad \theta^{i+1} = \theta^i + \Delta\theta$$

#### 2) Moore-Penrose 의사역행렬 $J^\dagger$의 최적화 기반 완전 유도 (여유 vs 과잉제약 + SVD)

##### Case A: 여유 자유도 시스템 ($n > m$, 부족결정 Underdetermined, $\operatorname{rank} J = m$)

방정식 수 $m$보다 미지수 수 $n$이 많으므로 $J\Delta\theta = \Delta x$를 만족하는 해 $\Delta\theta$가 무한히 많다. 이 중 관절 변화량의 제곱 노름이 가장 작은 **최소 노름 해(Minimum-Norm Solution)**를 라그랑주 승수법(Lagrange Multipliers)으로 유도한다.

$$\min_{\Delta\theta \in \mathbb{R}^n} \; \frac{1}{2}\Delta\theta^\top \Delta\theta \qquad \text{subject to} \quad J\Delta\theta = \Delta x$$

라그랑지안 함수 $\mathcal{L}(\Delta\theta, \lambda)$를 정의하고 1차 최적성 조건(KKT 정상 조건)을 적용한다.

$$\mathcal{L}(\Delta\theta, \lambda) = \frac{1}{2}\Delta\theta^\top \Delta\theta + \lambda^\top (\Delta x - J\Delta\theta)$$

$$\frac{\partial \mathcal{L}}{\partial \Delta\theta} = \Delta\theta - J^\top \lambda = 0 \implies \Delta\theta = J^\top \lambda$$

이를 등식 제약 $J\Delta\theta = \Delta x$에 대입한다. $J$가 행 최대 랭크($\operatorname{rank} J = m$)이므로 $JJ^\top \in \mathbb{R}^{m \times m}$은 대칭 양정치(SPD)로서 가역이다.

$$J(J^\top \lambda) = (J J^\top)\lambda = \Delta x \implies \lambda = (J J^\top)^{-1}\Delta x$$

다시 $\Delta\theta = J^\top\lambda$에 대입하면 **우측 의사역행렬(Right Pseudoinverse)**을 얻는다.

$$\Delta\theta^* = J^\top (J J^\top)^{-1}\Delta x \implies J^\dagger = J^\top (J J^\top)^{-1} \qquad (n > m, \; J J^\dagger = I_m)$$

##### Case B: 과잉제약 시스템 ($n < m$, 과잉결정 Overdetermined, $\operatorname{rank} J = n$)

관절 자유도가 작업공간 차원보다 작아 $J\Delta\theta = \Delta x$의 정확한 해가 일반적으로 존재하지 않는다. 대신 작업공간 오차의 제곱 노름을 최소화하는 **최소제곱 해(Least-Squares Solution)**를 구한다.

$$\min_{\Delta\theta \in \mathbb{R}^n} \; \frac{1}{2}\Vert J\Delta\theta - \Delta x \Vert^2 = \frac{1}{2}\left(\Delta\theta^\top J^\top J \Delta\theta - 2\Delta x^\top J \Delta\theta + \Delta x^\top \Delta x\right)$$

목적함수의 그래디언트를 0으로 놓으면 **정규 방정식(Normal Equations)**이 도출된다. $J$가 열 최대 랭크($\operatorname{rank} J = n$)이므로 $J^\top J \in \mathbb{R}^{n \times n}$은 SPD로서 가역이다.

$$\nabla_{\Delta\theta}\!\left(\frac{1}{2}\Vert J\Delta\theta - \Delta x \Vert^2\right) = J^\top J \Delta\theta - J^\top \Delta x = 0 \implies \Delta\theta^* = (J^\top J)^{-1} J^\top \Delta x$$

따라서 **좌측 의사역행렬(Left Pseudoinverse)**은 다음과 같다.

$$J^\dagger = (J^\top J)^{-1} J^\top \qquad (n < m, \; J^\dagger J = I_n)$$

##### Case C: 특이값 분해(SVD)를 통한 통합 표현 및 랭크 결손 처리

위 두 공식은 모두 $J$가 최대 랭크일 때만 $(JJ^\top)^{-1}$ 또는 $(J^\top J)^{-1}$이 존재한다. 그러나 $J \in \mathbb{R}^{m \times n}$의 **특이값 분해(Singular Value Decomposition, SVD)**를 이용하면 랭크 $r \le \min(m, n)$인 **임의의 행렬(특이점 포함)**에 대해 모든 경우를 단일 공식으로 통합할 수 있다.

$$J = U \Sigma V^\top, \qquad \Sigma = \begin{bmatrix} \operatorname{diag}(\sigma_1, \dots, \sigma_r) & 0 \\ 0 & 0 \end{bmatrix} \in \mathbb{R}^{m \times n}$$

여기서 $U \in O(m)$, $V \in O(n)$은 직교 행렬이고 $\sigma_1 \ge \cdots \ge \sigma_r > 0$이다. 그러면 Moore-Penrose 의사역행렬은 0이 아닌 특이값만 역수를 취하고 전치한 형태와 **정확히 일치**한다.

$$J^\dagger = V \Sigma^\dagger U^\top = \sum_{k=1}^{r} \frac{1}{\sigma_k} v_k u_k^\top, \qquad \Sigma^\dagger = \begin{bmatrix} \operatorname{diag}(\sigma_1^{-1}, \dots, \sigma_r^{-1}) & 0 \\ 0 & 0 \end{bmatrix} \in \mathbb{R}^{n \times m}$$

- **극한 및 일치성 검증**: $r = m < n$이면 $J^\top(JJ^\top)^{-1} = V\Sigma^\top U^\top (U \Sigma \Sigma^\top U^\top)^{-1} = V\Sigma^\dagger U^\top$이고, $r = n < m$이면 $(J^\top J)^{-1}J^\top = (V \Sigma^\top \Sigma V^\top)^{-1} V\Sigma^\top U^\top = V\Sigma^\dagger U^\top$이며, $r = m = n$이면 $J^\dagger = J^{-1}$로 정확히 환원된다.
- **특이점 폭발의 수학적 원인**: $J^\dagger = \sum_{k=1}^r \frac{1}{\sigma_k} v_k u_k^\top$에서 로봇이 특이점에 근접해 $\sigma_r \to 0^+$가 되면, 오차 벡터 $\Delta x$가 $u_r$ 방향 성분을 조금만 가져도 $\frac{u_r^\top \Delta x}{\sigma_r} v_r$ 항이 **무한대로 폭발**하여 Newton-Raphson이 발산하거나 관절 한계를 이탈한다.

### 4.4 리 군 $SE(3)$ 위에서의 Newton-Raphson 수치 역기구학과 감쇠 최소제곱법(DLS)

3차원 공간 로봇의 목표는 벡터 $x_d \in \mathbb{R}^m$가 아니라 동차 변환 행렬 $T_{sd} \in SE(3)$이다. $SE(3)$는 벡터 공간이 아니므로 $T_{sd} - T_{sb}(\theta^i)$처럼 단순 행렬 뺄셈을 하면 결과의 회전 블록이 $SO(3)$를 벗어나고 물리적 오차 의미도 잃는다. 대신 3장의 **행렬 로그(Matrix Logarithm) $\log: SE(3) \to \mathfrak{se}(3)$**를 사용하여 현재 포즈 $T_{sb}(\theta^i)$에서 목표 포즈 $T_{sd}$로 단위 시간($\Delta t = 1$) 안에 이동시키는 **오차 트위스트(Error Twist)**를 정의한다!

#### 1) 바디 프레임 $SE(3)$ 수치 역기구학 알고리즘 (`IKinBody`)

현재 말단 좌표계 `{b}`에서 바라본 목표 좌표계 `{d}`의 상대 변환(오차 변환)은 다음과 같다.

$$T_{bd}(\theta^i) = T_{sb}^{-1}(\theta^i)\, T_{sd} \in SE(3)$$

이 상대 변환의 행렬 로그를 취하면, 현재 `{b}`를 단위 시간 만에 `{d}`로 정확히 일치시키는 **바디 오차 트위스트 $\mathcal{V}_b = (\omega_b, v_b)^\top \in \mathbb{R}^6$**를 얻는다($T_{sb}(\theta^i)\, e^{[\mathcal{V}_b]} = T_{sd}$).

$$[\mathcal{V}_b] = \log\!\left(T_{sb}^{-1}(\theta^i)\, T_{sd}\right) \in \mathfrak{se}(3)$$

바디 자코비안의 정의 $\mathcal{V}_b = J_b(\theta)\dot{\theta}$를 단위 시간 증분 $\dot{\theta}\cdot 1 \approx \Delta\theta$에 선형 근사하면 **바디 프레임 수치 IK 반복식**이 완성된다.

1. **초기화**: 초기 추정치 $\theta^0 \in \mathbb{R}^n$, 허용 오차 $\epsilon_\omega, \epsilon_v > 0$, 반복 횟수 $i = 0$ 설정.
2. **오차 트위스트 계산**: 순기구학 $T_{sb}(\theta^i)$를 계산하고 $[\mathcal{V}_b] = \log\left(T_{sb}^{-1}(\theta^i) T_{sd}\right)$로부터 $\mathcal{V}_b = (\omega_b, v_b)^\top$ 추출.
3. **수렴 판정**: 아래 두 조건을 동시에 만족하면 종료하고 $\theta^i$를 반환한다.

$$\Vert \omega_b \Vert < \epsilon_\omega \qquad \text{and} \qquad \Vert v_b \Vert < \epsilon_v$$

4. **관절 갱신**: 수렴하지 않았으면 바디 자코비안 $J_b(\theta^i)$의 의사역행렬로 관절을 갱신하고 $i \leftarrow i + 1$ 후 2단계로 복귀한다.

$$\theta^{i+1} = \theta^i + J_b^\dagger(\theta^i)\, \mathcal{V}_b$$

#### 2) 공간 프레임 $SE(3)$ 수치 역기구학 알고리즘 (`IKinSpace`)

고정 좌표계 `{s}` 표현을 직접 쓰고 싶다면 3장의 수반 변환(Adjoint)을 이용해 바디 오차 트위스트 $\mathcal{V}_b$를 공간 오차 트위스트 $\mathcal{V}_s$로 변환한다.

$$\mathcal{V}_s = \left[\text{Ad}_{T_{sb}(\theta^i)}\right] \mathcal{V}_b \qquad \Longleftrightarrow \qquad [\mathcal{V}_s] = T_{sb}(\theta^i)[\mathcal{V}_b]T_{sb}^{-1}(\theta^i) = \log\!\left(T_{sd}\, T_{sb}^{-1}(\theta^i)\right)$$

이는 $e^{[\mathcal{V}_s]} T_{sb}(\theta^i) = T_{sd}$를 만족하는 공간 트위스트이며, 공간 자코비안 $J_s(\theta^i)$를 이용한 갱신식과 수렴 조건은 다음과 같다.

$$\theta^{i+1} = \theta^i + J_s^\dagger(\theta^i)\, \mathcal{V}_s, \qquad \text{종료 조건:} \quad \Vert \omega_s \Vert < \epsilon_\omega \;\; \text{and} \;\; \Vert v_s \Vert < \epsilon_v$$

- **단위 일관성 및 실무 주의점**:
  - `IKinBody`의 $\Vert v_b \Vert$는 실제 말단 원점의 위치 오차 크기와 밀접한 반면, `IKinSpace`의 $\Vert v_s \Vert$에는 지렛대 항 $p_{sb} \times \omega_s$가 섞여 있어 말단이 베이스에서 멀리 떨어질수록 같은 각도 오차에도 $\Vert v_s \Vert$가 크게 나타난다.
  - 또한 초기 추정치 $\theta^0$이 특이점에 너무 가깝거나 목표 해의 **흡인 영역(Basin of Attraction)** 밖에 있으면 발산하거나 진동할 수 있으므로, 실무에서는 최대 반복 횟수 제한, 스텝 크기 제한(Line Search / Clamping), 다중 무작위 초기값(Multi-Start), 그리고 아래의 DLS를 함께 적용한다.

#### 3) 특이점 근방 안정화: 감쇠 최소제곱법 (Damped Least Squares, DLS / Levenberg-Marquardt)

특이점 근처에서 $J^\dagger$의 $\frac{1}{\sigma_{\min}}$ 폭발을 원천 차단하기 위해, **트위스트 추종 오차**와 **관절 갱신량 크기**의 가중 합을 동시에 최소화하는 정칙화 최적화 문제(**Damped Least Squares, DLS** 또는 Levenberg-Marquardt법)를 정식화한다.

$$\min_{\Delta\theta \in \mathbb{R}^n} \; \frac{1}{2}\Vert J\Delta\theta - \mathcal{V} \Vert^2 + \frac{1}{2}\lambda^2 \Vert \Delta\theta \Vert^2 \qquad (\lambda > 0: \text{감쇠 계수})$$

**Step 1: 1차 최적성 조건**

목적함수를 $\Delta\theta$에 대해 미분해 0으로 놓는다.

$$J^\top (J\Delta\theta - \mathcal{V}) + \lambda^2 \Delta\theta = 0 \implies \left(J^\top J + \lambda^2 I_n\right)\Delta\theta = J^\top \mathcal{V}$$

$J^\top J \succeq 0$이고 $\lambda^2 I_n \succ 0$이므로 행렬 $(J^\top J + \lambda^2 I_n)$은 **특이점에서도 항상 대칭 양정치(SPD)이며 무조건 가역**이다!

$$\Delta\theta_{\text{DLS}} = \left(J^\top J + \lambda^2 I_n\right)^{-1} J^\top \mathcal{V}$$

**Step 2: 행렬 푸시-스루 항등식(Push-Through Identity)으로 $m \times m$ 형태 유도**

다음 행렬 항등식이 항상 성립한다.

$$J^\top \left(J J^\top + \lambda^2 I_m\right) = J^\top J J^\top + \lambda^2 J^\top = \left(J^\top J + \lambda^2 I_n\right) J^\top$$

양변 왼쪽에 $(J^\top J + \lambda^2 I_n)^{-1}$, 오른쪽에 $(J J^\top + \lambda^2 I_m)^{-1}$을 곱하면 두 가지 동치인 **DLS 의사역행렬** 표현을 얻는다.

$$J_{\text{DLS}}^\dagger = \left(J^\top J + \lambda^2 I_n\right)^{-1} J^\top = J^\top \left(J J^\top + \lambda^2 I_m\right)^{-1}$$

($n > m$인 여유 자유도 로봇에서는 크기가 작은 $m \times m$ 행렬 $(JJ^\top + \lambda^2 I_m)$을 역변환하는 우측 형태가 훨씬 빠르다!)

**Step 3: SVD 스펙트럼 필터 해석**

$J = U\Sigma V^\top$를 대입하면 DLS가 각 특이값 $\sigma_k$를 어떻게 필터링하는지 한눈에 드러난다.

$$J_{\text{DLS}}^\dagger = V \operatorname{diag}\!\left(\frac{\sigma_1}{\sigma_1^2 + \lambda^2},\; \dots,\; \frac{\sigma_r}{\sigma_r^2 + \lambda^2},\; 0,\; \dots\right) U^\top = \sum_{k=1}^{r} \frac{\sigma_k}{\sigma_k^2 + \lambda^2} v_k u_k^\top$$

- **특이점에서 멀 때 ($\sigma_k \gg \lambda$)**: $\frac{\sigma_k}{\sigma_k^2 + \lambda^2} \approx \frac{1}{\sigma_k}$가 되어 원래의 정확한 의사역행렬 $J^\dagger$와 동일하게 빠르게 수렴한다.
- **특이점에 접근할 때 ($\sigma_k \ll \lambda$)**: $\frac{\sigma_k}{\sigma_k^2 + \lambda^2} \approx \frac{\sigma_k}{\lambda^2} \to 0$으로 부드럽게 감쇠되어 관절 속도가 절대 폭발하지 않으며, 전 구간에서 증폭 이득의 최댓값은 $\frac{1}{2\lambda}$ (at $\sigma_k = \lambda$)로 엄격히 유계(Bounded)된다.

### 4.5 역속도 기구학 (Inverse Velocity Kinematics)과 여유 자유도 해소 (Redundancy Resolution)

로봇이 목표 궤적 $T_{sd}(t)$를 실시간으로 추종할 때 매 제어 주기마다 비선형 위치 IK를 처음부터 풀지 않고, 현재 자세 $\theta$에서 목표 트위스트 $\mathcal{V}_d$를 만족하는 관절 속도 $\dot{\theta}$를 직접 구하는 문제를 **역속도 기구학(Inverse Velocity Kinematics)**이라 한다.

$$J(\theta)\,\dot{\theta} = \mathcal{V}_d, \qquad J(\theta) \in \mathbb{R}^{m \times n}$$

#### 1) 여유 자유도 로봇 ($n > m$)의 일반해와 영공간 직교 사영 증명

$n > m$이고 $J(\theta)$가 행 최대 랭크($\operatorname{rank} J = m$)이면, $J\dot{\theta} = \mathcal{V}_d$의 모든 해는 **특수해(최소 노름 해)**와 **동차해(영공간 속도)**의 합으로 유일하게 표현된다.

$$\dot{\theta} = J^\dagger(\theta)\,\mathcal{V}_d + \left(I_n - J^\dagger(\theta)\,J(\theta)\right)\dot{\theta}_0$$

여기서 $J^\dagger = J^\top(JJ^\top)^{-1}$이고, $\dot{\theta}_0 \in \mathbb{R}^n$은 사용자가 2차 목적(관절 한계 회피, 장애물 회피, 조작성 향상 등)을 위해 자유롭게 설계하는 임의의 보조 관절 속도 벡터다. 사영 행렬 $P \triangleq I_n - J^\dagger J$의 세 가지 핵심 대수 성질을 직접 증명하자.

1. **말단 속도 불변성 (Null-Space Mapping 증명)**:

$$J\left(I_n - J^\dagger J\right) = J - \left(J J^\dagger\right) J = J - I_m J = 0$$

   따라서 $J\dot{\theta} = J J^\dagger \mathcal{V}_d + J(I_n - J^\dagger J)\dot{\theta}_0 = \mathcal{V}_d + 0 = \mathcal{V}_d$가 모든 $\dot{\theta}_0 \in \mathbb{R}^n$에 대해 항등적으로 성립한다! 즉, $(I_n - J^\dagger J)\dot{\theta}_0$는 말단 장치의 운동을 전혀 방해하지 않으면서 내부 관절 형상만 재배치하는 **내부 운동(Self-Motion / Internal Motion)**을 생성한다.

2. **멱등성 (Idempotency) 및 대칭성 (Symmetry)**:

$$P^2 = (I_n - J^\dagger J)(I_n - J^\dagger J) = I_n - 2 J^\dagger J + J^\dagger \underbrace{(J J^\dagger)}_{I_m} J = I_n - J^\dagger J = P$$

$$P^\top = I_n - J^\top (J^\dagger)^\top = I_n - J^\top (JJ^\top)^{-1} J = I_n - J^\dagger J = P$$

3. **직교 분해 (Orthogonal Decomposition)**: 특수해 $\dot{\theta}_{\text{task}} = J^\dagger \mathcal{V}_d \in \operatorname{Row}(J)$와 영공간 성분 $\dot{\theta}_{\text{null}} = P\dot{\theta}_0 \in \operatorname{Null}(J)$의 내적은 정확히 0이다.

$$\dot{\theta}_{\text{task}}^\top \dot{\theta}_{\text{null}} = \mathcal{V}_d^\top (JJ^\top)^{-1} \underbrace{J(I_n - J^\dagger J)}_{0} \dot{\theta}_0 = 0$$

#### 2) 가중 의사역행렬 ($J_W^\dagger$)과 2차 비용함수 최적화의 완전 유도

유클리드 노름 $\Vert \dot{\theta} \Vert^2$은 관절 간 물리 단위(회전 $\text{rad/s}$ vs 직동 $\text{m/s}$)나 링크 관성 차이를 반영하지 못한다. 이를 일반화하기 위해 대칭 양정치 가중 행렬 $W(\theta) \in \mathbb{R}^{n \times n}$ ($W = W^\top \succ 0$)과 2차 보조 목적함수 $h(\theta)$의 변화율 $\dot{h} = \nabla h(\theta)^\top \dot{\theta}$를 동시에 최소화하는 **제약 이차 최적화 문제(교재 Section 6.3 & Appendix D)**를 세우자.

$$\min_{\dot{\theta} \in \mathbb{R}^n} \; \frac{1}{2}\dot{\theta}^\top W(\theta)\,\dot{\theta} + \nabla h(\theta)^\top \dot{\theta} \qquad \text{subject to} \quad J(\theta)\,\dot{\theta} = \mathcal{V}_d$$

**Step 1: 라그랑지안 및 정상 조건**

$$\mathcal{L}(\dot{\theta}, \lambda) = \frac{1}{2}\dot{\theta}^\top W \dot{\theta} + \nabla h^\top \dot{\theta} - \lambda^\top (J\dot{\theta} - \mathcal{V}_d)$$

$$\frac{\partial \mathcal{L}}{\partial \dot{\theta}} = W\dot{\theta} + \nabla h - J^\top \lambda = 0 \implies \dot{\theta} = W^{-1}\left(J^\top \lambda - \nabla h\right)$$

**Step 2: 라그랑주 승수 $\lambda$ 소거**

양변 왼쪽에 $J$를 곱하고 제약식 $J\dot{\theta} = \mathcal{V}_d$를 대입한다. $W^{-1} \succ 0$이고 $\operatorname{rank} J = m$이므로 $J W^{-1} J^\top \in \mathbb{R}^{m \times m}$은 SPD로서 가역이다.

$$J\dot{\theta} = \left(J W^{-1} J^\top\right)\lambda - J W^{-1}\nabla h = \mathcal{V}_d$$

$$\lambda = \left(J W^{-1} J^\top\right)^{-1}\left(\mathcal{V}_d + J W^{-1}\nabla h\right)$$

**Step 3: 가중 의사역행렬 $J_W^\dagger$와 최적 관절 속도 도출**

$\lambda$를 $\dot{\theta} = W^{-1}(J^\top\lambda - \nabla h)$에 대입하고 **가중 의사역행렬(Weighted Pseudoinverse)** $J_W^\dagger$를 정의한다.

$$J_W^\dagger \triangleq W^{-1} J^\top \left(J W^{-1} J^\top\right)^{-1} \qquad \left(J J_W^\dagger = I_m\right)$$

$$\dot{\theta}^* = J_W^\dagger \mathcal{V}_d + J_W^\dagger J W^{-1}\nabla h - W^{-1}\nabla h = J_W^\dagger \mathcal{V}_d - \left(I_n - J_W^\dagger J\right) W^{-1}\nabla h(\theta)$$

*(주: 교재 2017년 5월 프리프린트 Section 6.3 및 Appendix D 본문에는 두 번째 항의 부호가 `+`로 인쇄된 오식이 있으나, $h(\theta)$를 **최소화**하려면 기울기 하강 방향 $-\nabla h$로 움직여야 하며 위 라그랑지안 유도 및 무제약 극한 $J=0 \implies \dot{\theta}^* = -W^{-1}\nabla h$에서도 엄밀히 `-` 부호가 맞다. 반대로 $h(\theta)$를 **최대화**(예: 조작성 $\mu_3$ 최대화)할 때는 $+\left(I_n - J_W^\dagger J\right) W^{-1}\nabla h$를 사용한다.)*

- **대표적인 가중치 $W$ 및 2차 태스크 $h(\theta)$ 설계**:
  1. **운동에너지 최소화 ($W = M(\theta)$)**: $W$로 8장의 질량 행렬(Mass Matrix) $M(\theta)$를 택하면 $\frac{1}{2}\dot{\theta}^\top M(\theta)\dot{\theta}$가 로봇의 총 운동에너지 $K$가 된다. 이때 $J_M^\dagger = M^{-1}J^\top(J M^{-1} J^\top)^{-1}$은 Khatib의 **동역학 일관성 의사역행렬(Dynamically Consistent Pseudoinverse)**이 되어, 영공간 내부 운동이 말단 가속도에 관성 간섭을 일으키지 않는다.
  2. **관절 한계 회피 (Joint-Limit Avoidance)**: $h(\theta) = \frac{1}{2}\sum_{i=1}^n \left(\frac{\theta_i - \bar{\theta}_i}{\theta_{i,\max} - \theta_{i,\min}}\right)^2$ ($\bar{\theta}_i$는 관절 중앙값)의 음의 기울기 $-\nabla h(\theta)$를 영공간에 사영해 관절을 가동 범위 중앙으로 유도한다.
  3. **특이점 회피 / 조작성 최대화**: 5장의 요시카와 조작성 $w(\theta) = \sqrt{\det(JJ^\top)}$에 대해 $h(\theta) = -w(\theta)$를 최소화(즉 $+\nabla w(\theta)$ 사영)해 특이점에서 멀어지게 한다.
  4. **장애물 회피 (Obstacle Avoidance)**: 로봇 링크 상의 최근접점과 장애물 사이 거리 $d(\theta)$의 역수형 포텐셜을 $h(\theta)$로 두어 말단 작업은 유지하면서 팔꿈치를 장애물에서 떼어낸다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 수치 역기구학은 초기 추정치 $\theta^0$에서 "가장 가까운 해"로 항상 수렴하는가? (흡인 영역과 Exercise 6.7)**
> - *생각해볼 점*: Newton-Raphson법은 보통 초기값 $\theta^0$에 가장 가까운 해를 찾는다고 알려져 있다. 정말 항상 가장 가까운 해로 수렴하는가? 반례를 상상해 보라.
> - *핵심 힌트 및 해설*: **아니다!** 1차원 곡선 $g(\theta) = x_d - f(\theta)$에서 $\theta^0$ 위치의 접선 기울기 $f'(\theta^0)$가 매우 완만(극값 또는 특이점 근방)하면, 접선이 $x$축과 만나는 다음 추정치 $\theta^1$이 가장 가까운 근을 훌쩍 뛰어넘어 멀리 떨어진 다른 근의 **흡인 영역(Basin of Attraction)**으로 떨어질 수 있다. 따라서 실시간 궤적 추종에서는 직전 제어 주기의 해 $\theta(t_{k-1})$를 현재의 초기값 $\theta^0$로 사용하는 **웜 스타트(Warm Start)**가 필수이며, 전역 초기 자세 탐색 시에는 다중 초기값(Multi-Start)이나 해석해 시드를 병행한다.

> **고민 2. 바디 프레임 수치 IK(`IKinBody`)와 공간 프레임 수치 IK(`IKinSpace`)는 매 반복 스텝마다 정확히 같은 관절 갱신량 $\Delta\theta$를 만드는가?**
> - *생각해볼 점*: $\mathcal{V}_s = [\text{Ad}_{T_{sb}}]\mathcal{V}_b$이고 $J_s = [\text{Ad}_{T_{sb}}]J_b$이다. 그렇다면 $J_s^\dagger \mathcal{V}_s$와 $J_b^\dagger \mathcal{V}_b$는 항상 같은가? $n = m = 6$(정방 가역), $n > 6$(여유 자유도), $n < 6$(과잉제약)의 세 경우로 나누어 직접 수식으로 검증해 보라.
> - *핵심 힌트 및 해설*: $A \triangleq [\text{Ad}_{T_{sb}}]$는 가역이지만 **직교 행렬이 아니다**($A^\top A \neq I_6$).
>   - **$n = 6$ (가역)** 및 **$n > 6$ (행 최대 랭크)**: $J_s^\dagger \mathcal{V}_s = (AJ_b)^\top (A J_b J_b^\top A^\top)^{-1} A \mathcal{V}_b = J_b^\top A^\top A^{-\top} (J_b J_b^\top)^{-1} A^{-1} A \mathcal{V}_b = J_b^\top (J_b J_b^\top)^{-1} \mathcal{V}_b = J_b^\dagger \mathcal{V}_b$로 **완벽히 동일**하다! (단, 종료 기준 $\Vert v_s \Vert < \epsilon_v$ vs $\Vert v_b \Vert < \epsilon_v$는 다르다.)
>   - **$n < 6$ (과잉제약 최소제곱)**: $(A J_b)^\dagger A \mathcal{V}_b = (J_b^\top A^\top A J_b)^{-1} J_b^\top A^\top A \mathcal{V}_b \neq (J_b^\top J_b)^{-1} J_b^\top \mathcal{V}_b$이다! 즉, 부족자유도 로봇에서는 바디 오차 노름 $\Vert \mathcal{V}_b \Vert^2$을 최소화하는 것과 공간 오차 노름 $\Vert \mathcal{V}_s \Vert^2$을 최소화하는 것이 **서로 다른 최적해**를 낳는다.

> **고민 3. DLS에서 감쇠 계수 $\lambda$를 너무 작게 잡거나 너무 크게 잡으면 어떤 문제가 생기며, 실무에서는 어떻게 해결하는가?**
> - *생각해볼 점*: SVD 필터 함수 $g(\sigma) = \frac{\sigma}{\sigma^2 + \lambda^2}$의 그래프를 그려보고, $\sigma \to 0$, $\sigma = \lambda$, $\sigma \gg \lambda$에서의 거동을 분석해 보라.
> - *핵심 힌트 및 해설*: $g(\sigma)$는 $\sigma = \lambda$에서 최댓값 $\frac{1}{2\lambda}$를 갖는다. $\lambda$가 너무 작으면 특이점 근방에서 최대 이득 $\frac{1}{2\lambda}$가 여전히 커서 관절이 튈 수 있고, 반대로 상수 $\lambda$를 너무 크게 잡으면 특이점에서 먼 정상 영역($\sigma$가 큰 구간)에서도 유효 스텝 크기가 줄어들어 **Newton-Raphson의 2차 수렴 속도가 느린 경사하강법 수준으로 저하**된다. 따라서 실무에서는 최소 특이값 $\sigma_{\min}$(또는 조작성 $\mu_3$)이 임계값 $\sigma_0$보다 작을 때만 $\lambda^2 = \lambda_{\max}^2 \left(1 - (\sigma_{\min}/\sigma_0)^2\right)$처럼 **적응형 감쇠(Adaptive Damping)**를 켜서 정상 영역에서는 $\lambda = 0$을 유지한다.

> **고민 4. 여유 자유도 로봇이 $\dot{\theta} = J^\dagger(\theta)\mathcal{V}_d$로 작업 공간의 폐곡선(Closed Loop)을 한 바퀴 돌고 제자리로 돌아오면, 관절 각도 $\theta$도 원래 값으로 돌아오는가?**
> - *생각해볼 점*: 말단 포즈 $T(t)$가 $t=0$과 $t=T$에서 같고 매 순간 최소 노름 속도 $\dot{\theta} = J^\dagger(\theta)\mathcal{V}_d$로 움직였다. 과연 $\theta(T) = \theta(0)$인가?
> - *핵심 힌트 및 해설*: **일반적으로 돌아오지 않는다! (비반복성 / Non-Repeatability / Non-Cyclicity)** 미분기하학(Frobenius 정리) 관점에서 $J^\dagger(\theta)$의 열벡터들이 이루는 수평 분포(Horizontal Distribution)는 일반적으로 비적분(Non-Integrable, 즉 리 괄호 $[J^\dagger_i, J^\dagger_j]$가 영공간 성분을 가짐)이다. 따라서 작업 공간에서 닫힌 루프를 반복하면 관절 자세가 조금씩 표류(**Joint Drift / Holonomy**)하는 현상이 발생하며, 이를 방지하려면 영공간에 기준 자세 복원 포텐셜 $h(\theta) = \frac{1}{2}\Vert \theta - \theta_{\text{ref}} \Vert^2$을 추가하거나 위치 수준 IK로 보정해야 한다.

> **고민 5. 가중 의사역행렬 분해 $\dot{\theta} = J_W^\dagger \mathcal{V}_d + (I_n - J_W^\dagger J)\dot{\theta}_0$에서 두 항은 유클리드 내적으로 직교하는가? 어떤 계량(Metric)에서 직교하는가?**
> - *생각해볼 점*: $W = I_n$일 때는 $(J^\dagger \mathcal{V}_d)^\top (I - J^\dagger J)\dot{\theta}_0 = 0$이었다. 일반 SPD 가중 행렬 $W \neq I_n$일 때도 두 벡터의 일반 내적이 0인지, 아니면 $W$-가중 내적이 0인지 직접 전개해 확인해 보라.
> - *핵심 힌트 및 해설*: 일반 유클리드 내적은 일반적으로 0이 아니다($J_W^\dagger J$가 대칭 행렬이 아니기 때문!). 대신 **$W$-계량 내적** $\langle a, b \rangle_W \triangleq a^\top W b$을 계산하면 $(J_W^\dagger \mathcal{V}_d)^\top W (I_n - J_W^\dagger J)\dot{\theta}_0 = \mathcal{V}_d^\top (J W^{-1} J^\top)^{-1} J W^{-1} W (I_n - J_W^\dagger J)\dot{\theta}_0 = \mathcal{V}_d^\top (J W^{-1} J^\top)^{-1} J(I_n - J_W^\dagger J)\dot{\theta}_0 = 0$으로 정확히 소거된다. 즉, $J_W^\dagger \mathcal{V}_d$와 영공간 속도 $(I_n - J_W^\dagger J)\dot{\theta}_0$는 **$W$-직교**하며, $W = M(\theta)$일 때 총 운동에너지가 교차항 없이 $K = \frac{1}{2}\dot{\theta}_{\text{task}}^\top M \dot{\theta}_{\text{task}} + \frac{1}{2}\dot{\theta}_{\text{null}}^\top M \dot{\theta}_{\text{null}}$로 완벽히 분리된다!

## 6. 논문 및 후속 챕터와의 연결 포인트

- **Ch. 7 폐연쇄 기구학 (Kinematics of Closed Chains)**: 본 장의 개방 연쇄와 달리 병렬 기구(스튜어트 플랫폼 등)에서는 **역기구학이 오히려 닫힌 형태로 매우 간단**하고 순기구학이 다중 해를 갖는 쌍대적 구조가 나타난다.
- **Ch. 8 동역학 & Ch. 11 로봇 제어**: 본 장의 가중 의사역행렬에서 $W = M(\theta)$를 택하면 Ch. 8의 작업공간 관성 행렬 $\Lambda(\theta) = (J M^{-1} J^\top)^{-1}$과 직결되며, Ch. 11의 **작업공간 피드백 제어(Task-Space Control)**에서 말단 오차 트위스트 $[\mathcal{V}_b] = \log(T_{sb}^{-1} T_{sd})$가 비선형 비례-미분(PD) 제어 법칙의 핵심 오차 신호로 그대로 쓰인다.
- **QP 기반 전신 제어(WBC) 및 휴머노이드·모바일 매니퓰레이터**: 현대 로봇 제어에서는 단순 영공간 사영 $(I - J^\dagger J)$을 부등식 제약(관절 위치/속도/토크 한계, 자기 충돌 회피, 접촉 마찰 원뿔)까지 다루는 **계층적 이차 계획법(Hierarchical QP / Task-Space IK-QP)**으로 확장하며, **차분 역기구학(Differential IK)**과 DLS는 모방학습·강화학습 정책이 출력한 말단 델타 포즈 명령을 실제 관절 명령으로 변환하는 핵심 하위 계층으로 광범위하게 활용된다.

## 7. 핵심 정리 체크리스트

- [ ] 평면 2R 로봇의 코사인 법칙 기반 해석해(Righty/Lefty)를 유도하고, 작업공간 경계가 팔꿈치 특이점($\det J = 0$)과 일치함을 보일 수 있다.
- [ ] 구형 손목 6R PUMA 로봇이 위치($p_w \to \theta_1,\theta_2,\theta_3$)와 자세($R_{36} = R_{03}^\top R_{06} \to \theta_4,\theta_5,\theta_6$)로 분리되어 최대 8개의 해를 가짐(일반 6R은 최대 16개)을 설명할 수 있다.
- [ ] 라그랑주 승수법($n > m$)과 정규 방정식($n < m$), 그리고 SVD를 통해 Moore-Penrose 의사역행렬 $J^\dagger$를 유도하고 특이점 폭발 원인을 설명할 수 있다.
- [ ] 리 군 $SE(3)$ 위에서 오차 트위스트 $[\mathcal{V}_b] = \log(T_{sb}^{-1}T_{sd})$와 $\mathcal{V}_s = [\text{Ad}_{T_{sb}}]\mathcal{V}_b$를 이용한 Body/Space Newton-Raphson IK 및 DLS($J^\top(JJ^\top + \lambda^2 I)^{-1}$)를 유도하고 구현할 수 있다.
- [ ] 여유 자유도 역속도 기구학의 영공간 사영 $J(I - J^\dagger J) = 0$과 가중 의사역행렬 $J_W^\dagger = W^{-1}J^\top(J W^{-1} J^\top)^{-1}$의 $W$-직교성 및 2차 태스크 최적화 활용법을 증명할 수 있다.
