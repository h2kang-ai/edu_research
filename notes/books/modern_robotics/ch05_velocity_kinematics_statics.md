---
id: "book-modern-robotics-ch05"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 5"
title: "Ch. 5 속도 기구학과 정역학 (Velocity Kinematics & Statics: Jacobian · 특이점 · 조작성)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "control-nonlinear"]
platform: ["general", "manipulator", "humanoid"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["Jacobian", "Space Jacobian", "Body Jacobian", "Statics", "Singularity", "Manipulability Ellipsoid", "Force Ellipsoid", "Adjoint"]
summary: "PoE 순기구학을 미분하여 공간·바디 자코비안의 각 열이 현재 자세의 관절 스크류 축임을 유도하고, 가상 일률 보존에 의한 정역학 쌍대성, 6R 특이점 기하 조건, 속도·힘 조작성 타원체까지 통합 정립한다."
relations:
  - target: "book-modern-robotics-ch04"
    type: "builds_on"
    label: "순기구학 미분"
---

## 1. 챕터 핵심 요약

> 4장이 관절 위치 $\theta$에서 말단 포즈 $T(\theta)$로의 정적 사상을 다루었다면, 5장은 그 일차 미분인 **속도 기구학(Velocity Kinematics)**과 에너지 쌍대 관계인 **정역학(Statics)**을 다룬다. 공간형·바디형 **PoE 순기구학**을 시간에 대해 직접 미분하면, 관절 속도 $\dot{\theta}$를 말단 트위스트 $\mathcal{V}$로 매핑하는 **공간 자코비안 $J_s(\theta)$**과 **바디 자코비안 $J_b(\theta)$**의 각 열이 단순한 편미분 공식이 아니라 **"현재 자세 $\theta$에서 관절 $i$가 갖는 공간·바디 스크류 축"**이라는 놀라운 기하학적 구조를 드러낸다. 이어서 가상 일률 보존 법칙으로부터 정역학 쌍대식 $\tau = J^\top(\theta)\mathcal{F}$를 유도하고, 자코비안의 랭크 저하가 일으키는 **기구학적 특이점(Kinematic Singularity)**의 5가지 기하 조건과 특이점 근접도를 정량화하는 **조작성 타원체(Manipulability Ellipsoid)** 및 **힘 타원체(Force Ellipsoid)**의 역수 쌍대성을 완전히 분석한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 880 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 5 자코비안, 정역학 쌍대성, 특이점 및 조작성 타원체 구조">
    <defs>
      <marker id="arrow-ch05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch05-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-ch05-rose" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#be123c"/>
      </marker>
    </defs>

    <!-- Joint Space -->
    <rect x="20" y="34" width="166" height="94" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="103" y="60" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">관절 공간 (Joint Space)</text>
    <text x="103" y="84" text-anchor="middle" font-size="12" fill="#2563eb">관절 속도: θ̇ ∈ Rⁿ</text>
    <text x="103" y="106" text-anchor="middle" font-size="12" fill="#be123c">관절 토크: τ ∈ Rⁿ</text>

    <!-- Center Jacobian Box -->
    <rect x="266" y="18" width="320" height="126" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="426" y="42" text-anchor="middle" font-size="13.5" font-weight="700" fill="#065f46">매니퓰레이터 자코비안 J(θ) ∈ R⁶ˣⁿ</text>
    <text x="426" y="66" text-anchor="middle" font-size="12" font-weight="600" fill="#047857">J_si = [Ad_(e^[S₁]θ₁···e^[Sᵢ₋₁]θᵢ₋₁)] Sᵢ</text>
    <text x="426" y="88" text-anchor="middle" font-size="12" font-weight="600" fill="#047857">J_bi = [Ad_(e^-[Bₙ]θₙ···e^-[Bᵢ₊₁]θᵢ₊₁)] Bᵢ</text>
    <rect x="308" y="102" width="236" height="28" rx="6" fill="#ffffff" stroke="#059669" stroke-width="1.3"/>
    <text x="426" y="120" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">J_s(θ) = [Ad_(T_sb(θ))] J_b(θ)</text>

    <!-- Task Space -->
    <rect x="670" y="34" width="190" height="94" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="765" y="60" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">작업 공간 (Task Space)</text>
    <text x="765" y="84" text-anchor="middle" font-size="12" fill="#2563eb">말단 트위스트: V ∈ R⁶</text>
    <text x="765" y="106" text-anchor="middle" font-size="12" fill="#be123c">말단 렌치: F ∈ R⁶</text>

    <!-- Forward Velocity Arrow -->
    <path d="M 186 64 L 262 64" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-ch05-blue)"/>
    <path d="M 586 64 L 666 64" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-ch05-blue)"/>
    <text x="224" y="55" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">V = J θ̇</text>
    <text x="626" y="55" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">속도 사상</text>

    <!-- Backward Statics Arrow -->
    <path d="M 670 104 L 590 104" fill="none" stroke="#be123c" stroke-width="2" marker-end="url(#arrow-ch05-rose)"/>
    <path d="M 266 104 L 190 104" fill="none" stroke="#be123c" stroke-width="2" marker-end="url(#arrow-ch05-rose)"/>
    <text x="628" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#be123c">τ = Jᵀ F</text>
    <text x="224" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#be123c">가상 일률 τᵀθ̇ = FᵀV</text>

    <!-- Bottom Analysis Cards -->
    <rect x="28" y="184" width="256" height="96" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="156" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#9a3412">특이점 분석 (Singularity)</text>
    <text x="156" y="230" text-anchor="middle" font-size="11.5" fill="#7c2d12">rank J(θ) &lt; min(6, n)</text>
    <text x="156" y="249" text-anchor="middle" font-size="11" fill="#7c2d12">• 이동 자유도 상실 (유한 속도 → ∞ 관절속도)</text>
    <text x="156" y="267" text-anchor="middle" font-size="11" fill="#7c2d12">• Null(Jᵀ) 방향 무한 외력 지지 (τ = 0)</text>

    <rect x="312" y="184" width="260" height="96" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="442" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">속도 조작성 타원체 (Velocity)</text>
    <text x="442" y="230" text-anchor="middle" font-size="11.5" fill="#1d4ed8">‖θ̇‖ = 1  ⇒  vᵀ(JJᵀ)⁻¹v = 1</text>
    <text x="442" y="249" text-anchor="middle" font-size="11" fill="#1e40af">• 주축 방향: A = JJᵀ의 고유벡터 vᵢ</text>
    <text x="442" y="267" text-anchor="middle" font-size="11" fill="#1e40af">• 반축 길이: √λᵢ, 부피 ∝ μ₃ = √det(JJᵀ)</text>

    <rect x="600" y="184" width="256" height="96" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="1.8"/>
    <text x="728" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#831843">힘 타원체 (Force Ellipsoid)</text>
    <text x="728" y="230" text-anchor="middle" font-size="11.5" fill="#9d174d">‖τ‖ = 1  ⇒  fᵀ(JJᵀ)f = 1</text>
    <text x="728" y="249" text-anchor="middle" font-size="11" fill="#831843">• 주축 방향 동일 (B = A⁻¹ 고유벡터)</text>
    <text x="728" y="267" text-anchor="middle" font-size="11" fill="#831843">• 반축 길이 1/√λᵢ (V_A · V_B = const)</text>

    <!-- Downward links -->
    <path d="M 340 144 L 156 180" fill="none" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch05)"/>
    <path d="M 426 144 L 442 180" fill="none" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch05)"/>
    <path d="M 512 144 L 728 180" fill="none" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-ch05)"/>
  </svg>
  <p class="diagram-caption">그림 1. 매니퓰레이터 자코비안 $J(\theta)$를 중심으로 한 속도 기구학, 정역학 쌍대성, 특이점 및 속도·힘 조작성 타원체의 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

