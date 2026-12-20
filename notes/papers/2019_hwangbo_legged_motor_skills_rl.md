---
id: "paper-2019-hwangbo-legged-rl"
type: "paper"
title: "Learning Agile and Dynamic Motor Skills for Legged Robots"
authors: ["Jemin Hwangbo", "Joonho Lee", "Alexey Dosovitskiy", "Dario Bellicoso", "Vassilios Tsounis", "Vladlen Koltun", "Marco Hutter"]
year: 2019
venue: "Science Robotics"
venue_tier: "SCIE-Top"
doi: "10.1126/scirobotics.aau5872"
url: "https://doi.org/10.1126/scirobotics.aau5872"
pdf_path: "library/papers/2019_hwangbo_learning_agile_dynamic_motor_skills_legged_robots.pdf"
method: ["rl", "control-wbc"]
platform: ["quadruped"]
system_scale: ["single-agent"]
task: ["locomotion"]
keywords: ["RL", "Sim-to-Real", "SEA", "TRPO", "WBC", "MLP", "CoT", "LCP", "CRBA", "RNEA", "FOC", "IMU", "DoF"]
summary: "부유 기저 강체 동역학(RaiSim)과 실물 데이터로 학습한 비선형 SEA 액추에이터 신경망(Actuator Network)을 결합한 하이브리드 시뮬레이터와 커리큘럼 기반 TRPO 학습으로, 4족 로봇 ANYmal의 Zero-shot 고속 보행(1.5 m/s)과 전복 자가 기립(9/9, 100%)을 실물 검증한 분기점 논문입니다."
relations:
  - target: "book-modern-robotics-ch08"
    type: "textbook_foundation"
    label: "강체 동역학 한계 돌파"
  - target: "book-modern-robotics-ch11"
    type: "compares_with"
    label: "모델 기반 제어 대비 RL"
---

## 1. 한 줄 핵심 요약
> 4족 보행 로봇의 시뮬레이션-실세계 전이(**Sim-to-Real**)가 실패하는 핵심 원인은 강체 동역학 자체가 아니라, **직렬 탄성 액추에이터(SEA)** 내부의 기어 마찰·히스테리시스·스프링 탄성·다중 피드백 루프(PD–PID–FOC)·통신 지연으로 인한 모델링 불가 토크 오차입니다. 이 논문은 **강체·접촉 동역학은 해석적 고속 물리 엔진(RaiSim)으로 풀고, 액추에이터 토크 매핑만 실물 데이터 기반 MLP(Actuator Network)로 대체**하는 하이브리드 시뮬레이터(실시간 대비 약 $1000\times$)를 구축했습니다. 여기에 로지스틱 커널($K(x)$)과 지수형 커리큘럼 팩터($k_c$)를 결합한 **TRPO** 정책 학습을 적용해, 실물 재튜닝 없는 **Zero-shot 전이**만으로 기존 최첨단 **WBC** 대비 **속도 $+25\%$ ($1.5\text{ m/s}$)**, **평균 토크 $23\text{–}36\%$ 절감**, **기계적 소비전력(CoT) 약 $20\%$ 절감**, 그리고 **임의 전복 자세 자가 기립 $9/9$ ($100\%$)**을 실제 ANYmal 로봇에서 달성했습니다.

## 2. 대표 블록다이어그램 (하이브리드 시뮬레이터 & Sim-to-Real RL 파이프라인)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hwangbo 2019 ANYmal Actuator Network 및 하이브리드 Sim-to-Real RL 파이프라인">
    <defs>
      <marker id="arr-hw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-purp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-grn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
    </defs>

    <!-- Stage 1: Real Robot SEA Data -->
    <rect x="14" y="24" width="182" height="114" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="105" y="47" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">1. 실물 SEA 데이터 수집</text>
    <text x="105" y="67" text-anchor="middle" font-size="10.5" fill="#b45309">ANYmal (12-DoF, 400 Hz)</text>
    <text x="105" y="85" text-anchor="middle" font-size="10.5" fill="#b45309">&lt;4분 사인파 가진 (&gt;10^6 샘플)</text>
    <text x="105" y="103" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">입력: (q*-q, q̇) @ t, t-10, t-20ms</text>
    <text x="105" y="121" text-anchor="middle" font-size="10.5" font-weight="700" fill="#78350f">타깃: 실측 관절 토크 τ_meas</text>

    <!-- Stage 2: Hybrid Simulator -->
    <rect x="234" y="14" width="332" height="134" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2.2"/>
    <text x="400" y="36" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">2. 하이브리드 시뮬레이터 (~5×10^5 steps/s, ~1000× RT)</text>

    <rect x="248" y="48" width="144" height="88" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.6"/>
    <text x="320" y="67" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">Actuator Network f_φ</text>
    <text x="320" y="84" text-anchor="middle" font-size="10" fill="#334155">MLP (6→32→32→32→1)</text>
    <text x="320" y="100" text-anchor="middle" font-size="10" fill="#334155">softsign (12.2 μs / 12관절)</text>
    <text x="320" y="117" text-anchor="middle" font-size="10" font-weight="700" fill="#1e40af">비선형 SEA 토크 τ_t 예측</text>

    <rect x="408" y="48" width="144" height="88" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.6"/>
    <text x="480" y="67" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1d4ed8">RaiSim 강체·접촉 물리</text>
    <text x="480" y="84" text-anchor="middle" font-size="10" fill="#334155">M(q)u̇+h(q,u)=Sᵀτ+J_cᵀλ</text>
    <text x="480" y="100" text-anchor="middle" font-size="10" fill="#334155">CRBA / RNEA + 3D 쿨롱 원뿔</text>
    <text x="480" y="117" text-anchor="middle" font-size="10" font-weight="700" fill="#1e40af">30종 질량·CoM 랜덤화</text>

    <line x1="392" y1="92" x2="408" y2="92" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arr-hw)"/>

    <!-- Stage 3: RL Policy Optimization -->
    <rect x="614" y="24" width="232" height="114" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="730" y="47" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4c1d95">3. TRPO 정책 학습 (4~11h)</text>
    <text x="730" y="67" text-anchor="middle" font-size="10.5" fill="#6d28d9">정책 MLP (256-128, tanh)</text>
    <text x="730" y="85" text-anchor="middle" font-size="10.5" fill="#6d28d9">로지스틱 커널 K(x) ∈ [-0.25, 0)</text>
    <text x="730" y="103" text-anchor="middle" font-size="10.5" fill="#6d28d9">커리큘럼 k_{c,j+1} = (k_{c,j})^0.997</text>
    <text x="730" y="121" text-anchor="middle" font-size="10.5" font-weight="700" fill="#4c1d95">행동: 목표 관절각 φ* = φ_0 + a_k</text>

    <!-- Stage 4: Zero-shot Deployment -->
    <rect x="86" y="196" width="688" height="106" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="430" y="220" text-anchor="middle" font-size="13.5" font-weight="800" fill="#065f46">4. 실제 ANYmal 로봇 Zero-Shot Sim-to-Real 배포 (실물 재튜닝 없음)</text>

    <rect x="106" y="232" width="196" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="204" y="252" text-anchor="middle" font-size="10.8" font-weight="700" fill="#047857">고유수용성 관측 o_k</text>
    <text x="204" y="270" text-anchor="middle" font-size="9.8" fill="#334155">IMU(φ_g, ω), r_z, v, φ, φ̇, Θ, a_{k-1}, C</text>

    <rect x="328" y="232" width="184" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="420" y="252" text-anchor="middle" font-size="10.8" font-weight="700" fill="#047857">학습 정책 π_θ (100~200 Hz)</text>
    <text x="420" y="270" text-anchor="middle" font-size="9.8" fill="#334155">CPU 0.25% 코어 점유 → φ* 출력</text>

    <rect x="538" y="232" width="218" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="647" y="252" text-anchor="middle" font-size="10.8" font-weight="700" fill="#047857">실물 SEA PD–PID–FOC 캐스케이드</text>
    <text x="647" y="270" text-anchor="middle" font-size="9.8" fill="#334155">1.5 m/s (+25%) · CoT -20% · 기립 100%</text>

    <line x1="302" y1="259" x2="328" y2="259" stroke="#059669" stroke-width="1.8" marker-end="url(#arr-grn)"/>
    <line x1="512" y1="259" x2="538" y2="259" stroke="#059669" stroke-width="1.8" marker-end="url(#arr-grn)"/>

    <!-- Connecting Arrows -->
    <line x1="196" y1="81" x2="234" y2="81" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-hw)"/>
    <text x="215" y="71" text-anchor="middle" font-size="9.5" fill="#92400e">지도학습</text>

    <line x1="566" y1="62" x2="614" y2="62" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-hw)"/>
    <text x="590" y="53" text-anchor="middle" font-size="9.5" fill="#334155">o_k, r_k</text>

    <line x1="614" y1="100" x2="566" y2="100" stroke="#7c3aed" stroke-width="2" marker-end="url(#arr-purp)"/>
    <text x="590" y="116" text-anchor="middle" font-size="9.5" fill="#6d28d9">φ* = φ_0+a_k</text>

    <path d="M 730 138 L 730 172 L 420 172 L 420 196" fill="none" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-grn)"/>
    <text x="576" y="166" text-anchor="middle" font-size="10.5" font-weight="700" fill="#059669">Zero-Shot 정책 가중치 θ 직접 이식</text>
  </svg>
  <p class="diagram-caption">그림 1. 실물 SEA 데이터 기반 액추에이터 신경망(Actuator Network)과 고속 강체 물리 엔진(RaiSim)을 결합한 ANYmal Zero-shot Sim-to-Real 파이프라인</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 기법의 이론적·실무적 한계
