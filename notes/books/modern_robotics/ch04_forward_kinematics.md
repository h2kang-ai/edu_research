---
id: "book-modern-robotics-ch04"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 4"
title: "Ch. 4 순기구학 (Forward Kinematics: PoE 공식 · URDF)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "planning"]
platform: ["general", "manipulator", "humanoid"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["FK", "PoE", "Screw Axis", "Matrix Exponential", "DH Parameters", "URDF", "SE(3)"]
summary: "개방 연쇄 로봇의 순기구학을 스크류 축과 행렬 지수의 곱(PoE 공식)으로 공간형·바디형 양쪽에서 엄밀히 유도하고, 고전 DH 파라미터와의 비교 및 ROS 표준 URDF 트리 표현까지 정립한다."
relations:
  - target: "book-modern-robotics-ch03"
    type: "builds_on"
    label: "지수좌표 → 순기구학"
---

## 1. 챕터 핵심 요약

> **순기구학(Forward Kinematics, FK)**은 개방 연쇄(Open-Chain) 로봇의 관절 변수 벡터 $\theta = (\theta_1, \dots, \theta_n)^\top \in \mathbb{R}^n$이 주어졌을 때, 고정 기준 좌표계 `{s}`에 대한 말단 장치(End-Effector) 좌표계 `{b}`의 위치와 자세 $T(\theta) \in SE(3)$를 계산하는 문제다. 본 장에서는 고전적인 **Denavit-Hartenberg(DH) 파라미터**처럼 링크마다 중간 좌표계를 까다롭게 할당하는 대신, 오직 `{s}`와 `{b}` 두 좌표계와 영점 자세(Home Configuration) $M$, 그리고 각 관절의 **스크류 축(Screw Axis)**만으로 순기구학을 완결하는 **지수곱 공식(Product of Exponentials, PoE)**을 **공간형(Space Form)**과 **바디형(Body Form)** 두 관점에서 엄밀히 유도한다. 나아가 두 공식의 대수적 동치성을 **수반 표현(Adjoint Representation)**으로 증명하고, 실제 다관절 로봇(3R, RRPRRR, UR5, WAM) 적용 예제와 현대 로보틱스 소프트웨어 표준인 **URDF(Unified Robot Description Format)** 트리 구조로 연결한다.

## 2. 대표 블록다이어그램 (Core Concept Map)

<div class="diagram-card">
  <svg viewBox="0 0 860 280" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 4 PoE 순기구학 공간형과 바디형 및 URDF 변환 구조">
    <defs>
      <marker id="arrow-ch04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
      <marker id="arrow-ch04-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e"/>
      </marker>
    </defs>

    <!-- Inputs -->
    <rect x="20" y="34" width="168" height="62" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="104" y="59" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">영점 자세 M ∈ SE(3)</text>
    <text x="104" y="79" text-anchor="middle" font-size="11.5" fill="#475569">θ = 0 에서의 {b} in {s}</text>

    <rect x="20" y="114" width="168" height="62" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="104" y="139" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">관절 변수 θ ∈ Rⁿ</text>
    <text x="104" y="159" text-anchor="middle" font-size="11.5" fill="#475569">Revolute / Prismatic</text>

    <rect x="20" y="194" width="168" height="62" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <text x="104" y="219" text-anchor="middle" font-size="13" font-weight="700" fill="#92400e">URDF (XML Tree)</text>
    <text x="104" y="239" text-anchor="middle" font-size="11.5" fill="#92400e">Link(관성) · Joint(origin/axis)</text>

    <!-- PoE Space Form -->
    <rect x="258" y="24" width="332" height="84" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="424" y="49" text-anchor="middle" font-size="13.5" font-weight="700" fill="#065f46">Space Form PoE (고정 좌표계 {s})</text>
    <text x="424" y="72" text-anchor="middle" font-size="13" font-weight="600" fill="#047857">T(θ) = e^[S₁]θ₁ · e^[S₂]θ₂ · · · e^[Sₙ]θₙ · M</text>
    <text x="424" y="93" text-anchor="middle" font-size="11" fill="#065f46">말단(n) → 근위(1) 순서로 좌측 곱 적용 (원위 변위가 근위 Sᵢ 불변)</text>

    <!-- PoE Body Form -->
    <rect x="258" y="168" width="332" height="84" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="424" y="193" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e3a8a">Body Form PoE (말단 좌표계 {b})</text>
    <text x="424" y="216" text-anchor="middle" font-size="13" font-weight="600" fill="#1d4ed8">T(θ) = M · e^[B₁]θ₁ · e^[B₂]θ₂ · · · e^[Bₙ]θₙ</text>
    <text x="424" y="237" text-anchor="middle" font-size="11" fill="#1e3a8a">근위(1) → 말단(n) 순서로 우측 곱 적용 (근위 변위가 원위 Bᵢ 불변)</text>

    <!-- Adjoint Bridge -->
    <line x1="424" y1="108" x2="424" y2="164" stroke="#0f766e" stroke-width="2" marker-start="url(#arrow-ch04-accent)" marker-end="url(#arrow-ch04-accent)"/>
    <rect x="318" y="122" width="212" height="28" rx="6" fill="#ffffff" stroke="#0f766e" stroke-width="1.4"/>
    <text x="424" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f766e">Bᵢ = [Ad_(M⁻¹)] Sᵢ (대수적 동치)</text>

    <!-- Output -->
    <rect x="656" y="88" width="184" height="102" rx="12" fill="#faf5ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="748" y="116" text-anchor="middle" font-size="13.5" font-weight="700" fill="#5b21b6">말단 자세 T_sb(θ)</text>
    <text x="748" y="139" text-anchor="middle" font-size="12" fill="#6d28d9">R(θ) ∈ SO(3), p(θ) ∈ R³</text>
    <text x="748" y="160" text-anchor="middle" font-size="11" fill="#4c1d95">Ch. 5 자코비안 미분 기반</text>
    <text x="748" y="177" text-anchor="middle" font-size="11" fill="#4c1d95">Ch. 6 역기구학 수치해 기반</text>

    <!-- Arrows -->
    <path d="M 188 65 L 254 65" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
    <path d="M 188 145 L 222 145 L 222 78 L 254 78" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
    <path d="M 188 145 L 222 145 L 222 205 L 254 205" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
    <path d="M 188 225 L 254 225" fill="none" stroke="#b45309" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#arrow-ch04)"/>

    <path d="M 590 66 L 622 66 L 622 126 L 652 126" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
    <path d="M 590 210 L 622 210 L 622 152 L 652 152" fill="none" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-ch04)"/>
  </svg>
  <p class="diagram-caption">그림 1. PoE 순기구학의 공간형(Space Form)과 바디형(Body Form)의 대수적 동치 관계 및 URDF 트리 모델과의 연결 구조</p>
