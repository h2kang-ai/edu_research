---
id: "paper-2024-chi-diffusion-policy"
type: "paper"
title: "Diffusion Policy: Visuomotor Policy Learning via Action Diffusion"
authors: ["Cheng Chi", "Zhenjia Xu", "Siyuan Feng", "Eric A. Cousineau", "Yilun Du", "Benjamin Burchfiel", "Russ Tedrake", "Shuran Song"]
year: 2024
venue: "IJRR"
venue_tier: "SCIE-Top"
doi: "10.1177/02783649241273668"
url: "https://arxiv.org/abs/2303.04137"
pdf_path: "library/papers/2024_chi_diffusion_policy_visuomotor_action_diffusion.pdf"
method: ["imitation-vla"]
platform: ["manipulator"]
system_scale: ["single-agent"]
task: ["manipulation"]
keywords: ["DDPM", "DDIM", "BC", "EBM", "IBC", "BET", "FiLM", "EMA", "Score Matching", "Receding Horizon"]
summary: "로봇의 시각-운동 정책을 관측 조건부 확산 생성 과정(Conditional DDPM)으로 정식화하여 다봉 행동 분포, 고차원 액션 시퀀스 예측(후퇴 지평선 제어), 안정적 학습을 동시에 달성하고, 4개 벤치마크 15개 태스크에서 기존 SOTA 대비 평균 +46.9% 성능 향상과 고난도 실물 단팔·양팔 조작을 입증한 모방학습 분기점 논문입니다."
relations:
  - target: "book-modern-robotics-ch12"
    type: "textbook_foundation"
    label: "접촉·조작 물리 기반"
  - target: "book-modern-robotics-ch09"
    type: "textbook_foundation"
    label: "궤적 생성 → 액션 청크 생성"
  - target: "paper-2019-hwangbo-legged-rl"
    type: "compares_with"
    label: "강화학습 vs 확산 모방학습"
---

## 1. 한 줄 핵심 요약
> 기존 행동 복제(**BC**, Behavioral Cloning)는 인간 시연에 내재된 **다봉(Multimodal) 행동 분포**를 단일 평균으로 뭉개버리거나(MSE 회귀), 에너지 기반 모델(**IBC**)의 정규화 상수 추정 때문에 학습이 극도로 불안정해지는 근본적 한계를 안고 있었습니다. **Diffusion Policy**는 로봇의 시각-운동 정책을 **시각 관측 $\mathbf{O}_t$에 조건부인 잡음 제거 확산 과정(DDPM)**으로 정식화하여, 에너지 함수의 기울기(Stein 스코어)를 안정적인 MSE 손실로 직접 학습하고 추론 시 확률적 랑주뱅 동역학으로 **미래 행동 시퀀스($T_p$ 스텝)**를 생성합니다. 여기에 **후퇴 지평선 실행($T_a$ 스텝)**, **1회 시각 인코딩 조건화**, **위치 제어 행동 공간**, **DDIM 가속 추론(10 Hz)**을 결합해 4개 시뮬레이션 벤치마크(15개 태스크)에서 기존 SOTA 대비 평균 **+46.9%**의 성능 향상을 달성하고, 실물 단팔·양팔 6-DoF 조작에서도 인간 수준에 근접한 강인성을 입증했습니다.

## 2. 대표 블록다이어그램 (Conditional Action Diffusion & Receding-Horizon Loop)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diffusion Policy 시각 조건부 액션 확산 및 후퇴 지평선 폐루프 아키텍처">
    <defs>
      <marker id="arr-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-dp-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-dp-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-dp-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
    </defs>

    <!-- 1. Observation & Visual Encoder -->
    <rect x="16" y="24" width="176" height="122" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="104" y="48" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">1. 시각·고유수용 관측</text>
    <text x="104" y="68" text-anchor="middle" font-size="11" fill="#1d4ed8">최근 T_o 스텝 (보통 T_o=2)</text>
    <rect x="28" y="80" width="152" height="54" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="104" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#1e40af">ResNet-18 (End-to-End)</text>
    <text x="104" y="116" text-anchor="middle" font-size="10" fill="#475569">Spatial Softmax + GroupNorm</text>
    <text x="104" y="129" text-anchor="middle" font-size="9.5" fill="#2563eb">루프 외부 1회 인코딩 → O_t</text>

    <!-- 2. Conditional Denoising Diffusion Loop -->
    <rect x="232" y="16" width="388" height="168" rx="14" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="426" y="40" text-anchor="middle" font-size="13.5" font-weight="800" fill="#4c1d95">2. 관측 조건부 디노이징 확산 루프 (k = K → 0)</text>

    <!-- Gaussian Noise Init -->
    <rect x="246" y="54" width="106" height="52" rx="8" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.5"/>
    <text x="299" y="75" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b21b6">초기 가우시안 잡음</text>
    <text x="299" y="93" text-anchor="middle" font-size="11" fill="#6d28d9">A_t^K ~ N(0, I)</text>

    <!-- Noise Predictor Network -->
    <rect x="372" y="50" width="234" height="62" rx="8" fill="#ffffff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="489" y="70" text-anchor="middle" font-size="12" font-weight="800" fill="#4c1d95">잡음 예측망 ε_θ(O_t, A_t^k, k)</text>
    <text x="489" y="87" text-anchor="middle" font-size="10.2" fill="#475569">1D Temporal CNN (FiLM 조건화)</text>
    <text x="489" y="102" text-anchor="middle" font-size="10.2" fill="#475569">또는 Time-Series Transformer (Causal+Cross)</text>

    <!-- Langevin / DDIM Update -->
    <rect x="266" y="126" width="326" height="46" rx="8" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.5"/>
    <text x="429" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#4c1d95">랑주뱅 / DDIM 역방 업데이트 (K=100 학습, 10~16 추론)</text>
    <text x="429" y="163" text-anchor="middle" font-size="10.8" fill="#5b21b6">A_t^{k-1} = α ( A_t^k - γ · ε_θ(O_t, A_t^k, k) + N(0, σ²I) )</text>

    <!-- 3. Receding Horizon Execution -->
    <rect x="656" y="24" width="188" height="122" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="750" y="48" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">3. 후퇴 지평선 액션 청크</text>
    <text x="750" y="68" text-anchor="middle" font-size="11" fill="#047857">예측 시퀀스 A_t^0 (T_p = 16)</text>
    <rect x="668" y="80" width="164" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="750" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#065f46">앞선 T_a=8 스텝만 실행</text>
    <text x="750" y="116" text-anchor="middle" font-size="10" fill="#475569">위치 제어 + 6D 회전 (10 Hz)</text>
    <text x="750" y="129" text-anchor="middle" font-size="9.5" fill="#059669">시간적 일관성 &amp; 지연 강인성</text>

    <!-- 4. Mid-level Controller & Robot Plant -->
    <rect x="190" y="226" width="480" height="74" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="430" y="250" text-anchor="middle" font-size="13.5" font-weight="800" fill="#92400e">4. 중위 제어기 및 물리 로봇 환경 (Closed-Loop Plant)</text>
    <text x="430" y="270" text-anchor="middle" font-size="11" fill="#b45309">UR5 (125 Hz 선형 보간) · Franka Panda 단팔/양팔 (1 kHz QP 미분 역기구학 + 충돌 회피)</text>
    <text x="430" y="288" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">접촉·유체·변형물 상호작용 후 차기 관측 O_{t+T_a} 수집 → 재계획</text>

    <!-- Connecting Arrows -->
    <!-- Obs -> Network -->
    <path d="M 192 82 L 232 82" fill="none" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-dp-blue)"/>
    <text x="212" y="74" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2563eb">O_t</text>

    <!-- Init -> Network -->
    <line x1="352" y1="80" x2="372" y2="80" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr-dp-purple)"/>

    <!-- Network -> Update -->
    <line x1="489" y1="112" x2="489" y2="126" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr-dp-purple)"/>

    <!-- Update loop back to Network -->
    <path d="M 380 126 L 380 118 L 415 118 L 415 112" fill="none" stroke="#6d28d9" stroke-width="1.6" stroke-dasharray="3,2" marker-end="url(#arr-dp-purple)"/>
    <text x="342" y="121" text-anchor="middle" font-size="9.5" fill="#6d28d9">반복(k-1)</text>

    <!-- Diffusion Loop -> Action Chunk -->
    <path d="M 620 82 L 656 82" fill="none" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-dp-green)"/>
    <text x="638" y="73" text-anchor="middle" font-size="10.5" font-weight="700" fill="#059669">A_t^0</text>

    <!-- Action Chunk -> Robot Plant -->
    <path d="M 750 146 L 750 263 L 670 263" fill="none" stroke="#1e293b" stroke-width="2.2" marker-end="url(#arr-dp)"/>
    <text x="795" y="210" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e293b">목표 포즈</text>
    <text x="795" y="224" text-anchor="middle" font-size="10" fill="#475569">T_a 스텝 실행</text>

    <!-- Feedback Loop: Robot Plant -> Sensors -->
    <path d="M 190 263 L 104 263 L 104 146" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-dp-blue)"/>
    <text x="58" y="210" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2563eb">폐루프 피드백</text>
    <text x="58" y="224" text-anchor="middle" font-size="10" fill="#475569">RGB + 고유수용</text>
  </svg>
  <p class="diagram-caption">그림 1. Diffusion Policy의 시각 조건부 디노이징 확산 과정(DDPM/DDIM)과 후퇴 지평선 폐루프 제어 파이프라인</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 행동 복제(BC) 기법의 이론적·실무적 한계