- **모델 기반 제어(MPC / WBC)의 추상화 한계**: 다족 로봇 보행은 발의 접지·이륙에 따라 동역학 방정식이 이산적으로 전환되는 하이브리드 시스템(Hybrid Dynamics)입니다. 기존 최첨단 모델 기반 기법(예: Bellicoso et al.의 ZMP/Centroidal Dynamics + QP 기반 WBC)은 실시간 계산을 위해 모델을 여러 단계로 단순화하고 사전에 보행 패턴(Gait Schedule)을 고정했습니다. 이로 인해 상위 계획 모듈이 실제 액추에이터의 최대 토크($40\text{ Nm}$)·최대 속도($12\text{ rad/s}$) 제약을 인지하지 못하며, **41개 충돌체(Collision Bodies)**의 비정형 다중 접촉이 발생하는 **전복 후 자가 기립(Recovery from a Fall)** 같은 동작은 해석적 궤적 계획 자체가 사실상 불가능합니다.
- **기존 시뮬레이션 강화학습(RL)의 Sim-to-Real 갭**: 물리 시뮬레이터에서 이상적 토크원 또는 이상적 PD 제어기를 가정해 학습한 정책은 실제 로봇에 올리는 순간 격렬한 진동과 함께 **단 한 걸음도 걷지 못하고 전복**됩니다. 저자들은 그 주원인이 링크의 강체 동역학이 아니라, **SEA(Series Elastic Actuator)** 내부의 비선형·비평활 마찰, 기어 백래시, 탄성 스프링, 다중 내부 제어 루프(PD $\to$ PID $\to$ FOC), 그리고 진폭 의존적(Amplitude-dependent) 응답 지연에 있음을 실험적으로 규명했습니다.

### 3.2 핵심 기호 표 (Notation Table)
논문 본문(Fig. 5) 및 보충 자료(Section S1, S3, S4)의 표기를 기준으로 하되, 강체 동역학 일반 관례($q^*-q, \dot{q}$)와의 대응 관계를 함께 정리합니다.

| 기호 | 차원 / 범위 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $q$ | $\mathbb{R}^{19}$ | 일반화 좌표(Generalized Coordinates): 부유 기저 위치($3$) + 단위 쿼터니언 자세($4$) + 12개 관절 각도($12$) |
| $u$ | $\mathbb{R}^{18}$ | 일반화 속도(Generalized Velocities): 기저 선속도 $v \in \mathbb{R}^3$, 기저 각속도 $\omega \in \mathbb{R}^3$, 관절 속도 $\dot{\phi} \in \mathbb{R}^{12}$ |
| $\phi,\; \phi^*,\; \dot{\phi}$ | $\mathbb{R}^{12}$ | 관절 각도(문헌 표기 $\varphi$ 또는 $q_{\text{joint}}$), 목표 관절 각도($q^*$), 관절 각속도($\dot{q}_{\text{joint}}$) |
| $e_{i,t} = \phi^*_{i,t} - \phi_{i,t}$ | $\mathbb{R}$ | $i$번째 관절의 시점 $t$ 위치 오차($q^*_{i,t} - q_{i,t}$): Actuator Network의 핵심 입력 상태 |
| $\tau,\; \tau_{\text{des}}$ | $\mathbb{R}^{12}$ | 실제(또는 Actuator Network 예측) 관절 토크 $\tau$, 저수준 PD 제어기의 목표 토크 $\tau_{\text{des}}$ |
| $M(q),\; h(q,u)$ | $\mathbb{R}^{18\times 18},\; \mathbb{R}^{18}$ | 일반화 관성 행렬(CRBA 계산), 코리올리·원심·중력 일반화 힘 벡터(RNEA 계산) |
| $S,\; J_c(q)$ | $\mathbb{R}^{12\times 18},\; \mathbb{R}^{3n_c \times 18}$ | 구동 관절 선택 행렬 $[0_{12\times 6}\;\; I_{12}]$, $n_c$개 활성 접촉점의 접촉 자코비안 |
| $\lambda,\; i_{c,n}$ | $\mathbb{R}^{3n_c},\; \mathbb{R}^3$ | 연속시간 접촉 반력 벡터 $\lambda$, 이산시간 $n$번째 접촉점의 접촉 충격량(Contact Impulse) $i_{c,n}$ |
| $g_i$ | $\mathbb{R}_{\ge 0}$ | $i$번째 잠재 접촉쌍의 간극 함수(Gap Function): $g_i > 0$이면 스윙(비접촉), $g_i = 0$이면 접지(스탠스) |
| $I_c,\; I_{c,f},\; I_{c,i}$ | 인덱스 집합 | 전체 접촉 집합 $I_c$, 발 접촉 집합 $I_{c,f}$, 자기 충돌(내부 접촉) 집합 $I_{c,i}$ |
| $\phi_g$ (또는 $\phi^g$) | $S^2 \subset \mathbb{R}^3$ | IMU/기저 좌표계에서 표현한 중력 방향 단위 벡터 (직립 시 $[0, 0, -1]^\top$) |
| $v_{IB}^I,\; \omega_{IB}^I$ | $\mathbb{R}^3$ | 관성 좌표계 $I$ 기준 기저 $B$의 선속도·각속도 ($\hat{v}_{IB}^I, \hat{\omega}_{IB}^I$는 목표 명령 속도) |
| $p_{f,i,z},\; v_{ft,i}$ | $\mathbb{R},\; \mathbb{R}^2$ | $i$번째 발의 지면 대비 수직 높이, 수평($x, y$) 접선 슬립 속도 |
| $K(x)$ | $[-0.25, 0)$ | 로지스틱 커널(Logistic Kernel): $K(x) = -(e^x + 2 + e^{-x})^{-1}$ |
| $k_c,\; k_d$ | $(0, 1]$ | 커리큘럼 팩터($k_{c,0} = 0.3$) 및 지수 감쇠 계수($k_d = 0.997$) |
| $\text{CoT}$ | 무차원 | 이동 비용(Cost of Transport): 단위 무게·단위 이동 거리당 소비 에너지 $P / (mgv)$ |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 부유 기저 다물체 강체 동역학 및 Sim-to-Real 물리 분해

