---
id: "paper-2024-radosavovic-humanoid-rl"
type: "paper"
title: "Real-World Humanoid Locomotion with Reinforcement Learning"
authors: ["Ilija Radosavovic", "Tete Xiao", "Bike Zhang", "Trevor Darrell", "Jitendra Malik", "Koushil Sreenath"]
year: 2024
venue: "Science Robotics"
venue_tier: "SCIE-Top"
doi: "10.1126/scirobotics.adi9579"
url: "https://arxiv.org/abs/2303.03381"
pdf_path: "library/papers/2024_radosavovic_humanoid_locomotion_rl.pdf"
method: ["rl", "control-wbc"]
platform: ["humanoid"]
system_scale: ["single-agent"]
task: ["locomotion"]
keywords: ["RL", "PPO", "POMDP", "Causal Transformer", "Sim-to-Real", "Teacher-Student", "In-Context Adaptation", "Domain Randomization", "Digit"]
summary: "전신 휴머노이드 보행을 부분 관측 마르코프 결정 과정(POMDP)의 자기회귀 궤적 예측 문제로 정식화하고, 1.4M 파라미터 인과 트랜스포머(Causal Transformer)와 교사-학생 KL 증류 + PPO 결합 목적함수(어닐링 λ), 폐쇄 운동학 사슬 가상 스프링 시뮬레이션을 통해 실물 Digit 로봇의 제로샷(Zero-Shot) 야외 보행·1 m/s 고속 보행·창발적 팔 흔들기 및 발 걸림(Foot-Trapping) 문맥 내 적응을 입증한 Science Robotics 대표 논문입니다."
relations:
  - target: "paper-2019-hwangbo-legged-rl"
    type: "builds_on"
    label: "4족 보행 Sim-to-Real RL을 전신 휴머노이드·인과 트랜스포머로 확장"
  - target: "book-rl-sutton-ch03"
    type: "textbook_foundation"
    label: "유한 MDP·보상 가설 및 정책 최적화 기초"
  - target: "book-rl-sutton-ch11"
    type: "textbook_foundation"
    label: "함수 근사·부분 관측(POMDP) 정책 학습 기반"
---

## 1. 한 줄 핵심 요약
> 기존 실물 전신 휴머노이드 보행 제어는 복잡한 동역학 모델(ZMP/LIPM/HZD)과 수작업으로 설계된 보행 라이브러리(Gait Library)에 의존하여, 미지의 불규칙 지형·외란·하중 변화에 취약했습니다. 본 논문은 실물 휴머노이드 보행을 **부분 관측 마르코프 결정 과정(POMDP)**으로 정식화하고, 최근 $l=16$ 스텝의 관측-행동 이력을 입력받아 다음 관절 PD 목표값과 **가변 PD 이득(Predicted PD Gains)**을 예측하는 **인과 트랜스포머(Causal Transformer, 1.4M 파라미터)** 정책을 제안합니다. 특권 상태(Privileged State)를 보는 교사 정책 $\pi_s$의 KL 발산 지도와 학생 정책 $\pi_o$의 **PPO 강화학습 손실을 결합하고 가중치 $\lambda$를 점진적으로 $0$으로 어닐링**하는 2단계 온-폴리시(On-Policy) 학습, 그리고 Isaac Gym 내 폐쇄 운동학 사슬의 **가상 스프링(Virtual Spring) + 교대 서브스텝 근사**를 통해, 미세조정 없이 실물 **Digit** 휴머노이드에 **제로샷(Zero-Shot) 전이**하여 일주일간의 야외 무낙상 보행, 1 m/s 고속 보행, 창발적(Emergent) 반대 위상 팔 흔들기 및 미지 단차 발 걸림(Foot-Trapping) 복구를 입증했습니다.

