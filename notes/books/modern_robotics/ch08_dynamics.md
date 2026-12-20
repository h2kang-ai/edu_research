---
id: "book-modern-robotics-ch08"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 8"
title: "Ch. 8 개방 연쇄 동역학 (Dynamics of Open Chains: 라그랑주 · RNEA · 작업공간 동역학)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc", "control-nonlinear"]
platform: ["general", "manipulator", "quadruped", "humanoid"]
system_scale: ["single-agent"]
task: ["foundation", "locomotion", "manipulation"]
keywords: ["Lagrangian Dynamics", "Christoffel Symbols", "Passivity", "RNEA", "Spatial Inertia", "Task-Space Dynamics", "Constrained Dynamics", "Reflected Inertia", "WBC"]
summary: "라그랑주(Lagrangian) 정식화와 Christoffel 기호·수동성 증명, 트위스트-렌치 기반 단일 강체 동역학, O(n) 재귀 뉴턴-오일러 알고리즘(RNEA) 및 블록 행렬 닫힌 해, 작업공간·구속 동역학, 그리고 감속기 반사 관성(G²I_rotor)까지 개방 연쇄 로봇 동역학의 전 체계를 유도합니다."
relations:
  - target: "book-modern-robotics-ch05"
    type: "builds_on"
    label: "자코비안 → 동역학"
---

## 1. 챕터 핵심 요약
> 기구학(Ch. 3~7)이 힘의 원인을 무시하고 운동의 기하학만 다루었다면, **동역학(Dynamics)**은 관절 토크 $\tau$와 가속도 $\ddot{\theta}$ 사이의 물리 법칙을 규정하는 2계 비선형 미분방정식 $\tau = M(\theta)\ddot{\theta} + C(\theta,\dot{\theta})\dot{\theta} + g(\theta)$을 구축합니다. 본 챕터는 에너지 기반의 **라그랑주(Lagrangian) 정식화**(구조적 성질·수동성 증명에 강력)와 리 대수 트위스트–렌치 기반의 **$O(n)$ 재귀 뉴턴-오일러 알고리즘(RNEA)**(실시간 제어·시뮬레이션 계산에 최적)이라는 두 기둥을 엄밀히 유도합니다. 나아가 말단 관점의 **작업공간 동역학(Task-Space Dynamics)**, 접촉·루프 제약이 걸린 **구속 동역학(Constrained Dynamics)**, 그리고 실제 모터·감속기의 **반사 관성(Reflected Inertia, $G^2 I_{\text{rotor}}$)**까지 통합함으로써 현대 전신 제어(WBC), 물리 시뮬레이터, Sim-to-Real 연구의 핵심 토대를 완성합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="개방 연쇄 동역학: 라그랑주, RNEA, 순동역학, 작업공간 및 구속 동역학 체계">
    <defs>
      <marker id="arr-ch8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Left Top: Lagrangian -->
    <rect x="16" y="16" width="262" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="147" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">라그랑주 정식화 (Energy-Based)</text>
    <line x1="30" y1="48" x2="264" y2="48" stroke="#bfdbfe" stroke-width="1.2"/>
    <text x="147" y="68" text-anchor="middle" font-size="11.5" fill="#1e40af">L = K − P = ½ θ̇ᵀ M(θ) θ̇ − P(θ)</text>
    <text x="147" y="88" text-anchor="middle" font-size="11.5" fill="#1d4ed8">d/dt(∂L/∂θ̇) − ∂L/∂θ = τ</text>
    <text x="147" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">Christoffel 기호 Γ_ijk → Ṁ − 2C 왜대칭</text>
    <text x="147" y="126" text-anchor="middle" font-size="10.5" fill="#3b82f6">(Passivity: 제어기 안정성 증명의 핵심)</text>

    <!-- Center Top: RNEA -->
    <rect x="304" y="16" width="268" height="122" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="438" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">재귀 뉴턴-오일러 RNEA · O(n)</text>
    <line x1="318" y1="48" x2="558" y2="48" stroke="#a7f3d0" stroke-width="1.2"/>
    <text x="438" y="68" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">Forward (1→n): V_i, V̇_i 전파 (V̇_0 = (0,−g))</text>
    <text x="438" y="88" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">Backward (n→1): F_i = G_i V̇_i − adᵀ G_i V_i + …</text>
    <text x="438" y="108" text-anchor="middle" font-size="11.5" fill="#065f46">관절 토크: τ_i = F_iᵀ A_i  (역동역학)</text>
    <text x="438" y="126" text-anchor="middle" font-size="10.5" fill="#047857">블록 행렬 조립: M = Aᵀ Lᵀ G L A</text>

    <!-- Right Top: Forward Dynamics -->
    <rect x="598" y="16" width="246" height="122" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="721" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">순동역학 (Forward Dynamics)</text>
    <line x1="612" y1="48" x2="830" y2="48" stroke="#ddd6fe" stroke-width="1.2"/>
    <text x="721" y="70" text-anchor="middle" font-size="11.8" font-weight="700" fill="#6d28d9">θ̈ = M⁻¹(θ)(τ − h(θ,θ̇) − Jᵀ F_tip)</text>
    <text x="721" y="92" text-anchor="middle" font-size="11" fill="#5b21b6">• RNEA n회 호출로 M(θ) 열 조립</text>
    <text x="721" y="110" text-anchor="middle" font-size="11" fill="#5b21b6">• Euler / RK4 적분 → (θ, θ̇) 갱신</text>
    <text x="721" y="128" text-anchor="middle" font-size="10.5" fill="#7c3aed">물리 시뮬레이터(MuJoCo/RaiSim) 엔진</text>

    <!-- Connecting horizontal arrows -->
    <line x1="278" y1="77" x2="304" y2="77" stroke="#334155" stroke-width="1.8" marker-end="url(#arr-ch8)"/>
    <line x1="572" y1="77" x2="598" y2="77" stroke="#334155" stroke-width="1.8" marker-end="url(#arr-ch8)"/>

    <!-- Middle Unified Equation Bar -->
    <rect x="16" y="156" width="828" height="44" rx="8" fill="#0f172a" stroke="#1e293b" stroke-width="1.5"/>
    <text x="430" y="183" text-anchor="middle" font-size="13.5" font-weight="700" fill="#f8fafc">표준 개방 연쇄 동역학:  τ = M(θ)θ̈ + C(θ, θ̇)θ̇ + g(θ) + Jᵀ(θ)F_tip  (+ Aᵀ(θ)λ)</text>

    <line x1="147" y1="138" x2="147" y2="156" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>
    <line x1="438" y1="138" x2="438" y2="156" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>
    <line x1="721" y1="156" x2="721" y2="138" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>

    <!-- Bottom 3 Extensions -->
    <rect x="16" y="218" width="262" height="96" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="1.6"/>
    <text x="147" y="240" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">작업공간 동역학 (Task-Space)</text>
    <text x="147" y="262" text-anchor="middle" font-size="11.5" font-weight="700" fill="#b45309">Λ(θ) V̇ + η(θ, V) = F</text>
    <text x="147" y="282" text-anchor="middle" font-size="11" fill="#78350f">Λ(θ) = J⁻ᵀ M J⁻¹ = (J M⁻¹ Jᵀ)⁻¹</text>
    <text x="147" y="300" text-anchor="middle" font-size="10.5" fill="#92400e">말단 유효 질량 타원체 · 임피던스 제어</text>

    <rect x="304" y="218" width="268" height="96" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="1.6"/>
    <text x="438" y="240" text-anchor="middle" font-size="12.5" font-weight="800" fill="#991b1b">구속 동역학 (Constrained)</text>
    <text x="438" y="262" text-anchor="middle" font-size="11.5" font-weight="700" fill="#b91c1c">A(θ)θ̇ = 0  ⇒  P τ = P(Mθ̈ + h)</text>
    <text x="438" y="282" text-anchor="middle" font-size="11" fill="#7f1d1d">P = I − Aᵀ(AM⁻¹Aᵀ)⁻¹AM⁻¹</text>
    <text x="438" y="300" text-anchor="middle" font-size="10.5" fill="#991b1b">운동 자유도(n−k)와 구속력(k) 직교 분리</text>

    <rect x="598" y="218" width="246" height="96" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.6"/>
    <text x="721" y="240" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">구동기 · 감속기 반사 관성</text>
    <text x="721" y="262" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">I_app = I_link + G² I_rotor</text>
    <text x="721" y="282" text-anchor="middle" font-size="11" fill="#475569">고감속비 G ↑ → M(θ) 대각화·비결합</text>
    <text x="721" y="300" text-anchor="middle" font-size="10.5" fill="#64748b">역구동성(Backdrivability) 저하 트레이드오프</text>

    <line x1="147" y1="200" x2="147" y2="218" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>
    <line x1="438" y1="200" x2="438" y2="218" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>
    <line x1="721" y1="200" x2="721" y2="218" stroke="#334155" stroke-width="1.6" marker-end="url(#arr-ch8)"/>
  </svg>
  <p class="diagram-caption">그림 1. 개방 연쇄 동역학의 두 정식화(라그랑주·RNEA), 순/역동역학 구조, 그리고 작업공간·구속·감속기 동역학으로의 확장</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 두 가지 정식화(Lagrangian vs Newton–Euler)를 모두 배워야 하는가?