ANYmal은 6자유도 부유 기저(Floating Base)와 12개의 회전 관절(다리 4개 $\times$ HAA·HFE·KFE 3관절)로 구성된 18자유도 속도 공간($u \in \mathbb{R}^{18}$) 시스템입니다. 라그랑주 역학([[book-modern-robotics-ch08]])에 지면·신체 접촉 구속을 추가한 연속시간 운동 방정식은 다음과 같습니다.

$$
M(q)\dot{u} + h(q, u) = S^\top \tau + J_c(q)^\top \lambda
$$

여기서 $S = \begin{bmatrix} 0_{12 \times 6} & I_{12} \end{bmatrix}$는 기저 6자유도가 비구동(Underactuated)이고 12개 관절만 토크 $\tau$로 구동됨을 나타냅니다.

1. **이산화 및 강성 접촉 충격량(Hard-Contact Impulse) 정식화**:
   고속 시뮬레이션에서 페널티 스프링-댐퍼 접촉 모델은 강성이 클수록 수치 적분 스텝 $\Delta t$가 극도로 작아져야 합니다. 저자들은 RaiSim 물리 엔진의 **충격량 기반 강성 접촉 정식화(Velocity-level Impulse Formulation)**를 채택합니다. 시간 구간 $[t_k, t_k + \Delta t]$에 대해 운동 방정식을 적분하고 충격량 $i_c = \int_{t_k}^{t_k+\Delta t} \lambda\, dt$를 도입하면 다음의 선형 속도 갱신식을 얻습니다.

$$
M(q_k)(u_{k+1} - u_k) + \Delta t\, h(q_k, u_k) = \Delta t\, S^\top \tau_k + J_c(q_k)^\top i_c
$$

2. **Signorini 상보 조건 및 비선형 3D 쿨롱 마찰 원뿔**:
   각 접촉점 $n \in I_c$의 법선 성분($N$)과 접선 성분($T$)은 비관통(Signorini) 상보 조건과 등방성 3D 쿨롱 마찰 원뿔(Friction Cone)을 만족해야 합니다.

$$
g_n \ge 0, \qquad i_{c,n,N} \ge 0, \qquad g_n\, i_{c,n,N} = 0, \qquad \Vert i_{c,n,T} \Vert_2 \le \mu\, i_{c,n,N}
$$

   일반적인 물리 엔진(ODE, Bullet 등)은 이를 선형 상보 문제(**LCP**)로 바꾸기 위해 원형 마찰 원뿔을 사각뿔(Friction Pyramid)로 선형 근사하므로 이방성 마찰 왜곡과 큰 행렬 풀이가 발생합니다. 반면 RaiSim(Hwangbo et al. [41])은 $M(q)$를 **CRBA**(Composite Rigid-Body Algorithm), $h(q,u)$를 **RNEA**(Recursive Newton-Euler Algorithm)로 $O(n)$ 수준에서 계산한 뒤, **접촉별 반복법(Per-Contact Iteration Method)**으로 비선형 3D 쿨롱 원뿔을 직접 풀어냅니다. 이로써 강체 동역학 단독 시 약 $900{,}000\text{ steps/s}$, 12개 액추에이터 신경망 결합 시에도 약 **$500{,}000\text{ steps/s}$ (실시간 대비 약 $1000\times$)** 속도를 단일 데스크톱 PC(CPU 1개 + GPU 1개)에서 달성합니다.

3. **왜 $(M, h, J_c)$는 해석적으로, $\tau$는 데이터 기반으로 분해하는가?**:
   - **강체 항 $(M, h, J_c)$**: 고정밀 볼 베어링과 가공 링크로 이루어진 ANYmal의 관성 파라미터는 CAD 모델로 비교적 정확히 알 수 있으며, 케이블·전장품으로 인한 최대 ~20% 오차는 **30종 랜덤화 모델(CoM $\pm 2\text{ cm}$, 질량 $\pm 15\%$, 관절 위치 $\pm 2\text{ cm}$)**로 충분히 흡수 가능합니다.
   - **액추에이터 토크 항 $\tau$**: ANYdrive SEA의 실제 토크 생성 경로는 다음과 같은 다단 비선형 캐스케이드를 거칩니다.

$$
\phi^* \xrightarrow{\text{PD}} \tau_{\text{des}} = k_p(\phi^* - \phi) - k_d\dot{\phi} \xrightarrow{\text{내부 PID}} I_{\text{des}} \xrightarrow{\text{FOC}} V_{3\text{-phase}} \xrightarrow{\text{고감속 기어(마찰·백래시)}} \tau_{\text{motor}} \xrightarrow{\text{직렬 탄성 스프링}} \tau
$$

   여기에 다층 통신/소프트웨어 지연과 **진폭 의존적 기계 응답 시간(Amplitude-dependent mechanical response time)**이 겹쳐, 약 100개 파라미터를 식별한 해석적 SEA 모델(Gehring et al.)조차 3주 이상의 개발과 1주 이상의 수동 튜닝 후에도 실물 보행에 완전히 실패했습니다. 따라서 물리 방정식 전체를 블랙박스화하지 않고 **오직 모델링 불가능한 $\tau$ 매핑만 신경망으로 분리 치환**한 것이 본 논문의 결정적 돌파구입니다.

---

### 4.2 액추에이터 신경망(Actuator Network) 정식화 및 마르코프 복원