## 2. 대표 블록다이어그램 (Causal Transformer POMDP Control & Two-Stage Sim-to-Real Loop)
<div class="diagram-card">
  <svg viewBox="0 0 880 335" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="인과 트랜스포머 기반 휴머노이드 강화학습 및 Sim-to-Real 2단계 학습 파이프라인">
    <defs>
      <marker id="arr-humrl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-humrl-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-humrl-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-humrl-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
      <marker id="arr-humrl-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706" />
      </marker>
    </defs>

    <!-- Top Strip: Stage 1 Teacher Policy (Sim Only) -->
    <rect x="16" y="14" width="420" height="72" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5,3"/>
    <text x="226" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">Stage 1 (시뮬레이션 전용): 특권 상태 교사 정책 π_s(a_t | s_t)</text>
    <text x="226" y="53" text-anchor="middle" font-size="10.5" fill="#b45309">입력 s_t = [로봇 관측 + 지형/질량/마찰/외란 특권 상태] → 4층 MLP [512,512,256,128]</text>
    <text x="226" y="72" text-anchor="middle" font-size="10" font-weight="700" fill="#78350f">Isaac Gym (4×A100 GPU · 가상 스프링 폐쇄 사슬) + PPO 순수 RL 학습</text>

    <!-- Joint Loss Box -->
    <rect x="466" y="14" width="398" height="72" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
    <text x="665" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#991b1b">Stage 2 결합 목적함수 (On-Policy Joint RL + IL)</text>
    <text x="665" y="54" text-anchor="middle" font-size="11.5" font-weight="700" fill="#b91c1c">L(π_o) = L_RL(π_o) + λ(t) · D_KL(π_o ‖ π_s)</text>
    <text x="665" y="72" text-anchor="middle" font-size="10" fill="#7f1d1d">초반 교사 모방으로 탐색 가속 → 학습 중반 λ → 0 어닐링 → 교사 초월</text>

    <!-- Arrow Stage 1 -> Joint Loss -->
    <line x1="436" y1="50" x2="466" y2="50" stroke="#d97706" stroke-width="2" marker-end="url(#arr-humrl-amber)"/>

    <!-- Main Closed Loop: Deployment Architecture -->
    <!-- 1. Context History Buffer -->
    <rect x="16" y="114" width="194" height="122" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="113" y="137" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a8a">1. 관측-행동 이력 버퍼</text>
    <text x="113" y="155" text-anchor="middle" font-size="10.5" fill="#1d4ed8">문맥 길이 l = 16 (0.32 s)</text>
    <rect x="28" y="166" width="170" height="58" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="113" y="184" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1e40af">토큰: (o_t, a_{t-1}, …, o_{t-l+1}, a_{t-l})</text>
    <text x="113" y="199" text-anchor="middle" font-size="9.6" fill="#475569">Blind 고유수용 (엔코더+IMU)</text>
    <text x="113" y="213" text-anchor="middle" font-size="9.6" fill="#475569">+ 속도 명령 (v_x, v_y, ω_z)</text>

    <!-- 2. Causal Transformer Policy -->
    <rect x="242" y="114" width="234" height="122" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="359" y="137" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4c1d95">2. 학생 정책 π_o (Causal Transformer)</text>
    <text x="359" y="155" text-anchor="middle" font-size="10.5" fill="#6d28d9">1.4M Params · 4 Blocks · 4 Heads · d=192</text>
    <rect x="256" y="166" width="206" height="58" rx="8" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.5"/>
    <text x="359" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="#5b21b6">Softmax(QK^T / √d_k + Mask) V</text>
    <text x="359" y="199" text-anchor="middle" font-size="9.6" fill="#475569">MLP 임베딩 [512,512] + Sinusoidal PE</text>
    <text x="359" y="213" text-anchor="middle" font-size="9.6" fill="#6d28d9">문맥 내 암묵적 지형·접촉·외란 추론</text>

    <!-- 3. Action Head & 1 kHz PD Controller -->
    <rect x="508" y="114" width="174" height="122" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="595" y="137" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">3. 행동 출력 &amp; 저수준 PD</text>
    <text x="595" y="155" text-anchor="middle" font-size="10.5" fill="#047857">정책 50 Hz → PD 1 kHz</text>
    <rect x="518" y="166" width="154" height="58" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="595" y="184" text-anchor="middle" font-size="10.2" font-weight="700" fill="#065f46">16개 관절 PD 목표 위치</text>
    <text x="595" y="199" text-anchor="middle" font-size="10.2" font-weight="700" fill="#059669">+ 8개 다리 관절 가변 PD 이득</text>
    <text x="595" y="213" text-anchor="middle" font-size="9.4" fill="#475569">(발가락 4모터는 고정 PD)</text>

    <!-- 4. Verification & Real Digit Deployment -->
    <rect x="712" y="114" width="152" height="122" rx="12" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
    <text x="788" y="137" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f172a">4. 제로샷 전이</text>
    <text x="788" y="155" text-anchor="middle" font-size="10.3" fill="#334155">파라미터 수정 없음</text>
    <rect x="722" y="166" width="132" height="58" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="1.4"/>
    <text x="788" y="184" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">Agility 고정밀 시뮬 검증</text>
    <text x="788" y="199" text-anchor="middle" font-size="10" font-weight="700" fill="#2563eb">↓ 실물 Digit 휴머노이드</text>
    <text x="788" y="213" text-anchor="middle" font-size="9.3" fill="#475569">30 DoF · 20 Actuated</text>

    <!-- Bottom Feedback Strip -->
    <rect x="190" y="266" width="500" height="54" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="440" y="288" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e293b">폐루프 고유수용 피드백 + 도메인 랜덤화 (질량·마찰·지형·센서 노이즈·지연)</text>
    <text x="440" y="307" text-anchor="middle" font-size="10.2" fill="#475569">경사면 보폭 축소 · 미지 단차 발 걸림(Foot-Trapping) 시 차기 스텝 더 높고 빠르게 들어 올림</text>

    <!-- Connecting Arrows -->
    <line x1="210" y1="175" x2="242" y2="175" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-humrl-blue)"/>
    <line x1="476" y1="175" x2="508" y2="175" stroke="#7c3aed" stroke-width="2.2" marker-end="url(#arr-humrl-purple)"/>
    <line x1="682" y1="175" x2="712" y2="175" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-humrl-green)"/>

    <!-- Joint Loss -> Transformer update -->
    <path d="M 665 86 L 665 100 L 359 100 L 359 114" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,2" marker-end="url(#arr-humrl)"/>

    <!-- Feedback loop -->
    <path d="M 788 236 L 788 293 L 690 293" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-humrl)"/>
    <path d="M 190 293 L 113 293 L 113 236" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-humrl-blue)"/>
  </svg>
  <p class="diagram-caption">그림 1. 특권 교사 정책(Stage 1), 결합 RL+IL 학습(Stage 2), 1.4M 인과 트랜스포머 학생 정책 및 Agility 시뮬레이션 검증을 거치는 실물 Digit 제로샷 전이 파이프라인</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 휴머노이드 보행 제어의 난제와 기존 기법의 한계