</div>

## 3. 개념적 동기 및 물리적 직관

고전 로보틱스에서는 인접 링크마다 좌표계 $\{i\}$를 부착하고 4개의 **Denavit-Hartenberg(DH) 파라미터** $(a_i, \alpha_i, d_i, \theta_i)$로 인접 변환 $T_{i-1,i}$를 연쇄 곱하여 순기구학을 기술해 왔다. 그러나 DH 방식은 (1) 인접 관절 축 사이의 **공통 수선(Common Normal)**을 찾아 좌표계를 엄격한 규칙대로 설정해야 하고, (2) 두 관절 축이 평행에 가까울 때 작은 제작 오차만으로도 공통 수선 위치가 무한대로 튀는 **기하학적 불연속성(Discontinuity)**이 발생하며, (3) 링크 좌표계 배치가 유일하지 않아 설계자마다 표가 달라지는 문제가 있다.

반면 3장에서 정립한 **Chasles-Mozzi 정리**와 $SE(3)$ **행렬 지수(Matrix Exponential)**를 활용하면, 각 관절의 운동을 하나의 **스크류 운동(Screw Motion)**으로 직접 해석할 수 있다. 이 접근법(**PoE 공식**)에서는 중간 링크 좌표계가 전혀 필요 없으며, 오직 고정 기준 좌표계 `{s}`와 말단 좌표계 `{b}` 단 두 개만 임의로 정하면 된다.

### 주요 기호 및 공간 정의 요약

| 기호 | 공간 / 차원 | 물리적 의미 및 정의 |
| :--- | :--- | :--- |
| `{s}`, `{b}` | 직교 좌표계 (Frames) | 고정 공간 좌표계(Space/Base Frame)와 말단 장치 좌표계(End-Effector/Body Frame) |
| $\theta = (\theta_1, \dots, \theta_n)^\top$ | $\mathbb{R}^n$ | $n$-자유도 개방 연쇄의 관절 변수 벡터 (회전 관절은 라디안, 직동 관절은 길이) |
| $M = T_{sb}(0)$ | $SE(3) \subset \mathbb{R}^{4 \times 4}$ | 모든 관절 변수가 0일 때의 영점 자세(Home Configuration)에서 `{s}` 기준 `{b}`의 포즈 |
| $\mathcal{S}_i = (\omega_i, v_i)^\top$ | $\mathbb{R}^6$ | 영점 자세에서 관절 $i$의 스크류 축을 **고정 좌표계 `{s}`**로 표현한 6차원 벡터 |
| $\mathcal{B}_i = (\omega_i, v_i)^\top$ | $\mathbb{R}^6$ | 영점 자세에서 관절 $i$의 스크류 축을 **말단 좌표계 `{b}`**로 표현한 6차원 벡터 |
| $[\mathcal{S}_i], [\mathcal{B}_i]$ | $\mathfrak{se}(3) \subset \mathbb{R}^{4 \times 4}$ | 스크류 축의 $4 \times 4$ 행렬 표현 $\begin{bmatrix} [\omega_i] & v_i \\ 0 & 0 \end{bmatrix}$ |
| $e^{[\mathcal{S}_i]\theta_i}$ | $SE(3)$ | 스크류 축 $\mathcal{S}_i$를 따라 변위 $\theta_i$만큼 이동시키는 강체 변환 행렬 |
| $[\text{Ad}_T]$ | $\mathbb{R}^{6 \times 6}$ | 변환 $T = (R, p)$에 의한 트위스트/스크류 축 좌표 변환 행렬 $\begin{bmatrix} R & 0 \\ [p]R & R \end{bmatrix}$ |

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 관절 스크류 축 $\mathcal{S}_i = (\omega_i, v_i)$의 구성 원리

모든 1자유도 표준 관절(회전 관절 R, 직동 관절 P, 나선 관절 H)의 단위 속도 운동은 하나의 정규화된 스크류 축 $\mathcal{S}_i = (\omega_i, v_i)^\top \in \mathbb{R}^6$으로 통합 표현된다.

1. **회전 관절 (Revolute Joint, 피치 $h = 0$)**:
   - $\omega_i \in \mathbb{R}^3$는 영점 자세에서 양의 회전 방향(오른손 법칙)을 가리키는 **단위 벡터**($\Vert \omega_i \Vert = 1$)이다.
   - $q_i \in \mathbb{R}^3$는 영점 자세에서 관절 $i$의 회전축 **위 임의의 한 점**의 좌표이다.
   - 회전축 위 점 $q_i$를 중심으로 각속도 $\omega_i$로 회전할 때 좌표계 원점에 고정된 가상 강체 점이 갖는 선속도가 $v_i$이므로 다음과 같이 주어진다.