1. **관절 독립성 및 회전 대칭성 활용**:
   ANYmal의 12개 관절은 물리적으로 동일한 회전형(Revolute) SEA이며, 축 주위로 회전 대칭(Radially Symmetric)이므로 토크 동역학은 절대 각도 $\phi_i$ 자체가 아니라 **위치 오차 $e_i = \phi^*_i - \phi_i$ (즉 $q^*_i - q_i$)**와 관절 속도 $\dot{\phi}_i$에만 의존합니다. 또한 12개 관절에 동일한 단일 네트워크 $f_\psi$를 공유 적용함으로써 단일 로봇에서 12배 병렬 데이터 수집이 가능합니다.

2. **내부 상태 미관측성과 시간 지연 임베딩(Delay Embedding)**:
   SEA의 참 동역학은 모터 각도·속도, 내부 PID 적분기, 전류/FOC 상태, 스프링 변형, 버스 지연 버퍼 등 고위 제어기에서 관측 불가능한 내부 은닉 상태 $z_{i,t}$를 포함하는 상태공간 시스템입니다.

$$
z_{i,t+\delta} = F(z_{i,t}, e_{i,t}, \dot{\phi}_{i,t}), \qquad \tau_{i,t} = H(z_{i,t}, e_{i,t}, \dot{\phi}_{i,t})
$$

   현재 시점 $(e_{i,t}, \dot{\phi}_{i,t})$만 입력하면 $z_{i,t}$가 누락되어 심각한 비마르코프(Non-Markovian) 매핑이 됩니다. 반면 통신 지연과 기계적 응답 시간의 합보다 긴 유한 시간창($20\text{ ms}$)에 걸친 과거 관측 이력을 입력하면, Takens의 지연 임베딩(Delay Embedding) 및 상태 관측기 원리와 동일하게 은닉 내부 상태 $z_{i,t}$가 이력 벡터로부터 암묵적으로 복원됩니다. 논문은 **현재 시점 $t$와 두 과거 시점 $t - 0.01\text{ s},\; t - 0.02\text{ s}$**의 총 3개 희소 시점(6차원 입력)을 사용합니다.

$$
\tau_{i,t} = f_\psi\!\left(e_{i,t},\; e_{i,t-0.01},\; e_{i,t-0.02},\; \dot{\phi}_{i,t},\; \dot{\phi}_{i,t-0.01},\; \dot{\phi}_{i,t-0.02}\right)
$$

   여기서 $e_{i,t} = \phi^*_{i,t} - \phi_{i,t}$ ($q^*_{i,t} - q_{i,t}$)입니다. 400 Hz 로깅 기준으로는 현재·4스텝 전·8스텝 전에 해당하며, 200 Hz 정책 기준으로는 현재·2스텝 전·4스텝 전에 해당합니다.

3. **신경망 구조, `softsign` 활성화 및 손실 함수**:
   - **아키텍처**: 3개 은닉층, 각 32유닛의 경량 **MLP** (`6 → 32 → 32 → 32 → 1`).
   - **활성화 함수**: `tanh` 대신 **`softsign`**을 채택했습니다.

$$
\operatorname{softsign}(x) = \frac{x}{1 + \lvert x \rvert}
$$

   두 함수 모두 매끄럽고 $[-1, 1]$로 유계이며 검증 RMS 오차($0.7\text{–}0.8\text{ Nm}$)가 사실상 동일하지만, `softsign`은 지수함수 $\exp(\cdot)$ 연산을 전혀 쓰지 않으므로 12개 관절 동시 추론 시간이 **`tanh`의 $31.6\ \mu\text{s}$에서 `softsign`의 $12.2\ \mu\text{s}$로 $2.6\times$ 단축**됩니다.
   - **지도학습 손실 함수**: 실제 ANYmal에서 사인파 발끝 궤적(진폭 $5\text{–}10\text{ cm}$, 주파수 $1\text{–}25\text{ Hz}$)과 반복적 지면 접촉·수동 외란을 가해 4분 미만 동안 400 Hz로 수집한 $10^6$개 이상의 데이터 $\mathcal{D}$에 대해 평균 제곱 오차(**MSE**)를 최소화합니다.

$$
\mathcal{L}(\psi) = \frac{1}{\lvert \mathcal{D} \rvert} \sum_{(x, \tau_{\text{meas}}) \in \mathcal{D}} \left( f_\psi(x) - \tau_{\text{meas}} \right)^2
$$

---

### 4.3 MDP, 저임피던스 위치 목표 행동 공간 및 TRPO 최적화

1. **관측 공간(Observation Space) 설계**:
   시점 $t_k$에서의 관측 벡터 $o_k$는 외부 비전/LiDAR나 발 힘 센서 없이 순수 고유수용성(Proprioceptive) 센서 정보로만 구성됩니다.

$$
o_k = \left(\phi^g,\; r_z,\; v,\; \omega,\; \phi,\; \dot{\phi},\; \Theta,\; a_{k-1},\; C\right)
$$

   - $\phi^g \in S^2$: IMU 기반 중력 방향 벡터 (요(Yaw) 각도는 드리프트로 관측 불가하므로 제외하고 롤·피치 2자유도만 표현).
   - $r_z, v$: 평지 기구학 기반 1D 칼만 필터/상태추정기 출력. **전복 자가 기립 태스크에서는 로봇이 발로 서 있지 않아 추정이 불가능하므로 $r_z, v, C$를 모두 제거**하고 $(\phi^g, \omega, \phi, \dot{\phi}, \Theta, a_{k-1})$만으로 학습합니다.
   - $\Theta$: 시점 $t_k - 0.01\text{ s},\; t_k - 0.02\text{ s}$의 희소 관절 위치 오차 및 속도 이력. 저자들은 이 이력이 **무거운 발 접촉력 센서 없이도 충격에 따른 관절 속도/오차 변화를 통해 암묵적 접촉 감지(Implicit Contact Detection)** 역할을 수행한다고 해석합니다.
   - $C = (\hat{v}_x, \hat{v}_y, \hat{\omega}_z)$: 상위 속도 명령 벡터.

2. **행동 공간(Action Space)과 암묵적 임피던스 안정화**:
   정책 $\pi_\theta(a_k \mid o_k)$는 토크 $\tau$를 직접 출력하지 않고, 고정 기준 자세 $\phi_0$(보행 시 직립 자세, 자가 기립 시 접힌(Folded) 자세)에 대한 **잔차 목표 관절각** $a_k \in \mathbb{R}^{12}$을 출력합니다.

$$
\phi^*_k = \phi_0 + a_k, \qquad \tau_{\text{des}, k} = k_p (\phi^*_k - \phi_k) - k_d \dot{\phi}_k
$$

   여기서 실제 하드웨어의 저수준 PD 게인은 $k_p = 50\text{ Nm/rad},\; k_d = 0.1\text{ Nm}\cdot\text{s/rad}$ (목표 속도 $0$)로 고정됩니다.
   임의의 단일 시점에서 $\phi^* \leftrightarrow \tau_{\text{des}}$는 일대일 대응이지만, RL 탐색과 폐루프 안정성 관점에서는 결정적인 차이가 발생합니다.
   - **초기 탐색 안정성**: 학습 초기 $a_k \approx 0$일 때 직접 토크 정책은 중력 보상조차 못 해 즉시 붕괴하지만, 위치 목표 정책은 즉시 $\phi_0$ 주변의 **기립 임피던스 제어기**로 작동해 유효한 보행 탐색 샘플을 생성합니다.
   - **고주파 접촉 감쇠(Passive Damping)**: 발이 지면에 충돌하는 고주파 순간에 100–200 Hz 정책이 반응하기 전에도, 저수준 PD 루프의 $-k_d \dot{\phi}$ 및 탄성 복원력 $k_p(\phi^* - \phi)$가 즉각적인 수동 안정화(Passive Stabilization)를 제공합니다.