4족 보행 로봇(Quadruped)은 넓은 지지 다각형(Support Polygon) 덕분에 정적 안정성이 높고 Sim-to-Real RL이 빠르게 성숙했습니다([Hwangbo et al., 2019](paper-2019-hwangbo-legged-rl)). 반면 전신 휴머노이드(Full-Sized Humanoid, 예: Agility Robotics **Digit**)는 다음과 같은 본질적 난제를 안고 있습니다.

1. **높은 무게중심과 좁은 지지 면적의 고유 불안정성**: 이족 보행은 본질적으로 역진자(Inverted Pendulum) 동역학을 가지며, 4족보다 훨씬 작은 외란에도 즉각 전도(Fall)됩니다.
2. **복잡한 폐쇄 운동학 사슬(Closed Kinematic Chain)과 부족구동(Underactuation)**: Digit은 총 30 DoF(팔·다리 20개 구동 관절, 그중 16개는 정책 제어, 4개 발가락 모터는 고정 PD) 중 무릎-정강이-발목(Knee-Shin-Tarsus) 및 발목-발가락(Tarsus-Toe)이 푸시로드(Pushrod)로 연결된 **폐쇄 사슬** 구조입니다. 기존 GPU 고속 병렬 시뮬레이터(Isaac Gym)는 폐쇄 운동학 사슬과 부족구동 동역학을 기본 지원하지 않아 심각한 Sim-to-Real 갭을 유발합니다.
3. **부분 관측(POMDP)과 비정상 지형 적응**: 시각 센서 없이(Blind) 고유수용 센서(관절 엔코더 + IMU)만 사용하는 실물 환경에서는 지면 경사, 마찰 계수, 미지 단차, 외부 충격, 적재 하중 등의 참 상태 $\mathbf{s}_t$를 직접 관측할 수 없습니다. 기존 모델 기반 제어기(MPC/WBC/HZD)는 정밀한 상태추정과 수작업 보행 라이브러리가 필요하고, 기존 RL 기반 이족 보행(Cassie 등)은 하반신 전용이거나 MLP/LSTM/TCN 구조로 인해 문맥 내 적응(In-Context Adaptation) 및 확장성(Scaling)에 한계가 있었습니다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 범위 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $\mathcal{S}, \mathcal{A}, \mathcal{O}$ | 연속 벡터 공간 | 참 상태 공간(특권 정보 포함), 행동 공간, 노이즈 포함 고유수용 관측 공간 |
| $P(\mathbf{s}_{t+1} \mid \mathbf{s}_t, \mathbf{a}_t)$ | 전이 확률 분포 | 로봇-지면 접촉 물리 동역학 전이 커널 |
| $Z(\mathbf{o}_t \mid \mathbf{s}_t)$ | 관측 방출 확률 | 참 상태로부터 노이즈·지연이 포함된 실물 센서 관측을 생성하는 함수 |
| $R(\mathbf{s}_{t+1} \mid \mathbf{s}_t, \mathbf{a}_t)$ | $\mathbb{R}$ | 인간 보행 생체역학에 착안한 스칼라 보상 함수 (사전 보행 라이브러리 없음) |
| $l$ | $\mathbb{Z}_+$ ($l = 16$) | **문맥 창 길이 (Context Window Length)**: 50 Hz 기준 최근 $0.32\text{ s}$의 이력 |
| $\mathbf{h}_t$ | $(\mathbf{o}_t, \mathbf{a}_{t-1}, \dots, \mathbf{o}_{t-l+1}, \mathbf{a}_{t-l})$ | 시점 $t$까지 인과 트랜스포머에 입력되는 관측-행동 이력 시퀀스 |
| $\mathbf{a}_t$ | $\mathbb{R}^{24}$ | 16개 구동 관절의 PD 목표 위치(Set Points) + 8개 다리 관절의 예측 PD 이득 |
| $\mathbf{Q}, \mathbf{K}, \mathbf{V}$ | $\mathbb{R}^{l \times d_k}, \mathbb{R}^{l \times d_v}$ | 자기 주의(Self-Attention)의 Query, Key, Value 행렬 ($d_{\mathrm{model}}=192$, 4 헤드, $d_k=48$) |
| $\pi_s(\mathbf{a}_t \mid \mathbf{s}_t)$ | 확률적 가우시안 정책 | Stage 1에서 완전 관측(특권 상태)으로 학습한 **교사(Teacher) 상태 정책** (MLP) |
| $\pi_o(\mathbf{a}_t \mid \mathbf{h}_t)$ | 확률적 가우시안 정책 | Stage 2에서 관측-행동 이력으로 학습한 **학생(Student) 관측 정책** (Causal Transformer) |
| $\mathcal{L}_{\mathrm{RL}}(\pi_o)$ | $\mathbb{R}$ | PPO(Proximal Policy Optimization) 클립된 대리 목적함수 손실 |
| $D_{\mathrm{KL}}(\pi_o \Vert \pi_s)$ | $\mathbb{R}_{\ge 0}$ | 학생 정책과 교사 정책 분포 간의 쿨백-라이블러 발산(KL Divergence) |
| $\lambda(t)$ | $\mathbb{R}_{\ge 0} \to 0$ | 교사 지도 가중치 (학습 중반에 $0$으로 선형/점진 어닐링) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 POMDP에서의 인과 트랜스포머 자기회귀 정책 정식화

