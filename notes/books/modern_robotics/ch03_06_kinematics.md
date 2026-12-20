---
id: "book-modern-robotics-ch03-06-kinematics"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 3–6"
title: "Ch. 3–6 강체 운동 · 순기구학(FK) · 속도 기구학 · 역기구학(IK)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "planning"]
platform: ["general", "manipulator", "humanoid"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["FK", "IK", "PoE", "DoF", "URDF", "SE(3)", "Jacobian"]
summary: "리 군(SE(3))과 스크류 이론(Screw Theory) 기반의 PoE 순기구학, 자코비안 속도·힘 쌍대성, Newton-Raphson 수치 역기구학을 통합 정리한 현대 로보틱스 기구학 핵심 챕터입니다."
relations: []
---

## 1. 챕터 핵심 요약
> 현대 로보틱스는 고전적인 Denavit–Hartenberg(DH) 파라미터 대신 **스크류 축(Screw Axis)**과 행렬 지수(Matrix Exponential)를 활용한 **PoE(Product of Exponentials)** 공식으로 로봇의 순기구학(FK)을 표현합니다. 링크마다 복잡한 좌표계를 붙일 필요 없이 고정 기준 좌표계 `{s}`와 초기 자세 $M \in SE(3)$만으로 기구학·속도 자코비안·수치 역기구학(IK)을 일관되게 전개할 수 있습니다.

## 2. 대표 블록다이어그램 (기구학 · 속도 · 역기구학 순환 구조)
<div class="diagram-card">
  <svg viewBox="0 0 820 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Modern Robotics 기구학 순기구학 역기구학 블록다이어그램">
    <defs>
      <marker id="arr-kin" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
      </marker>
    </defs>
    <!-- Joint Space -->
    <rect x="20" y="75" width="165" height="96" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="102" y="105" text-anchor="middle" font-size="14" font-weight="800" fill="#065f46">Joint Space</text>
    <text x="102" y="128" text-anchor="middle" font-size="12" fill="#047857">관절 각도 θ ∈ ℝⁿ</text>
    <text x="102" y="148" text-anchor="middle" font-size="11.5" fill="#047857">속도 θ̇ · 토크 τ</text>

    <!-- Forward Kinematics (Top) -->
    <rect x="250" y="20" width="320" height="72" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="410" y="47" text-anchor="middle" font-size="13.5" font-weight="800" fill="#1e3a8a">Forward Kinematics (PoE) &amp; Jacobian</text>
    <text x="410" y="68" text-anchor="middle" font-size="11.5" fill="#1d4ed8">T(θ) = e^[S₁]θ₁ ··· e^[Sₙ]θₙ M  |  V = J(θ)θ̇</text>

    <!-- Task Space -->
    <rect x="635" y="75" width="165" height="96" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="717" y="105" text-anchor="middle" font-size="14" font-weight="800" fill="#4c1d95">Task Space</text>
    <text x="717" y="128" text-anchor="middle" font-size="12" fill="#6d28d9">말단 자세 T ∈ SE(3)</text>
    <text x="717" y="148" text-anchor="middle" font-size="11.5" fill="#6d28d9">Twist V · Wrench F</text>

    <!-- Inverse Kinematics (Bottom) -->
    <rect x="250" y="156" width="320" height="74" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="410" y="183" text-anchor="middle" font-size="13.5" font-weight="800" fill="#92400e">Numerical IK &amp; Statics Duality</text>
    <text x="410" y="203" text-anchor="middle" font-size="11.5" fill="#b45309">θ^(i+1) = θ^(i) + J†(θ^(i)) V_b (Newton-Raphson)</text>
    <text x="410" y="220" text-anchor="middle" font-size="11" fill="#78350f">정역학 쌍대성: τ = Jᵀ(θ) F</text>

    <!-- Arrows -->
    <path d="M 185 100 L 250 56" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-kin)"/>
    <path d="M 570 56 L 635 100" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-kin)"/>
    <path d="M 635 148 L 570 192" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arr-kin)"/>
    <path d="M 250 192 L 185 148" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arr-kin)"/>
  </svg>
  <p class="diagram-caption">그림 1. 스크류 이론(PoE) 기반 관절 공간과 작업 공간 사이의 FK · Jacobian · 수치 IK 순환 관계</p>
</div>

## 3. 핵심 이론 및 수학적 구조

### 3.1 순기구학 (FK — Product of Exponentials)
고정 기준 좌표계 `{s}`에서 표현된 각 관절의 스크류 축 $\mathcal{S}_i = (\omega_i, v_i)$와 영점 자세(Home Configuration) $M \in SE(3)$로 개방 연쇄(Open Chain)의 말단 자세를 계산합니다.

$$T(\theta) = e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2} \cdots e^{[\mathcal{S}_n]\theta_n} M$$

- 말단 기준 좌표계 `{b}` 표현(Body Form): $T(\theta) = M e^{[\mathcal{B}_1]\theta_1} \cdots e^{[\mathcal{B}_n]\theta_n}$, 여기서 $\mathcal{B}_i = [\text{Ad}_{M^{-1}}]\mathcal{S}_i$.
- 실무에서는 ROS 표준인 **URDF**로 링크 관성·조인트 트리·충돌 기하를 정의해 기구학 및 모션 계획에 연동합니다.

### 3.2 속도 기구학과 힘-토크 쌍대성
- 관절 속도 $\dot{\theta}$와 말단 공간 속도(Twist) $\mathcal{V}$의 관계: $\mathcal{V} = J(\theta)\dot{\theta}$
- 가상 일의 원리에 의한 정역학 쌍대성(Statics Duality): 말단 렌치(Wrench) $\mathcal{F}$와 관절 토크 $\tau$는 $\tau = J^\top(\theta)\mathcal{F}$로 연결됩니다.
- 자코비안 $J(\theta)$가 랭크를 잃는 **특이점(Singularity)**에서는 특정 방향 속도 생성이나 힘 전달 능력을 상실합니다.

### 3.3 역기구학 (IK) 및 여유 자유도 (Redundancy)
- 일반 6R 매니퓰레이터는 최대 16개의 해석적 해가 존재하며, 자유도(DoF)가 $n > 6$인 여유 자유도 로봇은 무한히 많은 해를 가집니다.
- 해석해가 없을 때는 자코비안 의사역행렬(Pseudoinverse) $J^\dagger(\theta)$를 이용한 **Newton–Raphson 반복법**으로 수렴시킵니다.

$$\theta^{i+1} = \theta^{i} + J^\dagger(\theta^{i})\mathcal{V}_b, \quad [\mathcal{V}_b] = \log\left(T^{-1}(\theta^i) T_{sd}\right)$$

- 여유 자유도 로봇에서는 질량행렬 $M(\theta)$ 가중 의사역행렬을 써서 운동에너지를 최소화하거나 장애물 회피 같은 보조 목적함수를 영공간(Null-space)에 투영할 수 있습니다.

## 4. 논문 읽을 때 연결되는 포인트
- **전신제어(WBC) · 휴머노이드 · 매니퓰레이터 논문**: 다중 태스크 우선순위 제어에서 영공간 투영 $(I - J^\dagger J)$과 작업 공간 자코비안이 핵심 수식으로 그대로 등장합니다.
- **다음 기반 챕터**: 기구학 위에 질량·관성과 힘을 올린 [[book-modern-robotics-ch08-dynamics]]로 이어집니다.