3. **TRPO(Trust Region Policy Optimization) 정책 업데이트**:
   할인 누적 보상 $\mathbb{E}_{\tau \sim \pi_\theta}\!\left[\sum_{t=0}^\infty \gamma^t r_t\right]$를 최대화하기 위해, 저자들은 하이퍼파라미터 민감도가 낮고 단조 개선(Monotonic Improvement) 이론 보장을 갖는 **TRPO**를 기본 하이퍼파라미터 그대로 적용했습니다.

$$
\max_{\theta} \; \mathbb{E}_{(o, a) \sim \pi_{\theta_{\text{old}}}}\!\left[ \frac{\pi_\theta(a \mid o)}{\pi_{\theta_{\text{old}}}(a \mid o)} \, \hat{A}^{\pi_{\theta_{\text{old}}}}(o, a) \right]
$$

$$
\text{subject to} \quad \mathbb{E}_{o \sim \rho_{\theta_{\text{old}}}}\!\left[ D_{\mathrm{KL}}\!\left( \pi_{\theta_{\text{old}}}(\cdot \mid o) \,\Vert\, \pi_\theta(\cdot \mid o) \right) \right] \le \delta
$$

   정책 신경망은 2개 은닉층(`256 → 128`, `tanh` 활성화) MLP이며, 커스텀 고속 구현으로 단일 데스크톱 PC에서 보행 정책은 약 **4시간($\sim 2.5 \times 10^8$ 전이)**, 자가 기립 정책은 약 **11시간** 만에 수렴합니다.

---

### 4.4 보상/비용 함수 정식화와 커리큘럼 팩터($k_c$)의 수학적 역할

1. **로지스틱 커널 $K(x)$의 유도 및 경계 성질** (Section S3, Eq. 2):
   논문은 속도/자세 추종 오차 $x \ge 0$을 유계 보상(또는 상계가 0인 음의 비용)으로 변환하기 위해 로지스틱 커널을 정의합니다.

$$
K(x) = -\frac{1}{e^x + 2 + e^{-x}} = -\frac{1}{\left(e^{x/2} + e^{-x/2}\right)^2} = -\frac{1}{4}\operatorname{sech}^2\!\left(\frac{x}{2}\right) \in \left[-0.25,\, 0\right)
$$

   여기서 $x = 0$일 때 최소값 $-0.25$ (최대 보상 $+0.25$), $\lvert x \rvert \to \infty$일 때 $0$으로 지수적으로 수렴합니다. 유클리드 노름 비용 $\Vert v - \hat{v} \Vert^2$를 쓰면 학습 초기에 추종 오차가 클 때 매 스텝 거대한 음의 보상이 누적되어 **에이전트가 스스로 넘어져 에피소드를 조기 종료(Early Termination)하는 것이 최적 전략이 되는 병리적 국소해**가 발생합니다. 반면 $K(x)$는 추종 항을 유계 양의 보상으로 바꿔, **생존하여 목표에 조금이라도 가까워지는 행동이 항상 넘어지는 행동보다 엄격히 유리**하도록 보장합니다.

2. **명령 조건부 / 고속 보행 비용 항 (Section S3, Eqs. 3–10)**:
   논문 보충 자료 S3의 각 항은 다음과 같습니다(참고: 논문 본문은 보상과 비용을 부호 반전 관계로 혼용하며, S3 Eqs. 3–4의 음수 계수 $c_w, c_{v1}$와 음수 커널 $K(\cdot)$의 곱은 양의 추종 보상 형태이고, Eqs. 5–10은 $k_c$가 곱해진 양의 정규화 패널티 비용으로 추종 보상에서 차감되어 총 보상 $r_t = r_{\text{track}} - k_c \sum c_{\text{reg}}(\cdot)$를 이룹니다).

   - **기저 각속도 추종** ($c_w = -6\Delta t$): $\; c_w K\!\left(\lvert \omega_{IB}^I - \hat{\omega}_{IB}^I \rvert\right)$
   - **기저 선속도 추종** ($c_{v1} = -10\Delta t,\; c_{v2} = -4\Delta t$): $\; c_{v1} K\!\left(\lvert c_{v2} \cdot (v_{IB}^I - \hat{v}_{IB}^I) \rvert\right)$
   - **관절 토크 패널티** ($c_\tau = 0.005\Delta t$): $\; k_c c_\tau \Vert \tau \Vert^2$
   - **관절 속도 패널티** ($c_{js} = 0.03\Delta t$): $\; k_c c_{js} \sum_{i=1}^{12} (\dot{\phi}^i)^2$
   - **스윙 발 여유 높이(Foot Clearance)** ($c_f = 0.1\Delta t,\; \hat{p}_{f,i,z} = 0.07\text{ m}$, $g_i > 0$일 때):

$$
k_c c_f \sum_{i \in \{0,1,2,3\},\; g_i > 0} \left(\hat{p}_{f,i,z} - p_{f,i,z}\right)^2 \Vert v_{ft,i} \Vert
$$

   - **스탠스 발 미끄러짐(Foot Slip)** ($c_{fv} = 2.0\Delta t$, $g_i = 0$일 때):

$$
k_c c_{fv} \sum_{i \in \{0,1,2,3\},\; g_i = 0} \Vert v_{ft,i} \Vert
$$

   - **기저 직립 자세 유지** ($c_o = 0.4\Delta t$): $\; k_c c_o \Vert [0, 0, -1]^\top - \phi_g \Vert^2$
   - **토크 부드러움(Smoothness)** ($c_s = 0.5\Delta t$): $\; k_c c_s \Vert \tau_{t-1} - \tau_t \Vert^2$
     *(주목: 흔히 알려지듯 행동 변화량 $\Vert a_t - a_{t-1} \Vert^2$이 아니라, 실제 출력 토크의 시간 변화율 $\Vert \tau_{t-1} - \tau_t \Vert^2$을 직접 억제하여 하드웨어에 가해지는 고주파 충격과 진동을 원천 차단합니다.)*