시연 데이터셋 $\mathcal{D} = \{(\mathbf{O}_t, \mathbf{A}_t)\}$로부터 시각-운동 정책(Visuomotor Policy)을 학습하는 문제는 일반 지도 회귀와 본질적으로 다릅니다.

1. **명시적 결정론적 정책 (Explicit Regression Policy)**: 관측을 단일 행동으로 직접 매핑($\mathbf{a} = \pi_\theta(\mathbf{o})$)하고 MSE 손실로 학습합니다. 추론은 빠르지만, 인간 시연에 존재하는 **다봉성(Multimodality)**(예: 장애물을 왼쪽으로 돌아갈 수도, 오른쪽으로 돌아갈 수도 있음)을 표현하지 못하고 두 모드의 중간값을 출력하는 **모드 평균화(Mode Averaging)**로 실패합니다.
2. **이산화·혼합 분포 명시적 정책 (MDN / LSTM-GMM / BET)**: 행동을 이산 빈(Bin)으로 양자화하면 행동 차원 $d_a$가 커질 때 빈 개수가 지수적으로 폭발합니다. 가우시안 혼합 모델(**LSTM-GMM**, Mandlekar et al., 2021)이나 $k$-means 클러스터+오프셋(**BET**, Shafiullah et al., 2022)은 모드 개수 $M$을 사전에 고정해야 하며, 모드 붕괴(Mode Collapse), 하이퍼파라미터 민감성, 그리고 매 스텝 독립 샘플링에 따른 **시간적 비일관성(모드 진동)** 문제를 겪습니다.
3. **암묵적 에너지 기반 정책 (Implicit Policy / IBC, Florence et al., 2021)**: 에너지 함수 $E_\theta(\mathbf{o}, \mathbf{a})$를 학습해 $\arg\min_{\mathbf{a}} E_\theta(\mathbf{o}, \mathbf{a})$로 행동을 추론합니다. 이론적으로는 임의의 다봉 분포를 표현할 수 있지만, 학습 시 난해한 정규화 상수(Partition Function) $Z(\mathbf{o}, \theta)$를 부정 샘플링(InfoNCE)으로 근사해야 하므로 **심각한 학습 불안정성**과 고차원 행동 시퀀스 샘플링 한계를 보입니다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 범위 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $T_o$ | $\mathbb{Z}_+$ (보통 $2$) | **관측 지평선 (Observation Horizon)**: 정책 입력으로 사용하는 최근 관측 프레임 수 |
| $T_p$ | $\mathbb{Z}_+$ (보통 $16$ 또는 $10$) | **행동 예측 지평선 (Action Prediction Horizon)**: 확산 모델이 한 번에 생성하는 미래 행동 시퀀스 길이 |
| $T_a$ | $\mathbb{Z}_+$, $1 \le T_a \le T_p$ (보통 $8$) | **행동 실행 지평선 (Action Execution Horizon)**: 재계획 전 실제 로봇에 실행하는 행동 스텝 수 |
| $\mathbf{O}_t$ | $\mathbb{R}^{T_o \times d_o}$ | 시점 $t$ 기준 최근 $T_o$ 스텝의 관측 표현(다중 카메라 시각 임베딩 + 말단 포즈/그리퍼 고유수용 상태) |
| $\mathbf{A}_t, \mathbf{A}_t^0$ | $\mathbb{R}^{T_p \times d_a}$ | 시점 $t$에서 예측한 미래 $T_p$ 스텝의 무잡음 행동 청크(Action Sequence) |
| $k, K$ | $k \in \{1, \dots, K\}$ | 확산/디노이징 반복 단계 ($K=100$ 학습, DDIM 추론 시 $10 \sim 16$) |
| $\mathbf{A}_t^k$ | $\mathbb{R}^{T_p \times d_a}$ | 확산 단계 $k$에서의 잡음 행동 시퀀스 ($\mathbf{A}_t^K \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$) |
| $\beta_k, \tilde{\alpha}_k, \bar{\alpha}_k$ | $(0, 1)$ | 표준 DDPM 분산 스케줄 ($\tilde{\alpha}_k = 1 - \beta_k$, $\bar{\alpha}_k = \prod_{s=1}^k \tilde{\alpha}_s$, Square Cosine Schedule) |
| $\alpha_k, \gamma_k, \sigma_k$ | $\mathbb{R}_+$ | Chi et al. 표기의 역방 업데이트 잡음 스케줄 계수(학습률 및 섭동 크기 역할) |
| $\varepsilon^k$ | $\mathbb{R}^{T_p \times d_a}$ | 단계 $k$에 해당하는 가산 가우시안 잡음 (표준화 표기 $\boldsymbol{\epsilon} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$) |
| $\varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^k, k)$ | $\mathbb{R}^{T_p \times d_a}$ | 파라미터 $\theta$를 갖는 관측 조건부 잡음 예측 신경망 (CNN 또는 Transformer) |
| $\nabla_{\mathbf{A}} \log p(\mathbf{A} \mid \mathbf{O})$ | $\mathbb{R}^{T_p \times d_a}$ | 조건부 행동 분포의 **Stein 스코어 함수 (Score Function)** |
| $E_\theta(\mathbf{O}, \mathbf{A}), Z(\mathbf{O}, \theta)$ | $\mathbb{R}, \mathbb{R}_+$ | EBM(IBC)의 스칼라 에너지 함수 및 행동 공간 적분 정규화 상수 |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 표준 행동 복제(MSE Explicit Policy)의 다봉 분포 실패 증명 (Mode Averaging)
전문가 시연 데이터 $(\mathbf{O}, \mathbf{A}) \sim p_{\mathrm{data}}(\mathbf{O}, \mathbf{A})$에 대해 명시적 정책 $\pi_\theta(\mathbf{O})$가 평균 제곱 오차(MSE) 손실을 최소화한다고 가정합시다.

$$
\mathcal{J}(\theta) = \mathbb{E}_{(\mathbf{O}, \mathbf{A}) \sim p_{\mathrm{data}}}\!\left[\Vert \pi_\theta(\mathbf{O}) - \mathbf{A} \Vert_2^2\right] = \mathbb{E}_{\mathbf{O}}\!\left[\mathbb{E}_{\mathbf{A} \mid \mathbf{O}}\!\left[\Vert \pi_\theta(\mathbf{O}) - \mathbf{A} \Vert_2^2 \mid \mathbf{O}\right]\right]
$$

내부 조건부 기댓값에 조건부 평균 $\boldsymbol{\mu}(\mathbf{O}) := \mathbb{E}[\mathbf{A} \mid \mathbf{O}]$를 더하고 빼서 전개합니다.

$$
\begin{aligned}
\mathbb{E}\!\left[\Vert \pi_\theta(\mathbf{O}) - \mathbf{A} \Vert_2^2 \mid \mathbf{O}\right]
&= \mathbb{E}\!\left[\Vert (\pi_\theta(\mathbf{O}) - \boldsymbol{\mu}(\mathbf{O})) + (\boldsymbol{\mu}(\mathbf{O}) - \mathbf{A}) \Vert_2^2 \mid \mathbf{O}\right] \\
&= \Vert \pi_\theta(\mathbf{O}) - \boldsymbol{\mu}(\mathbf{O}) \Vert_2^2 + 2(\pi_\theta(\mathbf{O}) - \boldsymbol{\mu}(\mathbf{O}))^\top \underbrace{\mathbb{E}[\boldsymbol{\mu}(\mathbf{O}) - \mathbf{A} \mid \mathbf{O}]}_{=\,\mathbf{0}} + \mathbb{E}\!\left[\Vert \mathbf{A} - \boldsymbol{\mu}(\mathbf{O}) \Vert_2^2 \mid \mathbf{O}\right] \\
&= \Vert \pi_\theta(\mathbf{O}) - \mathbb{E}[\mathbf{A} \mid \mathbf{O}] \Vert_2^2 + \mathrm{Tr}\!\left(\mathrm{Cov}(\mathbf{A} \mid \mathbf{O})\right)
\end{aligned}
$$