순기구학 $x = f(\theta)$가 비선형 함수일지라도, 임의의 현재 자세 $\theta$ 근방에서 연쇄 법칙(Chain Rule)으로 시간 미분하면 관절 속도 $\dot{\theta}$와 말단 속도 $\dot{x}$ 사이에는 **선형 관계** $\dot{x} = J(\theta)\dot{\theta}$가 성립한다. 그러나 3차원 강체의 자세는 유클리드 공간 $\mathbb{R}^6$이 아닌 리 군 $SE(3)$ 위에 놓여 있으므로, 오일러 각 같은 최소 좌표를 단순히 미분하면 표현 특이점(Representation Singularity)이 끼어든다. 따라서 3장에서 정의한 **공간 트위스트 $\mathcal{V}_s$**와 **바디 트위스트 $\mathcal{V}_b$**를 출력으로 삼는 **기하학적 자코비안(Geometric Jacobian)** $J_s(\theta), J_b(\theta)$가 로봇 기구학·동역학·힘 제어의 중심 도구가 된다.

### 주요 기호 및 공간 정의 요약

| 기호 | 공간 / 차원 | 물리적 의미 및 정의 |
| :--- | :--- | :--- |
| $\dot{\theta}$ | $\mathbb{R}^n$ | 관절 속도 벡터 (회전: $\text{rad/s}$, 직동: $\text{m/s}$) |
| $\mathcal{V}_s = (\omega_s, v_s)^\top$ | $\mathbb{R}^6$ | 공간 트위스트, $[\mathcal{V}_s] = \dot{T}_{sb} T_{sb}^{-1} \in \mathfrak{se}(3)$ |
| $\mathcal{V}_b = (\omega_b, v_b)^\top$ | $\mathbb{R}^6$ | 바디 트위스트, $[\mathcal{V}_b] = T_{sb}^{-1} \dot{T}_{sb} \in \mathfrak{se}(3)$ |
| $J_s(\theta), J_b(\theta)$ | $\mathbb{R}^{6 \times n}$ | 공간 자코비안($\mathcal{V}_s = J_s\dot{\theta}$) 및 바디 자코비안($\mathcal{V}_b = J_b\dot{\theta}$) |
| $J_a(\theta)$ | $\mathbb{R}^{m \times n}$ | 최소 좌표 $q \in \mathbb{R}^m$의 시간 미분 $\dot{q} = J_a(\theta)\dot{\theta}$에 대응하는 해석적 자코비안 |
| $\tau$ | $\mathbb{R}^n$ | 관절 구동기 토크(회전: $\text{N}\cdot\text{m}$) 및 추력(직동: $\text{N}$) 벡터 |
| $\mathcal{F}_s, \mathcal{F}_b$ | $\mathbb{R}^6$ | 말단 장치가 환경에 가하는 공간/바디 렌치 $(m, f)^\top$ |
| $A = J J^\top, \; B = (J J^\top)^{-1}$ | $\mathbb{R}^{m \times m}$ | 속도 조작성 타원체 행렬($A$)과 힘 타원체 행렬($B = A^{-1}$) |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 공간 자코비안 $J_s(\theta)$의 PoE 기반 단계별 유도

공간형 PoE 순기구학 공식에서 출발하자.

$$T(\theta(t)) = e^{[\mathcal{S}_1]\theta_1(t)} e^{[\mathcal{S}_2]\theta_2(t)} \cdots e^{[\mathcal{S}_n]\theta_n(t)} M$$

**Step 1: 시간 미분 $\dot{T}$ 계산 (곱의 미분법 + 행렬 지수 미분)**

상수 행렬 $[\mathcal{S}_i]$와 스칼라 함수 $\theta_i(t)$에 대해 행렬 지수의 미분은 $\frac{d}{dt}\left(e^{[\mathcal{S}_i]\theta_i}\right) = [\mathcal{S}_i]\dot{\theta}_i e^{[\mathcal{S}_i]\theta_i} = e^{[\mathcal{S}_i]\theta_i}[\mathcal{S}_i]\dot{\theta}_i$로 교환 가능하다. 공간 트위스트 $[\mathcal{V}_s] = \dot{T}T^{-1}$에서 오른쪽 항들이 깔끔하게 상쇄되도록 $[\mathcal{S}_i]$를 $e^{[\mathcal{S}_i]\theta_i}$의 **왼쪽**에 뽑아내어 전개한다.

$$\dot{T} = [\mathcal{S}_1]\dot{\theta}_1 e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_n]\theta_n} M + e^{[\mathcal{S}_1]\theta_1}[\mathcal{S}_2]\dot{\theta}_2 e^{[\mathcal{S}_2]\theta_2}\cdots e^{[\mathcal{S}_n]\theta_n} M + \cdots + e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}}[\mathcal{S}_n]\dot{\theta}_n e^{[\mathcal{S}_n]\theta_n} M$$

**Step 2: 역행렬 $T^{-1}$ 계산**

행렬 곱의 역행렬 규칙 $(AB)^{-1} = B^{-1}A^{-1}$과 $(e^{[\mathcal{S}_i]\theta_i})^{-1} = e^{-[\mathcal{S}_i]\theta_i}$에 의해 다음과 같다.

$$T^{-1} = M^{-1} e^{-[\mathcal{S}_n]\theta_n} \cdots e^{-[\mathcal{S}_2]\theta_2} e^{-[\mathcal{S}_1]\theta_1}$$

**Step 3: $[\mathcal{V}_s] = \dot{T} T^{-1}$의 항별(Term-by-term) 상쇄**