3. **전복 후 자가 기립(Recovery from a Fall) 비용 항 (Section S4, Eqs. 11–21)**:
   - **항시 활성 직립 자세 비용** ($c_o = 6.0\Delta t$, $k_c$ 미적용): $\; c_o \Vert [0, 0, -1]^\top - \phi_g \Vert^2$
   - **조건부 목표 관절각 보상** ($\lvert \phi_{\text{roll}} \rvert < 0.25\pi$ 조건 달성 시에만 활성):
     - HAA ($c_{HAA} = 6.0\Delta t$, 목표 $0$): $\; k_c c_{HAA} K(\operatorname{angleDiff}(\phi^{HAA}, 0))$
     - HFE ($c_{HFE} = 7.0\Delta t$, 목표 $\pm 0.5\pi\text{ rad}$): $\; k_c c_{HFE} K(\operatorname{angleDiff}(\phi^{HFE}, \hat{\phi}^{HFE}))$
     - KFE ($c_{KFE} = 7.0\Delta t$, 목표 $\mp 2.45\text{ rad}$): $\; k_c c_{KFE} K(\operatorname{angleDiff}(\phi^{KFE}, \hat{\phi}^{KFE}))$
   - **안전·접촉·정규화 패널티** (모두 $k_c$ 적용):
     - 토크 ($c_\tau = 0.0005\Delta t$): $k_c c_\tau \Vert \tau \Vert^2$
     - 과속 관절 속도 ($c_{js} = 0.2\Delta t$, $\lvert \dot{\phi}^i \rvert > 8\text{ rad/s}$일 때): $k_c c_{js} (\dot{\phi}^i)^2$
     - 관절 가속도 ($c_{ja} = 5\times 10^{-7}\Delta t$): $k_c c_{ja} \sum_{i=1}^{12} (\ddot{\phi}^i)^2$
     - 평균 접촉 미끄러짐 ($c_{cv} = 6.0\Delta t$): $k_c c_{cv} \frac{1}{\lvert I_c \rvert}\sum_{n \in I_c} \Vert v_{c,n}^I \Vert^2$
     - 비-발(Body) 접촉 충격량 ($c_{cimp} = 6.0\Delta t$): $k_c c_{cimp} \frac{1}{\lvert I_c \rvert - \lvert I_{c,f} \rvert}\sum_{n \in I_c \setminus I_{c,f}} \Vert i_{c,n}^I \Vert$
     - 자기 충돌 개수 ($c_{cint} = 6.0\Delta t$): $k_c c_{cint} \lvert I_{c,i} \rvert$
     - 토크 부드러움 ($c_s = 0.0025\Delta t$): $k_c c_s \Vert \tau_{t-1} - \tau_t \Vert^2$

4. **커리큘럼 팩터 $k_c$의 동역학 및 자명한 국소해 회피 원리**:
   보행과 기립 모두에서 정규화·에너지·안전 패널티에는 반복 횟수 $j$에 따라 단조 증가하는 커리큘럼 팩터 $k_{c,j} \in (0, 1]$이 곱해지며, 다음 점화식으로 갱신됩니다.

$$
k_{c, j+1} = \left(k_{c, j}\right)^{k_d}, \qquad k_d = 0.997, \qquad k_{c,0} = 0.3
$$

   이를 반복 전개하면 $j$번째 정책 업데이트에서의 닫힌 해(Closed-form)를 즉시 얻을 수 있습니다.

$$
k_{c, j} = \left(k_{c,0}\right)^{k_d^j} = 0.3^{\,0.997^j} \xrightarrow{j \to \infty} 0.3^0 = 1
$$

   구체적 궤적은 $j=0$에서 $k_{c,0} = 0.300$, $j=300$에서 $k_{c,300} \approx 0.613$, $j=1000$에서 $k_{c,1000} \approx 0.942$, $j=1500$에서 $k_{c,1500} \approx 0.987$로 부드러운 S자형(이중 지수) 수렴을 보입니다.
   - **수학적 필요성**: 만약 $j=0$부터 $k_c = 1$로 강한 토크·관절속도·부드러움 패널티를 부과하면, 초기 무작위 정책은 발을 떼는 순간 막대한 패널티($\Vert \tau \Vert^2, \Vert \dot{\phi} \Vert^2, \Vert \Delta \tau \Vert^2$)를 얻는 반면 속도 추종 보상은 거의 얻지 못합니다. 그 결과 정책 경사(Policy Gradient)는 **제자리에 정지해 서 있는 자명한 국소 최적해($\dot{\phi} = 0, \Delta \tau = 0$)**로 수렴해 버립니다.
   - 초반 $k_c = 0.3$에서는 핵심 태스크(보행 속도 추종 / 기립 직립 자세)가 지배하므로 정책이 먼저 동적 보행과 뒤집기 기구학을 발견하고, 이후 $k_c \to 1$로 점진적 호모토피(Homotopy) 변형이 일어나며 이미 획득한 보행 모드 내에서 에너지 효율적이고 매끄러운 해로 다듬어집니다.

---

## 5. 이론적 검증 및 핵심 메커니즘 분석 (Theoretical Verification)

본 논문은 형식적 리아푸노프 정리 증명보다는 **물리적 모델 오차 분해, 최적화 지형(Landscape) 형성, 수치 접촉 정확도**의 4가지 원리로 Zero-shot 전이 성공을 논증하고 검증합니다.

1. **현실 갭(Reality Gap)의 오차 분해와 관측가능성(Observability)**:
   전체 시뮬레이션 예측 오차 $\epsilon_{\text{sim}}$을 강체 동역학 오차 $\epsilon_{\text{rigid}}$와 액추에이터 토크 오차 $\epsilon_{\text{act}}$로 분해할 때, 기존 시뮬레이터에서는 $\epsilon_{\text{act}} \gg \epsilon_{\text{rigid}}$가 지배항이었습니다. Actuator Network가 실물 보행 궤적 기준 토크 오차를 $5.74\text{ Nm} \to 0.966\text{ Nm}$ (**$5.9\times$ 감소**)으로 압축함으로써, 잔여 오차 $\epsilon_{\text{rigid}}$는 30종 강체 랜덤화와 관측 백색 잡음 주입만으로 보수적(Conservative) 정책 안정화 영역 안에 완전히 수용됩니다.
2. **비볼록 보상 지형에서 두 가지 대표 국소해의 수학적 차단**:
   - **조기 종료(자살) 국소해**: $K(x) \in [-0.25, 0)$의 하계/상계 유계성으로 차단.
   - **정지(부동) 국소해**: $k_{c,j} = 0.3^{0.997^j}$의 점진적 패널티 스케줄링으로 차단.
3. **고속·정확 접촉 적분의 필요성**:
   전복 자가 기립은 **41개 충돌체**가 지면 및 자기 자신과 동시에 접촉·미끄러짐을 일으킵니다. LCP 선형 마찰 피라미드 근사나 소프트 페널티 접촉은 내부 충돌에서 수치 발산하거나 비물리적 관통을 일으키지만, RaiSim의 비선형 3D 쿨롱 원뿔 기반 접촉별 반복법은 내부 충돌이 많은 구간에서도 수치 안정성과 $1000\times$ 실시간 속도를 동시에 유지합니다.
4. **가정이 위배될 때 깨지는 지점**:
   - Actuator Network 학습 데이터 분포($1\text{–}25\text{ Hz}$ 사인파)를 크게 벗어나는 극단적 충격이나 고주파 채터링($> 100\text{ Hz}$)에서는 $10\text{ ms}$ 간격 희소 이력만으로는 Nyquist 한계상 고주파 내부 동역학을 포착하지 못할 수 있습니다(이를 토크 부드러움 패널티 $c_s \Vert \tau_{t-1} - \tau_t \Vert^2$가 간접적으로 억제).
   - 발이 모두 지면을 벗어나거나 극도로 미끄러운 환경에서는 평지 기구학 기반의 $r_z, v$ 추정기가 드리프트하여 보행 정책 성능을 저하시킬 수 있습니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