실물 보행은 참 물리 파라미터(지면 경사, 마찰, 외부 외란, 적재 하중, 접촉 상태)가 관측되지 않는 **POMDP** $\langle \mathcal{S}, \mathcal{A}, P, R, \mathcal{O}, Z, \gamma \rangle$입니다. 베이즈 최적 제어 이론에 따르면 POMDP의 최적 정책은 현재 관측 $\mathbf{o}_t$만의 함수가 아니라 전체 이력에 기반한 **신념 상태(Belief State)** $b_t(\mathbf{s}_t) = p(\mathbf{s}_t \mid \mathbf{o}_{0:t}, \mathbf{a}_{0:t-1})$의 함수 $\pi^*(\mathbf{a}_t \mid b_t)$여야 합니다.

본 논문은 명시적인 상태추정기(EKF 등)나 잠재 벡터 인코더(RMA의 Adaptation Module)를 별도로 분리하는 대신, 최근 $l=16$ 스텝의 관측-행동 쌍 $(\mathbf{o}_k, \mathbf{a}_{k-1})$을 각각 하나의 **토큰(Token)**으로 임베딩(MLP `[512, 512]` + Sinusoidal 위치 인코딩 $\mathbf{E}_{\mathrm{pos}}$)하여 **인과 트랜스포머(Causal Transformer)**로 암묵적 신념 추론과 행동 예측을 동시에 수행합니다.

각 토큰 행렬 $\mathbf{X} \in \mathbb{R}^{l \times d}$에 대해 선형 투영 $\mathbf{Q} = \mathbf{X}\mathbf{W}_Q$, $\mathbf{K} = \mathbf{X}\mathbf{W}_K$, $\mathbf{V} = \mathbf{X}\mathbf{W}_V$을 수행하고, 미래 시점 참조를 차단하는 인과 마스크 $\mathbf{M}_{\mathrm{causal}}$ ($M_{ij} = 0$ if $i \ge j$, $-\infty$ if $i < j$)를 적용한 스케일드 닷-프로덕트 어텐션(Eq. 1)을 4개 블록(4 헤드, $d=192$, MLP ratio 2.0, 총 **1.4M 파라미터**) 반복합니다.

$$
\mathrm{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \mathrm{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}} + \mathbf{M}_{\mathrm{causal}}\right)\mathbf{V}
$$

마지막 시점의 출력 은닉 상태 $\mathbf{z}_t \in \mathbb{R}^{192}$는 행동 예측 MLP `[256, 128]`을 거쳐 16개 관절 목표 위치 $\mathbf{q}_{\mathrm{des}}$와 8개 다리 관절의 가변 PD 이득 $(k_p, k_d)$을 출력하며, 저수준 1 kHz 관절 제어기는 다음 토크 법칙을 실행합니다.

$$
\boldsymbol{\tau}_j = k_{p,j}\!\left(q_{\mathrm{des}, j} - q_j\right) - k_{d,j}\,\dot{q}_j
$$

> **왜 가변 PD 이득까지 예측하는가?** 지면 충격 흡수(낮은 강성)와 단차 극복·고속 추진(높은 강성)은 동일한 위치 오차에서도 서로 다른 임피던스(Impedance)를 요구합니다. 정책이 PD 이득을 동적으로 조절함으로써 문맥에 따른 순응성(Compliance)을 직접 제어할 수 있습니다.

### 4.2 교사-학생 순수 모방의 한계와 결합 RL+IL 목적함수 유도

#### (1) 왜 순수 관측 공간 RL이나 순수 교사 증류(DAgger/BC)만으로는 부족한가?
1. **순수 관측 공간 RL의 샘플 비효율성**: 고차원 POMDP에서 인과 트랜스포머를 처음부터 PPO로만 학습하면 보상 신호가 희소·지연되어 수렴이 극도로 느리고 보상 튜닝 반복 주기가 길어집니다.
2. **순수 교사 모방(Behavior Distillation)의 정보 비대칭성 한계**: 교사 정책 $\pi_s(\mathbf{a}_t \mid \mathbf{s}_t)$는 시뮬레이션의 특권 상태 $\mathbf{s}_t$(정확한 지면 높이·마찰·외란)를 보고 즉각 최적 행동을 선택합니다. 반면 학생 정책 $\pi_o(\mathbf{a}_t \mid \mathbf{h}_t)$는 노이즈가 섞인 고유수용 이력만 봅니다. 즉 **상태 공간 $\mathcal{S}$와 관측 이력 공간 $\mathcal{H}$의 보상 다양체(Reward Manifold)가 근본적으로 다르기 때문에**, 학생이 교사의 행동을 맹목적으로 모방하면 관측 불확실성을 줄이기 위한 **정보 탐색적 보행(예: 발을 조심스럽게 딛거나 경사면에서 보폭을 줄이는 행동)**을 학습하지 못하고 차선(Suboptimal)에 갇힙니다.