$\dot{T}$의 $i$번째 항 오른쪽에 $T^{-1}$을 곱하면, $e^{[\mathcal{S}_i]\theta_i}\cdots e^{[\mathcal{S}_n]\theta_n} M$이 $T^{-1}$의 앞부분 $M^{-1}e^{-[\mathcal{S}_n]\theta_n}\cdots e^{-[\mathcal{S}_i]\theta_i}$과 정확히 상쇄되고, 앞쪽 $1, \dots, i-1$번 관절 변환만 양쪽에서 $[\mathcal{S}_i]$를 감싸는 **닮음 변환(Conjugation)** 형태로 남는다!

$$[\mathcal{V}_s] = \dot{T}T^{-1} = [\mathcal{S}_1]\dot{\theta}_1 + e^{[\mathcal{S}_1]\theta_1}[\mathcal{S}_2]e^{-[\mathcal{S}_1]\theta_1}\dot{\theta}_2 + \cdots + \left(e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}}\right)[\mathcal{S}_n]\left(e^{-[\mathcal{S}_{n-1}]\theta_{n-1}}\cdots e^{-[\mathcal{S}_1]\theta_1}\right)\dot{\theta}_n$$

**Step 4: 벡터 형태 전환 및 수반 표현(Adjoint) 적용**

임의의 $T \in SE(3)$에 대해 $T[\mathcal{S}]T^{-1} \iff [\text{Ad}_T]\mathcal{S}$이므로 위 행렬식을 6차원 트위스트 벡터식으로 쓰면 다음과 같다.

$$\mathcal{V}_s = \underbrace{\mathcal{S}_1}_{J_{s1}}\dot{\theta}_1 + \underbrace{[\text{Ad}_{e^{[\mathcal{S}_1]\theta_1}}]\mathcal{S}_2}_{J_{s2}(\theta)}\dot{\theta}_2 + \cdots + \underbrace{[\text{Ad}_{e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}}}]\mathcal{S}_n}_{J_{sn}(\theta)}\dot{\theta}_n = J_s(\theta)\dot{\theta}$$

따라서 **공간 자코비안 $J_s(\theta) \in \mathbb{R}^{6 \times n}$의 $i$번째 열**은 다음과 같이 주어진다.

$$J_{s1} = \mathcal{S}_1, \qquad J_{si}(\theta) = \left[\text{Ad}_{e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{i-1}]\theta_{i-1}}}\right] \mathcal{S}_i \quad (i = 2, \dots, n)$$

- **기하학적 의미 (미분 없는 직접 구성법)**:
  - 영점 자세에서 관절 $i$의 축은 $\mathcal{S}_i$였다. 관절 $1, \dots, i-1$이 $\theta_1, \dots, \theta_{i-1}$만큼 움직이면 관절 $i$의 물리적 축이 강체 변환 $T_{i-1} = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{i-1}]\theta_{i-1}}$에 의해 공간상 새 위치로 이동하며, 원위 관절 $\theta_i, \dots, \theta_n$은 관절 $i$ 축의 위치에 아무 영향을 주지 않는다.
  - 따라서 **$J_{si}(\theta)$는 임의의 현재 자세 $\theta$에서 관절 $i$가 갖는 공간 스크류 축(고정 좌표계 `{s}` 표현)** 그 자체이다! 즉, 회전 관절이라면 현재 자세에서 축 방향 $\omega_{si}(\theta)$와 축 위 임의 점 $q_i(\theta)$만 기하학적으로 찾아 $J_{si}(\theta) = (\omega_{si}(\theta), -\omega_{si}(\theta)\times q_i(\theta))^\top$로 바로 써 내려갈 수 있다.
  - **특수 경우 검증 ($\theta = 0$)**: 모든 $e^{[\mathcal{S}_k]\cdot 0} = I_4$이므로 $[\text{Ad}_{I_4}] = I_6$이 되어 $J_s(0) = \begin{bmatrix} \mathcal{S}_1 & \mathcal{S}_2 & \cdots & \mathcal{S}_n \end{bmatrix}$가 된다.

### 4.2 바디 자코비안 $J_b(\theta)$의 유도 및 $J_s(\theta)$와의 Adjoint 관계

바디형 PoE 순기구학 공식에서 출발한다.

$$T(\theta(t)) = M e^{[\mathcal{B}_1]\theta_1(t)} e^{[\mathcal{B}_2]\theta_2(t)} \cdots e^{[\mathcal{B}_n]\theta_n(t)}$$

**Step 1: $\dot{T}$와 $T^{-1}$ 전개**

이번에는 $[\mathcal{V}_b] = T^{-1}\dot{T}$에서 왼쪽 항들이 상쇄되도록 $[\mathcal{B}_i]$를 $e^{[\mathcal{B}_i]\theta_i}$의 **오른쪽**에 뽑아낸다.

$$\dot{T} = M e^{[\mathcal{B}_1]\theta_1}\cdots e^{[\mathcal{B}_n]\theta_n}[\mathcal{B}_n]\dot{\theta}_n + M e^{[\mathcal{B}_1]\theta_1}\cdots e^{[\mathcal{B}_{n-1}]\theta_{n-1}}[\mathcal{B}_{n-1}]e^{[\mathcal{B}_n]\theta_n}\dot{\theta}_{n-1} + \cdots + M e^{[\mathcal{B}_1]\theta_1}[\mathcal{B}_1]e^{[\mathcal{B}_2]\theta_2}\cdots e^{[\mathcal{B}_n]\theta_n}\dot{\theta}_1$$

$$T^{-1} = e^{-[\mathcal{B}_n]\theta_n}\cdots e^{-[\mathcal{B}_1]\theta_1} M^{-1}$$

**Step 2: $[\mathcal{V}_b] = T^{-1}\dot{T}$ 항별 상쇄**

$T^{-1}$을 $\dot{T}$의 왼쪽에 곱하면 $M^{-1}$과 $M$을 비롯해 $1, \dots, i$번 관절 지수들이 모두 상쇄되고, 원위 관절 $i+1, \dots, n$의 역변환만 남는다.

$$[\mathcal{V}_b] = [\mathcal{B}_n]\dot{\theta}_n + e^{-[\mathcal{B}_n]\theta_n}[\mathcal{B}_{n-1}]e^{[\mathcal{B}_n]\theta_n}\dot{\theta}_{n-1} + \cdots + \left(e^{-[\mathcal{B}_n]\theta_n}\cdots e^{-[\mathcal{B}_2]\theta_2}\right)[\mathcal{B}_1]\left(e^{[\mathcal{B}_2]\theta_2}\cdots e^{[\mathcal{B}_n]\theta_n}\right)\dot{\theta}_1$$