- **핵심 가정**:
  1. **관절 독립성 및 동질성**: 12개 액추에이터가 서로 독립적이며 동일 사양(단일 네트워크 공유)이라고 가정합니다.
  2. **고유수용성 센서 기반 평지 가정**: 보행 정책은 외수용성 센서(카메라, LiDAR) 없이 IMU와 관절 엔코더만으로 작동하며, 기저 높이 $r_z$는 평탄 지면 가정이 들어간 기구학 추정에 의존합니다.
  3. **하드웨어 데이터 사전 수집 가능성**: 각 로봇 플랫폼의 액추에이터에 대해 안전한 초기 가진 실험($\approx 4$분)과 관절 토크 측정(SEA 스프링 변형 센서 등)이 가능해야 합니다.
- **한계 및 후속 연구 여지**:
  - 시각·깊이 정보가 없어 계단, 단차, 장애물 같은 복잡한 3D 험지 지형 대응에는 한계가 있습니다(이후 Teacher-Student / Privileged Learning, 비전 결합 보행 RL로 발전).
  - 관절 토크 센서가 없는 순수 준직접 구동(QDD, Quasi-Direct Drive) 액추에이터에서는 모터 전류 기반 토크 추정 또는 별도의 동역학 식별이 필요합니다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 액추에이터 신경망 검증 정확도 (Fig. 6)
실물 ANYmal에서 수집한 검증 세트(사인파 가진)와 **완전히 분포 외(Out-of-distribution)인 학습 보행 정책의 실제 로봇 실행 궤적(테스트 세트)**에 대해 이상적 액추에이터 모델과 토크 예측 평균 오차를 비교했습니다.

| 평가 데이터셋 | 이상적 액추에이터 모델 오차 | Actuator Network 오차 | 개선 배율 및 비고 |
| :--- | :---: | :---: | :--- |
| 검증 세트 (사인파 가진, $1\text{–}25\text{ Hz}$) | $3.55\text{ Nm}$ | **$0.740\text{ Nm}$** | **$4.8\times$ 감소** (토크 센서 분해능 $0.2\text{ Nm}$ 근접) |
| 테스트 세트 (실물 보행 정책 궤적) | $5.74\text{ Nm}$ | **$0.966\text{ Nm}$** | **$5.9\times$ 감소** (미학습 동적 보행 분포 일반화) |

### 7.2 3대 핵심 태스크 실물 검증 결과 (ANYmal)

| 태스크 | 비교 대상 / 조건 | 핵심 정량 결과 (실물 ANYmal) | 물리적·제어적 시사점 |
| :--- | :--- | :--- | :--- |
| **1. 명령 조건부 보행** (Fig. 2, 30초 무작위 15회 명령 전환) | 최첨단 모델 기반 WBC (Bellicoso et al. [12], Flying Trot) | 선속도 오차 **$0.143$ vs. $0.231\text{ m/s}$**, 요 각속도 오차 **$0.174$ vs. $0.278\text{ rad/s}$**, 평균 토크 **$8.23$ vs. $11.7\text{ Nm}$** ($-29.7\%$), 평균 기계 전력 **$78.1$ vs. $97.3\text{ W}$** ($-19.7\%$) | WBC 대비 속도 오차 대폭 감소 및 기계적 CoT 약 $20\%$ 절감 |
| **1-b. 정속 스텝 보행** ($0.25\text{–}1.0\text{ m/s}$, Fig. 2B–E) | Bellicoso [12] Dynamic Walk & Flying Trot | 속도 오차: Walk 대비 **$1.5\text{–}2.5\times$**, Trot 대비 **$5\text{–}7\times$ 우수**; 토크 **$23\text{–}36\%$ 절감**; 시뮬-실물 평균 속도 오차 차이 단 **$1.1\%$** (실물 $2.2\%$) | 무릎을 **$10^\circ\text{–}15^\circ$ 더 곧게 편 자세**를 자율 발견해 중력 모멘트 암 축소 (WBC는 특이점·전복 위험으로 불가) |
| **2. 고속 주행** (Fig. 3, 명령 $1.6\text{ m/s}$) | ANYmal 기존 최고 기록 ($1.2\text{ m/s}$, Bellicoso [12]) | 시뮬 **$1.58\text{ m/s}$**, 실물 **$1.5\text{ m/s}$** (**$+25\%$ 신기록**) | 최대 토크 **$40\text{ Nm}$** 및 최대 속도 **$12\text{ rad/s}$** 하드웨어 한계까지 완전 활용; 보행 패턴 지정 없이 **긴 체공 비대칭 플라잉 트롯** 자발적 창발 |
| **3. 전복 후 자가 기립** (Fig. 4, 41개 충돌체) | 실물 임의 9개 난이도 전복 자세 (완전 뒤집힘 Pose 8, 다리 깔림 Pose 2·4 포함) | **첫 실물 시도 즉시 성공**, 관절 속도 제약 완화 후 **$9/9$ ($100\%$)** 달성 (실물 실험 2일 차 완료) | 100 Hz 실행 시 단일 CPU 코어 점유율 단 **$0.25\%$**; 다중 신체 접촉·운동량을 이용한 동적 뒤집기 자율 학습 |

### 7.3 핵심 Ablation 분석 (액추에이터 모델 & 랜덤화)
- **이상적 액추에이터(Ideal Actuator)로 학습한 정책 (Movie S4)**: 무한 대역폭·무지연을 가정해 학습한 정책은 실물 ANYmal에서 극심한 다리 진동을 일으키며 **단 한 걸음도 걷지 못하고 즉시 전복**했습니다.
- **해석적 SEA 모델(Analytical SEA Model)로 학습한 정책 (Movie S5)**: 실제 액추에이터 제어 코드 + CAD + 실험 파라미터 식별 + 1주일 이상의 수동 지연·감쇠·마찰 튜닝을 거쳤음에도, 진폭 의존적 기계 응답 지연을 고정 지연 파라미터로 재현하지 못해 역시 **단 한 걸음도 걷지 못하고 실패**했습니다.
- **확률적 도메인 랜덤화 및 관측 잡음의 역할**:
  - 30종 랜덤화 강체 모델(CoM $\pm 2\text{ cm}$, 질량 $\pm 15\%$, 관절 위치 $\pm 2\text{ cm}$), 관측 백색 잡음($\phi: \pm 0.01\text{ rad}$, $\dot{\phi}: \pm 0.1\text{ rad/s}$, $v: \pm 0.05\text{ m/s}$, $\omega: \pm 0.1\text{ rad/s}$, $\phi^g: \pm 0.05\text{ rad}$, $r_z: \pm 0.02\text{ m}$), 2초마다 최대 $1.5\text{ m/s}$ 무작위 외란 충격이 결합되어, Actuator Network가 대폭 줄인 잔여 현실 갭에 대해 정책이 과도한 보수성 없이도 충분한 강인성(5분 연속 무실패, 외부 발길질·미끄러운 바닥 극복)을 확보합니다.