#### (2) 결합 온-폴리시 목적함수 (Eq. 2) 및 어닐링 구조
이 딜레마를 해결하기 위해 본 논문은 오프라인 데이터셋 없이 **온-폴리시(On-Policy)로 PPO 강화학습 손실과 교사 KL 발산 지도를 결합**합니다 (Eq. 2).

$$
\mathcal{L}(\pi_o) = \mathcal{L}_{\mathrm{RL}}(\pi_o) + \lambda(t)\, D_{\mathrm{KL}}\!\left(\pi_o(\cdot \mid \mathbf{h}_t) \;\Vert\; \pi_s(\cdot \mid \mathbf{s}_t)\right)
$$

여기서 각 항의 구체적 전개는 다음과 같습니다.
- **PPO 클립된 대리 손실 ($\mathcal{L}_{\mathrm{RL}}$)**: 확률비 $r_t(\theta) = \frac{\pi_{o,\theta}(\mathbf{a}_t \mid \mathbf{h}_t)}{\pi_{o,\theta_{\mathrm{old}}}(\mathbf{a}_t \mid \mathbf{h}_t)}$와 일반화 이점 추정치(GAE) $\hat{A}_t$에 대해:

$$
\mathcal{L}_{\mathrm{RL}}(\pi_o) = -\mathbb{E}_t\!\left[\min\!\left(r_t(\theta)\hat{A}_t,\; \mathrm{clip}(r_t(\theta), 1-\epsilon, 1+\epsilon)\hat{A}_t\right)\right]
$$

- **가우시안 정책 간 해석적 KL 발산 ($D_{\mathrm{KL}}$)**: 교사와 학생 정책이 대각 공분산 가우시안 $\pi_o = \mathcal{N}(\boldsymbol{\mu}_o, \boldsymbol{\Sigma}_o)$, $\pi_s = \mathcal{N}(\boldsymbol{\mu}_s, \boldsymbol{\Sigma}_s)$일 때, 매 롤아웃 스텝 $t$에서 시뮬레이터가 제공하는 참 상태 $\mathbf{s}_t$에 교사를 평가해 폐형식 KL 발산을 계산합니다.

$$
D_{\mathrm{KL}}(\pi_o \Vert \pi_s) = \frac{1}{2}\left[\mathrm{Tr}\!\left(\boldsymbol{\Sigma}_s^{-1}\boldsymbol{\Sigma}_o\right) + (\boldsymbol{\mu}_s - \boldsymbol{\mu}_o)^\top \boldsymbol{\Sigma}_s^{-1} (\boldsymbol{\mu}_s - \boldsymbol{\mu}_o) - d_a + \ln\frac{\det \boldsymbol{\Sigma}_s}{\det \boldsymbol{\Sigma}_o}\right]
$$

- **어닐링 스케줄 $\lambda(t)$**: 학습 초반에는 $\lambda(t) > 0$으로 교사 $\pi_s$가 학생 $\pi_o$를 안정적 보행 영역으로 빠르게 끌어당기고, **학습 전체 기간의 중반(Midpoint)에 $\lambda(t) \to 0$으로 감소**시킵니다. 중반 이후에는 순수 $\mathcal{L}_{\mathrm{RL}}(\pi_o)$만 남게 되어, 학생 정책이 POMDP 환경에 최적화된 고유 전략(예: 경사면 소보폭 적응, 발 걸림 복구)을 스스로 발견하여 **교사 정책의 성능을 뛰어넘게** 됩니다.

### 4.3 폐쇄 운동학 사슬(Closed Kinematic Chain)의 가상 스프링 근사

Isaac Gym은 트리 구조(Open Kinematic Tree) 다물체 동역학만 기본 지원하므로, Digit 다리의 푸시로드 폐쇄 루프(무릎-정강이-발목, 발목-발가락)를 직접 구속할 수 없습니다. 본 논문은 두 강체 상의 부착점 $\mathbf{p}_A, \mathbf{p}_B$ 사이의 명목 로드 길이 $L_0$에 대해 고강성 **가상 스프링(Virtual Spring)** 힘을 외력으로 인가합니다.

$$
\mathbf{f}_{\mathrm{spring}} = k_{\mathrm{virt}}\!\left(\Vert \mathbf{p}_B - \mathbf{p}_A \Vert_2 - L_0\right)\frac{\mathbf{p}_B - \mathbf{p}_A}{\Vert \mathbf{p}_B - \mathbf{p}_A \Vert_2}
$$

단일 큰 시간 스텝에서는 고강성 $k_{\mathrm{virt}}$가 수치 발산(Stiffness Instability)을 일으키므로, **교대 시뮬레이션 서브스텝(Alternating Simulation Substep)** 기법을 적용해 매 물리 스텝 내부에서 가상 스프링 길이 오차를 명목값 $L_0$로 빠르게 보정함으로써 GPU 병렬 학습 속도를 유지하면서도 실물 전이가 가능한 동역학 충실도를 확보했습니다.

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