두 번째 항은 $\theta$에 무관한 조건부 분산(Bayes 불가약 오차)이므로, 신경망 표현력이 무한할 때 MSE 손실의 전역 최적 정책은 반드시 **조건부 기댓값**으로 수렴합니다.

$$
\pi^*(\mathbf{O}) = \mathbb{E}[\mathbf{A} \mid \mathbf{O}]
$$

이제 Push-T 태스크(Fig. 3)처럼 T-블록 정면에서 왼쪽 우회($\boldsymbol{\mu}_L$)와 오른쪽 우회($\boldsymbol{\mu}_R$)가 동등하게 시연된 대칭 이봉(Bimodal) 분포 $p(\mathbf{A} \mid \mathbf{O}) = \frac{1}{2}\mathcal{N}(\boldsymbol{\mu}_L, \sigma^2 \mathbf{I}) + \frac{1}{2}\mathcal{N}(\boldsymbol{\mu}_R, \sigma^2 \mathbf{I})$를 고려하면:

$$
\pi^*(\mathbf{O}) = \frac{1}{2}\boldsymbol{\mu}_L + \frac{1}{2}\boldsymbol{\mu}_R
$$

이 평균 행동은 두 유효 모드 사이의 **저확률 밀도 영역($p(\pi^*(\mathbf{O}) \mid \mathbf{O}) \approx 0$)**에 놓이며, 물리적으로는 블록을 비켜 가지 못하고 정면으로 충돌하거나 어느 쪽으로도 진행하지 못하는 **모드 평균화(Mode Averaging)** 실패를 일으킵니다. 따라서 결정론적 회귀가 아닌 **조건부 확률 분포 $p(\mathbf{A}_t \mid \mathbf{O}_t)$ 자체를 샘플링할 수 있는 생성 모델**이 필수적입니다.

### 4.2 시각 관측 조건부 DDPM 전방 과정 및 역방 디노이징 유도

#### (1) 전방 노이징 과정 (Forward Diffusion Process)의 폐형식 유도
무잡음 전문가 행동 시퀀스 $\mathbf{A}^0 \equiv \mathbf{A}_t^0 \sim q(\mathbf{A}^0 \mid \mathbf{O}_t)$에 $K$ 스텝에 걸쳐 점진적으로 가우시안 잡음을 주입하는 마르코프 체인을 정의합니다.

$$
q(\mathbf{A}^k \mid \mathbf{A}^{k-1}) = \mathcal{N}\!\left(\mathbf{A}^k;\; \sqrt{1 - \beta_k}\,\mathbf{A}^{k-1},\; \beta_k \mathbf{I}\right), \quad k = 1, \dots, K
$$

편의상 $\tilde{\alpha}_k := 1 - \beta_k$, 누적곱 $\bar{\alpha}_k := \prod_{s=1}^k \tilde{\alpha}_s$라 두면(Chi et al.의 업데이트 계수 $\alpha$와 구분하기 위해 표준 DDPM 계수를 $\tilde{\alpha}_k$로 표기), 재매개변수화 트릭(Reparameterization Trick)을 재귀적으로 전개할 수 있습니다.

$$
\begin{aligned}
\mathbf{A}^k &= \sqrt{\tilde{\alpha}_k}\,\mathbf{A}^{k-1} + \sqrt{1 - \tilde{\alpha}_k}\,\boldsymbol{\epsilon}_{k-1} \\
&= \sqrt{\tilde{\alpha}_k \tilde{\alpha}_{k-1}}\,\mathbf{A}^{k-2} + \sqrt{\tilde{\alpha}_k(1 - \tilde{\alpha}_{k-1})}\,\boldsymbol{\epsilon}_{k-2} + \sqrt{1 - \tilde{\alpha}_k}\,\boldsymbol{\epsilon}_{k-1}
\end{aligned}
$$

독립 표준 가우시안 변수의 합 $\mathcal{N}(\mathbf{0}, \sigma_1^2 \mathbf{I}) + \mathcal{N}(\mathbf{0}, \sigma_2^2 \mathbf{I}) = \mathcal{N}(\mathbf{0}, (\sigma_1^2 + \sigma_2^2)\mathbf{I})$ 성질을 이용하면 분산이 $\tilde{\alpha}_k(1 - \tilde{\alpha}_{k-1}) + (1 - \tilde{\alpha}_k) = 1 - \tilde{\alpha}_k\tilde{\alpha}_{k-1}$로 합쳐집니다. 이를 $k=1$까지 귀납적으로 반복하면 임의의 단계 $k$를 단 한 번에 샘플링하는 **폐형식(Closed-Form) 전방 분포**가 얻어집니다.

$$
q(\mathbf{A}^k \mid \mathbf{A}^0) = \mathcal{N}\!\left(\mathbf{A}^k;\; \sqrt{\bar{\alpha}_k}\,\mathbf{A}^0,\; (1 - \bar{\alpha}_k)\mathbf{I}\right)
$$

$$
\mathbf{A}^k = \sqrt{\bar{\alpha}_k}\,\mathbf{A}^0 + \sqrt{1 - \bar{\alpha}_k}\,\boldsymbol{\epsilon}, \qquad \boldsymbol{\epsilon} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})
$$

$K$가 충분히 크면 $\bar{\alpha}_K \to 0$이 되어 $q(\mathbf{A}^K \mid \mathbf{A}^0) \approx \mathcal{N}(\mathbf{0}, \mathbf{I})$인 등방성 표준 가우시안 사전 분포로 수렴합니다.

#### (2) 변분 하한(VLB)으로부터 잡음 예측 MSE 손실 유도
Diffusion Policy는 Diffuser(Janner et al., 2022)처럼 관측-행동 결합 분포 $p(\mathbf{A}_t, \mathbf{O}_t)$를 모델링하지 않고, **관측 조건부 분포 $p_\theta(\mathbf{A}_t^0 \mid \mathbf{O}_t)$**를 직접 근사합니다. 옌센 부등식(Jensen's Inequality)을 적용한 음의 로그 우도의 변분 상한(VLB)은 다음과 같이 전개됩니다.

$$
\begin{aligned}
\mathbb{E}_{q}\!\left[-\log p_\theta(\mathbf{A}^0 \mid \mathbf{O})\right]
&\le \mathbb{E}_q\!\left[-\log \frac{p_\theta(\mathbf{A}^{0:K} \mid \mathbf{O})}{q(\mathbf{A}^{1:K} \mid \mathbf{A}^0)}\right] \\
&= \mathbb{E}_q\!\left[ \underbrace{D_{\mathrm{KL}}\!\left(q(\mathbf{A}^K \mid \mathbf{A}^0) \Vert p(\mathbf{A}^K)\right)}_{L_K:\;\theta\text{ 무관}} + \sum_{k=2}^K \underbrace{D_{\mathrm{KL}}\!\left(q(\mathbf{A}^{k-1} \mid \mathbf{A}^k, \mathbf{A}^0) \Vert p_\theta(\mathbf{A}^{k-1} \mid \mathbf{A}^k, \mathbf{O})\right)}_{L_{k-1}} - \log p_\theta(\mathbf{A}^0 \mid \mathbf{A}^1, \mathbf{O}) \right]
\end{aligned}
$$

베이즈 정리에 의해 $\mathbf{A}^0$가 주어졌을 때의 참 역방 사후 분포 $q(\mathbf{A}^{k-1} \mid \mathbf{A}^k, \mathbf{A}^0) = \mathcal{N}(\tilde{\boldsymbol{\mu}}_k(\mathbf{A}^k, \mathbf{A}^0), \tilde{\beta}_k \mathbf{I})$는 해석적으로 계산되며, 평균과 분산은 다음과 같습니다.

$$
\tilde{\boldsymbol{\mu}}_k(\mathbf{A}^k, \mathbf{A}^0) = \frac{\sqrt{\bar{\alpha}_{k-1}}\,\beta_k}{1 - \bar{\alpha}_k}\mathbf{A}^0 + \frac{\sqrt{\tilde{\alpha}_k}(1 - \bar{\alpha}_{k-1})}{1 - \bar{\alpha}_k}\mathbf{A}^k, \qquad \tilde{\beta}_k = \frac{1 - \bar{\alpha}_{k-1}}{1 - \bar{\alpha}_k}\beta_k
$$

여기에 전방 공식에서 얻은 $\mathbf{A}^0 = \frac{1}{\sqrt{\bar{\alpha}_k}}\!\left(\mathbf{A}^k - \sqrt{1 - \bar{\alpha}_k}\,\boldsymbol{\epsilon}\right)$를 대입해 정리하면 $\mathbf{A}^0$가 소거되고 잡음 $\boldsymbol{\epsilon}$의 선형 함수로 깔끔하게 환원됩니다.

$$
\tilde{\boldsymbol{\mu}}_k(\mathbf{A}^k, \boldsymbol{\epsilon}) = \frac{1}{\sqrt{\tilde{\alpha}_k}}\!\left(\mathbf{A}^k - \frac{1 - \tilde{\alpha}_k}{\sqrt{1 - \bar{\alpha}_k}}\,\boldsymbol{\epsilon}\right)
$$

따라서 학습 모델 $p_\theta(\mathbf{A}^{k-1} \mid \mathbf{A}^k, \mathbf{O}) = \mathcal{N}(\boldsymbol{\mu}_\theta(\mathbf{O}, \mathbf{A}^k, k), \tilde{\sigma}_k^2 \mathbf{I})$의 평균을 동일한 구조로 매개변수화하면:

$$
\boldsymbol{\mu}_\theta(\mathbf{O}_t, \mathbf{A}_t^k, k) = \frac{1}{\sqrt{\tilde{\alpha}_k}}\!\left(\mathbf{A}_t^k - \frac{1 - \tilde{\alpha}_k}{\sqrt{1 - \bar{\alpha}_k}}\,\varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^k, k)\right)
$$