다관절 로봇의 운동 방정식은 두 경로로 유도되며, **항상 수학적으로 완전히 동일한 방정식**에 도달합니다. 그럼에도 두 방법을 모두 익혀야 하는 이유는 용도가 상호 보완적이기 때문입니다.
- **라그랑주(Lagrangian) 정식화**: 스칼라 에너지(운동에너지 $\mathcal{K}$, 위치에너지 $\mathcal{P}$)만으로 출발하므로 **관절 내부의 구속 반력(Constraint Forces)을 일절 계산하지 않아도** 됩니다. 자유도가 작을 때($n \le 3$) 손으로 닫힌 해를 구하기 좋고, 특히 $M(\theta)$의 대칭 양정치성, **$\dot{M} - 2C$의 왜대칭성(수동성, Passivity)** 같은 비선형 제어 안정성 증명에 필수적인 구조적 성질을 투명하게 드러냅니다. 다만 $n$이 커지면 편미분이 기하급수적으로 번잡해집니다.
- **뉴턴–오일러(Newton–Euler) 정식화**: 각 링크의 자유 물체도(Free-Body Diagram)에 $SE(3)$ 트위스트–렌치 동역학을 적용해 베이스→말단(전방) 및 말단→베이스(후방) 재귀식으로 계산합니다. 미분 연산이 필요 없고 복잡도가 **$O(n)$**으로 극도로 빨라 실시간 제어(1 kHz 이상), 전신 제어(WBC), 그리고 물리 시뮬레이션의 표준 엔진입니다.

### 3.2 주요 기호 및 공간 정의 요약표
| 기호 | 차원 / 공간 | 물리적 의미 |
| :--- | :--- | :--- |
| $\theta, \dot{\theta}, \ddot{\theta}$ | $\mathbb{R}^n$ | 일반화 좌표(관절 변위), 관절 속도, 관절 가속도 |
| $\tau$ | $\mathbb{R}^n$ | 일반화 힘(회전 관절 토크 $[\text{N}\cdot\text{m}]$, 직동 관절 힘 $[\text{N}]$), 일률 $\tau^\top \dot{\theta}$ |
| $M(\theta)$ | $\mathbb{R}^{n \times n}$ | 대칭 양정치(SPD) 질량·관성 행렬 ($\mathcal{K} = \frac{1}{2}\dot{\theta}^\top M(\theta)\dot{\theta}$) |
| $\Gamma_{ijk}(\theta),\; C(\theta,\dot{\theta})$ | $\mathbb{R},\; \mathbb{R}^{n \times n}$ | 제1종 Christoffel 기호 및 코리올리 행렬 ($C_{ij} = \sum_k \Gamma_{ijk}\dot{\theta}_k$) |
| $h(\theta,\dot{\theta}) = c(\theta,\dot{\theta}) + g(\theta)$ | $\mathbb{R}^n$ | 속도 이차항(원심력·코리올리) $c$와 중력 토크 $g = \partial \mathcal{P}/\partial \theta$의 합 |
| $\mathcal{I}_b,\; \mathcal{G}_b$ | $\mathbb{R}^{3\times 3},\; \mathbb{R}^{6\times 6}$ | 질량중심 바디 프레임 $\{b\}$의 3×3 회전 관성 텐서 및 6×6 공간 관성 행렬 |
| $[\text{ad}_{\mathcal{V}}]$ | $\mathbb{R}^{6 \times 6}$ | 트위스트의 리 괄호(Lie Bracket) 수반 표현 행렬 |
| $\Lambda(\theta),\; \eta(\theta,\mathcal{V})$ | $\mathbb{R}^{6\times 6},\; \mathbb{R}^6$ | 작업공간(말단) 유효 관성 행렬 및 작업공간 비선형(코리올리+중력) 렌치 |
| $A(\theta),\; P(\theta),\; P_{\ddot{\theta}}(\theta)$ | $\mathbb{R}^{k\times n},\; \mathbb{R}^{n\times n}$ | Pfaffian 속도 제약 행렬 및 동역학 일관 토크·가속도 사영 행렬 |
| $G,\; I_{\text{rotor}},\; G^2 I_{\text{rotor}}$ | $\mathbb{R}_{>0}$ | 감속기 기어비, 모터 로터 관성, 관절 출력축에서 체감되는 반사(겉보기) 관성 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 라그랑주 정식화, Christoffel 기호, 그리고 수동성($\dot{M} - 2C$ 왜대칭성) 증명

#### Step 1: 오일러–라그랑주(Euler–Lagrange) 방정식에서 Christoffel 기호 도출
일반화 좌표 $\theta \in \mathbb{R}^n$와 그에 쌍대인 일반화 힘 $\tau \in \mathbb{R}^n$에 대해 **라그랑지안(Lagrangian)**을 운동에너지와 위치에너지의 차로 정의합니다.

$$\mathcal{L}(\theta, \dot{\theta}) = \mathcal{K}(\theta, \dot{\theta}) - \mathcal{P}(\theta)$$

강체 개방 연쇄의 운동에너지는 항상 관절 속도의 이차형식(Section 4.3에서 구성적으로 증명됨)으로 쓰입니다.

$$\mathcal{K}(\theta, \dot{\theta}) = \frac{1}{2} \dot{\theta}^\top M(\theta) \dot{\theta} = \frac{1}{2} \sum_{j=1}^{n} \sum_{k=1}^{n} M_{jk}(\theta)\,\dot{\theta}_j \dot{\theta}_k$$

여기서 $M(\theta)$는 대칭($M_{ij} = M_{ji}$)이고 양정치($\dot{\theta}^\top M(\theta)\dot{\theta} > 0, \;\forall \dot{\theta} \neq 0$)입니다. 이제 외력 $\tau_i$가 포함된 **오일러–라그랑주 방정식**에 직접 대입하여 항별로 전개합니다.

$$\tau_i = \frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{\theta}_i}\right) - \frac{\partial \mathcal{L}}{\partial \theta_i}, \qquad i = 1, \dots, n$$

1. **첫 번째 항 $\frac{\partial \mathcal{L}}{\partial \dot{\theta}_i}$ 계산**: 위치에너지 $\mathcal{P}(\theta)$는 $\dot{\theta}$에 무관하므로 $\mathcal{K}$만 미분합니다. $M_{ij} = M_{ji}$ 대칭성을 이용하면 계수 $\frac{1}{2}$이 상쇄됩니다.

$$\frac{\partial \mathcal{L}}{\partial \dot{\theta}_i} = \frac{\partial \mathcal{K}}{\partial \dot{\theta}_i} = \sum_{j=1}^{n} M_{ij}(\theta)\,\dot{\theta}_j$$

2. **시간 미분 $\frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{\theta}_i}\right)$ 계산**: 곱의 미분법과 연쇄 법칙 $\frac{d M_{ij}}{dt} = \sum_{k=1}^{n} \frac{\partial M_{ij}}{\partial \theta_k} \dot{\theta}_k$를 적용합니다.

$$\frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{\theta}_i}\right) = \sum_{j=1}^{n} M_{ij}(\theta)\,\ddot{\theta}_j + \sum_{j=1}^{n} \sum_{k=1}^{n} \frac{\partial M_{ij}(\theta)}{\partial \theta_k}\,\dot{\theta}_j \dot{\theta}_k$$

3. **두 번째 항 $-\frac{\partial \mathcal{L}}{\partial \theta_i}$ 계산**:

$$-\frac{\partial \mathcal{L}}{\partial \theta_i} = -\frac{\partial \mathcal{K}}{\partial \theta_i} + \frac{\partial \mathcal{P}}{\partial \theta_i} = -\frac{1}{2} \sum_{j=1}^{n} \sum_{k=1}^{n} \frac{\partial M_{jk}(\theta)}{\partial \theta_i}\,\dot{\theta}_j \dot{\theta}_k + \frac{\partial \mathcal{P}(\theta)}{\partial \theta_i}$$

4. **인덱스 대칭화(Symmetrization)를 통한 Christoffel 기호 도출**: 2단계의 이중합에서 더미 인덱스 $j$와 $k$를 맞바꾸어도 합은 동일하므로, 절반씩 나누어 대칭 형태로 씁니다.

$$\sum_{j,k} \frac{\partial M_{ij}}{\partial \theta_k}\,\dot{\theta}_j \dot{\theta}_k = \frac{1}{2} \sum_{j=1}^{n} \sum_{k=1}^{n} \left( \frac{\partial M_{ij}}{\partial \theta_k} + \frac{\partial M_{ik}}{\partial \theta_j} \right) \dot{\theta}_j \dot{\theta}_k$$

이를 3단계의 항과 합치면 마침내 로봇 동역학의 닫힌 성분 방정식이 완성됩니다!

$$\tau_i = \sum_{j=1}^{n} M_{ij}(\theta)\,\ddot{\theta}_j + \sum_{j=1}^{n} \sum_{k=1}^{n} \Gamma_{ijk}(\theta)\,\dot{\theta}_j \dot{\theta}_k + g_i(\theta)$$