$$v_i = -\omega_i \times q_i = q_i \times \omega_i$$

   - **점 $q_i$ 선택의 불변성 확인**: 축 위의 다른 점 $q_i' = q_i + \alpha \omega_i$ ($\alpha \in \mathbb{R}$)를 택해도 $\omega_i \times \omega_i = 0$이므로 $-\omega_i \times q_i' = -\omega_i \times q_i$가 되어 $v_i$는 $q_i$의 선택에 무관하다. 따라서 계산이 가장 단순해지는 점(예: 좌표축과의 교점)을 고르면 된다.

2. **직동 관절 (Prismatic Joint, 피치 $h = \infty$)**:
   - 회전 성분이 없으므로 $\omega_i = (0, 0, 0)^\top \in \mathbb{R}^3$이다.
   - $v_i \in \mathbb{R}^3$는 영점 자세에서 양의 병진 방향을 가리키는 **단위 벡터**($\Vert v_i \Vert = 1$)이다. 이 경우 관절 변수 $\theta_i$는 병진 거리(단위: $\text{m}$)를 의미하며, 지수 행렬은 순수 병진 변환으로 단순화된다.

$$e^{[\mathcal{S}_i]\theta_i} = \begin{bmatrix} I_{3 \times 3} & v_i \theta_i \\ 0 & 1 \end{bmatrix}$$

3. **나선 관절 (Helical/Screw Joint, 유한 피치 $h$)**:
   - 회전 각속도 $\Vert \omega_i \Vert = 1$과 함께 축 방향으로 단위 라디안당 $h$만큼 병진하므로 $v_i = -\omega_i \times q_i + h \omega_i$가 된다.

### 4.2 PoE 공간형 공식(Space Form)의 귀납적 유도

$n$-자유도 개방 연쇄에서 영점 자세($\theta_1 = \cdots = \theta_n = 0$)일 때 말단 좌표계 `{b}`의 `{s}` 기준 포즈를 $M \in SE(3)$라 하자. 이제 관절 변수를 $0$에서 목표값 $\theta = (\theta_1, \dots, \theta_n)$으로 변화시킬 때 최종 말단 포즈 $T(\theta)$를 **가장 원위(Distal) 관절인 $n$번 관절부터 역순으로 근위(Proximal) 관절인 1번 관절까지 하나씩 움직이며** 귀납적으로 유도한다.

**Step 1: 오직 말단 관절 $n$만 $\theta_n$만큼 이동**

관절 $1, \dots, n-1$은 모두 $0$에 고정되어 있으므로, 관절 $n$의 축은 정확히 영점 자세에서의 스크류 축 $\mathcal{S}_n$에 놓여 있다. 3장에서 유도한 바와 같이 고정 좌표계 `{s}`에서 표현된 스크류 축 $\mathcal{S}_n$을 따라 강체 자세 $M$을 $\theta_n$만큼 이동시키면 변환 행렬 $e^{[\mathcal{S}_n]\theta_n}$이 $M$의 **왼쪽(Left-multiplication)**에 곱해진다.

$$T_n = e^{[\mathcal{S}_n]\theta_n} M$$

**Step 2: 관절 $n$을 $\theta_n$에 고정한 채 관절 $n-1$을 $\theta_{n-1}$만큼 이동**

여기서 **핵심 기하학적 통찰**이 등장한다. 방금 전 관절 $n$을 움직인 것은 링크 $n$과 말단 장치 `{b}`만 움직였을 뿐, 그보다 베이스 쪽(근위)에 있는 **관절 $n-1$의 물리적 축 위치와 방향은 `{s}` 기준에서 전혀 변하지 않았다!** 따라서 관절 $n-1$의 스크류 축은 여전히 영점 자세에서 계산해 둔 $\mathcal{S}_{n-1}$ 그대로다. 관절 $n-1$을 $\theta_{n-1}$만큼 움직이면 링크 $n-1$ 이후의 모든 부분(현재 포즈가 $T_n$인 말단 장치 포함)이 하나의 강체처럼 $\mathcal{S}_{n-1}$ 주위로 강체 운동하므로, 좌측에 $e^{[\mathcal{S}_{n-1}]\theta_{n-1}}$이 곱해진다.

$$T_{n-1} = e^{[\mathcal{S}_{n-1}]\theta_{n-1}} T_n = e^{[\mathcal{S}_{n-1}]\theta_{n-1}} e^{[\mathcal{S}_n]\theta_n} M$$

**Step 3: 귀납적 일반화 (관절 $n-2, \dots, 1$ 순차 적용)**

동일한 논리로 관절 $k$를 움직일 때 관절 $k+1, \dots, n$의 변위는 모두 관절 $k$보다 원위에 있으므로 `{s}`에서 본 관절 $k$의 스크류 축 $\mathcal{S}_k$를 전혀 변화시키지 못한다. 반대로 **만약 관절 1부터 움직였다면** 관절 1의 회전으로 인해 관절 2의 축이 `{s}`에서 이동해 버리므로 영점 스크류 축 $\mathcal{S}_2$를 그대로 쓸 수 없다. 따라서 반드시 **원위($n$) → 근위($1$) 순서로 적용**해야 하며, 최종적으로 **공간형 지수곱 공식(Space Form PoE Formula)**을 얻는다.

$$T(\theta) = e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} \cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}} e^{[\mathcal{S}_n]\theta_n} M$$