본 논문은 순수 정리-증명형 제어 논문이 아니라 **대규모 시뮬레이션-실물 경험적 검증 + 신경망 내부 표현 해석(Mechanistic Interpretability)**을 통해 핵심 가설(“관측-행동 이력에 세계의 물리적 문맥이 내재되어 있으며, 인과 트랜스포머가 이를 문맥 내 추론한다”)을 입증합니다.

1. **가설 1 — 정보 비대칭성과 결합 목적함수의 이론적 타당성**:
   - POMDP에서 $\max_{\pi_o} J(\pi_o) \le \max_{\pi_s} J(\pi_s)$이지만, 교사의 행동 $\pi_s^*(\cdot \mid \mathbf{s}_t)$를 관측 이력에 사영(Projection)한 순수 모방 정책 $\hat{\pi}_o^{\mathrm{IL}} = \arg\min_{\pi_o} \mathbb{E}[D_{\mathrm{KL}}(\pi_o \Vert \pi_s^*)]$는 일반적으로 POMDP 최적 정책 $\pi_o^* = \arg\max_{\pi_o} J(\pi_o)$와 일치하지 않습니다(Imitation Gap / Dual Control 효과).
   - $\lambda(t) \to 0$ 어닐링은 초반 KL 정규화로 정책 탐색 공간을 제약해 분산(Variance)을 줄인 뒤, 후반부에는 편향(Bias) 없는 참 POMDP 목적함수 $J(\pi_o)$를 직접 최적화하므로 **편향-분산 트레이드오프를 시간축으로 해소**합니다. 이는 Fig. 8C의 Ablation에서 Joint Objective가 RL-only 및 IL-only 모두를 압도함으로써 정량 검증됩니다.
2. **가설 2 — 문맥 내 적응(In-Context Adaptation)의 신경 표현 검증 (Fig. 5 & Fig. 6)**:
   - 학습 중 보지 못한 **평지 $\to$ 내리막 경사 $\to$ 평지** 시퀀스에서 로봇은 자발적으로 보폭과 발 들기 높이를 줄였다가 복귀합니다.
   - 마지막 트랜스포머 층의 192차원 은닉 상태를 분석한 결과:
     - 특정 개별 뉴런들은 보행 주기(Gait Phase)에 동기화되어 평지에서는 큰 진폭, 경사면에서는 작은 진폭으로 진동(Fig. 5B).
     - 다른 뉴런들은 지형 유형(Terrain Type)에 반응하는 계단 함수 형태를 보임(Fig. 5C).
     - 192차원 은닉 상태를 **PCA 및 t-SNE**로 2차원 투영하면 지형 라벨 없이 학습했음에도 평지와 경사면 상태가 뚜렷한 클러스터로 분리됨(Fig. 5D).
   - 학습 중 전혀 경험하지 못한 **이산 단차 장애물 발 걸림(Foot-Trapping)** 시, 마지막 층 평균 뉴런 활성화에 뚜렷한 스파이크가 발생하며(Fig. 6B–C), 정책은 즉각 후속 스텝에서 다리를 **더 높고 빠르게** 들어 올려 장애물을 넘어갑니다.
3. **가설 3 — 어텐션 맵의 시간적 구조 분석 (Fig. 9)**:
   - 인과 트랜스포머의 어텐션 가중치를 시각화하면, 단순 최근 프레임만 보는 것이 아니라 **보행 주기에 맞춘 주기적(Periodic) 패턴**과 과거 발 접촉·충격 시점에 집중하는 선택적 어텐션이 자발적으로 형성됨을 확인했습니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)

- **핵심 가정 (Assumptions)**:
  1. **Blind 고유수용 보행**: 카메라/LiDAR 같은 외수용(Exteroceptive) 센서 없이 관절 엔코더와 IMU 이력만으로 지면과 외란을 반응적으로 추론합니다.
  2. **발가락 모터 고정 PD**: 4개의 발가락 모터는 정책이 제어하지 않고 기본 위치의 고정 PD로 유지합니다(모델 기반 제어 관행 채택).
  3. **2단계 시뮬레이션 필터링**: Isaac Gym의 폐쇄 사슬 근사 오차가 남아있을 수 있으므로, 실물 배포 전 제조사 고정밀 **Agility 시뮬레이터**에서 파라미터 변경 없이 안전성 검증(Filtering)을 거칩니다.
- **논문이 직접 밝힌 한계 및 향후 과제 (Limitations)**:
  1. **좌우 비대칭성 (Asymmetry)**: 보상 함수나 네트워크 구조에 좌우 대칭 제약(Symmetry Augmentation / Equivariant Network)을 강제하지 않아 좌측 횡보가 우측 횡보보다 더 매끄러운 미세 비대칭이 발생했습니다.
  2. **명령 속도 추종 오차**: 1 m/s 고속 보행 등에서 목표 속도를 1초 이내에 도달·추종하지만, 정상 상태(Steady-State)에서 약간의 추종 오차가 존재합니다.
  3. **극심한 외란 및 시각 부재**: 케이블로 매우 강하게 잡아당기는 수준의 극단적 외란에서는 넘어질 수 있으며, 높은 계단이나 구덩이처럼 사전 인지가 필수적인 지형은 외수용 비전 모달리티 통합이 필요합니다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 학습·검증 인프라 및 배포 사양