두 가우시안 사이의 KL 발산 $L_{k-1}$은 $\frac{1}{2\tilde{\sigma}_k^2}\Vert \tilde{\boldsymbol{\mu}}_k - \boldsymbol{\mu}_\theta \Vert_2^2$에 비례하므로, 단계별 가중치 상수를 제거한 Ho et al. (2020)의 단순화 목적함수이자 Chi et al. (Eq. 5)의 훈련 손실로 귀결됩니다.

$$
\mathcal{L}(\theta) = \mathrm{MSE}\!\left(\varepsilon^k,\; \varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^0 + \varepsilon^k, k)\right)
$$

*(참고: 실제 DDPM 분산 보존 구현에서는 입력을 $\sqrt{\bar{\alpha}_k}\mathbf{A}_t^0 + \sqrt{1-\bar{\alpha}_k}\boldsymbol{\epsilon}$로 스케일링하여 $\boldsymbol{\epsilon}$을 예측하며, 논문 Eq. (5)는 직관적 가산 잡음 형태 $\mathbf{A}_t^0 + \varepsilon^k$로 표기합니다.)*

#### (3) 역방 디노이징 샘플링 (Stochastic Langevin Dynamics / DDPM Update)
학습된 잡음 예측망 $\varepsilon_\theta$를 이용해 $\mathbf{A}_t^K \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$에서 출발해 $k = K, K-1, \dots, 1$ 순으로 잡음을 제거하는 역방 업데이트(Chi et al. Eq. 4)는 다음과 같습니다.

$$
\mathbf{A}_t^{k-1} = \alpha\left(\mathbf{A}_t^k - \gamma\,\varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^k, k) + \mathcal{N}(\mathbf{0}, \sigma^2 \mathbf{I})\right)
$$

위에서 유도한 DDPM 역방 평균 $\boldsymbol{\mu}_\theta$와 정확히 대비하면 각 잡음 스케줄 파라미터의 대응 관계가 명확해집니다.

$$
\alpha_k = \frac{1}{\sqrt{\tilde{\alpha}_k}}, \qquad \gamma_k = \frac{1 - \tilde{\alpha}_k}{\sqrt{1 - \bar{\alpha}_k}}, \qquad \alpha_k \sigma_k = \tilde{\sigma}_k
$$

이 식은 $\mathbf{A}' = \mathbf{A} - \gamma \nabla E(\mathbf{A})$ 형태의 **확률적 경사 하강(Noisy Gradient Descent / Stochastic Langevin Dynamics)** 한 스텝으로 해석됩니다. 논문에서는 제어 신호의 저주파·고주파 특성을 균형 있게 포착하기 위해 iDDPM(Nichol & Dhariwal, 2021)의 **Square Cosine Schedule**을 채택합니다.

$$
\bar{\alpha}_k = \frac{f(k)}{f(0)}, \qquad f(k) = \cos^2\!\left(\frac{k/K + s}{1 + s} \cdot \frac{\pi}{2}\right)
$$

**관측 조건화의 결정적 이점**: $\mathbf{O}_t$를 확산 대상에서 제외하고 조건으로만 주입함으로써, 시각 인코더(ResNet-18)는 $K$번의 디노이징 루프 바깥에서 **단 1회만** 실행됩니다. 덕분에 추론 속도가 비약적으로 빨라지고 시각 인코더의 **종단간(End-to-End) 공동 학습**이 가능해집니다.

### 4.3 스코어 매칭(Score Matching) 및 에너지 기반 모델(IBC)과의 연결
왜 Diffusion Policy는 동일한 다봉성 표현력을 갖는 암묵적 행동 복제(**IBC**, Florence et al., 2021)와 달리 극도로 안정적인 학습 곡선을 보일까요? 이를 에너지 기반 모델(**EBM**) 수식에서 직접 유도합니다.

IBC는 조건부 행동 분포를 볼츠만(Boltzmann) 분포로 정의합니다 (Chi et al. Eq. 6).