- **차원 및 물리적 검증**:
  - 각 인자 $e^{[\mathcal{S}_i]\theta_i} \in SE(3)$는 $4 \times 4$ 동차 변환 행렬이며, $M \in SE(3)$와의 곱 역시 군의 닫힘 성질(Closure)에 의해 $T(\theta) \in SE(3)$이다.
  - **극한 검증 ($\theta = 0$)**: 모든 $\theta_i = 0$이면 $e^{[\mathcal{S}_i]\cdot 0} = e^{0} = I_4$이므로 $T(0) = I_4 \cdots I_4 M = M$이 되어 영점 자세 정의와 정확히 일치한다.
  - **교환 법칙 비성립 주의**: 행렬 지수의 곱은 일반적으로 비가환(Non-commutative)이므로 $e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} \neq e^{[\mathcal{S}_1]\theta_1 + [\mathcal{S}_2]\theta_2}$이며 곱셈 순서($1 \to 2 \to \cdots \to n$)가 반드시 지켜져야 한다.

### 4.3 PoE 바디형 공식(Body Form)과 대수적 동치성 증명

이번에는 각 관절의 영점 스크류 축을 고정 좌표계 `{s}` 대신 **영점 자세에서의 말단 좌표계 `{b}`** 기준으로 표현한 $\mathcal{B}_1, \dots, \mathcal{B}_n$을 사용하여 순기구학을 유도한다.

**Step 1: 행렬 지수의 닮음 변환(Conjugation) 항등식 증명**

임의의 가역 행렬 $M \in GL(4, \mathbb{R})$과 정방 행렬 $P \in \mathbb{R}^{4 \times 4}$에 대하여, 행렬 지수의 테일러 급수 전개를 이용하면 다음 항등식이 성립한다(Proposition 3.10).

$$M^{-1} e^{P} M = M^{-1} \left( \sum_{k=0}^{\infty} \frac{1}{k!} P^k \right) M = \sum_{k=0}^{\infty} \frac{1}{k!} \left( M^{-1} P M \right)^k = e^{M^{-1} P M}$$

양변 왼쪽에 $M$을 곱하면 $M$을 행렬 지수의 오른쪽에서 왼쪽으로 통과시킬 수 있는 핵심 교환 공식을 얻는다.

$$e^{P} M = M e^{M^{-1} P M}$$

**Step 2: 공간형 PoE에서 $M$을 가장 왼쪽으로 단계적 이동**

공간형 공식 $T(\theta) = e^{[\mathcal{S}_1]\theta_1} \cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}} e^{[\mathcal{S}_n]\theta_n} M$의 맨 오른쪽 항 $e^{[\mathcal{S}_n]\theta_n} M$에 위 항등식($P = [\mathcal{S}_n]\theta_n$)을 반복 적용한다.

$$T(\theta) = e^{[\mathcal{S}_1]\theta_1} \cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}} \left( e^{[\mathcal{S}_n]\theta_n} M \right) = e^{[\mathcal{S}_1]\theta_1} \cdots e^{[\mathcal{S}_{n-1}]\theta_{n-1}} M e^{M^{-1}[\mathcal{S}_n]M \theta_n}$$

이어서 $e^{[\mathcal{S}_{n-1}]\theta_{n-1}} M$에도 동일하게 적용하여 $M$을 한 칸 더 왼쪽으로 밀어낸다.

$$T(\theta) = e^{[\mathcal{S}_1]\theta_1} \cdots M e^{M^{-1}[\mathcal{S}_{n-1}]M \theta_{n-1}} e^{M^{-1}[\mathcal{S}_n]M \theta_n}$$

이 과정을 총 $n$번 반복해 $M$을 가장 왼쪽으로 끌어내면 다음 식을 얻는다.

$$T(\theta) = M e^{M^{-1}[\mathcal{S}_1]M \theta_1} e^{M^{-1}[\mathcal{S}_2]M \theta_2} \cdots e^{M^{-1}[\mathcal{S}_n]M \theta_n}$$

**Step 3: 수반 표현(Adjoint Map)을 통한 $\mathcal{B}_i$의 식별**

3장에서 임의의 변환 $T_{ab} \in SE(3)$와 리 대수 원소 $[\mathcal{V}_b] \in \mathfrak{se}(3)$ 사이의 좌표 변환이 $[\mathcal{V}_a] = T_{ab}[\mathcal{V}_b]T_{ab}^{-1} \iff \mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b$임을 보였다. 영점 자세에서 $M = T_{sb}(0)$이므로 $M^{-1} = T_{bs}(0)$이고, 따라서 각 지수 내부의 행렬은 정확히 `{b}` 좌표계로 변환된 스크류 축 $[\mathcal{B}_i]$가 된다.

$$[\mathcal{B}_i] = M^{-1} [\mathcal{S}_i] M \iff \mathcal{B}_i = [\text{Ad}_{M^{-1}}] \mathcal{S}_i, \qquad i = 1, \dots, n$$

역으로 $\mathcal{S}_i = [\text{Ad}_M]\mathcal{B}_i$이며, $M e^{[\mathcal{B}_i]\theta_i} M^{-1} = e^{M[\mathcal{B}_i]M^{-1}\theta_i} = e^{[\text{Ad}_M \mathcal{B}_i]\theta_i}$ 관계가 정확히 성립한다. 이를 대입하면 **바디형 지수곱 공식(Body Form PoE Formula)**이 완성된다.

$$T(\theta) = M e^{[\mathcal{B}_1]\theta_1} e^{[\mathcal{B}_2]\theta_2} \cdots e^{[\mathcal{B}_n]\theta_n}$$