여기서 $g_i(\theta) = \frac{\partial \mathcal{P}(\theta)}{\partial \theta_i}$는 중력 토크 성분이며, **제1종 Christoffel 기호(Christoffel Symbols of the First Kind)** $\Gamma_{ijk}(\theta)$는 다음과 같이 오직 질량 행렬 $M(\theta)$의 편미분만으로 완전히 결정됩니다.

$$\Gamma_{ijk}(\theta) = \frac{1}{2} \left( \frac{\partial M_{ij}}{\partial \theta_k} + \frac{\partial M_{ik}}{\partial \theta_j} - \frac{\partial M_{jk}}{\partial \theta_i} \right)$$

이제 **코리올리 행렬(Coriolis Matrix)** $C(\theta, \dot{\theta}) \in \mathbb{R}^{n \times n}$의 $(i,j)$ 원소를 다음과 같이 정의하면:

$$C_{ij}(\theta, \dot{\theta}) = \sum_{k=1}^{n} \Gamma_{ijk}(\theta)\,\dot{\theta}_k$$

벡터–행렬 형태의 표준 매니퓰레이터 동역학 방정식을 얻습니다.

$$M(\theta)\ddot{\theta} + C(\theta, \dot{\theta})\dot{\theta} + g(\theta) = \tau$$

- **원심력(Centripetal) vs 코리올리(Coriolis) 물리적 직관**: 이중합 $\sum_{j,k}\Gamma_{ijk}\dot{\theta}_j\dot{\theta}_k$ 중 $j = k$인 항($\dot{\theta}_j^2$)이 **원심력 항**, $j \neq k$인 교차항($\dot{\theta}_j\dot{\theta}_k$)이 **코리올리 항**입니다. 교재 Fig. 8.1~8.2의 2R 평면 로봇이 $\theta = (0, \pi/2)$에서 $\ddot{\theta} = 0$, $\dot{\theta}_1 > 0, \dot{\theta}_2 > 0$로 회전할 때, 관절 2가 안쪽으로 접히면서 끝단 질량 $m_2$가 관절 1 축에 가까워져 관성 모멘트가 감소합니다. 각속도 $\dot{\theta}_1$을 일정하게 유지하려면(피겨 스케이터가 팔을 접을 때 빨라지는 것을 막으려면) 관절 1이 **음(-)의 코리올리 토크** $-2 m_2 L_1 L_2 \sin\theta_2\,\dot{\theta}_1\dot{\theta}_2$를 걸어주어야 합니다.

#### Step 2: 핵심 정리 증명 — $\dot{M}(\theta) - 2C(\theta, \dot{\theta})$의 왜대칭성 (Passivity, Proposition 8.1)
비선형 로봇 제어(Ch. 11)의 리아푸노프(Lyapunov) 안정성 증명에서 가장 자주 쓰이는 황금 정리입니다.

**정리 (Proposition 8.1)**: $C_{ij}(\theta,\dot{\theta}) = \sum_{k=1}^n \Gamma_{ijk}(\theta)\dot{\theta}_k$로 정의된 코리올리 행렬에 대해, 행렬 $N(\theta,\dot{\theta}) \triangleq \dot{M}(\theta) - 2C(\theta,\dot{\theta})$는 **왜대칭(Skew-Symmetric)**이다. 즉, $N^\top = -N$이며 임의의 벡터 $x \in \mathbb{R}^n$에 대해 $x^\top (\dot{M} - 2C) x = 0$이다.

**증명**:
1. $\dot{M}(\theta)$의 $(i,j)$ 원소는 연쇄 법칙에 의해 $\dot{M}_{ij} = \sum_{k=1}^n \frac{\partial M_{ij}}{\partial \theta_k} \dot{\theta}_k$입니다.
2. $2 C_{ij}$는 Christoffel 기호 정의에서 계수 $\frac{1}{2}$이 정확히 사라집니다.

$$2 C_{ij} = \sum_{k=1}^{n} \left( \frac{\partial M_{ij}}{\partial \theta_k} + \frac{\partial M_{ik}}{\partial \theta_j} - \frac{\partial M_{jk}}{\partial \theta_i} \right) \dot{\theta}_k$$

3. 두 식을 빼면 첫 번째 항 $\frac{\partial M_{ij}}{\partial \theta_k}\dot{\theta}_k$가 완벽하게 소거됩니다!

$$N_{ij} = \dot{M}_{ij} - 2 C_{ij} = \sum_{k=1}^{n} \left( \frac{\partial M_{jk}}{\partial \theta_i} - \frac{\partial M_{ik}}{\partial \theta_j} \right) \dot{\theta}_k$$

4. 인덱스 $i$와 $j$를 맞바꾸고 $M$의 대칭성($M_{ik} = M_{ki}, M_{jk} = M_{kj}$)을 확인하면 정확히 부호가 반전됩니다.

$$N_{ji} = \sum_{k=1}^{n} \left( \frac{\partial M_{ik}}{\partial \theta_j} - \frac{\partial M_{jk}}{\partial \theta_i} \right) \dot{\theta}_k = -N_{ij} \qquad \square$$

- **물리적 의미 (에너지 보존과 수동성)**: 운동에너지 $\mathcal{K} = \frac{1}{2}\dot{\theta}^\top M(\theta)\dot{\theta}$의 시간 미분을 구해봅시다.

$$\frac{d\mathcal{K}}{dt} = \dot{\theta}^\top M\ddot{\theta} + \frac{1}{2}\dot{\theta}^\top \dot{M}\dot{\theta} = \dot{\theta}^\top (\tau - C\dot{\theta} - g) + \frac{1}{2}\dot{\theta}^\top \dot{M}\dot{\theta} = \dot{\theta}^\top(\tau - g) + \frac{1}{2}\underbrace{\dot{\theta}^\top (\dot{M} - 2C)\dot{\theta}}_{= 0}$$

즉, $\frac{d}{dt}(\mathcal{K} + \mathcal{P}) = \dot{\theta}^\top \tau$가 성립합니다! **원심력과 코리올리 힘은 시스템의 총 역학적 에너지를 생성하거나 소멸시키지 않는다(Workless)**는 에너지 보존 법칙의 행렬적 표현입니다.

---

### 4.2 트위스트–렌치 형태의 단일 강체 동역학 (Single Rigid Body Dynamics)

뉴턴–오일러 재귀 알고리즘의 기본 블록은 **단일 강체**의 6차원 운동 방정식입니다.

#### Step 1: 질량중심 프레임 $\{b\}$에서의 뉴턴 법칙 & 오일러 방정식 유도
강체를 수많은 점질량 $m_i$ (총질량 $m = \sum_i m_i$)의 강체 결합으로 모델링합니다. 바디 프레임 $\{b\}$의 원점을 **질량중심(Center of Mass, CoM)**에 두면 고정 위치 벡터 $r_i \in \mathbb{R}^3$은 $\sum_i m_i r_i = 0$ (따라서 $\sum_i m_i [r_i] = 0$)을 만족합니다.

순간적으로 바디 프레임 $\{b\}$와 일치하는 관성 프레임에서 점질량 $i$의 궤적 $p_i(t)$가 바디 트위스트 $\mathcal{V}_b = (\omega_b, v_b)^\top$로 움직일 때 속도와 가속도는 다음과 같습니다.

$$\dot{p}_i = v_b + \omega_b \times p_i$$

$$\ddot{p}_i = \dot{v}_b + \dot{\omega}_b \times p_i + \omega_b \times (v_b + \omega_b \times p_i) = \dot{v}_b + [\dot{\omega}_b]r_i + [\omega_b]v_b + [\omega_b]^2 r_i$$

점질량 힘 $f_i = m_i \ddot{p}_i$와 모멘트 $m_i = [r_i] f_i$를 모든 질량에 대해 합산합니다.