- **하드웨어 플랫폼**: Agility Robotics **Digit** (전신 휴머노이드, 30 DoF, 20개 구동 관절, 폐쇄 운동학 사슬).
- **학습 환경**: Isaac Gym + **4× NVIDIA A100 GPU**, 수천 개 병렬 환경, 도메인 랜덤화(로봇 동역학·제어 파라미터·지면 물리·평지/거친 평지/경사면 지형·관측 노이즈 및 지연).
- **실행 주기**: 신경망 정책 **50 Hz**, 저수준 관절 PD 제어기 **1 kHz**. (Agility 고정밀 시뮬레이터로 사전 안전 필터링 후 파라미터 수정 없이 **Zero-Shot** 실물 배포).

### 7.2 실물 야외/실내 강인성 및 시뮬레이션 벤치마크 (Fig. 1–4)
- **야외 실물 테스트**: 1주일간 버클리 캠퍼스 일대(잔디, 낙엽, 젖은 아스팔트, 경사로, 자갈, 보도블록 등)에서 **단 한 번의 낙상(Fall)도 없이** 신뢰성 높은 장거리 보행 달성.
- **실내 외란·지형·하중 테스트 (Fig. 2A–C)**: 축구공 투척/막대 밀기 등 외부 충격, 스펀지/경사판/미끄러운 표면/케이블 더미 등 비학습 지형, 다양한 무게의 배낭·쓰레기봉투 적재 하중에서도 안정 보행.
- **제조사 네이티브 제어기 대비 시뮬레이션 벤치마크 (Fig. 2D)**: 평지, 단차(Steps), 불안정 지면(Unstable Ground) 3개 시나리오 모두에서 Agility Robotics의 SOTA 네이티브 모델 기반 제어기를 큰 격차로 능가(특히 단차와 불안정 지면에서 압도적 안정성 우위).
- **자연스러운 보행 특성 (Fig. 3–4)**: 조이스틱 기반 연속 전진·후진·회전 전방향 보행, 정지 상태에서 **1초 이내에 1.0 m/s** 도달 및 유지, 그리고 팔에 대한 참조 궤적이나 명시적 제약 없이 에너지 최소화 보상만으로 **인간과 동일한 다리-팔 반대 위상(Contralateral) 팔 흔들기**가 창발.

### 7.3 핵심 Ablation 연구 (Fig. 8A–C, 30회 시행 평균 및 95% CI)

| Ablation 항목 | 비교 대상 | 핵심 결과 및 시사점 |
| :--- | :--- | :--- |
| **신경망 아키텍처 (Fig. 8A)** | MLP vs TCN vs LSTM vs **Causal Transformer** | 3개 난이도 시나리오(30회 시행) 평균 성공률에서 **Causal Transformer가 MLP·TCN·LSTM을 큰 폭으로 능가**. 언어·비전처럼 휴머노이드 보행에서도 트랜스포머의 스케일링 잠재력 확인 |
| **문맥 길이 $l$ (Fig. 8B)** | 짧은 문맥 vs 긴 문맥 ($l = 16$ 등, 1 m/s 경사면 2종) | 두 경사면 환경 모두에서 **문맥 길이 $l$이 길어질수록 성공률과 안정성이 일관되게 상승** — 과거 관측-행동 이력이 지형·동역학 추론에 핵심적임을 입증 |
| **학습 목적함수 (Fig. 8C)** | IL Only ($D_{\mathrm{KL}}$) vs RL Only ($\mathcal{L}_{\mathrm{RL}}$) vs **Joint (RL + 어닐링 $\lambda D_{\mathrm{KL}}$)** | **결합 목적함수(Joint)**가 순수 모방(4족 보행 RMA류 관행)과 순수 RL(교사 없는 학습) 모두를 뚜렷하게 상회 |

- **실무 구현 포인트**:
  1. **Actor-Critic 가중치 비공유**: PPO 학습 시 액터(Causal Transformer)와 크리틱(특권 상태를 입력받는 비대칭 크리틱 활용 가능)의 가중치를 공유하지 않는 것이 안정적입니다.
  2. **어닐링 시점**: $\lambda(t)$를 학습 시작부터 끝까지 0으로 떨어뜨리는 것보다 **학습 중반(Midpoint)에 0에 도달**하게 하여, 후반부 절반을 순수 POMDP RL 최적화에 할당하는 것이 성능 극대화의 열쇠입니다.
  3. **속도 명령 컷오프(Cut-off)**: 매우 작은 랜덤 속도 명령은 $0$으로 클리핑해 제자리 정지(Standing) 안정성을 확보해야 합니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 교사 정책 $\pi_s(\mathbf{a}_t \mid \mathbf{s}_t)$는 완벽한 참 상태 $\mathbf{s}_t$를 보는데, 왜 Stage 2에서 $\lambda$를 $0$으로 어닐링한 뒤 학생 정책 $\pi_o(\mathbf{a}_t \mid \mathbf{h}_t)$가 순수 모방($\lambda > 0$ 고정)보다 더 높은 실물·시뮬레이션 성공률을 보이는가?