- **바디형의 기하학적 해석 (근위 → 원위 순서 불변성)**:
  - 바디형에서는 $M$에 **오른쪽(Right-multiplication)**으로 $e^{[\mathcal{B}_1]\theta_1}$부터 차례대로 $e^{[\mathcal{B}_n]\theta_n}$까지 곱해진다. 이는 **관절 1부터 시작해 관절 $n$으로 진행하는 순서**에 대응한다.
  - 왜 영점 스크류 축 $\mathcal{B}_i$만 써도 되는가? 관절 1을 움직이면 로봇 전체(관절 2, ..., $n$과 말단 좌표계 `{b}` 모두)가 강체처럼 함께 회전하므로, **말단 좌표계 `{b}`의 눈으로 바라본 관절 2, ..., $n$의 축 위치와 방향은 전혀 변하지 않는다!** 즉, 근위 관절의 변위는 원위 관절의 바디 스크류 축 $\mathcal{B}_i$에 영향을 주지 않는다.
  - 이는 공간형의 성질("원위 변위는 근위 $\mathcal{S}_i$에 영향 없음")과 완벽한 대칭(Duality)을 이룬다.

### 4.4 대표 매니퓰레이터 PoE 단계별 적용 예제

#### 예제 A: 평면 3R 개방 연쇄 (3R Planar Open Chain)

링크 길이가 각각 $L_1, L_2, L_3$이고 모든 회전축이 $\hat{z}_s$ 방향이며 영점 자세에서 $\hat{x}_s$ 축을 따라 일직선으로 펼쳐진 3R 로봇을 고려하자.

1. **영점 자세 $M$**: 말단 좌표계 `{b}`의 축 방향이 `{s}`와 동일하고 원점이 $(L_1+L_2+L_3, 0, 0)$에 위치하므로,

$$M = \begin{bmatrix} 1 & 0 & 0 & L_1 + L_2 + L_3 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

2. **공간 스크류 축 $\mathcal{S}_i = (\omega_i, -\omega_i \times q_i)$ 구성**:
   - 관절 1: $\omega_1 = (0, 0, 1)^\top$, $q_1 = (0, 0, 0)^\top \implies v_1 = (0, 0, 0)^\top$
   - 관절 2: $\omega_2 = (0, 0, 1)^\top$, $q_2 = (L_1, 0, 0)^\top \implies v_2 = -(0, 0, 1)^\top \times (L_1, 0, 0)^\top = (0, -L_1, 0)^\top$
   - 관절 3: $\omega_3 = (0, 0, 1)^\top$, $q_3 = (L_1+L_2, 0, 0)^\top \implies v_3 = (0, -(L_1+L_2), 0)^\top$

3. **물리적 직관 확인**: 관절 2가 반시계 방향($+\hat{z}_s$)으로 단위 각속도로 회전하면, 관절 2에 강체로 연결되어 있다고 상상한 원점 $(0,0,0)$은 아래쪽($-\hat{y}_s$)으로 선속도 $L_1$을 갖는다. 이것이 정확히 $v_2 = (0, -L_1, 0)^\top$의 물리적 의미다.

#### 예제 B: 직동 관절이 포함된 6-DoF RRPRRR 공간 매니퓰레이터 (Example 4.4)

관절 3이 $\hat{y}_s$ 방향 직동(Prismatic) 관절이고 링크 길이가 $L_1, L_2$인 RRPRRR 로봇의 경우:
- 영점 자세: $R = I_3$, $p = (0, L_1+L_2, 0)^\top$.
- 회전 관절($i \in \{1,2,4,5,6\}$)은 $\Vert \omega_i \Vert = 1, v_i = -\omega_i \times q_i$로 구하고,
- 직동 관절($i = 3$)은 회전이 없으므로 $\omega_3 = (0, 0, 0)^\top$, 병진 단위벡터 $v_3 = (0, 1, 0)^\top$로 기술한다.