벡터 형태로 정리하면 **바디 자코비안 $J_b(\theta) \in \mathbb{R}^{6 \times n}$**과 그 $i$번째 열을 얻는다.

$$\mathcal{V}_b = J_b(\theta)\dot{\theta}, \qquad J_{bn} = \mathcal{B}_n, \qquad J_{bi}(\theta) = \left[\text{Ad}_{e^{-[\mathcal{B}_n]\theta_n}\cdots e^{-[\mathcal{B}_{i+1}]\theta_{i+1}}}\right] \mathcal{B}_i \quad (i = 1, \dots, n-1)$$

- **기하학적 의미**: $J_{bi}(\theta)$는 **현재 자세 $\theta$에서 관절 $i$의 스크류 축을 말단 좌표계 `{b}`로 표현한 벡터**다. 관절 $1, \dots, i$는 관절 $i$ 축과 `{b}`를 함께 강체로 움직이므로 `{b}` 기준 축 표현에 영향을 주지 않고, 오직 원위 관절 $i+1, \dots, n$만이 `{b}`를 관절 $i$ 축으로부터 상대적으로 이동시킨다.

**Step 3: $J_s(\theta)$와 $J_b(\theta)$의 변환 공식 및 랭크 불변성 증명**

동일한 말단 운동에 대해 $\mathcal{V}_s = [\text{Ad}_{T_{sb}(\theta)}]\mathcal{V}_b$가 성립하고 $\mathcal{V}_s = J_s(\theta)\dot{\theta}$, $\mathcal{V}_b = J_b(\theta)\dot{\theta}$이므로, 모든 $\dot{\theta} \in \mathbb{R}^n$에 대해 다음이 성립한다.

$$J_s(\theta)\dot{\theta} = [\text{Ad}_{T_{sb}(\theta)}] J_b(\theta)\dot{\theta} \quad \forall \dot{\theta} \in \mathbb{R}^n$$

따라서 두 자코비안은 수반 행렬을 통해 정확히 상호 변환된다.

$$J_s(\theta) = [\text{Ad}_{T_{sb}(\theta)}] J_b(\theta), \qquad J_b(\theta) = [\text{Ad}_{T_{bs}(\theta)}] J_s(\theta)$$

또한 $[\text{Ad}_{T_{sb}}] = \begin{bmatrix} R_{sb} & 0 \\ [p_{sb}]R_{sb} & R_{sb} \end{bmatrix}$에서 $R_{sb} \in SO(3)$가 항상 가역($\det R_{sb} = 1$)이므로 $\begin{bmatrix} R_{sb} & 0 \\ [p_{sb}]R_{sb} & R_{sb} \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = 0 \implies R_{sb}x = 0 \implies x = 0 \implies R_{sb}y = 0 \implies y = 0$이 되어 $[\text{Ad}_{T_{sb}}]$는 **항상 정칙(Invertible, Rank 6)**이다. 정칙 행렬을 곱해도 행렬의 랭크는 변하지 않으므로 다음 불변성이 증명된다.

$$\operatorname{rank} J_s(\theta) = \operatorname{rank} J_b(\theta)$$