1. **선형 동역학 (Newton's Equation)**: $\sum_i m_i [r_i] = 0$ 덕분에 $[\dot{\omega}_b]r_i = -[r_i]\dot{\omega}_b$와 $[\omega_b]^2 r_i = -[\omega_b][r_i]\omega_b$ 항이 깔끔하게 사라집니다.

$$f_b = \sum_i f_i = m \left( \dot{v}_b + [\omega_b] v_b \right)$$

(회전하는 바디 프레임에서 일정한 $v_b$로 움직이려면 관성 프레임에서는 속도 방향이 계속 꺾이므로 구심항 $m[\omega_b]v_b$가 나타납니다.)

2. **회전 동역학 (Euler's Equation)**: 합 모멘트 $m_b = \sum_i [r_i] f_i$에서도 $\sum_i m_i [r_i] = 0$에 의해 $\dot{v}_b, [\omega_b]v_b$ 항이 소거됩니다! 남은 두 항에 왜대칭 행렬 항등식 $[a]b = -[b]a$와 $[a][b] = ([b][a])^\top$ (그리고 야코비/외적 성질 $[r_i][\omega_b]^2 r_i = -[\omega_b][r_i]^2 \omega_b$)을 적용합니다.

$$m_b = \sum_i m_i [r_i]\left( [\dot{\omega}_b] r_i + [\omega_b]^2 r_i \right) = \left( -\sum_i m_i [r_i]^2 \right) \dot{\omega}_b + [\omega_b] \left( -\sum_i m_i [r_i]^2 \right) \omega_b$$

여기서 대칭 양정치 **회전 관성 행렬(Rotational Inertia Matrix)** $\mathcal{I}_b \triangleq -\sum_i m_i [r_i]^2 \in \mathbb{R}^{3\times 3}$을 정의하면 유명한 **오일러 방정식(Euler's Equation)**을 얻습니다.

$$m_b = \mathcal{I}_b \dot{\omega}_b + [\omega_b] \mathcal{I}_b \omega_b = \mathcal{I}_b \dot{\omega}_b + \omega_b \times (\mathcal{I}_b \omega_b)$$

- **주관성축(Principal Axes) & 슈타이너 정리(Steiner's Theorem)**:
  - 회전 변환 $R_{bc}$에 대해 운동에너지 불변 $\frac{1}{2}\omega_c^\top \mathcal{I}_c \omega_c = \frac{1}{2}\omega_b^\top \mathcal{I}_b \omega_b$으로부터 $\mathcal{I}_c = R_{bc}^\top \mathcal{I}_b R_{bc}$이며, $\mathcal{I}_b$의 고유벡터 축에 프레임을 정렬하면 $\mathcal{I}_b = \text{diag}(I_{xx}, I_{yy}, I_{zz})$로 대각화됩니다.
  - 질량중심에서 벡터 $q \in \mathbb{R}^3$만큼 평행 이동한 점에서의 관성 텐서는 **슈타이너 정리**(평행축 정리의 3D 텐서 일반화)로 주어집니다: $\mathcal{I}_q = \mathcal{I}_b + m(q^\top q I - q q^\top)$.

#### Step 2: 6차원 공간 관성 $\mathcal{G}_b$와 리 괄호 $[\text{ad}_{\mathcal{V}_b}]$로의 통합
뉴턴 방정식과 오일러 방정식을 6×1 블록 벡터로 나란히 쌓아봅시다.

$$\begin{bmatrix} m_b \\ f_b \end{bmatrix} = \begin{bmatrix} \mathcal{I}_b & 0 \\ 0 & m I \end{bmatrix} \begin{bmatrix} \dot{\omega}_b \\ \dot{v}_b \end{bmatrix} + \begin{bmatrix} [\omega_b] & 0 \\ 0 & [\omega_b] \end{bmatrix} \begin{bmatrix} \mathcal{I}_b & 0 \\ 0 & m I \end{bmatrix} \begin{bmatrix} \omega_b \\ v_b \end{bmatrix}$$

여기서 놀라운 대수적 트릭이 쓰입니다! $[v_b](m v_b) = m (v_b \times v_b) = 0$이므로 오른쪽 위 블록의 $0$을 $[v_b]$로 채워 넣어도 등식이 정확히 유지됩니다! 그리고 왜대칭 행렬의 전치 성질 $[a] = -[a]^\top$를 적용하면:

$$\begin{bmatrix} [\omega_b] & [v_b] \\ 0 & [\omega_b] \end{bmatrix} = -\begin{bmatrix} [\omega_b] & 0 \\ [v_b] & [\omega_b] \end{bmatrix}^\top = -[\text{ad}_{\mathcal{V}_b}]^\top$$

이 행렬 $[\text{ad}_{\mathcal{V}}]$는 단순한 우연이 아니라, 두 트위스트의 행렬 교환자 $[\mathcal{V}_1][\mathcal{V}_2] - [\mathcal{V}_2][\mathcal{V}_1]$으로 정의되는 **$se(3)$ 리 괄호(Lie Bracket)**의 6×6 행렬 표현입니다!

$$[\text{ad}_{\mathcal{V}}] = \begin{bmatrix} [\omega] & 0 \\ [v] & [\omega] \end{bmatrix} \in \mathbb{R}^{6 \times 6}, \qquad \mathcal{G}_b = \begin{bmatrix} \mathcal{I}_b & 0 \\ 0 & m I \end{bmatrix} \in \mathbb{R}^{6 \times 6}$$

결과적으로 뉴턴과 오일러의 방정식은 단 한 줄의 **6차원 공간 강체 동역학 방정식**으로 완벽히 통합됩니다!

$$\mathcal{F}_b = \mathcal{G}_b \dot{\mathcal{V}}_b - [\text{ad}_{\mathcal{V}_b}]^\top \mathcal{G}_b \mathcal{V}_b$$

- **공간 운동량(Spatial Momentum)** $\mathcal{P}_b = \mathcal{G}_b \mathcal{V}_b$와 **운동에너지** $\mathcal{K} = \frac{1}{2}\mathcal{V}_b^\top \mathcal{G}_b \mathcal{V}_b$.
- **좌표계 불변성 (일반화 슈타이너 정리)**: 질량중심이 아닌 임의의 프레임 $\{a\}$에서도 운동에너지 불변 $\frac{1}{2}\mathcal{V}_a^\top \mathcal{G}_a \mathcal{V}_a = \frac{1}{2}([\text{Ad}_{T_{ba}}]\mathcal{V}_a)^\top \mathcal{G}_b ([\text{Ad}_{T_{ba}}]\mathcal{V}_a)$로부터 공간 관성을 다음처럼 변환하면:

$$\mathcal{G}_a = [\text{Ad}_{T_{ba}}]^\top \mathcal{G}_b [\text{Ad}_{T_{ba}}]$$

비대각 블록에 질량중심 오프셋이 자동으로 포함되며, 동역학 방정식의 형태는 **임의의 프레임 $\{a\}$에서도 100% 동일**하게 유지됩니다: $\mathcal{F}_a = \mathcal{G}_a \dot{\mathcal{V}}_a - [\text{ad}_{\mathcal{V}_a}]^\top \mathcal{G}_a \mathcal{V}_a$.

---

### 4.3 $O(n)$ 재귀 뉴턴–오일러 알고리즘 (RNEA) 및 블록 행렬 닫힌 해

이제 $n$개의 링크로 이루어진 개방 연쇄에 위 6차원 강체 방정식을 연결합니다.
- 프레임 설정: 베이스 $\{0\}$, 각 링크 $i \in \{1,\dots,n\}$의 질량중심 프레임 $\{i\}$, 말단 프레임 $\{n+1\}$(링크 $n$에 고정).
- 홈 위치($\theta = 0$) 변환 $M_{i,i-1} = M_i^{-1} M_{i-1}$, 관절 $i$의 스크류 축을 링크 $\{i\}$에서 표현한 상수 벡터 $\mathcal{A}_i = \text{Ad}_{M_i^{-1}}(\mathcal{S}_i) \in \mathbb{R}^6$.
- 인접 링크 간 상대 변환: $T_{i,i-1}(\theta_i) = e^{-[\mathcal{A}_i]\theta_i} M_{i,i-1}$.

#### Step 1: 전방 재귀 (Forward Pass, $i = 1 \to n$) — 속도 및 가속도 전파
링크 $i$의 바디 트위스트 $\mathcal{V}_i$는 부모 링크 $i-1$의 트위스트를 프레임 $\{i\}$로 변환한 것과 관절 $i$가 추가하는 상대 트위스트의 합입니다.

$$\mathcal{V}_i = \text{Ad}_{T_{i,i-1}}(\mathcal{V}_{i-1}) + \mathcal{A}_i \dot{\theta}_i$$

양변을 시간 미분하여 가속도 $\dot{\mathcal{V}}_i$를 구할 때, 핵심은 시변 행렬 $[\text{Ad}_{T_{i,i-1}(\theta_i)}]$의 시간 미분입니다. $T_{i,i-1} = e^{-[\mathcal{A}_i]\theta_i} M_{i,i-1}$이므로 $\dot{T}_{i,i-1} T_{i,i-1}^{-1} = -[\mathcal{A}_i]\dot{\theta}_i$가 되며, 이를 직접 미분 전개하면(교재 p. 292):

$$\frac{d}{dt}\left( [\text{Ad}_{T_{i,i-1}}] \right) \mathcal{V}_{i-1} = -[\text{ad}_{\mathcal{A}_i \dot{\theta}_i}]\,[\text{Ad}_{T_{i,i-1}}]\mathcal{V}_{i-1} = -[\text{ad}_{\mathcal{A}_i \dot{\theta}_i}](\mathcal{V}_i - \mathcal{A}_i \dot{\theta}_i) = -[\text{ad}_{\mathcal{A}_i \dot{\theta}_i}]\mathcal{V}_i = [\text{ad}_{\mathcal{V}_i}] \mathcal{A}_i \dot{\theta}_i$$

(마지막 등호는 리 괄호의 반대칭성 $[\text{ad}_{X}]Y = -[\text{ad}_{Y}]X$ 및 $[\text{ad}_{X}]X = 0$을 사용!)
따라서 링크 가속도의 정확한 재귀 공식이 완성됩니다.

$$\dot{\mathcal{V}}_i = \text{Ad}_{T_{i,i-1}}(\dot{\mathcal{V}}_{i-1}) + [\text{ad}_{\mathcal{V}_i}] \mathcal{A}_i \dot{\theta}_i + \mathcal{A}_i \ddot{\theta}_i$$

- **중력 처리의 기발한 트릭 (아인슈타인 등가 원리)**: 모든 링크에 중력을 따로 더하는 대신, **베이스 $\{0\}$가 중력 반대 방향으로 가속도 $\dot{\mathcal{V}}_0 = (0, -g)$를 받으며 가속 상승한다**고 초기화합니다! 그러면 전방 재귀가 자동으로 모든 링크의 프레임 $\{i\}$로 중력 가속도를 정확히 회전·전파해 줍니다.

#### Step 2: 후방 재귀 (Backward Pass, $i = n \to 1$) — 렌치 균형 및 관절 토크 투영
링크 $i$의 자유 물체도에서 링크 $i$에 작용하는 순(Net) 렌치는 부모 관절 $i$로부터 받는 렌치 $\mathcal{F}_i$에서, 링크 $i$가 자식 링크 $i+1$에 가하는 렌치의 반작용 $-\text{Ad}_{T_{i+1,i}}^\top(\mathcal{F}_{i+1})$을 더한 것입니다(말단 $i=n$에서는 환경에 가하는 렌치 $\mathcal{F}_{n+1} = \mathcal{F}_{\text{tip}}$). 이것이 단일 강체 동역학과 같아야 합니다.

$$\mathcal{G}_i \dot{\mathcal{V}}_i - [\text{ad}_{\mathcal{V}_i}]^\top \mathcal{G}_i \mathcal{V}_i = \mathcal{F}_i - \text{Ad}_{T_{i+1,i}}^\top(\mathcal{F}_{i+1})$$

미지수 $\mathcal{F}_i$에 대해 정리하고, 1-DoF 관절 $i$의 구속 구조가 5개 직교 방향 반력을 "공짜로" 떠받치므로 구동기가 담당해야 할 스칼라 토크는 스크류 축 $\mathcal{A}_i$로의 내적(투영)으로 얻습니다.

$$\mathcal{F}_i = \text{Ad}_{T_{i+1,i}}^\top(\mathcal{F}_{i+1}) + \mathcal{G}_i \dot{\mathcal{V}}_i - [\text{ad}_{\mathcal{V}_i}]^\top \mathcal{G}_i \mathcal{V}_i$$

$$\tau_i = \mathcal{F}_i^\top \mathcal{A}_i$$

- **계산 복잡도**: 전방 $n$회 + 후방 $n$회 반복에 각 스텝이 고정 크기 $6 \times 6$ 행렬 연산뿐이므로 전체 역동역학 계산량은 정확히 **$O(n)$**입니다.

#### Step 3: 닫힌 형태(Closed-Form) 블록 행렬 표현 & 질량 행렬의 구성적 증명
1. **질량 행렬의 구성적 증명**: 링크 $i$의 바디 자코비안 $J_{ib}(\theta) \in \mathbb{R}^{6 \times n}$(뒤쪽 $n-i$개 열은 0으로 패딩)에 대해 $\mathcal{V}_i = J_{ib}(\theta)\dot{\theta}$이므로 총 운동에너지는 다음과 같습니다.

$$\mathcal{K} = \frac{1}{2}\sum_{i=1}^{n} \mathcal{V}_i^\top \mathcal{G}_i \mathcal{V}_i = \frac{1}{2}\dot{\theta}^\top \left( \sum_{i=1}^{n} J_{ib}^\top(\theta) \mathcal{G}_i J_{ib}(\theta) \right) \dot{\theta} \implies M(\theta) = \sum_{i=1}^{n} J_{ib}^\top(\theta) \mathcal{G}_i J_{ib}(\theta)$$

2. **RNEA의 블록 행렬 조립**: $\mathcal{V} = [\mathcal{V}_1^\top, \dots, \mathcal{V}_n^\top]^\top \in \mathbb{R}^{6n}$, $\mathcal{F} \in \mathbb{R}^{6n}$, 블록 대각 행렬 $\mathcal{A} = \text{blkdiag}(\mathcal{A}_i) \in \mathbb{R}^{6n \times n}$, $\mathcal{G} = \text{blkdiag}(\mathcal{G}_i) \in \mathbb{R}^{6n \times 6n}$, 그리고 부대각(Subdiagonal)에 $[\text{Ad}_{T_{i,i-1}}]$만 들어 있는 멱영 행렬(Nilpotent Matrix, $\mathcal{W}^n = 0$) $\mathcal{W}(\theta) \in \mathbb{R}^{6n \times 6n}$을 정의합니다. 그러면 RNEA의 모든 재귀식은 단 4개의 행렬 방정식으로 압축됩니다!

$$\mathcal{V} = \mathcal{W}\mathcal{V} + \mathcal{A}\dot{\theta} + \mathcal{V}_{\text{base}}, \qquad \dot{\mathcal{V}} = \mathcal{W}\dot{\mathcal{V}} + \mathcal{A}\ddot{\theta} - [\text{ad}_{\mathcal{A}\dot{\theta}}](\mathcal{W}\mathcal{V} + \mathcal{V}_{\text{base}}) + \dot{\mathcal{V}}_{\text{base}}$$

$$\mathcal{F} = \mathcal{W}^\top \mathcal{F} + \mathcal{G}\dot{\mathcal{V}} - [\text{ad}_{\mathcal{V}}]^\top \mathcal{G}\mathcal{V} + \mathcal{F}_{\text{tip}}, \qquad \tau = \mathcal{A}^\top \mathcal{F}$$

$\mathcal{W}$가 멱영이므로 $\mathcal{L}(\theta) \triangleq (I - \mathcal{W}(\theta))^{-1} = I + \mathcal{W} + \dots + \mathcal{W}^{n-1}$는 하삼각 블록 행렬(원소 $[\text{Ad}_{T_{i,j}}],\; i \ge j$)로 명시적으로 구해집니다. 이를 대입해 정리하면($\mathcal{V}_{\text{base}} = 0$일 때) $M, c, g$의 완벽한 닫힌 행렬 표현을 얻습니다.

$$M(\theta) = \mathcal{A}^\top \mathcal{L}^\top(\theta) \mathcal{G} \mathcal{L}(\theta) \mathcal{A}$$

$$c(\theta, \dot{\theta}) = -\mathcal{A}^\top \mathcal{L}^\top(\theta) \left( \mathcal{G}\mathcal{L}(\theta)[\text{ad}_{\mathcal{A}\dot{\theta}}]\mathcal{W}(\theta) + [\text{ad}_{\mathcal{V}}]^\top \mathcal{G} \right) \mathcal{L}(\theta)\mathcal{A}\dot{\theta}$$

$$g(\theta) = \mathcal{A}^\top \mathcal{L}^\top(\theta) \mathcal{G} \mathcal{L}(\theta) \dot{\mathcal{V}}_{\text{base}}$$

#### Step 4: 순동역학 (Forward Dynamics)과 시뮬레이션
주어진 상태 $(\theta, \dot{\theta})$, 인가 토크 $\tau$, 말단 외력 $\mathcal{F}_{\text{tip}}$로부터 관절 가속도 $\ddot{\theta}$를 구하는 **순동역학**은 선형 시스템 $M(\theta)\ddot{\theta} = \tau - h(\theta,\dot{\theta}) - J^\top(\theta)\mathcal{F}_{\text{tip}}$을 푸는 문제입니다.

$$\ddot{\theta} = M^{-1}(\theta)\left( \tau - h(\theta,\dot{\theta}) - J^\top(\theta)\mathcal{F}_{\text{tip}} \right)$$

- **RNEA를 이용한 실용적 계산법**:
  1. $h(\theta,\dot{\theta}) + J^\top \mathcal{F}_{\text{tip}}$는 $\ddot{\theta} = 0$을 넣어 RNEA를 **1회** 호출하면 즉시 얻습니다.
  2. $M(\theta)$의 $j$번째 열은 $g=0, \dot{\theta}=0, \mathcal{F}_{\text{tip}}=0$이고 $\ddot{\theta} = e_j$($j$번째 원소만 1인 단위 벡터)를 넣어 RNEA를 **$n$회** 호출해 조립합니다(총 $O(n^2)$).
  3. Cholesky 분해 등으로 $M\ddot{\theta} = b$를 풀고($O(n^3)$), Euler 적분 또는 4차 Runge–Kutta(RK4)로 다음 스텝 $(\theta, \dot{\theta})$을 적분합니다. (참고: Featherstone의 Articulated-Body Algorithm(ABA)을 쓰면 순동역학도 $O(n)$으로 풀 수 있습니다.)

---

### 4.4 작업공간 동역학 (Task-Space Dynamics)

말단 장치의 위치·힘을 직접 제어할 때는 관절 가속도 $\ddot{\theta}$ 대신 **말단 트위스트 미분 $\dot{\mathcal{V}}$**와 **말단 렌치 $\mathcal{F}$**로 동역학을 다시 쓰는 것이 훨씬 자연스럽습니다(Khatib의 Operational-Space Formulation).

#### 단계별 유도 (6-DoF 가역 자코비안 $J(\theta)$ 기준)
말단 트위스트 $\mathcal{V} = J(\theta)\dot{\theta}$를 시간 미분하면 $\dot{\mathcal{V}} = \dot{J}(\theta)\dot{\theta} + J(\theta)\ddot{\theta}$입니다. $J(\theta)$가 가역인 형상에서 $\dot{\theta}$와 $\ddot{\theta}$에 대해 풀면:

$$\dot{\theta} = J^{-1}\mathcal{V}, \qquad \ddot{\theta} = J^{-1}\dot{\mathcal{V}} - J^{-1}\dot{J} J^{-1}\mathcal{V}$$

이를 관절 동역학 $\tau = M(\theta)\ddot{\theta} + h(\theta, \dot{\theta})$에 대입하고 양변 왼쪽에 $J^{-\top}$를 곱합니다. 정역학 관계 $\tau = J^\top \mathcal{F} \iff \mathcal{F} = J^{-\top}\tau$를 적용하면 작업공간 동역학이 도출됩니다!

$$\Lambda(\theta)\dot{\mathcal{V}} + \eta(\theta, \mathcal{V}) = \mathcal{F}$$

여기서 작업공간 유효 관성 행렬 $\Lambda(\theta)$와 비선형 렌치 $\eta(\theta, \mathcal{V})$는 다음과 같습니다.

$$\Lambda(\theta) = J^{-\top}(\theta) M(\theta) J^{-1}(\theta) = \left( J(\theta) M^{-1}(\theta) J^\top(\theta) \right)^{-1}$$

$$\eta(\theta, \mathcal{V}) = J^{-\top}(\theta) h(\theta, J^{-1}\mathcal{V}) - \Lambda(\theta)\dot{J}(\theta) J^{-1}\mathcal{V}$$

- **잉여 자유도($n > 6$)로의 일반화**: $J \in \mathbb{R}^{6 \times n}$이 정방 행렬이 아닐 때는 $J^{-1}$이 존재하지 않지만, $\Lambda(\theta) = (J M^{-1} J^\top)^{-1}$ 형태는 $J$가 행 풀랭크(Row Full Rank)이기만 하면 그대로 성립합니다!
- **물리적 직관 (말단 유효 질량 타원체)**: $\dot{\theta} = 0$일 때 사람이 손으로 로봇 끝단을 잡고 힘 $\mathcal{F}$를 가하면 로봇은 $\Lambda(\theta)$만큼의 방향 의존적 질량으로 저항합니다. 교재 Fig. 8.4처럼 2R 로봇이 $(0^\circ, 90^\circ)$에 있을 때는 $\Lambda = \text{diag}(1, 2)$이므로 $\hat{y}$로 밀면 $m_1+m_2=2$를 느끼고 $\hat{x}$로 밀면 $m_2=1$만 느끼며, $(0^\circ, 150^\circ)$에서는 비대각 항 때문에 **힘을 준 방향과 말단이 가속되는 방향이 어긋납니다!**

---

### 4.5 구속 동역학 (Constrained Dynamics)과 사영 행렬 $P(\theta)$

로봇이 문손잡이를 잡거나, 펜 끝으로 종이 위를 누르며 그리거나, 보행 로봇의 발이 지면에 닿으면 $k$개의 Pfaffian 속도 제약이 걸립니다.

$$A(\theta)\dot{\theta} = 0, \qquad A(\theta) \in \mathbb{R}^{k \times n} \;\; (\text{full row rank } k)$$

#### 단계별 유도 (라그랑주 승수 $\lambda$ 소거와 동역학 일관 사영)
1. **일을 하지 않는 구속력 (Workless Constraint Forces)**: 마찰이 없다면 구속 반력 $\tau_{\text{con}}$은 허용된 모든 속도 $\dot{\theta}$에 대해 일률이 $0$이어야 합니다($\tau_{\text{con}}^\top \dot{\theta} = 0$). 따라서 $\tau_{\text{con}}$은 $A(\theta)$의 행공간에 놓여야 하며, 라그랑주 승수 $\lambda \in \mathbb{R}^k$를 이용해 $\tau_{\text{con}} = A^\top(\theta)\lambda$로 표현됩니다.

$$\tau = M(\theta)\ddot{\theta} + h(\theta, \dot{\theta}) + A^\top(\theta)\lambda, \qquad A(\theta)\dot{\theta} = 0$$

로봇은 $n - k$개의 **운동 자유도**와 $k$개의 **힘 자유도**($A^\top \lambda$)를 갖습니다.
2. **가속도 수준 제약과 $\lambda$ 해석적 해**: 제약식 $A(\theta)\dot{\theta} = 0$을 시간 미분하면 $\dot{A}\dot{\theta} + A\ddot{\theta} = 0$입니다. 동역학에서 $\ddot{\theta} = M^{-1}(\tau - h - A^\top \lambda)$를 구해 $A\ddot{\theta} = -\dot{A}\dot{\theta}$에 대입합니다.

$$A M^{-1}(\tau - h - A^\top \lambda) = -\dot{A}\dot{\theta} \quad (\text{또는 } A\ddot{\theta} \text{ 그대로 유지})$$

$A M^{-1} A^\top \in \mathbb{R}^{k \times k}$는 $M$이 SPD이고 $A$가 행 풀랭크이므로 반드시 가역입니다! 따라서 $\lambda$를 닫힌 형태로 풀 수 있습니다.

$$\lambda = \left( A M^{-1} A^\top \right)^{-1} \left( A M^{-1}(\tau - h) - A\ddot{\theta} \right) = \left( A M^{-1} A^\top \right)^{-1} \left( A M^{-1}(\tau - h) + \dot{A}\dot{\theta} \right)$$

3. **동역학 일관 사영 행렬(Dynamically Consistent Projection) $P(\theta)$와 $P_{\ddot{\theta}}(\theta)$**:
$\lambda$의 첫 번째 식을 원래 동역학 $\tau - M\ddot{\theta} - h = A^\top \lambda$에 대입하고 정리하면 $\lambda$가 완전히 소거됩니다!

$$P(\theta)\,\tau = P(\theta)\left( M(\theta)\ddot{\theta} + h(\theta, \dot{\theta}) \right)$$

여기서 **토크 사영 행렬** $P(\theta) \in \mathbb{R}^{n \times n}$ (랭크 $n-k$, 멱등 $P^2 = P$)은 다음과 같습니다.

$$P(\theta) = I - A^\top \left( A M^{-1} A^\top \right)^{-1} A M^{-1}$$

양변 왼쪽에 $M^{-1}$을 곱하고 $M^{-1} P = P_{\ddot{\theta}} M^{-1}$ 관계를 이용하면 순동역학용 **가속도 사영 행렬** $P_{\ddot{\theta}}(\theta)$ 형태를 얻습니다.

$$P_{\ddot{\theta}}(\theta)\,\ddot{\theta} = P_{\ddot{\theta}}(\theta) M^{-1}(\theta)\left( \tau - h(\theta, \dot{\theta}) \right), \qquad P_{\ddot{\theta}}(\theta) = M^{-1} P M = I - M^{-1} A^\top \left( A M^{-1} A^\top \right)^{-1} A$$

- **물리적 의미**:
  - $P(\theta)\tau$는 전체 인가 토크 중 구속 벽을 미는 데 쓰이는 성분 $(I - P)\tau$을 제거하고 **실제로 로봇을 가속시키는 유효 토크 성분**만 남깁니다.
  - $P_{\ddot{\theta}}(\theta)\ddot{\theta}$는 구속을 위반하는 가속도 성분을 제거하고 제약 다양체에 접하는 허용 가속도만 추출합니다(단, 위 식에서 $A\ddot{\theta} = -\dot{A}\dot{\theta}$가 $0$이 아닐 때는 우변에 곡률 가속도 보정항 $-M^{-1}A^\top (A M^{-1} A^\top)^{-1}\dot{A}\dot{\theta}$가 동반됩니다).

---

### 4.6 구동기, 감속기, 그리고 반사 관성 (Reflected / Apparent Inertia)

실제 로봇의 관절은 이상적인 토크 소스가 아니라 **DC 모터 + 감속기(Gearhead) + 마찰**로 이루어집니다.

#### Step 1: DC 모터 방정식 및 속도–토크 곡선
모터 토크는 전류에 비례($\tau_{\text{motor}} = k_t I$)하며, 전력 평형 $I V = \tau w + I^2 R + L I \frac{dI}{dt}$로부터 전압 방정식을 얻습니다.

$$V = k_t w + I R + L \frac{dI}{dt}$$

정상 상태($L\frac{dI}{dt} \approx 0$)에서 역기전력(Back-EMF) $k_t w$ 때문에 모터 속도는 토크에 따라 선형 감소합니다: $w = \frac{V}{k_t} - \frac{R}{k_t^2}\tau$. 최대 전압 $V_{\max}$에서 무부하 속도 $w_0 = V_{\max}/k_t$와 구속 토크(Stall Torque) $\tau_{\text{stall}} = k_t V_{\max}/R$가 정해집니다.

#### Step 2: 기어비 $G$와 반사 관성 $G^2 I_{\text{rotor}}$의 유도
일반 DC 모터는 고속·저토크이므로 기어비 $G \gg 1$인 감속기를 붙여 토크를 키우고 속도를 낮춥니다(효율 $\eta \le 1$).

$$w_{\text{gear}} = \frac{w_{\text{motor}}}{G}, \qquad \tau_{\text{gear}} = \eta G \tau_{\text{motor}}$$

이제 관절 출력축이 각속도 $\dot{\theta}$로 돌 때, 감속기 뒤쪽의 모터 로터는 **$G$배 빠른 각속도 $G\dot{\theta}$**로 회전합니다! 로터의 회전축 관성 모멘트를 $I_{\text{rotor}}$라 하면, 링크와 로터의 합 운동에너지는 다음과 같습니다.

$$\mathcal{K}_{\text{joint}} = \frac{1}{2} I_{\text{link}} \dot{\theta}^2 + \frac{1}{2} I_{\text{rotor}} (G \dot{\theta})^2 = \frac{1}{2} \left( \underbrace{I_{\text{link}} + G^2 I_{\text{rotor}}}_{I_{\text{app}}\text{ (겉보기/반사 관성)}} \right) \dot{\theta}^2$$

$$I_{\text{app}} = I_{\text{link}} + G^2 I_{\text{rotor}}$$

#### Step 3: 고감속비 $G$의 양날의 검 — 동역학 비결합 vs 역구동성(Backdrivability) 상실
- **장점 (동역학 대각화 & 비결합)**: $I_{\text{rotor}}$ 자체는 매우 작지만 **$G^2$배**로 증폭됩니다! 예컨대 $G=100$이면 $G^2 = 10{,}000$배가 됩니다. 교재 2R 로봇 예시($I_{\text{rotor}}=0.00125$)에서 $G=10$일 때 질량 행렬의 대각 원소는 $4.13 + 2\cos\theta_2$와 $1.13$으로 비대각 결합항 $1.01+\cos\theta_2$가 매우 크지만, $G=100$이 되면 대각 원소가 $16.5 + 2\cos\theta_2$와 $13.5$로 압도적으로 커집니다! 즉, **고감속비 로봇은 $M(\theta)$가 거의 대각 상수 행렬이 되어 관절 간 동역학 결합(Coupling)과 형상 변화의 영향이 크게 희석**되므로 단순한 독립 PID 관절 제어만으로도 높은 위치 정밀도를 냅니다(전통 산업용 로봇 팔의 비결).
- **치명적 단점 (역구동성 상실 & 충격 취약성)**: 반대로 외부에서 로봇 링크나 발에 충격을 가하면(예: 4족 로봇이 착지하거나 협동 로봇이 사람과 충돌), 외력은 **$G^2 I_{\text{rotor}}$라는 거대한 관성 벽**과 증가된 기어 마찰에 정면으로 부딪힙니다! 이로 인해 손으로 밀어도 움직이지 않는 **비역구동(Non-Backdrivable)** 상태가 되며, 감속기 치아가 충격으로 파손되고 정밀한 힘/토크 제어가 어려워집니다.
- **현대 로보틱스의 해법**: 이 $G^2$ 법칙 때문에 MIT Cheetah 같은 현대 동적 보행 로봇은 $G \approx 6 \sim 10$의 저감속비 **준직접구동(Quasi-Direct Drive, QDD)**을 채택해 반사 관성을 최소화하고, ANYmal([[paper-2019-hwangbo-legged-rl]]) 등은 고감속비 기어 뒤에 스프링을 직렬로 넣어 충격을 차단하는 **직렬 탄성 액추에이터(SEA)**를 사용합니다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 코리올리 행렬 $C(\theta, \dot{\theta})$는 유일하게 정해지는가? 만약 Christoffel 기호 대신 다른 $C'(\theta, \dot{\theta})$를 잡아도 $C'\dot{\theta} = c(\theta,\dot{\theta})$가 성립한다면 $\dot{M} - 2C'$도 여전히 왜대칭일까?**
> - *생각해볼 점*: 주어진 벡터 $c(\theta, \dot{\theta})$를 행렬과 벡터의 곱 $C(\theta,\dot{\theta})\dot{\theta}$로 분해하는 방법은 사실 무수히 많습니다($n \ge 2$일 때 $C'$에 임의의 왜대칭 행렬 $S(\theta,\dot{\theta})$이나 $\dot{\theta}$에 직교하는 항을 더할 수 있음). 아무 $C'$나 써도 Proposition 8.1이 성립할까요?
> - *핵심 힌트 및 해설*: **아닙니다!** 예컨대 2R 로봇에서 $c_1 = -m_2 L_1 L_2 s_2 (2\dot{\theta}_1 \dot{\theta}_2 + \dot{\theta}_2^2)$의 $-2\dot{\theta}_1\dot{\theta}_2$ 항을 $C_{11}\dot{\theta}_1$ 쪽에 몰아넣을 수도 있고($C_{11} = -2 m_2 L_1 L_2 s_2 \dot{\theta}_2, C_{12} = -m_2 L_1 L_2 s_2 \dot{\theta}_2$), Christoffel 기호처럼 절반씩 나눌 수도 있습니다($C_{11} = -m_2 L_1 L_2 s_2 \dot{\theta}_2, C_{12} = -m_2 L_1 L_2 s_2(\dot{\theta}_1 + \dot{\theta}_2)$). 두 행렬 모두 $C\dot{\theta} = c$를 만족하지만, **직접 $\dot{M} - 2C$를 계산해 보면 오직 Christoffel 기호로 구성한 $C$만이 모든 $(\theta, \dot{\theta})$에서 $\dot{M} - 2C$를 정확히 왜대칭으로 만듭니다!** (단, 어떤 $C'$를 쓰더라도 $\dot{\theta}^\top (\dot{M} - 2C')\dot{\theta} = 0$인 스칼라 에너지 보존은 성립하지만, 비선형 적응 제어나 패시비티 제어기 증명에서는 임의의 오차 벡터 $e$에 대해 $e^\top(\dot{M}-2C)e = 0$가 필요하므로 반드시 Christoffel 행렬 $C$를 써야 합니다.)

> **고민 2. 단일 강체 동역학 $\mathcal{F}_b = \mathcal{G}_b \dot{\mathcal{V}}_b - [\text{ad}_{\mathcal{V}_b}]^\top \mathcal{G}_b \mathcal{V}_b$에서 왜 $[\text{ad}_{\mathcal{V}_b}]$에 전치($\top$)와 마이너스 부호가 붙는가?**
> - *생각해볼 점*: 3차원 오일러 방정식 $m_b = \mathcal{I}_b \dot{\omega}_b + [\omega_b]\mathcal{I}_b \omega_b$에는 $+$ 부호가 붙어 있는데, 6차원 식에는 왜 $-[\text{ad}_{\mathcal{V}_b}]^\top$가 붙어 있을까요? 그리고 이 식을 기하학적으로 어떻게 해석할 수 있을까요?
> - *핵심 힌트 및 해설*: 첫째, 대수적으로 $[\omega_b] = -[\omega_b]^\top$이므로 3차원 회전식도 $m_b = \mathcal{I}_b \dot{\omega}_b - [\omega_b]^\top \mathcal{I}_b \omega_b$로 쓸 수 있고, 6차원에서는 하삼각 블록 행렬 $[\text{ad}_{\mathcal{V}_b}]$를 전치해 상삼각으로 만들어야 위쪽 모멘트 방정식에 $[v_b]^\top (m v_b) = 0$이 깔끔하게 들어가고 아래쪽 힘 방정식에는 $-[\omega_b]^\top (m v_b) = [\omega_b](m v_b)$만 남습니다! 둘째, 리 군(Lie Group) 이론에서 트위스트 $\mathcal{V}_b \in se(3)$에 작용하는 연산자가 $\text{ad}_{\mathcal{V}_b}$라면, 그 쌍대 공간(Dual Space) $se^*(3)$의 원소인 **공간 운동량 $\mathcal{P}_b = \mathcal{G}_b \mathcal{V}_b$**와 렌치 $\mathcal{F}_b$에 작용하는 쌍대 연산자(Co-adjoint Action)가 정확히 $\text{ad}^*_{\mathcal{V}_b} = -[\text{ad}_{\mathcal{V}_b}]^\top$입니다! 즉, $\mathcal{F}_b = \dot{\mathcal{P}}_b + \text{ad}^*_{\mathcal{V}_b}(\mathcal{P}_b)$는 오일러–푸앵카레(Euler–Poincaré) 방정식의 가장 순수한 표현입니다.

> **고민 3. RNEA에서 중력을 처리할 때 왜 $\dot{\mathcal{V}}_0 = (0, +g)$가 아니라 $\dot{\mathcal{V}}_0 = (0, -g)$ (중력 반대 방향 가속도)로 설정하는가?**
> - *생각해볼 점*: 지면에 가만히 정지해 있는($\dot{\theta} = \ddot{\theta} = 0$) 수직 1링크 진자를 상상해 보세요. 중력 벡터는 $g = (0, -9.81, 0)^\top$ (아래 방향)입니다. 이때 $\dot{\mathcal{V}}_0 = (0, -g) = (0, +9.81, 0)^\top$ (위 방향)을 넣으면 어떤 물리적 힘이 계산되나요?
> - *핵심 힌트 및 해설*: 중력이 없는 우주 공간의 엘리베이터 안에서 베이스가 위쪽($-g = +9.81\,\hat{y}$)으로 가속할 때, 링크가 베이스와 함께 정지 상태를 유지하려면 관절이 링크를 위쪽으로 $+m(-g) = -mg$만큼 밀어 올려야 합니다! RNEA 후방 식 $\mathcal{F}_i = \mathcal{G}_i \dot{\mathcal{V}}_i$에서 $\dot{v}_i = -g$를 대입하면 관절이 링크에 가하는 힘이 $f_i = m_i (-g) = +9.81 m_i\,\hat{y}$(위쪽 지지력)으로 정확히 산출됩니다. 만약 $+g$를 넣으면 중력이 위로 작용하는 반중력 로봇이 계산되므로 부호에 각별히 주의해야 합니다!

> **고민 4. 구속 동역학의 사영 행렬 $P(\theta) = I - A^\top (A M^{-1} A^\top)^{-1} A M^{-1}$은 왜 단순 유클리드 직교 사영 $P_{\text{euclid}} = I - A^\top(A A^\top)^{-1} A$이 아니라 질량 행렬 $M^{-1}$으로 가중되어 있는가?**
> - *생각해볼 점*: $P_{\text{euclid}} = I - A^\top (A A^\top)^{-1} A$도 $P_{\text{euclid}} A^\top \lambda = 0$을 만족해 구속력 $A^\top \lambda$를 완벽히 지웁니다! 그런데 왜 동역학에서는 굳이 $M^{-1}$이 들어간 복잡한 $P(\theta)$를 써야만 $P\tau = P(M\ddot{\theta}+h)$가 성립할까요?
> - *핵심 힌트 및 해설*: $P_{\text{euclid}}$를 쓰면 구속력 $A^\top \lambda$는 지울 수 있지만, **사영된 토크 $P_{\text{euclid}}\tau$가 만든 가속도 $\ddot{\theta} = M^{-1} P_{\text{euclid}}\tau$가 구속 조건 $A\ddot{\theta} = 0$을 만족한다는 보장이 전혀 없습니다!** 실제로 확인해 보면 $A M^{-1} P_{\text{euclid}} \neq 0$입니다. 반면 $M^{-1}$ 가중 사영 $P$를 쓰면 $A M^{-1} P = A M^{-1} - (A M^{-1} A^\top)(A M^{-1} A^\top)^{-1} A M^{-1} = 0$이 항등적으로 성립합니다! 즉, **$P(\theta)$는 운동에너지 내적($M^{-1}$ 계량)에 대한 직교 사영(Dynamically Consistent Nullspace Projection)**이므로, 구속을 깨뜨리는 가속도를 일절 유발하지 않고 운동 공간과 구속력 공간을 동역학적으로 완벽히 분리합니다.

> **고민 5. 직접 계산 검증: 1자유도 관절에서 모터 토크 한계 $\tau_{\max}$가 고정일 때, 순수 링크 가속도 $\ddot{\theta}$를 최대화하는 최적 기어비 $G^*$는 얼마인가?**
> - *생각해볼 점*: 감속비 $G$를 키우면 출력 토크는 $G \tau_{\max}$로 선형 증가하지만, 겉보기 관성은 $I_{\text{link}} + G^2 I_{\text{rotor}}$로 제곱 증가합니다. $\ddot{\theta} = \frac{G \tau_{\max}}{I_{\text{link}} + G^2 I_{\text{rotor}}}$를 최대화하는 $G^*$를 미분으로 구하고 물리적 의미를 해석해 보세요!
> - *핵심 힌트 및 해설*: $\frac{d\ddot{\theta}}{dG} = \tau_{\max} \frac{(I_{\text{link}} + G^2 I_{\text{rotor}}) - G(2 G I_{\text{rotor}})}{(I_{\text{link}} + G^2 I_{\text{rotor}})^2} = 0$에서 **$G^* = \sqrt{I_{\text{link}} / I_{\text{rotor}}}$**, 즉 **$G^2 I_{\text{rotor}} = I_{\text{link}}$**일 때 가속도가 극대화됩니다! 이를 액추에이터 설계의 **관성 매칭(Inertia Matching)** 원리라고 합니다. $G$를 $G^*$보다 무작정 크게 잡으면 출력 토크는 늘어나더라도 모터가 자기 자신의 로터를 가속하는 데 에너지를 다 써버려 링크 가속도는 오히려 떨어집니다!

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **시간 최적 궤적 생성([[book-modern-robotics-ch09]])**: 본 챕터의 $\tau = M(\theta)\ddot{\theta} + c(\theta,\dot{\theta}) + g(\theta)$에 경로 매개변수화 $\theta(s(t))$를 대입하면 1차원 스칼라 경로 동역학 $m(s)\ddot{s} + c(s)\dot{s}^2 + g(s) = \tau$로 축약되어 구동기 토크 한계 내 최단 시간 궤적을 푸는 데 직접 사용됩니다.
- **비선형 제어 · Computed Torque · WBC([[book-modern-robotics-ch11]])**: RNEA 역동역학을 피드포워드 보상에 사용해 비선형 결합을 선형화하는 것이 **계산 토크 제어(Computed Torque Control)**이며, 다중 접촉 보행 로봇의 **전신 제어(WBC)**는 본 챕터의 작업공간 동역학($\Lambda, \eta$)과 구속 동역학($A\dot{\theta}=0, P(\theta)$)을 QP 최적화로 결합한 프레임워크입니다.
- **Sim-to-Real 갭과 학습 기반 액추에이터 모델링([[paper-2019-hwangbo-legged-rl]])**: 강체 동역학($M, C, g$)은 물리 시뮬레이터(RaiSim, MuJoCo 등)로 매우 정밀하게 풀 수 있지만, 4.6절에서 다룬 감속기 비선형 마찰, 백래시, SEA 탄성, 전류 루프 지연은 해석적으로 모델링하기 어렵습니다. [[paper-2019-hwangbo-legged-rl]]이 강체 시뮬레이터에 실제 하드웨어 데이터로 학습한 **신경망 액추에이터 네트워크**를 결합해 4족 보행 로봇의 Zero-shot Sim-to-Real을 달성한 근본적 이유가 바로 본 챕터 8.9절에 있습니다.

---

## 7. 핵심 정리 체크리스트
- [ ] 라그랑지안 $\mathcal{L} = \frac{1}{2}\dot{\theta}^\top M(\theta)\dot{\theta} - \mathcal{P}(\theta)$로부터 오일러–라그랑주 방정식을 전개해 제1종 Christoffel 기호 $\Gamma_{ijk}$를 유도하고, $\dot{M} - 2C$의 왜대칭성(수동성)을 직접 증명할 수 있다.
- [ ] 단일 강체의 뉴턴·오일러 방정식을 6차원 트위스트–렌치 방정식 $\mathcal{F}_b = \mathcal{G}_b \dot{\mathcal{V}}_b - [\text{ad}_{\mathcal{V}_b}]^\top \mathcal{G}_b \mathcal{V}_b$으로 통합하고, 임의 프레임 변환 $\mathcal{G}_a = [\text{Ad}_{T_{ba}}]^\top \mathcal{G}_b [\text{Ad}_{T_{ba}}]$을 유도할 수 있다.
- [ ] $O(n)$ RNEA의 전방 재귀($\mathcal{V}_i, \dot{\mathcal{V}}_i$, 중력 트릭 $\dot{\mathcal{V}}_0 = (0,-g)$)와 후방 재귀($\mathcal{F}_i, \tau_i = \mathcal{F}_i^\top \mathcal{A}_i$)를 쓰고, 이를 블록 행렬 $M = \mathcal{A}^\top \mathcal{L}^\top \mathcal{G}\mathcal{L}\mathcal{A}$ 및 순동역학 $\ddot{\theta} = M^{-1}(\tau - h - J^\top \mathcal{F}_{\text{tip}})$으로 연결할 수 있다.
- [ ] 작업공간 동역학 $\Lambda(\theta) = (J M^{-1} J^\top)^{-1}$과 구속 동역학의 동역학 일관 사영 행렬 $P(\theta) = I - A^\top(AM^{-1}A^\top)^{-1}AM^{-1}$의 유도 과정과 물리적 의미를 설명할 수 있다.
- [ ] 반사 관성 $I_{\text{app}} = I_{\text{link}} + G^2 I_{\text{rotor}}$로부터 고감속비의 동역학 비결합 효과, 역구동성 상실, 그리고 관성 매칭 원리($G^* = \sqrt{I_{\text{link}}/I_{\text{rotor}}}$)를 설명할 수 있다.