| 관절 $i$ | 종류 | $\omega_i$ | 축 위 점 $q_i$ | $v_i$ |
| :---: | :---: | :--- | :--- | :--- |
| 1 | R | $(0, 0, 1)$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 2 | R | $(1, 0, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 3 | P | $(0, 0, 0)$ | — (직동) | $(0, 1, 0)$ |
| 4 | R | $(0, 1, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 5 | R | $(1, 0, 0)$ | $(0, L_1, 0)$ | $(0, 0, -L_1)$ |
| 6 | R | $(0, 1, 0)$ | $(0, 0, 0)$ | $(0, 0, 0)$ |

#### 예제 C: Universal Robots UR5 6R 산업용 협동로봇 (Example 4.5)

실제 산업·연구 현장에서 표준 벤치마크로 쓰이는 UR5의 기하 치수는 $W_1 = 109\text{ mm}$, $W_2 = 82\text{ mm}$, $L_1 = 425\text{ mm}$, $L_2 = 392\text{ mm}$, $H_1 = 89\text{ mm}$, $H_2 = 95\text{ mm}$이다.

- 영점 자세 $M$:

$$M = \begin{bmatrix} -1 & 0 & 0 & L_1 + L_2 \\ 0 & 0 & 1 & W_1 + W_2 \\ 0 & 1 & 0 & H_1 - H_2 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

- 공간 스크류 축 $\mathcal{S}_1, \dots, \mathcal{S}_6$:

| 관절 $i$ | $\omega_i$ | 대표 축 점 $q_i$ | $v_i = -\omega_i \times q_i$ |
| :---: | :--- | :--- | :--- |
| 1 | $(0, 0, 1)$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 2 | $(0, 1, 0)$ | $(0, 0, H_1)$ | $(-H_1, 0, 0)$ |
| 3 | $(0, 1, 0)$ | $(L_1, 0, H_1)$ | $(-H_1, 0, L_1)$ |
| 4 | $(0, 1, 0)$ | $(L_1+L_2, 0, H_1)$ | $(-H_1, 0, L_1+L_2)$ |
| 5 | $(0, 0, -1)$ | $(L_1+L_2, W_1, 0)$ | $(-W_1, L_1+L_2, 0)$ |
| 6 | $(0, 1, 0)$ | $(L_1+L_2, 0, H_1-H_2)$ | $(H_2-H_1, 0, L_1+L_2)$ |

- **수치 검증 ($\theta_2 = -\pi/2, \theta_5 = \pi/2$, 나머지 $0$)**: 나머지 관절 지수 행렬이 모두 $I_4$가 되므로 $T(\theta) = e^{-[\mathcal{S}_2]\pi/2} e^{[\mathcal{S}_5]\pi/2} M$만 계산하면 되며, 결과 위치는 $p = (0.095, 0.109, 0.988)^\top\text{ m}$로 로봇 팔이 수직 상방으로 뻗고 말단이 앞쪽을 향하는 물리적 자세와 정확히 일치한다.
- **바디형 실전 사례 (Barrett WAM 7R, Example 4.7)**: 여유 자유도(7-DoF) 로봇인 WAM은 구형 어깨(J1–J3)와 구형 손목(J5–J7)을 가지며 영점 자세에서 말단 좌표계 `{b}`의 $\hat{z}_b$축이 관절 1, 3, 5, 7의 축을 관통하므로 바디 스크류 축 $\mathcal{B}_1, \mathcal{B}_3, \mathcal{B}_5, \mathcal{B}_7$의 선속도 성분이 모두 $v_i = (0,0,0)$으로 단순화된다. 이처럼 기하 대칭성이 말단에 집중된 경우 바디형이 훨씬 간결하다.

### 4.5 PoE vs 고전 Denavit-Hartenberg(DH) 파라미터 비교

| 비교 항목 | 고전 Denavit-Hartenberg (DH) | 지수곱 공식 (PoE) |
| :--- | :--- | :--- |
| **필요한 좌표계 수** | 베이스 + 모든 링크마다 1개 (총 $n+1$개 이상) | 오직 **2개** (`{s}`와 `{b}`) |
| **좌표계 배치 자유도** | $\hat{z}_i$는 관절축, $\hat{x}_i$는 공통 수선 등 엄격한 규칙 필수 | `{s}`와 `{b}`의 위치·방향을 설계자가 완전히 자유롭게 선택 |
| **파라미터 최소성** | 관절당 4개 파라미터 (최소 표현, 단 일반 좌표계 변환은 불가) | 스크류 축 6개 성분 (내부 제약 2개 존재 $\to$ 실질 4자유도) + $M$ |
| **관절 종류의 통일성** | 회전 관절($\theta_i$)과 직동 관절($d_i$)을 서로 다른 변수 슬롯으로 처리 | 회전·직동·나선 관절 모두 동일한 $e^{[\mathcal{S}_i]\theta_i}$ 형식 |
| **평행축 오차 민감도** | 두 축이 거의 평행일 때 미세 오차로 공통 수선($d_i$)이 무한대로 발산 (**파라미터 불연속**) | 스크류 축 $\mathcal{S}_i$는 미세 오차에 대해 **매끄럽게(Smooth) 연속 변화** (기구학 캘리브레이션에 유리) |
| **후속 이론 확장성** | 자코비안·동역학 유도 시 좌표계별 회전 행렬을 일일이 추적해야 함 | 미분 시 Adjoint 기반 **자코비안(Ch. 5)**과 **리 군 동역학(Ch. 8)**으로 직결 |

### 4.6 URDF (Unified Robot Description Format) 트리 표현

실제 ROS, MuJoCo, Isaac Gym/Sim, Pinocchio 같은 로보틱스 소프트웨어 생태계에서는 로봇의 기구학·관성·충돌 형상을 XML 기반 **URDF**로 정의한다.

- **트리 구조 (Tree Structure)**: 노드(Node)는 **링크(Link)**, 방향성 간선(Edge)은 **관절(Joint)**에 해당한다. 직렬 로봇 팔, 휴머노이드, 다지 핸드 같은 개방형 트리 구조는 모두 표현 가능하지만, 스튜어트 플랫폼(Stewart Platform) 같은 **폐연쇄(Closed-Loop)** 기구는 표준 URDF만으로 직접 표현할 수 없다(SDF 또는 제약 태그로 우회).
- **Joint 요소 (기구학 정의)**:
  - `type`: `revolute`(범위 제한 회전), `continuous`(무제한 회전), `prismatic`(직동), `fixed`(고정 가상 관절).
  - `<parent link="..."/>` 및 `<child link="..."/>`: 부모-자식 연결 관계.
  - `<origin xyz="..." rpy="..."/>`: 관절 변수가 0일 때 부모 링크 좌표계에 대한 자식 링크 좌표계의 원점 위치와 자세. URDF의 RPY(Roll-Pitch-Yaw)는 **고정 부모 축 기준** $x$-축 Roll $\to$ $y$-축 Pitch $\to$ $z$-축 Yaw 순서($R = R_z(\psi) R_y(\theta) R_x(\phi)$)를 따른다.
  - `<axis xyz="..."/>`: **자식 링크 좌표계**에서 표현된 양의 회전/병진 단위 축 벡터.
- **Link 요소 (동역학·관성 정의)**:
  - `<mass value="..."/>`: 링크 질량 $m_i$.
  - `<origin xyz="..." rpy="..."/>`: 링크의 관절 좌표계에 대한 **질량 중심(CoM) 좌표계**의 상대 포즈.
  - `<inertia ixx="..." ixy="..." ixz="..." iyy="..." iyz="..." izz="..."/>`: CoM 좌표계에서 표현된 $3 \times 3$ 대칭 양정치 관성 행렬의 상삼각 6개 성분(8장 동역학에서 직접 사용).
- **URDF와 PoE의 연결**: URDF는 각 관절마다 로컬 좌표계를 두어 $T_{sb}(\theta) = T_{0,1}(\theta_1) T_{1,2}(\theta_2) \cdots T_{n-1,n}(\theta_n) T_{n,b}$ 형태로 연쇄 곱한다. 여기서 $\theta = 0$일 때의 누적 변환을 계산하면 $M$을 얻고, 각 관절의 `<axis>`와 원점을 `{s}`로 변환하면 PoE 스크류 축 $\mathcal{S}_i$를 자동으로 추출할 수 있다.

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 공간형 PoE에서 왜 "원위($n$)에서 근위($1$)로" 움직여야만 영점 스크류 축 $\mathcal{S}_i$를 그대로 쓸 수 있는가?**
> - *생각해볼 점*: 만약 관절 1을 먼저 $\theta_1$만큼 회전시킨 뒤 관절 2를 $\theta_2$만큼 회전시키면 최종 포즈가 달라지는가? 아니라면 식 $e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} M$과 어떻게 일치하는가?
> - *핵심 힌트 및 해설*: 물리적 최종 포즈는 관절을 움직이는 순서와 무관하다(홀로노믹 시스템). 만약 관절 1을 먼저 $\theta_1$만큼 움직이면 관절 2의 실제 공간 축은 $\mathcal{S}_2$가 아니라 변환된 축 $\mathcal{S}_2' = [\text{Ad}_{e^{[\mathcal{S}_1]\theta_1}}]\mathcal{S}_2$로 이동한다. 이때 이동된 축 주위로 $\theta_2$만큼 회전하는 변환은 $e^{[\mathcal{S}_2']\theta_2} = e^{e^{[\mathcal{S}_1]\theta_1}[\mathcal{S}_2]e^{-[\mathcal{S}_1]\theta_1}\theta_2} = e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} e^{-[\mathcal{S}_1]\theta_1}$이다. 이를 관절 1 이동 후의 포즈 $e^{[\mathcal{S}_1]\theta_1} M$의 **왼쪽**에 곱하면 중간의 $e^{-[\mathcal{S}_1]\theta_1}$과 $e^{[\mathcal{S}_1]\theta_1}$이 상쇄되어 정확히 $e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} M$이 복원된다! 즉, 원위→근위 순서는 이 닮음 변환 상쇄를 한 번에 피하기 위한 영리한 기하학적 해석이다.