$$
p_\theta(\mathbf{a} \mid \mathbf{o}) = \frac{e^{-E_\theta(\mathbf{o}, \mathbf{a})}}{Z(\mathbf{o}, \theta)}, \qquad Z(\mathbf{o}, \theta) = \int e^{-E_\theta(\mathbf{o}, \mathbf{a}')}\,d\mathbf{a}'
$$

행동 공간이 연속 고차원(예: $T_p \times d_a = 16 \times 7 = 112$차원)일 때 정규화 상수 $Z(\mathbf{o}, \theta)$는 적분이 불가능하므로, IBC는 $N_{\mathrm{neg}}$개의 부정 샘플 $\{\tilde{\mathbf{a}}^j\}_{j=1}^{N_{\mathrm{neg}}}$을 뽑아 InfoNCE 대조 손실로 음의 로그 우도를 근사합니다 (Eq. 7).

$$
\mathcal{L}_{\mathrm{InfoNCE}} = -\log \frac{e^{-E_\theta(\mathbf{o}, \mathbf{a})}}{e^{-E_\theta(\mathbf{o}, \mathbf{a})} + \sum_{j=1}^{N_{\mathrm{neg}}} e^{-E_\theta(\mathbf{o}, \tilde{\mathbf{a}}^j)}}
$$

그러나 고차원 공간에서 유한한 부정 샘플로 $Z(\mathbf{o}, \theta)$를 추정하면 편향과 분산이 폭증하여, **에너지 손실은 매끄럽게 감소하는데도 실제 추론 행동의 오차가 요동치고 성공률이 급락하는 학습 불안정성**(Fig. 5)이 발생합니다.

반면, EBM의 로그 밀도에 대해 행동 $\mathbf{a}$로 그래디언트(Stein 스코어 함수)를 취하면 정규화 상수 항이 **항등적으로 소거**됩니다 (Eq. 8).

$$
\nabla_{\mathbf{a}} \log p_\theta(\mathbf{a} \mid \mathbf{o}) = -\nabla_{\mathbf{a}} E_\theta(\mathbf{o}, \mathbf{a}) - \underbrace{\nabla_{\mathbf{a}} \log Z(\mathbf{o}, \theta)}_{=\,\mathbf{0}}
$$

한편 DDPM의 전방 조건부 가우시안 $q(\mathbf{A}^k \mid \mathbf{A}^0) = \mathcal{N}(\sqrt{\bar{\alpha}_k}\mathbf{A}^0, (1 - \bar{\alpha}_k)\mathbf{I})$에 대해 $\mathbf{A}^k$로 로그 미분을 취하면:

$$
\nabla_{\mathbf{A}^k} \log q(\mathbf{A}^k \mid \mathbf{A}^0) = -\frac{\mathbf{A}^k - \sqrt{\bar{\alpha}_k}\mathbf{A}^0}{1 - \bar{\alpha}_k} = -\frac{\boldsymbol{\epsilon}}{\sqrt{1 - \bar{\alpha}_k}}
$$

주변 분포 $q(\mathbf{A}^k \mid \mathbf{O}) = \int q(\mathbf{A}^k \mid \mathbf{A}^0)\,q(\mathbf{A}^0 \mid \mathbf{O})\,d\mathbf{A}^0$에 로그 미분 트릭(Tweedie's Formula / Denoising Score Matching)을 적용하면:

$$
\begin{aligned}
\nabla_{\mathbf{A}^k} \log q(\mathbf{A}^k \mid \mathbf{O})
&= \frac{\int q(\mathbf{A}^k \mid \mathbf{A}^0)\,\nabla_{\mathbf{A}^k}\log q(\mathbf{A}^k \mid \mathbf{A}^0)\,q(\mathbf{A}^0 \mid \mathbf{O})\,d\mathbf{A}^0}{q(\mathbf{A}^k \mid \mathbf{O})} \\
&= \mathbb{E}_{q(\mathbf{A}^0 \mid \mathbf{A}^k, \mathbf{O})}\!\left[\nabla_{\mathbf{A}^k} \log q(\mathbf{A}^k \mid \mathbf{A}^0)\right] \\
&= -\frac{1}{\sqrt{1 - \bar{\alpha}_k}}\,\mathbb{E}\!\left[\boldsymbol{\epsilon} \mid \mathbf{A}^k, \mathbf{O}\right] \approx -\frac{1}{\sqrt{1 - \bar{\alpha}_k}}\,\varepsilon_\theta(\mathbf{O}, \mathbf{A}^k, k)
\end{aligned}
$$

즉, **잡음 $\boldsymbol{\epsilon}$을 MSE로 예측하는 것은 정확히 조건부 행동 분포의 음의 Stein 스코어 $-\nabla_{\mathbf{A}} \log p(\mathbf{A} \mid \mathbf{O})$를 학습하는 것과 수학적으로 동치**입니다. 훈련과 추론 어느 과정에서도 $Z(\mathbf{o}, \theta)$나 부정 샘플링이 전혀 필요 없기 때문에, Diffusion Policy는 IBC와 동등 이상의 다봉 표현력을 유지하면서도 **압도적인 학습 안정성**을 확보합니다.

### 4.4 후퇴 지평선 액션 청킹($T_o, T_p, T_a$) 및 DDIM 실시간 가속 추론

#### (1) 후퇴 지평선 제어 (Receding-Horizon Action-Sequence Prediction)
시점 $t$에서 최근 $T_o$ 스텝의 관측 $\mathbf{O}_t = [\mathbf{o}_{t-T_o+1}, \dots, \mathbf{o}_t]$를 입력받아 미래 $T_p$ 스텝의 행동 청크 $\mathbf{A}_t^0 = [\mathbf{a}_t, \mathbf{a}_{t+1}, \dots, \mathbf{a}_{t+T_p-1}]$를 한꺼번에 생성한 뒤, 이 중 앞선 **$T_a$ 스텝($[\mathbf{a}_t, \dots, \mathbf{a}_{t+T_a-1}]$)만 로봇에 실행**하고 즉시 새 관측 $\mathbf{O}_{t+T_a}$를 받아 재계획합니다. 이는 모델 예측 제어(**MPC**)의 후퇴 지평선 원리(Mayne & Michalska, 1988)를 확산 생성 모델에 결합한 것으로, 장기 일관성과 단기 폐루프 반응성의 균형을 맞추며 필요시 이전 미실행 꼬리 행동으로 차기 추론을 Warm-start할 수도 있습니다.

#### (2) DDIM (Denoising Diffusion Implicit Models) 가속 샘플링
표준 DDPM은 학습에 사용한 $K=100$ 스텝을 추론에도 그대로 거쳐야 해 실시간 로봇 제어(10 Hz)에 병목이 됩니다. **DDIM**(Song et al., 2021)은 동일한 주변 분포 $q(\mathbf{A}^k \mid \mathbf{A}^0)$를 유지하는 비마르코프(Non-Markovian) 역방 과정을 도입해 학습 스텝($K=100$)과 추론 부분 수열 $\{\tau_1, \dots, \tau_S\}$ ($S \ll K$)을 분리(Decouple)합니다.

$$
\mathbf{A}_t^{\tau_{i-1}} = \sqrt{\bar{\alpha}_{\tau_{i-1}}}\underbrace{\left(\frac{\mathbf{A}_t^{\tau_i} - \sqrt{1 - \bar{\alpha}_{\tau_i}}\,\varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^{\tau_i}, \tau_i)}{\sqrt{\bar{\alpha}_{\tau_i}}}\right)}_{\text{예측된 무잡음 행동 }\hat{\mathbf{A}}_t^0} + \sqrt{1 - \bar{\alpha}_{\tau_{i-1}} - \eta^2 \tilde{\sigma}_{\tau_i}^2}\;\varepsilon_\theta(\mathbf{O}_t, \mathbf{A}_t^{\tau_i}, \tau_i) + \eta \tilde{\sigma}_{\tau_i}\mathbf{z}
$$

여기서 $\eta = 0$이면 완전 결정론적 ODE 적분(초기 잡음 $\mathbf{A}_t^K$만으로 다봉 모드 결정)이 됩니다. 실제 로봇 실험에서 학습 $K=100$, DDIM 추론 $10 \sim 16$ 스텝을 적용해 Nvidia RTX 3080 GPU 기준 **추론 지연 약 0.1초(10 Hz 폐루프 제어)**를 달성했습니다.

### 4.5 아키텍처 설계, 시각 인코더 및 위치 vs 속도 행동 공간 분석

#### (1) 1D Temporal CNN + FiLM vs Time-Series Diffusion Transformer

| 설계 항목 | CNN 기반 (`DiffusionPolicy-C`) | Transformer 기반 (`DiffusionPolicy-T`) |
| :--- | :--- | :--- |
| **백본 구조** | 1D 시간축 U-Net (Janner et al., 2022b 개조) | minGPT 기반 8-Layer Transformer Decoder |
| **관측 조건화 방식** | 모든 1D Conv 층에 채널별 **FiLM** 아핀 변조 | 공유 MLP 임베딩 후 각 블록 **Multi-Head Cross-Attention** |
| **시간축 의존성** | 국소 1D 시간 합성곱 수용장 | **인과적 자기 주의(Causal Self-Attention)** 마스크 |
| **주파수 유도 편향** | 저주파 선호(Tancik et al., 2020) → 급변 시 **과평활화** | 고주파 급변 행동·속도 제어·복잡한 다단계 전환에 탁월 |
| **튜닝 및 확장성** | 기본 설정으로 대부분 즉시 작동, 파라미터 증가 시 성능 상승 | 하이퍼파라미터 민감(Dropout·Weight Decay), 과대 층수 시 저하 |
| **실무 권장 전략** | **1차 기본 모델**로 우선 시도 | 복잡 태스크·고주파 행동에서 성능 부족 시 전환 |

CNN 백본의 **FiLM (Feature-wise Linear Modulation, Perez et al., 2018)**은 각 합성곱 층의 출력 피처 $\mathbf{h}$에 대해 관측 $\mathbf{O}_t$와 확산 단계 $k$ 임베딩으로부터 예측한 스케일·시프트 벡터 $(\boldsymbol{\gamma}, \boldsymbol{\beta})$를 채널별로 적용합니다.

$$
\mathrm{FiLM}(\mathbf{h} \mid \mathbf{O}_t, k) = \boldsymbol{\gamma}(\mathbf{O}_t, k) \odot \mathbf{h} + \boldsymbol{\beta}(\mathbf{O}_t, k)
$$

#### (2) 시각 인코더 설계 (ResNet-18의 두 가지 필수 개조)
다중 카메라 뷰마다 독립된 ResNet-18을 배치해 시점별 이미지를 인코딩한 뒤 연결하여 $\mathbf{O}_t$를 구성하며, 두 가지 핵심 수정을 가합니다.
1. **Global Average Pooling → Spatial Softmax 교체**: 공간 평균 풀링은 물체의 2D 픽셀 좌표 정보를 파괴하지만, Spatial Softmax는 각 특징 채널의 공간 확률 분포 기댓값 $(u_c, v_c)$를 출력해 정밀 파지·밀기에 필수적인 기하 좌표를 보존합니다.
2. **BatchNorm → GroupNorm 교체**: DDPM 학습 안정화에 필수적인 **EMA (Exponential Moving Average)** 가중치 유지 기법은 BatchNorm의 러닝 평균/분산 통계 업데이트와 충돌하여 추론 시 분포 불일치와 성능 붕괴를 유발합니다. 배치 통계에 의존하지 않는 GroupNorm(Wu & He, 2018)으로 교체해 EMA 호환성과 학습 안정성을 확보합니다.

#### (3) 위치 제어(Position Control) vs 속도 제어(Velocity Control) 행동 공간
기존 모방학습(BC-RNN, BET 등)은 대부분 **속도(상대 변위 델타) 제어**에서 최고 성능을 보였으나, Diffusion Policy는 정반대로 **위치(목표 포즈) 제어에서 압도적 성능 향상**을 보입니다 (Fig. 4).
- **다봉성 강도**: 위치 제어 공간은 "어느 최종 목표로 이동할지"에 따라 모드 간 거리가 훨씬 크고 다봉성이 강해 기존 정책(LSTM-GMM, BET)이 붕괴하지만, Diffusion Policy는 다봉 분포를 정밀하게 표현하므로 이 페널티를 거의 받지 않습니다.
- **누적 오차(Compounding Error) 억제**: 속도 명령 시퀀스 $\{\dot{\mathbf{x}}_{t+i}\}_{i=0}^{T_a-1}$를 $T_a$ 스텝 개루프 적분하면 매 스텝 예측 오차 $\mathbf{e}_i$가 $\sum_{i=0}^{T_a-1} \mathbf{e}_i \Delta t$로 **누적 발산**합니다. 반면 절대 위치 명령 시퀀스는 오차가 적분되지 않으므로 $T_a$ 액션 청킹 및 통신 지연(Latency)과 완벽한 시너지를 냅니다.
- **6D 연속 회전 표현 & 정규화**: 위치 제어 시 3D 축-각(Axis-Angle)이나 오일러각의 불연속성·특이점을 피하기 위해 **6D 연속 회전 표현(Zhou et al., 2019)**을 사용하며, DDPM 샘플링의 $[-1, 1]$ 클리핑과 호환되도록 표준화(Z-score) 대신 차원별 **Min-Max $[-1, 1]$ 정규화**를 적용합니다.

---

## 5. 이론적 검증 및 제어이론과의 연결 (Theoretical Analysis & Control Theory)

### 5.1 다봉 분포 표현의 이중 메커니즘과 시간적 일관성
1. **이중 확률성(Stochastic Initialization + Langevin Perturbation)**: 초기 가우시안 샘플 $\mathbf{A}_t^K \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$이 서로 다른 수렴 유역(Basins of Attraction)을 선택하고, 역방 단계마다 주입되는 가우시안 섭동이 에너지 장벽을 넘어 정확한 다봉 밀도 비율로 수렴하게 합니다.
2. **시간적 일관성(Temporal Action Consistency)**: 단일 스텝 정책(BET, LSTM-GMM)은 매 시점 독립적으로 모드를 샘플링하므로 좌우 우회 경로 사이를 오가며 진동(Jitter)합니다. Diffusion Policy는 $T_p$ 스텝 결합 분포 $p(\mathbf{a}_t, \dots, \mathbf{a}_{t+T_p-1} \mid \mathbf{O}_t)$에서 한 번에 궤적 청크를 뽑으므로 한 번 선택한 모드에 일관되게 커밋(Commit)합니다.
3. **유휴 행동(Idle Action) 강인성**: 원격조종 중 일시 정지하거나 국자에 점성 소스가 채워지길 기다리는 구간에서는 $\Delta \mathbf{x} \approx \mathbf{0}$인 유휴 행동이 다수 발생합니다. 단일 스텝 정책은 이에 과적합해 현장에 영구 정지(Stuck)하지만, $T_p=16$ 시퀀스 예측은 정지 구간 이후 다시 움직이는 궤적까지 함께 생성하므로 유휴 데이터 필터링 없이도 작업 흐름을 유지합니다.

### 5.2 선형 제어이론(LQR) 극한 해석 및 태스크 관련 동역학 표현 학습 (Sec. 4.5)
IJRR 확장판에서 저자들은 Diffusion Policy가 고전 선형 제어이론의 극한에서 정확히 올바른 해로 환원됨을 해석적으로 검증합니다. 다음과 같은 확률적 선형 상태공간 시스템과 선형 피드백 전문가 정책(예: LQR 최적 게인 $\mathbf{K}$)을 고려합니다.

$$
\mathbf{s}_{t+1} = \mathbf{A}\mathbf{s}_t + \mathbf{B}\mathbf{a}_t + \mathbf{w}_t, \qquad \mathbf{w}_t \sim \mathcal{N}(\mathbf{0}, \boldsymbol{\Sigma}_w), \qquad \mathbf{a}_t = -\mathbf{K}\mathbf{s}_t
$$

**Case 1: 단일 스텝 예측 ($T_p = 1$)**
학습 손실(Chi et al. Eq. 9)은 다음과 같습니다.

$$
\mathcal{L} = \mathrm{MSE}\!\left(\varepsilon^k,\; \varepsilon_\theta(\mathbf{s}_t, -\mathbf{K}\mathbf{s}_t + \varepsilon^k, k)\right)
$$

잡음이 섞인 입력을 $\mathbf{a} = -\mathbf{K}\mathbf{s}_t + \varepsilon^k$라 두면 $\varepsilon^k = \mathbf{a} + \mathbf{K}\mathbf{s}_t$이므로, 손실을 0으로 만드는 전역 최적 디노이저는 다음과 같이 유일하게 결정됩니다.

$$
\varepsilon_\theta^*(\mathbf{s}, \mathbf{a}, k) = \mathbf{a} + \mathbf{K}\mathbf{s}
$$

따라서 추론 시 DDIM / 경사 하강 업데이트 $\mathbf{a} \leftarrow \mathbf{a} - \gamma(\mathbf{a} + \mathbf{K}\mathbf{s})$는 전역 최솟값 $\mathbf{a}^* = -\mathbf{K}\mathbf{s}$로 정확히 수렴합니다.

**Case 2: 액션 청크 예측 ($T_p > 1$)의 암묵적 동역학 학습**
현재 상태 $\mathbf{s}_t$만을 조건으로 $t'$ 스텝 뒤의 미래 전문가 행동 $\mathbf{a}_{t+t'}$를 예측해야 한다고 합시다. 폐루프 상태 전이는 $\mathbf{s}_{t+1} = (\mathbf{A} - \mathbf{B}\mathbf{K})\mathbf{s}_t + \mathbf{w}_t$이므로, 공정 잡음 $\mathbf{w}_t$의 기댓값이 0임을 이용하면 최적 디노이저의 예측 행동은 다음과 같습니다.

$$
\mathbb{E}[\mathbf{a}_{t+t'} \mid \mathbf{s}_t] = -\mathbf{K}(\mathbf{A} - \mathbf{B}\mathbf{K})^{t'}\mathbf{s}_t
$$

- **이론적 함의 (Task-Relevant Dynamics)**: 액션 시퀀스 예측($T_p > 1$)을 완벽히 수행하기 위해 정책 신경망은 반드시 폐루프 시스템 동역학 $(\mathbf{A} - \mathbf{B}\mathbf{K})$를 내부 표현으로 학습해야 합니다. 더욱 흥미롭게도 좌측에 게인 행렬 $-\mathbf{K}$가 곱해지므로, 만약 $\mathbf{K}$의 특정 열이 0이라면 해당 상태 변수와 연관된 동역학은 전혀 학습할 필요가 없습니다. 즉, **액션 청킹 기반 모방학습은 환경의 불필요한 세부 물리 대신 태스크 수행에 필수적인 동역학 부분공간(Task-Relevant Dynamics)만 선택적으로 추출하는 표현 학습기**로 작동합니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
1. **행동 복제(BC) 패러다임의 본질적 한계**: 전문가 시연의 품질과 분포 커버리지에 강하게 의존합니다. 시연 분포를 벗어난(Out-of-Distribution) 초기 배치(예: 양팔 Egg Beater 실험)나 파지 실패 후 회복 시연이 없는 상황에서는 여전히 오류가 발생하며, 실패·비최적 데이터를 활용하려면 오프라인/온라인 RL과의 결합이 필요합니다.
2. **반복 디노이징에 따른 추론 지연**: 단일 Forward Pass인 LSTM-GMM 대비 10~16회 반복 추론이 필요해(RTX 3080 기준 10 Hz), 수백 Hz의 고속 동적 제어(예: 공중 물체 포획, 고속 보행)에는 직접 적용하기 어렵습니다. Consistency Models, Flow Matching, Karras Solver 등의 가속 기법이 후속 과제로 제시됩니다.
3. **Transformer 백본의 튜닝 민감성 및 평가 제약**: `DiffusionPolicy-T`는 복잡한 상태 기반 태스크에서 최고 성능을 내지만 Weight Decay·Dropout·층수에 민감해 모델 크기를 키울수록 오히려 성능이 저하될 수 있습니다. 또한 Robomimic 시뮬레이션 평가 코드 버그로 인해 50개가 아닌 22개 환경 초기 조건이 사용되었음이 논문 각주(Note 1)에 투명하게 보고되어 있습니다(모든 베이스라인 동일 조건).

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 시뮬레이션 벤치마크 정량 결과 (4개 벤치마크, 15개 태스크 — 평균 +46.9% 향상)
모든 베이스라인은 각자 최적 행동 공간(기존 기법: 속도 제어, Diffusion Policy: 위치 제어)으로 평가되었으며, 3개 시드 × 50개 초기 조건의 `(최고 체크포인트) / (마지막 10개 체크포인트 평균)`을 보고합니다.

#### (1) 상태 기반 정책 (State Policy, Table 1)

| 방법론 | Lift (ph) | Lift (mh) | Can (ph) | Can (mh) | Square (ph) | Square (mh) | Transport (ph) | Transport (mh) | ToolHang (ph) | Push-T (ph) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LSTM-GMM** | 1.00/0.96 | 1.00/0.93 | 1.00/0.91 | 1.00/0.81 | 0.95/0.73 | 0.86/0.59 | 0.76/0.47 | 0.62/0.20 | 0.67/0.31 | 0.67/0.61 |
| **IBC** | 0.79/0.41 | 0.15/0.02 | 0.00/0.00 | 0.01/0.01 | 0.00/0.00 | 0.00/0.00 | 0.00/0.00 | 0.00/0.00 | 0.00/0.00 | 0.90/0.84 |
| **BET** | 1.00/0.96 | 1.00/0.99 | 1.00/0.89 | 1.00/0.90 | 0.76/0.52 | 0.68/0.43 | 0.38/0.14 | 0.21/0.06 | 0.58/0.20 | 0.79/0.70 |
| **DiffusionPolicy-C** | 1.00/0.98 | 1.00/0.97 | 1.00/0.96 | **1.00/0.96** | **1.00/0.93** | **0.97/0.82** | 0.94/0.82 | **0.68/0.46** | 0.50/0.30 | **0.95/0.91** |
| **DiffusionPolicy-T** | **1.00/1.00** | **1.00/1.00** | **1.00/1.00** | 1.00/0.94 | 1.00/0.89 | 0.95/0.81 | **1.00/0.84** | 0.62/0.35 | **1.00/0.87** | 0.95/0.79 |

#### (2) 시각 기반 정책 (Visual Policy, Table 3)

| 방법론 | Lift (ph) | Lift (mh) | Can (ph) | Can (mh) | Square (ph) | Square (mh) | Transport (ph) | Transport (mh) | ToolHang (ph) | Push-T (ph) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LSTM-GMM** | 1.00/0.96 | 1.00/0.95 | 1.00/0.88 | 0.98/0.90 | 0.82/0.59 | 0.64/0.38 | 0.88/0.62 | 0.44/0.24 | 0.68/0.49 | 0.69/0.54 |
| **IBC** | 0.94/0.73 | 0.39/0.05 | 0.08/0.01 | 0.00/0.00 | 0.03/0.00 | 0.00/0.00 | 0.00/0.00 | 0.00/0.00 | 0.00/0.00 | 0.75/0.64 |
| **DiffusionPolicy-C** | **1.00/1.00** | **1.00/1.00** | 1.00/0.97 | 1.00/0.96 | 0.98/**0.92** | **0.98/0.84** | **1.00/0.93** | **0.89/0.69** | **0.95/0.73** | **0.91/0.84** |
| **DiffusionPolicy-T** | **1.00/1.00** | 1.00/0.99 | **1.00/0.98** | **1.00/0.98** | **1.00**/0.90 | 0.94/0.80 | 0.98/0.81 | 0.73/0.50 | 0.76/0.47 | 0.78/0.66 |

#### (3) 장기 다봉성(Long-Horizon Multimodality) 다단계 태스크 (Table 4)

| 방법론 | BlockPush $p_1$ | BlockPush $p_2$ | Kitchen $p_1$ | Kitchen $p_2$ | Kitchen $p_3$ | Kitchen $p_4$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **LSTM-GMM** | 0.03 | 0.01 | **1.00** | 0.90 | 0.74 | 0.34 |
| **IBC** | 0.01 | 0.00 | 0.99 | 0.87 | 0.61 | 0.24 |
| **BET** | 0.96 | 0.71 | 0.99 | 0.93 | 0.71 | 0.44 |
| **DiffusionPolicy-C** | 0.36 | 0.11 | **1.00** | **1.00** | **1.00** | **0.99** |
| **DiffusionPolicy-T** | **0.99** | **0.94** | **1.00** | 0.99 | 0.99 | 0.96 |

- `BlockPush`는 마르코프 스크립트 오라클이 두 블록을 임의 순서로 밀기 때문에 급격한 속도/방향 전환이 필요하여 `DiffusionPolicy-T`가 $p_2 = 0.94$로 BET($0.71$) 대비 **+32%** 우위를 보인 반면, CNN은 저주파 과평활화로 $0.11$에 그쳤습니다.
- `Franka Kitchen`의 4개 객체 순차 상호작용($p_4$)에서는 `DiffusionPolicy-C`가 **0.99**를 달성해 BET($0.44$)·LSTM-GMM($0.34$)을 압도했습니다. 전체 벤치마크 평균 상대 성능 향상은 정확히 **+46.9%**(`0.46858`, Appendix B.2)입니다.

### 7.2 핵심 Ablation 분석
1. **행동 실행 지평선 $T_a$ 트레이드오프 (Fig. 6 Left)**: $T_a=1$이면 매 스텝 모드 재선택으로 시간 일관성이 무너지고, $T_a \ge 32$이면 반응 속도가 느려져 성능이 급락합니다. 대부분 태스크에서 **$T_a = 8$**이 최적점을 형성합니다.
2. **통신·추론 지연 강인성 (Fig. 6 Right)**: 위치 제어 기반 Diffusion Policy는 미래 궤적을 예측하므로 관측과 실행 사이에 **최대 4스텝의 지연(Latency)**이 발생해도 최고 성능을 유지합니다. 반면 속도 제어는 누적 오차로 인해 지연에 훨씬 민감하게 붕괴합니다.
3. **관측 지평선 $T_o$ (Fig. 13)**: 상태 기반 정책은 $T_o$에 둔감하지만, 시각 기반 CNN 정책은 $T_o$가 커질수록 입력 차원 증가로 과적합되어 오히려 성능이 하락합니다. **$T_o = 2$**가 속도 정보 암묵 추정과 일반화 사이의 최적 타협점입니다.
4. **시각 인코더 및 사전학습 전략 (Robomimic Square PH, Table 5)**:

| 시각 인코더 (사전학습) | From Scratch | Pretrained Frozen | Pretrained Finetuning (10× 작은 LR) |
| :--- | :---: | :---: | :---: |
| **ResNet-18** (ImageNet-21k) | **0.94** | 0.58 | 0.92 |
| **ResNet-34** (ImageNet-21k) | 0.92 | 0.40 | **0.94** |
| **ViT-B/16** (CLIP) | 0.22 | 0.70 | **0.98** (단 50 에포크 만에 달성) |

   - 고정(Frozen) 사전학습 인코더는 0.40~0.70으로 저조한데, 이는 일반 분류/대조 사전학습 특징이 조작에 필요한 정밀 공간 표현과 괴리가 있음을 시사합니다. 반면 **CLIP 사전학습 ViT-B/16을 정책 대비 10배 작은 학습률로 미세조정**하면 50 에포크 만에 **98%**로 최고 성능을 달성합니다.
5. **데이터 효율성 (Fig. 12)**: 시연 데이터 크기를 줄여도 모든 구간에서 Diffusion Policy가 LSTM-GMM을 일관되게 능가합니다.

### 7.3 실물 로봇 실험 (단팔 4종 + IJRR 확장 양팔 3종)

| 실물 태스크 (플랫폼) | 특성 및 시연 수 | 베이스라인 최고 성능 | Diffusion Policy 성능 | 핵심 관찰 |
| :--- | :--- | :--- | :--- | :--- |
| **Real Push-T** (UR5, 10→125 Hz) | 2단계(밀기+종료존), 136 demos | LSTM-GMM 20% (IoU 0.24)<br>IBC 0% (IoU 0.19) | **CNN E2E 95% (IoU 0.80)**<br>(인간 100%, IoU 0.84) | 3초 카메라 가림·블록 강제 이동·종료 중 외란에도 미시연 자가 복구 |
| **6-DoF Mug Flipping** (UR5) | 복합 3D 회전·잡기/밀기 다봉, 250 demos | LSTM-GMM 0% | **90%** (20 trials) | 미시연 다중 핸들 밀기 및 낙하 시 재파지(Regrasp) 발현 |
| **6-DoF Sauce Pouring** (Franka) | 점성 유체·국자 정지(Idle), 90(50) demos | LSTM-GMM 0% (IoU 0.06) | **79% (IoU 0.74)**<br>(인간 IoU 0.79) | Idle 구간 정지 후 자연스러운 들어올림 및 자가 종료 성공 |
| **Periodic Sauce Spreading** (Franka) | 주기적 나선 동작+유체 피드백 | LSTM-GMM 0% (Cov 0.27) | **100% (Cov 0.77)**<br>(인간 Cov 0.79) | 도우 위치 외란에도 실시간 재추종하며 균일 도포 |
| **Bimanual Egg Beater** (양팔 Franka) | 양방향 햅틱 원격조종, 210 demos | (햅틱 미사용 시 전문가도 0/10) | **55%** (20 trials) | 접촉력 집약 공구 협응; OOD 배치·크랭크 손잡이 이탈이 주 실패 |
| **Bimanual Mat Unrolling** (양팔 Franka) | VR 원격조종, 좌/우 양손 대칭, 162 demos | — | **75%** (20 trials) | 초기 조건에 따라 좌·우 방향 자동 선택(Omnidextrous) |
| **Bimanual Shirt Folding** (양팔 Franka) | VR 원격조종, 최대 9단계, 284 demos | — | **75%** (20 trials) | 1 kHz QP 미분 역기구학 중위 제어기의 양팔 충돌 회피가 핵심 |

### 7.4 실무 구현 핵심 체크리스트 (Appendix A)
- **정규화**: 표준화 대신 차원별 **Min-Max $[-1, 1]$** 정규화 적용(단, 분산이 극소인 차원은 스케일링 없이 영평균 이동만 수행).
- **이미지 증강**: 학습 시 Random Crop(예: $84\times 84 \to 76\times 76$, 실물 $320\times 240 \to 288\times 216$), 추론 시 동일 크기의 정적 Center Crop.
- **최적화기 설정**: `lr = 1e-4` (Cosine LR + Linear Warmup: CNN 500 스텝 / Transformer 1000 스텝), Batch Size 64(시각) / 256(상태), CNN Weight Decay `1e-6`, Transformer Weight Decay `1e-3` (Push-T `1e-1`).
- **안전 계층(Mid-level Safety Controller)**: 실물 양팔 조작에서 정책은 10 Hz로 목표 말단 포즈만 출력하고, 하위 1 kHz **QP 기반 미분 역기구학 제어기**가 양팔 간 충돌 회피, 테이블 충돌 제약, 관절 한계, 영공간(Null-space) 자세 제어를 강제하여 학습 정책의 안전을 보장합니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 왜 Diffusion Policy의 시각 인코더(ResNet-18)에서는 표준 BatchNorm 대신 **GroupNorm**을 반드시 사용해야 하는가?
> - *해설*: DDPM 계열은 학습 가중치의 고주파 진동을 줄이기 위해 추론 시 **EMA(지수 이동 평균)** 가중치를 사용합니다. 표준 BatchNorm은 역전파 파라미터$(\gamma, \beta)$ 외에 미니배치별 러닝 평균/분산 버퍼를 별도로 누적하는데, EMA가 가중치만 평균화하거나 통계 버퍼와 불일치를 일으키면 추론 시 활성화 분포가 크게 어긋납니다. GroupNorm은 샘플 내부의 채널 그룹별 통계만 계산하므로 배치 크기 및 EMA와 완전히 독립적이어서 안정적인 종단간 학습이 가능합니다.

> **고민 2.** 에너지 기반 모델(IBC)과 Diffusion Policy는 모두 볼츠만 형태 $p(\mathbf{a}\mid \mathbf{o}) = e^{-E(\mathbf{o},\mathbf{a})}/Z(\mathbf{o})$의 다봉 분포를 표현한다. 수식상 정확히 어느 단계에서 Diffusion Policy가 IBC의 학습 불안정성을 제거하는가?
> - *해설*: IBC는 로그 우도 $\log p_\theta(\mathbf{a}\mid \mathbf{o}) = -E_\theta(\mathbf{o},\mathbf{a}) - \log Z(\mathbf{o},\theta)$를 직접 최대화해야 하므로, 행동 공간 전체 적분인 $Z(\mathbf{o},\theta)$를 부정 샘플(InfoNCE)로 근사해야 합니다. 반면 Diffusion Policy는 $\log p$가 아닌 행동에 대한 기울기(스코어) $\nabla_{\mathbf{a}}\log p_\theta(\mathbf{a}\mid \mathbf{o}) = -\nabla_{\mathbf{a}}E_\theta(\mathbf{o},\mathbf{a}) - \nabla_{\mathbf{a}}\log Z(\mathbf{o},\theta)$를 학습합니다. $Z(\mathbf{o},\theta)$는 $\mathbf{a}$에 의존하지 않으므로 미분 시 정확히 $\mathbf{0}$으로 소거되어, 부정 샘플링 없이 순수 잡음 예측 MSE만으로 안정적 학습이 가능해집니다.

> **고민 3.** 기존 모방학습(LSTM-GMM, BET)은 속도 제어에서 더 잘 작동하는데, 왜 Diffusion Policy는 **위치 제어**에서 압도적이며 4스텝 통신 지연에도 성능이 유지되는가?
> - *해설*: 첫째, 위치 제어 공간은 서로 다른 목표 경로 간 모드 간격이 커서 다봉성이 극심하므로 기존 회귀/GMM 정책은 모드 평균화나 모드 붕괴를 겪지만, Diffusion Policy는 다봉 분포를 정밀하게 생성합니다. 둘째, $T_a$ 스텝의 행동 청크를 실행할 때 속도 명령은 예측 오차와 지연 오차가 시간 적분되어 말단 위치가 표류(Compounding Error)하는 반면, 절대 위치 명령 시퀀스는 시점 $t+k$의 목표 포즈를 직접 지시하므로 오차가 누적되지 않으며, 지연으로 앞선 몇 스텝을 건너뛰더라도 $T_p > T_a$ 버퍼 내 미래 목표 포즈를 그대로 추종할 수 있습니다.

> **고민 4.** 선형 확률 시스템 $\mathbf{s}_{t+1} = \mathbf{A}\mathbf{s}_t + \mathbf{B}\mathbf{a}_t + \mathbf{w}_t$와 선형 전문가 $\mathbf{a}_t = -\mathbf{K}\mathbf{s}_t$에서 $T_p > 1$ 액션 청킹을 학습하면 어떤 표현 학습 효과가 나타나는가?
> - *해설*: 현재 상태 $\mathbf{s}_t$로부터 미래 행동 $\mathbf{a}_{t+t'}$의 최적 조건부 기댓값은 $-\mathbf{K}(\mathbf{A}-\mathbf{B}\mathbf{K})^{t'}\mathbf{s}_t$입니다. 즉, 모델은 단순 상태-행동 매핑을 넘어 폐루프 천이 행렬 $(\mathbf{A}-\mathbf{B}\mathbf{K})$의 거듭제곱 동역학을 암묵적으로 학습해야 합니다. 동시에 좌측의 $-\mathbf{K}$ 사영으로 인해 제어 입력에 영향을 주지 않는 상태 차원($\mathbf{K}$의 영 열)의 동역학은 무시되므로, 태스크와 무관한 시각/물리 방해 요소를 걸러내는 **태스크 관련 동역학 표현 학습**이 자연스럽게 유도됩니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **교재 기반 연결**:
  - **접촉·조작 물리 기반 (`book-modern-robotics-ch12`)**: Push-T 평면 점접촉 밀기, 6-DoF 머그 뒤집기, 양팔 거품기 조작은 마찰원뿔(Friction Cone), 구속 동역학, 비홀로노믹 밀기 물리가 지배하는 접촉-풍부(Contact-Rich) 조작 문제이며, Diffusion Policy는 해석적 접촉 모델링 없이 시연 분포로부터 이를 데이터 기반으로 직접 학습합니다.
  - **궤적 생성에서 확률적 액션 청크로 (`book-modern-robotics-ch09`)**: 고전 로보틱스의 다항식/시간최적 궤적 생성과 후퇴 지평선 계획 개념을 고차원 조건부 확산 생성($T_p, T_a$)으로 대체·일반화했습니다.
- **패러다임 비교 (`paper-2019-hwangbo-legged-rl`)**:
  - Hwangbo et al. (2019)이 정확한 강체 시뮬레이터 + 학습된 액추에이터 모델 위에서 대규모 **강화학습(Sim-to-Real RL)**으로 보상 기반 고속 보행을 학습했다면, Chi et al. (2024)은 물리 시뮬레이션이 극도로 어려운 비정형·변형·유체 조작(소스, 셔츠 접기)을 보상 설계 없이 **실물 시연 데이터 기반 확산 모방학습**으로 돌파한 대척점의 분기점입니다.
- **후속 발전 흐름**:
  - 본 논문의 **액션 청킹 + 확산 생성** 패러다임은 이후 **ACT (Action Chunking with Transformers)**, **3D Diffusion Policy (DP3)**(포인트클라우드 조건화), **Consistency Policy / Flow Matching** 기반 고속 추론 정책, 그리고 대규모 멀티모달 **VLA 모델($\pi_0$, Octo, RDT-1B 등)**의 연속 행동 디코더(Action Expert) 표준 아키텍처로 직결되었습니다.