> - *해설*: 교사는 지면 경사나 단차 높이를 미리 알기 때문에 그에 딱 맞는 공격적 발 착지를 수행합니다. 반면 눈이 가려진(Blind) 학생이 그 행동을 평균적으로 따라 하면 실제 지형이 다를 때 발이 걸리거나 넘어집니다. $\lambda \to 0$이 되어 순수 POMDP 보상을 최적화하면, 학생은 관측 불확실성에 강인한 **보수적·탐색적 보행 전략(예: 경사면에서 작은 보폭으로 지면을 탐색하며 걷기)**을 스스로 터득하게 됩니다.

> **고민 2.** 왜 입력 토큰에 현재 관측 $\mathbf{o}_t$만 넣지 않고 **과거 행동 $\mathbf{a}_{t-1}$을 쌍 $(\mathbf{o}_t, \mathbf{a}_{t-1})$으로 함께** 넣는가?
> - *해설*: 로봇의 물리적 환경(마찰, 경사, 발 걸림, 하중)을 역추론(System Identification)하려면 **“내가 어떤 명령 $\mathbf{a}_{t-1}$을 내렸을 때 실제 관절과 몸체가 어떻게 반응($\mathbf{o}_t$)했는가”**의 입출력 차이를 비교해야 합니다. 예를 들어 다리를 앞으로 뻗는 명령 $\mathbf{a}_{t-1}$을 줬는데 관절 위치 $\mathbf{o}_t$가 예상만큼 변하지 않았다면, 트랜스포머는 즉시 ‘발 걸림(Foot-Trapping)’을 감지하고 다음 스텝에 다리를 더 높이 들어 올릴 수 있습니다.

> **고민 3.** 인과 트랜스포머에서 문맥 길이 $l=16$ (50 Hz 기준 $0.32\text{ s}$)은 물리적으로 어떤 시간 스케일에 해당하는가? 만약 $l=2$로 너무 짧거나 $l=200$으로 너무 길면 어떤 문제가 발생하는가?
> - *해설*: 인간 및 휴머노이드 보행의 한 발짝(Single Step) 주기는 대략 $0.3 \sim 0.6\text{ s}$입니다. $l=16$ ($0.32\text{ s}$)은 최근 반 주기~한 주기 내의 발 착지·스윙·충격 역학을 포착하기에 충분한 길이입니다. $l=2$이면 지형 경사나 주기적 보행 위상을 추론하기 어렵고, $l=200$이면 어텐션 연산량 $O(l^2)$이 50 Hz 온보드 실시간 추론 예산을 초과하고 오래된 무관한 이력에 과적합될 위험이 커집니다.

> **고민 4.** Isaac Gym에서 폐쇄 운동학 사슬을 가상 스프링 $\mathbf{f}_{\mathrm{spring}}$으로 근사할 때 왜 교대 서브스텝(Alternating Substep)이 필수적인가?
> - *해설*: 금속 푸시로드를 모사하려면 가상 스프링 강성 $k_{\mathrm{virt}}$가 매우 커야 합니다. 명시적 오일러(Explicit Euler) 적분기에서 고유진동수 $\omega_n = \sqrt{k_{\mathrm{virt}}/m}$가 시뮬레이션 시간 스텝 $\Delta t$의 안정 한계($\Delta t < 2/\omega_n$)를 넘으면 에너지가 폭발합니다. 서브스텝으로 스프링 길이 오차를 반복 보정하면 큰 메인 스텝의 GPU 병렬 효율을 유지하면서도 강성 발산 없이 폐쇄 기구학 구속을 유지할 수 있습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론 기반 교재 및 선행 연구**:
  - [Sutton & Barto Ch. 3 (유한 MDP)](book-rl-sutton-ch03) 및 [Ch. 11 (함수 근사·부분 관측)](book-rl-sutton-ch11): 보상 설계, POMDP 신념 근사, 온-폴리시 정책 경사법의 이론적 토대입니다.
  - [Hwangbo et al. (Science Robotics 2019, ANYmal)](paper-2019-hwangbo-legged-rl): 4족 보행에서 시뮬레이션 RL + Sim-to-Real 패러다임을 연 선구적 연구로, 본 논문은 이를 **전신 이족 휴머노이드 + 폐쇄 사슬 + 인과 트랜스포머 + 결합 어닐링 목적함수**로 확장했습니다.
  - Kumar et al. (RSS 2021, RMA)의 교사-학생 적응 모듈 패러다임을 별도 잠재 추정기 없이 **단일 인과 트랜스포머의 문맥 내 적응**으로 통합하고, 순수 모방의 한계를 **Joint RL+IL 어닐링**으로 극복했습니다.
- **후속 파생 흐름**:
  - **Humanoid-as-Next-Token-Prediction (Radosavovic et al., 2024)**: 본 논문의 저자들이 이어서 발표한 후속 연구로, 보행 정책을 넘어 감각-운동 궤적 전체를 자기회귀 트랜스포머(Humanoid Transformer)로 사전학습하는 로보틱스 파운데이션 모델 흐름으로 확장되었습니다.
  - **시각(Exteroceptive) 결합 휴머노이드 파쿠르 및 전신 로코-매니퓰레이션(Loco-Manipulation)**: 깊이 카메라·높이 맵(Elevation Map)과 상반신 조작을 결합해 계단·장애물 돌파와 물체 운반을 동시에 수행하는 현대 휴머노이드 RL(Unitree H1/G1, Digit, Figure, Optimus 등)의 표준 아키텍처 중 하나로 자리 잡았습니다.