> **고민 2. 영점 자세(Home Configuration) $\theta = 0$의 선택이나 `{s}`, `{b}`의 위치가 바뀌면 PoE 공식은 어떻게 변하는가?**
> - *생각해볼 점*: 로봇의 영점 관절각을 $\theta_{\text{new}} = \theta - \theta_0$으로 재정의하거나, 툴 팁(Tool Tip)에 새 말단 좌표계 `{t}`를 부착하면($T_{bt}$ 고정) $M$과 $\mathcal{S}_i, \mathcal{B}_i$ 중 무엇이 바뀌고 무엇이 불변인가?
> - *핵심 힌트 및 해설*: 툴 오프셋 $T_{bt}$만 추가되면 `{s}` 기준 스크류 축 $\mathcal{S}_i$는 단 하나도 바뀌지 않고 오직 $M_{\text{new}} = M T_{bt}$만 교체하면 된다(**공간형 PoE의 모듈성**). 반면 바디형에서는 $\mathcal{B}_i^{\text{new}} = [\text{Ad}_{T_{bt}^{-1}}]\mathcal{B}_i$로 모든 바디 스크류 축을 함께 변환해야 한다. 반대로 로봇 베이스를 이동 플랫폼 위에 올려 `{w}` 기준 $T_{ws}$가 바뀌면 바디형은 $M_{\text{new}} = T_{ws} M$만 바꾸면 되고 $\mathcal{B}_i$는 불변이다.

> **고민 3. 평행한 두 회전축을 가진 로봇에서 고전 DH 파라미터가 기구학 캘리브레이션(Calibration)에 취약한 수학적 이유는?**
> - *생각해볼 점*: 공칭(Nominal) 모델에서는 $\hat{z}_1 \parallel \hat{z}_2$인데, 실제 제작된 로봇에서는 가공 오차 $\delta = 0.01^\circ$만큼 미세하게 기울어져 교차하지 않고 꼬인 위치(Skew)에 놓였다고 가정해 보자.
> - *핵심 힌트 및 해설*: 두 축이 정확히 평행할 때는 공통 수선이 무수히 많아 $d_1 = 0$ 등으로 임의 고정할 수 있지만, $0.01^\circ$라도 틀어지면 두 꼬인 직선의 유일한 공통 수선이 갑자기 관절에서 수 미터 떨어진 지점으로 점프한다. 이로 인해 링크 오프셋 파라미터 $d_i$가 불연속적으로 폭발하여 최소자승 캘리브레이션이 발산한다. 반면 PoE의 스크류 축 $\mathcal{S}_i = (\omega_i, -\omega_i \times q_i)$는 축 방향이 $0.01^\circ$ 변할 때 성분도 $O(\delta)$만큼만 매끄럽게 변하므로 수치 최적화 기반 캘리브레이션에 압도적으로 유리하다.