나아가 `{s}`를 상수 $P \in SE(3)$로 옮기면 $T' = PT \implies (T')^{-1}\dot{T}' = T^{-1}P^{-1}P\dot{T} = T^{-1}\dot{T} \implies J_b' = J_b$이고, `{b}`를 상수 $Q \in SE(3)$로 옮기면 $T' = TQ \implies \dot{T}'(T')^{-1} = \dot{T}QQ^{-1}T^{-1} = \dot{T}T^{-1} \implies J_s' = J_s$이다. 따라서 **자코비안의 랭크와 특이점은 `{s}`와 `{b}`의 선택에 완전히 무관한 로봇의 고유 기하 성질**이다.

### 4.3 기하학적 자코비안 vs 해석적 자코비안 ($J_a(\theta)$)과 표현 특이점

작업 공간을 $SE(3)$ 대신 6개의 **최소 좌표(Minimal Coordinates)** $q = (r, x)^\top \in \mathbb{R}^6$ (예: 말단 원점 위치 $x \in \mathbb{R}^3$ + 회전의 지수좌표 $r = \hat{\omega}\phi$ 또는 오일러 각 $\phi = (\alpha, \beta, \gamma)^\top$)로 표현할 때, 좌표 미분 $\dot{q}$와 $\dot{\theta}$를 연결하는 행렬을 **해석적 자코비안(Analytic Jacobian)** $J_a(\theta)$라 한다.

$$\dot{q} = J_a(\theta)\dot{\theta}$$

바디 자코비안을 각속도/선속도 블록 $J_b(\theta) = \begin{bmatrix} J_\omega(\theta) \\ J_v(\theta) \end{bmatrix}$로 나누면, 말단 원점의 고정 좌표계 속도 $\dot{x} = R_{sb}(\theta) v_b$이고, 회전 지수좌표 $r \in \mathbb{R}^3$의 미분 $\dot{r}$은 바디 각속도와 $\omega_b = A(r)\dot{r}$ 관계를 갖는다(여기서 $A(r) = I - \frac{1-\cos\Vert r\Vert}{\Vert r\Vert^2}[r] + \frac{\Vert r\Vert - \sin\Vert r\Vert}{\Vert r\Vert^3}[r]^2$). 따라서 두 자코비안의 관계는 다음과 같다.

$$J_a(\theta) = \begin{bmatrix} A^{-1}(r) & 0 \\ 0 & R_{sb}(\theta) \end{bmatrix} J_b(\theta)$$

- **표현 특이점(Representation Singularity)의 함정**: 오일러 각(예: ZYX 롤-피치-요)을 쓰면 $\omega_b = E(\phi)\dot{\phi}$에서 피치 각 $\beta = \pm \pi/2$(짐벌 락)일 때 $E(\phi)$ 자체가 비가역이 되어 $J_a(\theta)$가 발산하거나 랭크를 잃는다. 지수좌표에서도 $\Vert r\Vert = 2\pi k$ ($k \neq 0$)에서 $A(r)$이 특이해진다. 이 현상은 로봇 기구가 실제로 움직이지 못하는 물리적 특이점이 아니라 **좌표계 선택이 만들어낸 인위적 특이점**이다. 반면 기하학적 자코비안 $J_s, J_b$는 전역적으로 표현 특이점이 전혀 없다.

### 4.4 개방 연쇄 정역학 쌍대성 ($\tau = J^\top(\theta)\mathcal{F}$)의 유도

마찰이 없고 정적 평형 상태(Static Equilibrium, 즉 로봇 가속 및 운동에너지 변화율이 0인 극한 $\dot{\theta} \to 0$)에 있는 개방 연쇄 로봇을 고려하자. 말단 장치가 환경에 가하는 렌치를 $\mathcal{F}$라 하면(환경이 말단에 가하는 외력은 $-\mathcal{F}$), **가상 일률 보존 법칙(Conservation of Virtual Power)**에 의해 관절 구동기가 공급하는 일률은 말단 장치가 외부에 하는 일률과 정확히 같아야 한다.

$$\text{Power at joints} = \text{Power at end-effector} \implies \tau^\top \dot{\theta} = \mathcal{F}_b^\top \mathcal{V}_b$$

여기에 속도 기구학 관계 $\mathcal{V}_b = J_b(\theta)\dot{\theta}$를 대입하고 정리한다.

$$\tau^\top \dot{\theta} = \mathcal{F}_b^\top J_b(\theta) \dot{\theta} \implies \left( \tau^\top - \mathcal{F}_b^\top J_b(\theta) \right) \dot{\theta} = 0$$

이 식은 임의의 가상 관절 속도 $\dot{\theta} \in \mathbb{R}^n$에 대해 항등적으로 성립해야 하므로, 괄호 안의 벡터가 반드시 영벡터여야 한다. 양변을 전치하면 **정역학 쌍대 방정식(Statics Duality)**을 얻는다.

$$\tau = J_b^\top(\theta)\mathcal{F}_b = J_s^\top(\theta)\mathcal{F}_s \quad \Longleftrightarrow \quad \tau = J^\top(\theta)\mathcal{F}$$

- **좌표계 일관성 확인**: $\mathcal{F}_s = [\text{Ad}_{T_{bs}}]^\top \mathcal{F}_b$와 $J_s = [\text{Ad}_{T_{sb}}] J_b$를 대입하면 $J_s^\top \mathcal{F}_s = J_b^\top [\text{Ad}_{T_{sb}}]^\top [\text{Ad}_{T_{bs}}]^\top \mathcal{F}_b = J_b^\top ([\text{Ad}_{T_{bs}}][\text{Ad}_{T_{sb}}])^\top \mathcal{F}_b = J_b^\top \mathcal{F}_b$가 되어 공간/바디 어느 쪽에서 계산해도 관절 토크 $\tau$는 정확히 동일하다.
- **영공간 $\operatorname{Null}(J^\top(\theta))$의 물리적 의미 (부족구동 및 문손잡이 비유)**:
  - $n < 6$이거나 특이 자세인 경우 $J^\top(\theta) \in \mathbb{R}^{n \times 6}$은 자명하지 않은 영공간 $\operatorname{Null}(J^\top(\theta)) = \{\mathcal{F} \in \mathbb{R}^6 \mid J^\top(\theta)\mathcal{F} = 0\}$을 갖는다.
  - 이 방향의 렌치 $\mathcal{F} \in \operatorname{Null}(J^\top)$은 로봇이 **능동적으로 생성할 수는 없지만**, 반대로 외부에서 아무리 큰 외력이 가해져도 **관절 토크 $\tau = 0$으로 구조적 강성만으로 무한히 지지(Resist)**할 수 있다.
  - 예컨대 1자유도 회전 경첩 문($n=1$)의 손잡이는 원호 접선 방향 힘만 모터로 낼 수 있지만, 경첩 쪽으로 당기거나 위아래로 누르는 나머지 5차원 직교 렌치 공간의 힘은 모터 토크 없이도 경첩 구조가 그대로 버틴다.
  - 반대로 **여유 자유도 로봇($n > 6$)**은 말단이 콘크리트에 고정되어도 $J(\theta)$의 영공간($\operatorname{Null}(J)$)을 따라 내부 링크가 움직일 수 있으므로 정역학만으로는 평형이 유일하지 않으며 동역학(Ch. 8)이 필요하다.

### 4.5 기구학적 특이점(Singularity) 분석 — 6R 개방 연쇄의 5대 기하 조건

자코비안 $J(\theta) \in \mathbb{R}^{6 \times n}$이 최대 랭크($\min(6, n)$)보다 작은 랭크를 갖는 자세 $\theta$를 **기구학적 특이점(Kinematic Singularity)**이라 한다. 이때 $J(\theta)$의 열공간(Column Space) 차원이 줄어들어 말단이 특정 방향의 순간 트위스트를 생성하지 못한다. 6-DoF 공간 개방 연쇄($n = 6$)에서 자주 발생하는 대표 특이점은 $J_s(\theta)$의 열들의 선형 종속성을 통해 기하학적으로 즉시 판별된다.

| 특이점 유형 | 기하학적 조건 | $J_s(\theta)$ 열들의 선형 종속성 증명 | 대표 물리적 사례 |
| :--- | :--- | :--- | :--- |
| **Case I** | **2개의 회전축이 동일 직선상(Collinear)** | $\omega_{s1} = \pm \omega_{s2}$이고 $\omega_{s1}\times(q_1-q_2)=0 \implies J_{s1} = \pm J_{s2}$ (두 열이 완전히 동일) | 구형 손목(Wrist)의 가운데 관절 $\theta_5 = 0$일 때 $\hat{\omega}_4, \hat{\omega}_6$ 일치 (**손목 특이점**) |
| **Case II** | **3개의 회전축이 평행하고 동일 평면상(Coplanar & Parallel)** | 모두 $\omega_{s1}$ 방향이고 $q_1, q_2, q_3$가 한 직선(예: $\hat{x}_s$축) 위 $\implies$ $v_{si}$가 모두 같은 방향 벡터의 스칼라배 $\implies$ 3열이 2차원 부분공간에 갇힘 | 팔꿈치가 완전히 펴지거나 접힌 자세 (**팔꿈치 특이점**, 작업공간 경계) |
| **Case III** | **4개의 회전축이 한 점에서 교차(Intersecting at a Point)** | 교점을 원점으로 잡으면 $q_1=\cdots=q_4=0 \implies v_{s1}=\cdots=v_{s4}=0$; 상단 3행 $\omega_{s1},\dots,\omega_{s4} \in \mathbb{R}^3$에서 4벡터는 필연적 선형 종속 | 엘보형 팔의 구형 손목 중심이 베이스 회전축 바로 위에 위치 (**어깨 특이점**) |
| **Case IV** | **4개의 회전축이 동일 평면상(Coplanar)** | 해당 평면을 $x$-$y$ 평면으로 잡으면 $\omega_{si}=(\omega_{six},\omega_{siy},0)^\top$, $v_{si}=(0,0,v_{siz})^\top$ $\implies$ 6행 중 0이 아닌 성분이 3개뿐이므로 4열이 선형 종속 | 평면 내 4개 회전축 정렬 자세 |
| **Case V** | **6개의 회전축이 모두 한 직선과 교차(Intersecting a Common Line)** | 공통 직선을 $\hat{z}_s$축으로 잡으면 $q_i=(0,0,q_{iz})^\top \implies v_{siz} = (-\omega_{si}\times q_i)_z = 0$ (6번째 행 전체가 0 $\implies \operatorname{rank} \le 5$) | 6개 관절축이 모두 중심선을 통과할 때 중심선 방향 순수 병진 불가 |

- **특이점의 이중 물리적 의미 (속도 vs 힘의 극단적 쌍대성)**:
  - **속도 측면 (위험)**: 특이점 근처에서 소실되는 방향(최소 특이값 $\sigma_{\min} \to 0$)으로 유한한 말단 속도 $\mathcal{V}$를 내려고 하면 $\dot{\theta} = J^{-1}\mathcal{V} \sim \frac{1}{\sigma_{\min}} \to \infty$가 되어 관절 속도가 폭발한다.
  - **힘 측면 (기계적 이득)**: 반대로 정역학 기본 정리 $\operatorname{Im}(J)^\perp = \operatorname{Null}(J^\top)$에 의해, 소실된 이동 방향은 정확히 $\operatorname{Null}(J^\top)$에 속하므로 **매우 작은 관절 토크만으로 그 방향의 거대한 정적 외력을 지탱**할 수 있다(인간이 무거운 짐을 들 때 팔꿈치를 쭉 펴는 이유).

### 4.6 조작성 타원체(Manipulability Ellipsoid)와 힘 타원체(Force Ellipsoid)

특이점은 "특이하다 / 아니다"의 이진 판별만 제공한다. 실제로 제어기와 경로 계획기에서는 **"현재 자세가 특이점에 얼마나 가까운가, 그리고 어느 방향으로 움직이기 쉽고 어려운가"**를 연속적으로 측정할 필요가 있다.

#### 1) 속도 조작성 타원체 유도

작업 공간 차원 $m \le n$이고 $J(\theta) \in \mathbb{R}^{m \times n}$이 최대 랭크($\operatorname{rank} J = m$)라 하자. 관절 속도 공간에서 단위 초구(Unit Sphere) $\Vert \dot{\theta} \Vert^2 = \dot{\theta}^\top \dot{\theta} = 1$을 자코비안 사상 $\dot{q} = J\dot{\theta}$로 통과시킨 상(Image)을 구한다.

정방 가역 행렬($m=n$)일 때 $\dot{\theta} = J^{-1}\dot{q}$를 대입하면(일반적인 $m < n$인 경우 최소 노름 해 $\dot{\theta} = J^\top(JJ^\top)^{-1}\dot{q}$를 대입해도 정확히 동일하다!):

$$1 = \dot{\theta}^\top \dot{\theta} = \left( J^\top (J J^\top)^{-1} \dot{q} \right)^\top \left( J^\top (J J^\top)^{-1} \dot{q} \right) = \dot{q}^\top (J J^\top)^{-1} (J J^\top) (J J^\top)^{-1} \dot{q} = \dot{q}^\top (J J^\top)^{-1} \dot{q}$$

여기서 $A = J(\theta) J^\top(\theta) \in \mathbb{R}^{m \times m}$은 대칭 양정치(Symmetric Positive Definite, SPD) 행렬이며, $\dot{q}^\top A^{-1} \dot{q} = 1$은 $\mathbb{R}^m$ 공간의 **타원체(Ellipsoid)** 방정식이다.
- $A = J J^\top$의 고유값과 정규직교 고유벡터를 각각 $\lambda_i > 0$, $v_i$ ($i=1,\dots,m$)라 하면(특이값 분해 $J = U\Sigma V^\top$에서 $\lambda_i = \sigma_i^2$, $v_i = u_i$):
  - **타원체 주축 방향**: 고유벡터 $v_i$
  - **주축 반길이(Semi-axis Length)**: $\sqrt{\lambda_i} = \sigma_i$
- **각속도·선속도 타원체 분리 원칙**: 기하학적 자코비안 $J_b = \begin{bmatrix} J_\omega \\ J_v \end{bmatrix}$에서 상단 3행($\text{rad/s}$)과 하단 3행($\text{m/s}$)은 물리 단위가 다르므로, $6 \times 6$ 행렬 $J J^\top$의 고유값을 그대로 섞지 않고 $A_\omega = J_\omega J_\omega^\top$ (**각속도 조작성 타원체**)와 $A_v = J_v J_v^\top$ (**선속도 조작성 타원체**) 두 개의 3차원 타원체로 분리해 해석한다. 특히 선속도 타원체는 `{s}` 원점의 가상 속도가 아니라 실제 말단 원점의 속도를 반영하는 **바디 자코비안 $J_b$의 $J_v$**를 사용하는 것이 물리적으로 타당하다.

#### 2) 3가지 스칼라 조작성 지표 ($\mu_1, \mu_2, \mu_3$)

1. **등방성 지수 (Inverse Isotropy / Ratio of Semi-Axes)**:

$$\mu_1(A) = \frac{\sqrt{\lambda_{\max}(A)}}{\sqrt{\lambda_{\min}(A)}} = \sqrt{\frac{\lambda_{\max}(A)}{\lambda_{\min}(A)}} = \frac{\sigma_{\max}(J)}{\sigma_{\min}(J)} \ge 1$$

   $\mu_1 = 1$이면 타원체가 완전한 구(Isotropic)로서 모든 방향으로 동일한 민첩성을 가지며, 특이점에 접근할수록 $\mu_1 \to \infty$로 발산한다.

2. **조건수 (Condition Number of $A = JJ^\top$)**:

$$\mu_2(A) = \frac{\lambda_{\max}(A)}{\lambda_{\min}(A)} = \mu_1(A)^2 \ge 1$$

   수치 선형대수에서 역변환의 오차 민감도를 나타내며 역시 $1$에 가까울수록 이상적이다.

3. **요시카와 조작성 지수 (Yoshikawa Manipulability Measure, 부피 비례)**:

$$\mu_3(A) = \sqrt{\lambda_1 \lambda_2 \cdots \lambda_m} = \sqrt{\det(A)} = \sqrt{\det(J J^\top)} = \sigma_1 \sigma_2 \cdots \sigma_m$$

   타원체 부피에 비례하며, $\mu_1, \mu_2$와 반대로 **값이 클수록 좋고** 특이점에서는 정확히 $\mu_3 = 0$이 된다($m=n$일 때 $\mu_3 = \lvert \det J \rvert$).

#### 3) 힘 타원체(Force Ellipsoid) 유도 및 역수 쌍대성

이번에는 관절 토크의 단위 초구 $\Vert \tau \Vert^2 = \tau^\top \tau = 1$이 정역학식 $\tau = J^\top f$를 통해 만들 수 있는 말단 힘 $f \in \mathbb{R}^m$의 집합을 구한다.

$$1 = \tau^\top \tau = (J^\top f)^\top (J^\top f) = f^\top (J J^\top) f = f^\top B^{-1} f, \qquad B = (J J^\top)^{-1} = A^{-1}$$

여기서 $B = A^{-1}$의 고유분해를 $A = \sum \lambda_i v_i v_i^\top$와 비교하면 다음과 같은 완벽한 기하학적 쌍대성이 도출된다.
- **동일한 주축 방향**: $A$와 $B = A^{-1}$의 고유벡터 $v_i$는 완전히 같다.
- **역수 관계의 반축 길이**: 속도 타원체의 반축 길이가 $\sqrt{\lambda_i}$인 방향에서 힘 타원체의 반축 길이는 정확히 그 역수인 $1/\sqrt{\lambda_i}$이다! 즉, **말단이 가장 빠르게 움직이기 쉬운 방향($\sqrt{\lambda_{\max}}$)은 단위 토크로 가장 작은 힘밖에 못 내는 방향($1/\sqrt{\lambda_{\max}}$)이며, 반대로 움직이기 가장 어려운 방향($\sqrt{\lambda_{\min}}$)은 가장 큰 정적 힘을 발휘할 수 있는 방향($1/\sqrt{\lambda_{\min}}$)**이다.
- **부피 곱 보존 법칙**: 속도 타원체 부피 $V_A \propto \sqrt{\lambda_1 \cdots \lambda_m}$와 힘 타원체 부피 $V_B \propto 1/\sqrt{\lambda_1 \cdots \lambda_m}$의 곱은 관절 자세 $\theta$에 무관하게 항상 일정하다.

$$V_A(\theta) \cdot V_B(\theta) = \text{const}$$

따라서 특이점에 가까워질수록 속도 타원체는 납작하게 찌그러져 $V_A \to 0$이 되는 동시에 힘 타원체는 소실된 운동 방향으로 끝없이 길어져 $V_B \to \infty$가 된다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. $J_{si}(\theta) = [\text{Ad}_{T_{i-1}}]\mathcal{S}_i$에서 왜 관절 $i$ 이후의 원위 관절 각도 $\theta_i, \theta_{i+1}, \dots, \theta_n$은 전혀 등장하지 않는가?**
> - *생각해볼 점*: $J_{si}(\theta)$의 정의식을 보면 $\theta_1, \dots, \theta_{i-1}$만 포함되고 심지어 자기 자신의 각도 $\theta_i$조차 포함되지 않는다. 반면 $J_{bi}(\theta)$에는 $\theta_{i+1}, \dots, \theta_n$만 포함되고 역시 자기 자신의 각도 $\theta_i$는 포함되지 않는다. 왜인가?
> - *핵심 힌트 및 해설*: 관절 $i$가 회전할 때 그 **회전축 자체는 자기 자신의 회전에 의해 이동하지 않기 때문**이다! 수학적으로도 $e^{[\mathcal{S}_i]\theta_i}[\mathcal{S}_i]e^{-[\mathcal{S}_i]\theta_i} = [\mathcal{S}_i]$ (즉 $[\text{Ad}_{e^{[\mathcal{S}_i]\theta_i}}]\mathcal{S}_i = \mathcal{S}_i$)가 항등적으로 성립한다. 공간 좌표계 `{s}`에서 관절 $i$의 축을 움직이는 것은 오직 베이스와 관절 $i$ 사이의 근위 관절($1 \dots i-1$)뿐이고, 말단 좌표계 `{b}`에서 관절 $i$의 축을 상대 이동시키는 것은 오직 관절 $i$와 말단 사이의 원위 관절($i+1 \dots n$)뿐이다.

> **고민 2. $J_s(\theta)$의 하단 3행($v_s$)을 이용해 선속도 조작성 타원체를 그리면 왜 물리적으로 오해를 부를 수 있는가?**
> - *생각해볼 점*: $J_s(\theta)$와 $J_b(\theta)$는 랭크가 같고 특이점도 동일하지만, $\mu_1, \mu_3$ 같은 조작성 지표와 선속도 타원체 모양은 $J_s$와 $J_b$에서 서로 다르게 나온다. 그 원인은 무엇인가?
> - *핵심 힌트 및 해설*: $[\text{Ad}_{T_{sb}}] = \begin{bmatrix} R_{sb} & 0 \\ [p_{sb}]R_{sb} & R_{sb} \end{bmatrix}$는 가역이지만 직교 행렬(Orthogonal Matrix)이 아니므로 특이값($\sigma_i$)을 보존하지 않는다! 물리적으로 공간 트위스트의 선속도 $v_s$는 말단 강체를 무한히 확장했을 때 **고정 좌표계 `{s}`의 원점을 지나가는 가상 점의 선속도**이므로 말단이 원점에서 멀어질수록 지렛대 항 $p_{sb} \times \omega_s$가 거대하게 섞인다. 반면 바디 트위스트의 $v_b$는 실제 **말단 좌표계 `{b}` 원점의 순수 선속도**(크기가 회전 $R_{sb}$에 불변)이므로, 말단의 병진 조작성은 반드시 $J_b$의 $J_v$로 계산해야 한다.

> **고민 3. 평면 2R 로봇($L_1 = L_2 = 1$)에서 특이점과 등방성 자세(Isotropic Configuration)를 직접 손으로 풀어보기**
> - *생각해볼 점*: 평면 2R 로봇의 위치 자코비안 $J(\theta) = \begin{bmatrix} -L_1 s_1 - L_2 s_{12} & -L_2 s_{12} \\ L_1 c_1 + L_2 c_{12} & L_2 c_{12} \end{bmatrix}$에서 $\det(J)$와 $A = JJ^\top$를 계산해 (a) 특이점 조건, (b) 조작성 부피 $\mu_3$가 최대가 되는 $\theta_2$, (c) 등방성($\mu_1 = 1$)이 달성되는 $\theta_2$가 존재하는지 확인해 보라.
> - *핵심 힌트 및 해설*: 직접 계산하면 $\det J = L_1 L_2 \sin\theta_2$이다. 따라서 (a) $\theta_2 = 0$ 또는 $\pi$일 때 특이점(팔이 완전히 펴지거나 접힘)이고, (b) 요시카와 조작성 $\mu_3 = \lvert \det J \rvert = L_1 L_2 \lvert \sin\theta_2 \rvert$는 $\theta_2 = \pm \pi/2$에서 최대다. 그러나 (c) $L_1 = L_2 = 1$일 때 $\theta_2 = \pi/2$에서도 $A = JJ^\top$의 두 고유값은 $\lambda_1 \neq \lambda_2$이므로 완전한 원($\mu_1 = 1$)이 되지 않는다! 실제로 $L_1 = L_2$에서는 $A = cI_2$를 만족하는 $\theta_2$가 존재하지 않으며, $L_1 = \sqrt{2} L_2$와 $\theta_2 = 3\pi/4$ 조건에서 비로소 완전 등방성($\mu_1 = 1$)이 달성된다(기구 설계 시 링크 길이 비율이 중요한 이유!).

> **고민 4. 정역학 공식 $\tau = J^\top(\theta)\mathcal{F}$에서 중력이 작용하거나 로봇이 가속 중일 때는 무엇이 달라지는가?**
> - *생각해볼 점*: 5장의 유도에서는 "정적 평형(Static Equilibrium)"과 "무중력/중력 보상 완료"를 가정했다. 실제 로봇 팔이 수직 평면에서 10 kg 물체를 들고 가속할 때 관절 토크는 어떤 항들이 추가되는가?
> - *핵심 힌트 및 해설*: 일률 보존의 완전한 식은 $\tau^\top \dot{\theta} = \frac{d}{dt}(K + P) + \mathcal{F}_{\text{tip}}^\top \mathcal{V}$이다(운동에너지 $K$, 위치에너지 $P$). 8장 라그랑지 동역학으로 전개하면 $\tau = M(\theta)\ddot{\theta} + C(\theta, \dot{\theta})\dot{\theta} + g(\theta) + J^\top(\theta)\mathcal{F}_{\text{tip}}$이 된다. 즉, 5장의 $\tau = J^\top\mathcal{F}$는 속도·가속도가 0이고 중력 보상 토크 $g(\theta)$를 분리했을 때의 **외력-토크 정적 매핑 항**이며, 임피던스 제어(Impedance Control)와 전신 제어(WBC)에서 말단 가상 스프링 힘 $f = K_p \Delta x$를 관절 토크 $\tau = J^\top K_p \Delta x$로 변환하는 핵심 수식이 된다.

> **고민 5. 중복 자유도($n > m$)일 때 속도 타원체 공식 $\dot{q}^\top (JJ^\top)^{-1}\dot{q} = 1$이 여전히 성립하는 이유는?**
> - *생각해볼 점*: $n > m$이면 $J$는 정방 행렬이 아니므로 $J^{-1}$이 존재하지 않는다. 그럼에도 왜 $\Vert \dot{\theta} \Vert \le 1$의 상(Image) 경계가 정확히 $\dot{q}^\top (JJ^\top)^{-1}\dot{q} = 1$로 주어지는가?
> - *핵심 힌트 및 해설*: 주어진 $\dot{q}$를 달성하는 무수한 관절 속도 $\dot{\theta} = J^\dagger \dot{q} + \dot{\theta}_{\text{null}}$ ($J^\dagger = J^\top(JJ^\top)^{-1}$) 중 피타고라스 정리에 의해 $\Vert \dot{\theta} \Vert^2 = \Vert J^\dagger \dot{q} \Vert^2 + \Vert \dot{\theta}_{\text{null}} \Vert^2 \ge \Vert J^\dagger \dot{q} \Vert^2$이다. 따라서 $\Vert \dot{\theta} \Vert \le 1$인 해가 존재할 필요충분조건은 최소 노름 해가 $\Vert J^\dagger \dot{q} \Vert^2 = \dot{q}^\top (JJ^\top)^{-1}\dot{q} \le 1$을 만족하는 것이며, 그 경계가 정확히 $\dot{q}^\top (JJ^\top)^{-1}\dot{q} = 1$이 된다!

## 6. 논문 및 후속 챕터와의 연결 포인트

- **Ch. 6 역기구학 (IK)**: 수치 역기구학의 Newton-Raphson 반복식은 본 장의 바디 자코비안 $J_b(\theta)$의 의사역행렬 $J_b^\dagger(\theta)$를 매 스텝 계산하며, 특이점 근방에서 $\sigma_{\min} \to 0$으로 해가 폭발하는 현상을 막기 위해 Damped Least Squares(Levenberg-Marquardt)가 도입된다.
- **Ch. 7 폐연쇄 기구학 & Ch. 8 동역학**: 스튜어트 플랫폼 같은 병렬 기구에서는 직렬 로봇의 특이점과 정반대인 **구동기 특이점(Actuator Singularity)**이 자코비안 쌍대성으로 분석되며, Ch. 8 동역학에서는 자코비안이 작업공간 관성 행렬 $\Lambda(\theta) = (J M^{-1} J^\top)^{-1}$과 외력 매핑 $J^\top \mathcal{F}$로 직결된다.
- **전신 제어(WBC) 및 임피던스/힘 제어 논문**: 사족보행·휴머노이드 로봇의 QP 기반 전신 제어(WBC)에서는 발 접촉 제약 $J_c \dot{q} = 0$과 지면 반력 매핑 $J_c^\top f_c$가 정역학 쌍대성의 직접적 응용이며, 양팔 협조 조작 논문에서는 요시카와 조작성 $\mu_3$나 조작성 타원체 추종(Manipulability Tracking)이 2차 최적화 목표로 널리 활용된다.

## 7. 핵심 정리 체크리스트

- [ ] 공간형 PoE에서 $\dot{T}T^{-1}$을 직접 전개하여 $J_{si}(\theta) = [\text{Ad}_{e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{i-1}]\theta_{i-1}}}]\mathcal{S}_i$를 유도하고 기하학적 의미를 설명할 수 있다.
- [ ] 바디형 PoE에서 $T^{-1}\dot{T}$로 $J_{bi}(\theta)$를 유도하고, $J_s(\theta) = [\text{Ad}_{T_{sb}(\theta)}] J_b(\theta)$와 특이점의 좌표계 불변성을 증명할 수 있다.
- [ ] 기하학적 자코비안($J_s, J_b$)과 해석적 자코비안($J_a$)의 차이 및 오일러 각 표현 특이점을 구분할 수 있다.
- [ ] 가상 일률 보존 $\tau^\top \dot{\theta} = \mathcal{F}^\top \mathcal{V}$로부터 $\tau = J^\top(\theta)\mathcal{F}$를 유도하고 $\operatorname{Null}(J^\top)$의 물리적 의미를 설명할 수 있다.
- [ ] 6R 로봇의 5가지 기하학적 특이점 조건과 속도/힘 조작성 타원체의 역수 쌍대성($A = JJ^\top$ vs $B = A^{-1}$, $V_A V_B = \text{const}$)을 수식으로 검증할 수 있다.