### 7.4 실무 구현 시 핵심 참고 포인트
- **실시간 추론 비용 최소화**: 액추에이터 신경망은 시뮬레이션 내부에서 초당 수십만 번 호출되므로 `tanh`/`sigmoid` 대신 나눗셈 1회로 끝나는 `softsign`을 써야 $2.6\times$ 속도 이득을 얻습니다.
- **보상 설계의 순서**: 속도 추종 보상($K$)과 직립 비용($c_o$)은 학습 초반부터 고정하고, 하드웨어 보호·효율 항(토크, 속도, 미끄러짐, 토크 변화율)만 $k_c$로 서서히 키워야 정지 국소해를 피하면서 매끄러운 실물 동작을 얻을 수 있습니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 왜 Actuator Network는 절대 관절 각도 $\phi_t$가 아닌 위치 오차 $\phi^*_t - \phi_t$와 속도 $\dot{\phi}_t$의 **최근 3개 시점($t, t-0.01, t-0.02\text{ s}$)**을 입력으로 받는가? 만약 현재 시점 $t$만 넣거나 100개 시점을 촘촘히 넣으면 어떤 문제가 생기는가?
> - *해설*: 회전형 SEA는 축 대칭이므로 토크 동역학이 절대 각도 $\phi$에 불변이며 오차와 속도에만 의존합니다. 현재 시점 $t$만 넣으면 모터 관성·스프링 변형·내부 PID 적분기·통신 지연 같은 미관측 내부 상태 $z_t$를 복원할 수 없어 비마르코프 오차가 폭증합니다. 반대로 100개 시점을 촘촘히 넣으면 시뮬레이션 추론 속도가 급락하고 가진 데이터에 과적합됩니다. $20\text{ ms}$ 창에 3개 희소 시점을 두면 통신 지연+기계 응답 시간보다 긴 문맥을 최소 차원($6$차원)으로 포착해 마르코프 근사와 $12.2\ \mu\text{s}$ 고속 추론을 동시에 달성합니다.

> **고민 2.** 속도 추종 보상에서 유클리드 노름 비용 $-\Vert v - \hat{v} \Vert^2$ 대신 로지스틱 커널 $K(x) = -(e^x + 2 + e^{-x})^{-1}$을 쓰고, 정규화 패널티에 $k_{c,j+1} = (k_{c,j})^{0.997}$ ($k_{c,0}=0.3$)를 곱하는 두 설계는 각각 어떤 서로 다른 국소 최적해를 방지하는가?
> - *해설*: 유클리드 노름은 초기 오차가 클 때 음의 보상이 무한히 커져 **조기 종료(스스로 넘어져 에피소드를 끝내는 전략)**를 유도하는 반면, $K(x) \in [-0.25, 0)$은 유계 양의 보상을 제공해 생존을 항상 유리하게 만듭니다. 한편 커리큘럼 팩터 $k_c$는 초반에 토크·관절속도·부드러움 패널티를 약화시켜 **제자리에 얼어붙어 토크를 최소화하는 정지 국소해**를 피하고, 보행·기립 능력을 획득한 뒤 $k_c \to 1$로 서서히 에너지 효율과 부드러움을 최적화합니다.

> **고민 3.** 임의의 순간에 저수준 PD 제어 식 $\tau_{\text{des}} = k_p(\phi^* - \phi) - k_d \dot{\phi}$는 $\phi^*$와 $\tau_{\text{des}}$ 사이의 일대일 전단사(Bijection)인데, 왜 정책이 $\tau_{\text{des}}$ 대신 $\phi^* = \phi_0 + a_k$를 출력할 때 학습 성능과 실물 안정성이 압도적으로 우수한가?
> - *해설*: 전단사라도 정책 파라미터 $\theta$ 공간에서의 최적화 지형과 초기 정책 분포는 완전히 다릅니다. $a_k \approx 0$으로 초기화된 위치 목표 정책은 즉시 기준 자세 $\phi_0$를 유지하는 **수동 스프링-댐퍼 임피던스 제어기**로 작동하므로 초반부터 양질의 기립·접촉 궤적을 탐색합니다. 또한 발 착지처럼 정책 주기($5\text{–}10\text{ ms}$)보다 빠른 고주파 충격이 들어올 때, 저수준 PD 루프의 $-k_d\dot{\phi}$ 항이 상위 정책 갱신 이전에도 즉각적인 감쇠 안정화를 제공합니다.

> **고민 4.** 본 논문의 학습 보행 정책이 기존 최첨단 WBC(Bellicoso et al.)보다 평균 관절 토크를 $23\text{–}36\%$나 덜 쓰면서도 더 빠르게($1.5\text{ m/s}$) 달릴 수 있었던 물리적 이유와, WBC가 동일한 전략을 쓰기 어려운 이유는 무엇인가?
> - *해설*: 학습된 정책은 기존 WBC보다 **무릎(KFE)을 $10^\circ\text{–}15^\circ$ 더 곧게 편 자세**로 보행하여 지면 반력에 대한 무릎 관절의 모멘트 암을 크게 줄였으며, 고속 주행 시에는 하드웨어 한계($40\text{ Nm}, 12\text{ rad/s}$)를 직접 인지한 채 긴 체공 비대칭 플라잉 트롯을 활용했습니다. 기존 WBC는 무릎을 곧게 펴면 기구학적 특이점(Singularity)에 근접해 제어 여유와 균형 마진이 급감하고 넘어질 확률이 폭증하며, 상위 계획기가 하위 액추에이터 포화 제약을 직접 반영하지 못해 이러한 경계 영역 동작을 안정적으로 구현할 수 없습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론적 기반 및 대비**: [[book-modern-robotics-ch08]]의 다물체 강체 동역학($M, h$ 계산의 CRBA/RNEA)을 물리 엔진의 뼈대로 삼되, 해석적 모델링이 붕괴하는 SEA 액추에이터 동역학을 신경망으로 분리 치환했습니다. 또한 [[book-modern-robotics-ch11]] 및 전통적 WBC/MPC 계열 제어기 대비, **모델 추상화 계층을 제거하고 액추에이터 한계와 41개 충돌체 다중 접촉을 End-to-End로 활용하는 Sim-to-Real RL 패러다임**의 실물 우위를 최초로 입증했습니다.
- **후속 발전 흐름**: 이 논문은 현대 4족 보행 및 휴머노이드 RL의 직접적인 시발점이 되었습니다. 이후 ETH Zurich와 글로벌 로보틱스 커뮤니티는 본 논문의 고유수용성 RL 파이프라인을 토대로 **야지·험지 블라인드 보행(Lee et al., Science Robotics 2020 — Teacher-Student / Privileged Learning)**, **온라인 환경 적응(RMA, RSS 2021)**, **GPU 대규모 병렬 시뮬레이션(Isaac Gym/Lab + PPO, Rudin et al., CoRL 2021)**, 그리고 **비전 결합 파쿠르·전신 휴머노이드 제어**로 폭발적으로 확장해 나갔습니다.