> **고민 4. 직동 관절과 회전 관절이 섞인 PoE에서 스크류 축의 단위(Unit) 일관성을 어떻게 검증할 수 있는가?**
> - *생각해볼 점*: $[\mathcal{S}_i]\theta_i$ 행렬 지수의 급수 $I + [\mathcal{S}_i]\theta_i + \frac{1}{2!}([\mathcal{S}_i]\theta_i)^2 + \cdots$가 물리적 차원 오류 없이 더해지려면 $[\mathcal{S}_i]\theta_i$의 각 블록은 어떤 단위를 가져야 하는가?
> - *핵심 힌트 및 해설*: $4 \times 4$ 행렬 $[\mathcal{S}_i]\theta_i = \begin{bmatrix} [\omega_i]\theta_i & v_i \theta_i \\ 0 & 0 \end{bmatrix}$에서 좌상단 $3 \times 3$ 블록 $[\omega_i]\theta_i$는 무차원(rad), 우상단 $3 \times 1$ 블록 $v_i \theta_i$는 길이($\text{m}$) 차원을 가져야 한다. 회전 관절은 $\omega_i$(무차원), $q_i(\text{m}) \implies v_i(\text{m})$, $\theta_i(\text{rad})$이므로 $v_i\theta_i$가 $\text{m}$가 된다. 직동 관절은 $\omega_i = 0$, $v_i$(무차원 단위벡터), $\theta_i(\text{m})$이므로 역시 $v_i\theta_i$가 $\text{m}$가 되며 $([\mathcal{S}_i]\theta_i)^2 = 0$이 되어 차원 정합성이 완벽히 유지된다.

> **고민 5. 직접 손으로 검증하기 — 3R 평면 로봇의 Space Form vs Body Form 동치성 확인**
> - *생각해볼 점*: 예제 A의 3R 평면 로봇에서 $\mathcal{B}_i = [\text{Ad}_{M^{-1}}]\mathcal{S}_i$ 공식을 직접 계산해 $\mathcal{B}_1, \mathcal{B}_2, \mathcal{B}_3$를 구하고, 이것이 `{b}` 좌표계에서 기하학적으로 직접 읽은 스크류 축과 일치하는지 확인해 보라.
> - *핵심 힌트 및 해설*: $M = (I_3, p)$ with $p = (L_1+L_2+L_3, 0, 0)^\top$이므로 $M^{-1} = (I_3, -p)$이고 $[\text{Ad}_{M^{-1}}] = \begin{bmatrix} I_3 & 0 \\ [-p] & I_3 \end{bmatrix}$이다. 따라서 $\mathcal{B}_i = (\omega_i, -p \times \omega_i + v_i)$가 된다. 관절 1의 경우 $v_{b1} = -(L_1+L_2+L_3, 0, 0)^\top \times (0, 0, 1)^\top + 0 = (0, L_1+L_2+L_3, 0)^\top$이다. 실제로 `{b}` 기준에서 관절 1은 $q_{b1} = (-(L_1+L_2+L_3), 0, 0)^\top$에 있으므로 $-\omega_1 \times q_{b1} = (0, L_1+L_2+L_3, 0)^\top$과 정확히 일치한다!

## 6. 논문 및 후속 챕터와의 연결 포인트

- **Ch. 5 속도 기구학과 정역학**: 본 장에서 유도한 공간형·바디형 PoE 공식 $T(\theta)$를 시간에 대해 미분하면 $\dot{T}T^{-1}$ 및 $T^{-1}\dot{T}$로부터 **공간 자코비안 $J_s(\theta)$**과 **바디 자코비안 $J_b(\theta)$**의 각 열이 Adjoint 변환된 스크류 축으로 즉시 유도된다.
- **Ch. 6 역기구학**: PoE 순기구학 평가 함수와 행렬 로그($\log(T_{sb}^{-1} T_{sd})$)가 결합되어 $SE(3)$ 다양체 위에서의 Newton-Raphson 수치 역기구학 알고리즘을 구성한다.
- **Ch. 8 개방 연쇄 동역학 & 현대 전신 제어(WBC)**: URDF의 링크 관성 텐서와 PoE 기구학 구조는 **재귀 뉴턴-오일러 알고리즘(RNEA)** 및 **Pinocchio** 같은 고속 리 군 동역학 라이브러리의 직접적인 수학적 엔진이며, 휴머노이드·사족보행 로봇의 전신 제어(WBC)에서 각 접촉점·말단의 순기구학과 자코비안을 초고속으로 계산하는 기반이 된다.

## 7. 핵심 정리 체크리스트

- [ ] 회전 관절($v_i = -\omega_i \times q_i$)과 직동 관절($\omega_i = 0, \Vert v_i \Vert = 1$)의 스크류 축을 영점 자세만으로 실수 없이 작성할 수 있다.
- [ ] 공간형 PoE $T(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_n]\theta_n} M$을 원위→근위 관절 이동 논리로 유도할 수 있다.
- [ ] 항등식 $e^P M = M e^{M^{-1} P M}$을 반복 적용해 공간형 PoE에서 바디형 PoE $T(\theta) = M e^{[\mathcal{B}_1]\theta_1}\cdots e^{[\mathcal{B}_n]\theta_n}$과 $\mathcal{B}_i = [\text{Ad}_{M^{-1}}]\mathcal{S}_i$를 증명할 수 있다.
- [ ] PoE가 고전 DH 파라미터 대비 갖는 기하학적 장점(좌표계 최소화, 평행축 연속성, 관절 표현 통일성)을 설명할 수 있다.
- [ ] URDF의 `<joint>`(`parent`, `child`, `origin`, `axis`)와 `<link>`(`mass`, `origin`, `inertia`) 요소가 로봇의 트리 기구학과 동역학을 어떻게 기술하는지 이해하고 PoE와 대응시킬 수 있다.
