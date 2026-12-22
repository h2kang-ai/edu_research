---
id: "paper-2024-kim-openvla"
type: "paper"
title: "OpenVLA: An Open-Source Vision-Language-Action Model"
authors: ["Moo Jin Kim", "Karl Pertsch", "Siddharth Karamcheti", "Ted Xiao", "Ashwin Balakrishna", "Suraj Nair", "Rafael Rafailov", "Ethan Foster", "Grace Lam", "Pannag Sanketi", "Quan Vuong", "Thomas Kollar", "Benjamin Burchfiel", "Russ Tedrake", "Dorsa Sadigh", "Sergey Levine", "Percy Liang", "Chelsea Finn"]
year: 2024
venue: "CoRL"
venue_tier: "Top-Conf"
doi: ""
url: "https://arxiv.org/abs/2406.09246"
pdf_path: "library/papers/2024_kim_openvla.pdf"
method: ["imitation-vla"]
platform: ["manipulator", "general"]
system_scale: ["single-agent"]
task: ["manipulation"]
keywords: ["VLA", "VLM", "OpenVLA", "LoRA", "Quantization", "Action Tokenization", "Prismatic", "DINOv2", "SigLIP", "Open X-Embodiment", "Llama 2"]
summary: "970k Open X-Embodiment 실물 로봇 조작 궤적으로 사전학습된 7B 오픈소스 Vision-Language-Action(VLA) 모델로, DINOv2+SigLIP 이중 시각 인코더·1~99 분위수 기반 256-빈 액션 토큰화·Llama 2 어휘 치환을 통해 7배 큰 폐쇄형 RT-2-X(55B)를 +16.5%p 능가하고, LoRA(파라미터 1.4%) 단일 GPU 미세조정과 4-bit 양자화(7.0 GB VRAM)로 실무 접근성을 혁신한 논문입니다."
relations:
  - target: "paper-2024-chi-diffusion-policy"
    type: "compares_with"
    label: "확산 모방학습(단일 태스크 정밀 조작) vs 자기회귀 VLA(다중 태스크·언어 일반화)"
  - target: "book-modern-robotics-ch12"
    type: "textbook_foundation"
    label: "로봇 조작·그리핑 및 말단 장치 델타 포즈 물리 기반"
---

## 1. 한 줄 핵심 요약
> RT-2-X(55B) 같은 선행 Vision-Language-Action(**VLA**) 모델은 인터넷 규모 시각-언어 사전학습을 로봇 제어로 전이하는 강력한 잠재력을 보였으나, 모델 가중치와 학습 파이프라인이 비공개였고 소비자급 GPU에서 미세조정·서빙하기 어려웠습니다. **OpenVLA**는 **DINOv2(저수준 공간 기하)**와 **SigLIP(고수준 의미 정렬)**을 채널 결합한 이중 시각 인코더와 **Llama 2 7B** 백본(Prismatic VLM)에, **1~99 분위수(Quantile) 기반 256-빈 균일 액션 토큰화**를 결합하여 **970k Open X-Embodiment** 다기종 실물 궤적으로 학습한 최초의 고성능 **7B 오픈소스 VLA**입니다. 29개 실물 조작 태스크(WidowX·Google Robot)에서 7배 큰 폐쇄형 **RT-2-X(55B) 대비 +16.5%p** 높은 성공률을 기록했으며, 새로운 로봇(Franka-Tabletop/DROID) 미세조정에서 **Diffusion Policy**를 다중 물체·언어 조건부 태스크 중심으로 평균 **+20.4%p** 상회하고, **LoRA($r=32$, 전체 파라미터의 1.4%)**와 **4-bit 양자화(7.0 GB VRAM, 성능 손실 없음)**를 통해 단일 소비자급 GPU 환경의 실용적 VLA 파이프라인을 확립했습니다.

## 2. 대표 블록다이어그램 (OpenVLA Dual-Encoder VLM & Autoregressive Action Decoding Loop)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="OpenVLA 이중 시각 인코더, Llama 2 7B 백본, 256-빈 액션 토큰화 및 LoRA·양자화 폐루프 제어 아키텍처">
    <defs>
      <marker id="arr-openvla" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b" />
      </marker>
      <marker id="arr-openvla-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb" />
      </marker>
      <marker id="arr-openvla-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed" />
      </marker>
      <marker id="arr-openvla-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
      </marker>
      <marker id="arr-openvla-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706" />
      </marker>
    </defs>

    <!-- 1. Dual Vision Encoder (Fused DinoSigLIP) -->
    <rect x="16" y="18" width="196" height="148" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="114" y="40" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a8a">1. 이중 시각 인코더</text>
    <text x="114" y="57" text-anchor="middle" font-size="10.3" fill="#1d4ed8">RGB 이미지 (224×224)</text>
    <rect x="28" y="66" width="172" height="34" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="114" y="81" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e40af">DINOv2 (공간·기하 특징)</text>
    <text x="114" y="94" text-anchor="middle" font-size="9.3" fill="#475569">미세조정 필수 (Frozen 시 급락)</text>
    <rect x="28" y="106" width="172" height="34" rx="7" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
    <text x="114" y="121" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e40af">SigLIP (언어·의미 정렬)</text>
    <text x="114" y="134" text-anchor="middle" font-size="9.3" fill="#475569">채널 방향 Concat + 2-Layer MLP</text>
    <text x="114" y="156" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2563eb">256 패치 시각 임베딩</text>

    <!-- Language Prompt Box -->
    <rect x="16" y="178" width="196" height="58" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="1.8"/>
    <text x="114" y="198" text-anchor="middle" font-size="12" font-weight="800" fill="#92400e">자연어 지시 프롬프트</text>
    <text x="114" y="216" text-anchor="middle" font-size="10" fill="#b45309">"What action should the robot</text>
    <text x="114" y="229" text-anchor="middle" font-size="10" fill="#b45309">take to {instruction}?"</text>

    <!-- 2. Llama 2 7B Backbone + LoRA / Quantization -->
    <rect x="248" y="18" width="244" height="218" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="370" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">2. Llama 2 7B LLM 백본</text>
    <text x="370" y="60" text-anchor="middle" font-size="10.5" fill="#6d28d9">Prismatic VLM 기반 · 총 7.19B Params</text>
    <rect x="262" y="72" width="216" height="54" rx="8" fill="#ffffff" stroke="#8b5cf6" stroke-width="1.5"/>
    <text x="370" y="90" text-anchor="middle" font-size="10.8" font-weight="700" fill="#5b21b6">자기회귀 다음 토큰 예측 (CE Loss)</text>
    <text x="370" y="106" text-anchor="middle" font-size="9.8" fill="#475569">L = -Σ_{j=1}^7 log P_θ(z_j | I_t, l, z_{&lt;j})</text>
    <text x="370" y="120" text-anchor="middle" font-size="9.5" fill="#6d28d9">오직 7개 액션 토큰에서만 손실 계산</text>

    <rect x="262" y="136" width="216" height="40" rx="8" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.4"/>
    <text x="370" y="153" text-anchor="middle" font-size="10.3" font-weight="700" fill="#4c1d95">사전학습: OpenX 970k (27 Epochs)</text>
    <text x="370" y="168" text-anchor="middle" font-size="9.5" fill="#5b21b6">64×A100 14일 (21,500 A100-hrs · 95% Acc)</text>

    <rect x="262" y="184" width="216" height="40" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>
    <text x="370" y="201" text-anchor="middle" font-size="10.3" font-weight="700" fill="#92400e">효율적 적응 &amp; 추론 (Consumer GPU)</text>
    <text x="370" y="216" text-anchor="middle" font-size="9.4" fill="#78350f">LoRA(r=32, 1.4%) · INT4(7.0 GB, 6 Hz)</text>

    <!-- 3. Action De-Tokenization & Un-Normalization -->
    <rect x="528" y="18" width="186" height="218" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="621" y="42" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">3. 256-빈 역토큰화</text>
    <text x="621" y="60" text-anchor="middle" font-size="10.2" fill="#047857">어휘 하위 256개 ID 치환</text>
    <rect x="540" y="72" width="162" height="72" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.4"/>
    <text x="621" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="#065f46">7개 이산 액션 토큰 출력</text>
    <text x="621" y="106" text-anchor="middle" font-size="9.8" fill="#475569">[Δx, Δy, Δz, Δφ, Δθ, Δψ, g]</text>
    <text x="621" y="121" text-anchor="middle" font-size="9.4" fill="#059669">각 차원별 [q_0.01, q_0.99] 분위수</text>
    <text x="621" y="135" text-anchor="middle" font-size="9.4" fill="#059669">이상치 제거 후 256 균일 빈 매핑</text>

    <rect x="540" y="154" width="162" height="70" rx="8" fill="#d1fae5" stroke="#059669" stroke-width="1.4"/>
    <text x="621" y="173" text-anchor="middle" font-size="10.3" font-weight="700" fill="#065f46">데이터셋별 역정규화</text>
    <text x="621" y="189" text-anchor="middle" font-size="9.5" fill="#047857">대상 로봇 통계(q_1%, q_99%)</text>
    <text x="621" y="204" text-anchor="middle" font-size="9.5" fill="#047857">적용 → 연속 7-DoF 명령</text>
    <text x="621" y="218" text-anchor="middle" font-size="9.3" fill="#065f46">a_t ∈ ℝ^7 (End-Effector Δ)</text>

    <!-- 4. Multi-Embodiment Robot Execution -->
    <rect x="744" y="18" width="120" height="218" rx="12" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
    <text x="804" y="42" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0f172a">4. 로봇 실행</text>
    <text x="804" y="60" text-anchor="middle" font-size="10" fill="#334155">Closed-Loop</text>
    <rect x="754" y="74" width="100" height="148" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="1.4"/>
    <text x="804" y="96" text-anchor="middle" font-size="10.2" font-weight="700" fill="#0f172a">Out-of-the-Box</text>
    <text x="804" y="112" text-anchor="middle" font-size="9.4" fill="#475569">WidowX (5 Hz)</text>
    <text x="804" y="126" text-anchor="middle" font-size="9.4" fill="#475569">Google Robot</text>
    <line x1="764" y1="138" x2="844" y2="138" stroke="#cbd5e1" stroke-width="1"/>
    <text x="804" y="156" text-anchor="middle" font-size="10.2" font-weight="700" fill="#2563eb">LoRA 미세조정</text>
    <text x="804" y="172" text-anchor="middle" font-size="9.4" fill="#475569">Franka Tabletop</text>
    <text x="804" y="186" text-anchor="middle" font-size="9.4" fill="#475569">Franka DROID</text>
    <text x="804" y="206" text-anchor="middle" font-size="9.3" font-weight="700" fill="#059669">RTX 4090 ~6 Hz</text>

    <!-- Bottom Feedback Strip -->
    <rect x="190" y="272" width="520" height="50" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8"/>
    <text x="450" y="293" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e293b">단일 3인칭 RGB 카메라 폐루프 피드백 (매 스텝 I_{t+1} 관측 → 재추론)</text>
    <text x="450" y="311" text-anchor="middle" font-size="10" fill="#475569">시각-언어-운동 통합 표현으로 미학습 배경·물체·언어 지시 일반화 (단, 고주파 다중모드 정밀 동작은 액션 청킹 부재가 한계)</text>

    <!-- Arrows -->
    <line x1="212" y1="92" x2="248" y2="92" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-openvla-blue)"/>
    <line x1="212" y1="207" x2="248" y2="207" stroke="#d97706" stroke-width="2.2" marker-end="url(#arr-openvla-amber)"/>
    <line x1="492" y1="127" x2="528" y2="127" stroke="#7c3aed" stroke-width="2.2" marker-end="url(#arr-openvla-purple)"/>
    <line x1="714" y1="127" x2="744" y2="127" stroke="#059669" stroke-width="2.2" marker-end="url(#arr-openvla-green)"/>

    <!-- Feedback loop -->
    <path d="M 804 236 L 804 297 L 710 297" fill="none" stroke="#1e293b" stroke-width="2" marker-end="url(#arr-openvla)"/>
    <path d="M 190 297 L 114 297 L 114 236" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arr-openvla-blue)"/>
  </svg>
  <p class="diagram-caption">그림 1. OpenVLA의 DinoSigLIP 이중 시각 인코더, Llama 2 7B 자기회귀 액션 예측, 분위수 기반 256-빈 역토큰화 및 LoRA/INT4 서빙 파이프라인</p>
</div>

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 범용 로봇 정책(Generalist Robot Policies)의 한계
로봇 조작에서 [Diffusion Policy (Chi et al., 2024)](paper-2024-chi-diffusion-policy) 같은 단일 태스크 모방학습 정책은 좁은 환경에서 높은 정밀도를 보이지만, 새로운 물체·배경·자연어 지시·로봇 형상(Embodiment)으로의 일반화가 어렵습니다. 이를 극복하려는 범용 정책 흐름은 두 갈래의 한계에 직면해 있었습니다.

1. **소형 오픈소스 범용 정책 (예: Octo, 93M 파라미터)**: Open X-Embodiment 데이터로 처음부터 학습되어 가볍고 빠르지만, 인터넷 규모의 시각-언어 사전학습 지식이 없어 미학습 물체·복잡한 언어 지시(Semantic/Language Grounding) 일반화가 크게 떨어집니다.
2. **대형 폐쇄형 VLA 모델 (예: RT-2-X, 55B 파라미터)**: 인터넷 사전학습 VLM(PaLI-X)을 미세조정해 강력한 시각-언어 일반화를 달성했으나, **가중치·학습 코드·데이터 레시피가 전면 비공개**이고, 55B 규모 때문에 연구실의 일반 GPU에서 미세조정하거나 서빙하기가 사실상 불가능했습니다.

OpenVLA는 **“7B 규모의 완전 오픈소스 VLA가 체계적인 데이터 큐레이션과 이중 시각 인코더 설계만으로 55B 폐쇄형 RT-2-X를 능가하고, LoRA·양자화로 단일 GPU에서 누구나 미세조정·배포할 수 있는가?”**라는 질문에 정면으로 답합니다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 범위 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $I_t$ | $\mathbb{R}^{224 \times 224 \times 3}$ | 시점 $t$의 단일 3인칭 RGB 카메라 입력 이미지 |
| $l$ | 텍스트 토큰 시퀀스 | 자연어 태스크 지시 프롬프트 (Llama 2 SentencePiece 토크나이저) |
| $\mathbf{f}_{\mathrm{DINO}}, \mathbf{f}_{\mathrm{SigLIP}}$ | $\mathbb{R}^{N_p \times d_1}, \mathbb{R}^{N_p \times d_2}$ | DINOv2(공간 기하) 및 SigLIP(의미 정렬) 시각 백본의 패치 특징 ($N_p = 256$ 패치) |
| $\mathbf{P}_\psi$ | 2-Layer MLP 프로젝터 | 결합 시각 특징 $[\mathbf{f}_{\mathrm{DINO}} \Vert \mathbf{f}_{\mathrm{SigLIP}}]$를 LLM 임베딩 차원($4096$)으로 투영 |
| $\mathbf{a}_t$ | $\mathbb{R}^7$ | 7-DoF 연속 로봇 행동 벡터 $(\Delta x, \Delta y, \Delta z, \Delta \phi, \Delta \theta, \Delta \psi, g_{\mathrm{grip}})$ |
| $q_{0.01}^{(j)}, q_{0.99}^{(j)}$ | $\mathbb{R}$ | 학습 데이터셋에서 행동 $j$번째 차원의 1번째 및 99번째 분위수(Quantile) |
| $B$ | $\mathbb{Z}_+$ ($B = 256$) | 각 연속 행동 차원을 균일 분할하는 이산 빈(Bin) 개수 |
| $z_j \in \mathcal{V}_{\mathrm{act}}$ | $\{V-256, \dots, V-1\}$ | Llama 2 어휘(크기 $V=32{,}000$) 중 최소 빈도 256개 토큰을 치환한 액션 토큰 ID |
| $\mathcal{L}_{\mathrm{VLA}}(\theta)$ | $\mathbb{R}_{\ge 0}$ | 액션 토큰 7개 위치에만 마스킹하여 계산하는 자기회귀 교차 엔트로피 손실 |
| $\mathbf{W}_0, \mathbf{B}\mathbf{A}$ | $\mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$, 랭크 $r$ | LoRA 저랭크 적응 가중치 ($\mathbf{W} = \mathbf{W}_0 + \frac{\alpha}{r}\mathbf{B}\mathbf{A}$, 기본 $r = 32$) |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 이중 시각 인코더 결합 (Fused DinoSigLIP) 및 Prismatic VLM 구조

기존 단일 시각 인코더 VLM은 근본적인 표현 트레이드오프를 가집니다. CLIP/SigLIP처럼 대조 학습(Contrastive Learning)으로 언어와 정렬된 인코더는 물체 이름과 의미적 맥락(Semantics)을 잘 포착하지만, 정밀한 3D 공간 관계·자세·접촉 위치 같은 저수준 기하 정보가 손실됩니다. 반면 자기지도 학습 기반 DINOv2는 저수준 공간·기하 특징이 뛰어나지만 언어 정렬이 약합니다.

OpenVLA는 **Prismatic-7B VLM**을 채택해 두 인코더의 패치 특징을 **채널 차원으로 직접 결합(Concatenation)**한 뒤 2층 MLP 프로젝터 $\mathbf{P}_\psi$로 Llama 2 7B 입력 공간에 매핑합니다.

$$
\mathbf{H}_{\mathrm{vis}}(I_t) = \mathbf{P}_\psi\!\left(\mathrm{Concat}_{\mathrm{ch}}\!\left(\mathbf{f}_{\mathrm{DINOv2}}(I_t),\; \mathbf{f}_{\mathrm{SigLIP}}(I_t)\right)\right) \in \mathbb{R}^{N_p \times d_{\mathrm{LLM}}}
$$

LLM 입력 시퀀스는 시각 패치 토큰과 프롬프트 텍스트 토큰의 연결 $[\mathbf{H}_{\mathrm{vis}}(I_t),\, \mathbf{E}_{\mathrm{txt}}(l)]$로 구성됩니다. 특히 **시각 인코더를 동결(Freeze)하지 않고 End-to-End로 함께 미세조정**하는 것이 핵심 설계 결정으로, VLM 사전학습 관행과 달리 로봇 조작에서는 세밀한 공간 특징 적응을 위해 시각 백본 업데이트가 필수적임을 실험(Table 1: Frozen Vision 47.0% vs Full FT 69.7%)으로 입증했습니다.

### 4.2 이상치 강인 분위수 기반 256-빈 액션 토큰화 및 어휘 치환

연속 7-DoF 말단 장치 제어 명령 $\mathbf{a}_t = (a_{t,1}, \dots, a_{t,7})^\top \in \mathbb{R}^7$을 LLM의 다음 토큰 예측 문제로 정식화하기 위해 각 차원 $j \in \{1, \dots, 7\}$을 $B = 256$개 이산 빈으로 양자화합니다.

#### (1) 왜 Min-Max가 아니라 1~99 분위수(Quantile) 정규화인가?
RT-2는 학습 데이터셋의 최솟값과 최댓값 $[\min a_j, \max a_j]$으로 균일 구간을 나누었습니다. 그러나 원격 조종(Teleoperation) 실물 데이터에는 센서 튀김이나 급격한 조작으로 인한 극단적 이상치(Outlier)가 존재합니다. Min-Max 구간을 쓰면 대다수 정상 행동이 몇 개의 중앙 빈에 몰려 **유효 양자화 해상도(Effective Granularity)가 붕괴**합니다. OpenVLA는 각 차원 $j$의 **1번째 분위수 $q_{0.01}^{(j)}$와 99번째 분위수 $q_{0.99}^{(j)}$** 사이로 클리핑한 뒤 $B=256$개 균일 빈으로 매핑합니다.

$$
\tilde{a}_{t,j} = \mathrm{clip}\!\left(\frac{a_{t,j} - q_{0.01}^{(j)}}{q_{0.99}^{(j)} - q_{0.01}^{(j)}},\; 0,\; 1\right), \qquad b_{t,j} = \left\lfloor (B - 1)\,\tilde{a}_{t,j} + \frac{1}{2} \right\rfloor \in \{0, 1, \dots, 255\}
$$

추론 시 역토큰화(De-Tokenization)는 빈 중심값 $b_{t,j}/(B-1)$을 대상 로봇 데이터셋의 분위수 통계 $(q_{0.01}^{(j)}, q_{0.99}^{(j)})$로 역정규화하여 연속 행동 $\hat{a}_{t,j}$를 복원합니다.

$$
\hat{a}_{t,j} = q_{0.01}^{(j)} + \frac{b_{t,j}}{B - 1}\left(q_{0.99}^{(j)} - q_{0.01}^{(j)}\right)
$$

#### (2) Llama 2 토크나이저 어휘 치환과 마스킹된 자기회귀 손실
Llama 2의 SentencePiece 토크나이저는 RT-2의 PaLI 토크나이저와 달리 별도의 미사용 예약 토큰을 100개만 제공합니다. OpenVLA는 새 토큰을 추가해 임베딩 행렬 크기를 키우는 대신, Llama 2 어휘(32,000개) 중 **사전학습 말뭉치에서 가장 적게 쓰인 마지막 256개 토큰**을 액션 토큰 집합 $\mathcal{V}_{\mathrm{act}}$로 덮어씁니다.

7-DoF 행동은 공백으로 구분된 7개 액션 토큰 시퀀스 $(z_{t,1}, \dots, z_{t,7})$로 인코딩되며, 학습 목적함수는 입력 이미지·언어 프롬프트 토큰을 제외하고 **오직 7개 액션 토큰 위치에서만 계산하는 자기회귀 음의 로그 우도(Cross-Entropy Loss)**입니다.

$$
\mathcal{L}_{\mathrm{VLA}}(\theta) = -\mathbb{E}_{(I_t, l, \mathbf{z}_t) \sim \mathcal{D}_{\mathrm{OXE}}}\!\left[\sum_{j=1}^{7} \log P_\theta\!\left(z_{t,j} \;\middle|\; I_t,\, l,\, z_{t,1}, \dots, z_{t,j-1}\right)\right]
$$

주목할 점은 7개 차원을 독립 예측하지 않고 **자기회귀적으로 결합 분포 $P_\theta(z_1, \dots, z_7 \mid I_t, l) = \prod_{j=1}^7 P_\theta(z_j \mid I_t, l, z_{<j})$를 분해**하므로, 병진$(\Delta x, \Delta y, \Delta z)$–회전$(\Delta \phi, \Delta \theta, \Delta \psi)$–그리퍼$(g)$ 사이의 **다봉(Multimodal) 상관관계**를 단일 스텝 내에서 정확히 모델링할 수 있다는 것입니다.

### 4.3 파라미터 효율적 미세조정(LoRA) 및 4-bit 양자화 추론

7.19B 파라미터 전체를 미세조정(Full FT)하면 8×A100 GPU로 5~15시간, 배치 16 기준 163.3 GB VRAM(FSDP 샤딩 필요)이 소요됩니다. OpenVLA는 모든 선형 층(시각 인코더 + 프로젝터 + LLM 백본)에 **LoRA (Low-Rank Adaptation)**를 적용합니다.

$$
\mathbf{h} = \mathbf{W}_0 \mathbf{x} + \frac{\alpha}{r}\,\mathbf{B}\mathbf{A}\mathbf{x}, \qquad \mathbf{A} \in \mathbb{R}^{r \times d_{\mathrm{in}}},\; \mathbf{B} \in \mathbb{R}^{d_{\mathrm{out}} \times r}
$$

기본 랭크 $r = 32$에서 학습 파라미터는 전체의 **1.4% (97.6M)**에 불과하며, 단일 A100 GPU(VRAM 59.7 GB)에서 10~15시간 만에 Full FT와 동등한 성능을 달성합니다. 추론 시에는 가중치만 **4-bit NormalFloat / INT4 양자화**를 적용해 메모리 점유량을 `bfloat16`의 **16.8 GB $\to$ 7.0 GB**로 절반 이하로 줄이면서도, RTX 4090 등 소비자급 GPU에서 **~6 Hz** 실시간 폐루프 제어를 유지합니다.

---

## 5. 이론적 검증 및 설계 결정 분석 (Design Analysis & Empirical Verification)

OpenVLA는 수학적 정리 증명보다는 **대규모 사전학습·미세조정·양자화 설계 선택의 체계적 검증(Empirical Science of VLAs)**에 기여합니다.

1. **사전학습 에포크와 토큰 정확도 수렴 법칙 (Section 3.4)**:
   - 일반적인 LLM/VLM 사전학습은 1~2 에포크만 학습하고 코사인 학습률 감쇠를 씁니다. 그러나 로봇 VLA에서는 액션 토큰 분포가 텍스트와 달리 **다중 기종·연속 물리량 이산화** 특성을 가지므로, 1~2 에포크에서는 정책이 수렴하지 않습니다.
   - OpenVLA는 **고정 학습률 $2\times 10^{-5}$**, **배치 크기 2048**로 **27 에포크**까지 반복 학습하여 **훈련 액션 토큰 정확도가 95%를 돌파할 때** 비로소 실물 조작 성능이 급격히 향상됨을 발견했습니다.
2. **시각 해상도 vs 연산량 트레이드오프**:
   - $384 \times 384$ 해상도는 VLM VQA 벤치마크에서는 유리하지만 로봇 조작 평가에서는 $224 \times 224$와 성능 차이가 없으면서 학습·추론 시간이 **3배** 느려지므로, $224 \times 224$가 최적 파레토 지점임을 검증했습니다.
3. **데이터 믹스 큐레이션 (Open X-Embodiment 970k)**:
   - 70+ 원본 데이터셋 중 최소 1개의 3인칭 카메라와 단일 팔 말단 장치 제어를 포함하는 27개 핵심 데이터셋(Octo 기반 믹스 + DROID 10% 가중치 등)을 선별했습니다. 특히 학습 중 **DROID의 액션 토큰 정확도가 70% 초반에 정체**되는 현상을 발견해 마지막 1/3 구간에서 DROID를 제외하고 95% 정확도까지 수렴시켰습니다.
4. **양자화 정밀도 역설 (`int4` > `int8`, Table 2)**:
   - 흥미롭게도 `int8`(58.1%)보다 `int4`(71.9%)가 `bfloat16`(71.3%)에 훨씬 근접하며 속도도 빠릅니다. 이는 `bitsandbytes`의 `LLM.int8()` 혼합 정밀도 이상치 분해가 추론 지연 및 수치 왜곡을 유발하는 반면, 4-bit 블록별 양자화(NF4 + Double Quantization)가 가중치 분포를 더 균일하게 보존하기 때문입니다.

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)

- **핵심 가정 (Assumptions)**:
  1. **단일 3인칭 RGB 입력 및 단일 팔 7-DoF 말단 델타 제어**: 현재 OpenVLA는 단일 정적 3인칭 카메라 이미지만 입력받으며, 손목(Wrist) 카메라, 고유수용 상태(Proprioception), 관측 이력(Observation History)을 입력으로 사용하지 않습니다.
  2. **단일 스텝 이산 액션 예측**: 액션 청킹(Action Chunking) 없이 매 스텝 $t$마다 1스텝 분량의 7개 토큰만 예측합니다.
- **논문이 명시한 한계 및 향후 연구 여지 (Section 6)**:
  1. **제어 주파수 한계 (~6 Hz)**: 7B 자기회귀 디코딩은 RTX 4090에서 약 6 Hz로, WidowX(5 Hz)나 Franka(5~15 Hz)에는 충분하지만 ALOHA(50 Hz) 같은 고주파 양팔 정밀 조작에는 부족합니다(액션 청킹·Speculative Decoding·병렬 디코딩으로 해결 필요).
  2. **정밀 단일 태스크에서 Diffusion Policy와의 트레이드오프**: 좁은 분포의 단일 태스크 정밀 동작(예: 당근을 바구니에 넣기)에서는 다봉 연속 분포와 액션 청킹을 쓰는 **Diffusion Policy**가 여전히 더 부드럽고 정확할 수 있습니다.
  3. **복합 관측 및 양팔 부재**: 손목 카메라·고유수용 이력·양팔 제어 미지원은 OpenVLA-OFT, $\pi_0$ 등 후속 연구의 직접적 동기가 되었습니다.
  4. **사전학습 데이터 규모와 신뢰성**: 현재 테스트 태스크 평균 성공률이 90% 미만인 경우가 있어, 안전 필수 실무 적용을 위해서는 더 큰 데이터·VLM 코트레이닝(Co-Training)이 필요합니다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

### 7.1 사전학습 인프라 및 오픈소스 배포
- **학습 자원**: **64× NVIDIA A100 GPU**, **14일** (총 **21,500 A100-hours**), PyTorch FSDP + FlashAttention, 배치 크기 2048, 고정 학습률 $2\times 10^{-5}$, 27 에포크.
- **배포**: HuggingFace `AutoModelForVision2Seq`와 호환되는 7B 체크포인트, 미세조정/추론/데이터 로더 코드 전면 공개.

### 7.2 Out-of-the-Box 다기종 실물 평가 (Section 5.1, Fig. 3–4)
- **BridgeData V2 (WidowX, 17개 태스크, 170 롤아웃)**:
  - **OpenVLA (7B)**가 **RT-1-X (35M)**, **Octo (93M)**, 그리고 7배 큰 **RT-2-X (55B)**를 모든 일반화 축(시각·운동·물리·의미·언어 지시)에서 압도.
- **Google Robot (12개 태스크, 60 롤아웃)**:
  - RT-2-X(55B)가 비공개 인터넷 VLM 코트레이닝 데이터 덕분에 일부 언어 지시에서 강점을 보였으나, 전체 29개 태스크(WidowX + Google Robot) 종합 평균에서 **OpenVLA (7B)가 RT-2-X (55B) 대비 +16.5%p 절대 성공률 우위**를 달성.

### 7.3 새로운 로봇 환경 미세조정 평가 (Section 5.2, Fig. 5)
- **환경**: 사전학습에 없는 **Franka-Tabletop** (5 Hz) 및 **Franka-DROID** (15 Hz)의 7개 태스크(태스크당 10~150개 시연).
- **비교 결과 (Diffusion Policy vs Octo vs OpenVLA)**:
  - **Diffusion Policy**는 단일 물체 정밀 조작(예: "Put Carrot in Bowl", "Pour Corn in Pot")에서 강력한 성능을 보였으나, 다중 물체·언어 조건부 태스크에서 실패.
  - **OpenVLA (Fine-Tuned)**는 다중 물체·언어 지시 태스크에서 압도적 우위를 보이며, 전체 7개 태스크 평균에서 **Diffusion Policy 대비 +20.4%p**, **Octo 대비 +20%p 이상** 높은 성공률 달성.

### 7.4 파라미터 효율적 미세조정(Table 1) 및 양자화 추론(Table 2)

| 미세조정 전략 (Table 1, Franka-Tabletop 33 롤아웃) | 평균 성공률 ($\pm$ StdErr) | 학습 파라미터 수 | VRAM (Batch 16) |
| :--- | :--- | :--- | :--- |
| **Full Fine-Tuning** | $69.7 \pm 7.2\%$ | $7{,}188.1\text{M}$ (100%) | $163.3\text{ GB}^*$ (2 GPU FSDP) |
| **Last Layer Only** | $30.3 \pm 6.1\%$ | $465.1\text{M}$ (6.5%) | $51.4\text{ GB}$ |
| **Frozen Vision Encoder** | $47.0 \pm 6.9\%$ | $6{,}760.4\text{M}$ (94.0%) | $156.2\text{ GB}^*$ |
| **Sandwich (Vision + Emb + Last)** | $62.1 \pm 7.9\%$ | $914.2\text{M}$ (12.7%) | $64.0\text{ GB}$ |
| **LoRA ($r = 32$, 권장)** | **$68.2 \pm 7.5\%$** | **$97.6\text{M}$ (1.4%)** | **$59.7\text{ GB}$ (단일 A100)** |
| **LoRA ($r = 64$)** | $68.2 \pm 7.8\%$ | $195.2\text{M}$ (2.7%) | $60.5\text{ GB}$ |

| 추론 양자화 정밀도 (Table 2, BridgeData V2 80 롤아웃) | 평균 성공률 ($\pm$ StdErr) | 추론 VRAM 점유량 | 비고 |
| :--- | :--- | :--- | :--- |
| **bfloat16 (기본)** | $71.3 \pm 4.8\%$ | $16.8\text{ GB}$ | RTX 4090 약 6 Hz |
| **int8** | $58.1 \pm 5.1\%$ | $10.2\text{ GB}$ | 혼합 정밀도 분해로 성능·속도 저하 |
| **int4 (권장 경량 서빙)** | **$71.9 \pm 4.7\%$** | **$7.0\text{ GB}$** | **성능 손실 없이 메모리 58% 절감** |

- **실무 구현 포인트**:
  1. **LoRA 적용 대상**: LLM 백본만 LoRA를 걸면 안 되고 **시각 인코더와 프로젝터의 모든 선형 층에도 반드시 LoRA를 함께 적용**해야 합니다(Table 1에서 시각 동결 시 -22.7%p 급락).
  2. **데이터셋별 역정규화 통계 저장**: 새로운 로봇으로 미세조정할 때 해당 로봇 데이터셋의 $(q_{0.01}, q_{0.99})$ 통계를 `dataset_statistics.json`에 저장하고 추론 시 동일한 키로 역정규화해야 좌표 스케일 오류가 나지 않습니다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** OpenVLA가 연속 7-DoF 행동을 256개 이산 빈으로 양자화할 때, 최솟값-최댓값(Min-Max) 대신 1~99 분위수 $[q_{0.01}, q_{0.99}]$를 쓰는 수학적 이유는 무엇인가? 만약 데이터에 1개의 센서 오류로 $+10\text{ m}$ 이상치가 섞였다면 Min-Max의 빈 간격은 어떻게 변하는가?
> - *해설*: 정상 말단 델타 이동이 $[-0.05, +0.05]\text{ m}$ 범위라면 256-빈 해상도는 약 $0.39\text{ mm}$입니다. 그러나 $+10\text{ m}$ 이상치가 단 하나라도 들어가 Min-Max를 쓰면 빈 간격이 $10.05 / 255 \approx 39.4\text{ mm}$로 **100배 이상 조악해져** 정상 범위 전체가 단 2~3개 빈에 뭉개집니다. 1~99 분위수 클리핑은 하위·상위 1% 이상치를 잘라내어 정상 조작 구간의 서브밀리미터급 유효 해상도를 보존합니다.

> **고민 2.** Table 1에서 파라미터의 94.0%(6.76B)를 학습하는 `Frozen Vision`이 47.0%에 그친 반면, 파라미터의 1.4%(97.6M)만 학습하는 `LoRA (r=32)`가 68.2%를 달성한 근본적 이유는 무엇인가?
> - *해설*: 새로운 로봇 환경(Franka)은 사전학습과 다른 카메라 시점, 조명, 그리퍼 형상, 배경 텍스처를 가집니다. 시각 인코더를 동결하면 이러한 도메인 이동(Visual Domain Shift)이 프로젝터 이전 단계에서 보정되지 못해, 아무리 거대한 6.7B LLM을 전부 업데이트해도 왜곡된 시각 특징 위에서 정확한 3D 조작 위치를 복원할 수 없습니다. 반면 LoRA는 소수의 저랭크 행렬이지만 **시각 인코더부터 LLM까지 전 계층의 선형 투영을 동시에 적응**시켜 시각-운동 정렬을 유지합니다.

> **고민 3.** OpenVLA는 7개 액션 토큰을 자기회귀로 순차 생성하고, [Diffusion Policy](paper-2024-chi-diffusion-policy)는 $T_p=16$ 스텝의 연속 액션 청크를 확산 과정으로 동시 생성한다. 두 방식이 **다봉성(Multimodality)**과 **시간적 일관성(Temporal Consistency)** 측면에서 각각 갖는 장단점을 비교하라.
> - *해설*: OpenVLA는 7개 차원의 결합 분포를 카테고리컬 자기회귀($P(z_j \mid z_{<j})$)로 분해하므로 단일 스텝 내 다봉 분포를 정확히 표현할 수 있고 VLM 사전학습 지식을 그대로 계승합니다. 그러나 1스텝씩 독립 샘플링하므로 연속 스텝 간 모드 진동(시간적 비일관성)과 저주파(6 Hz) 한계가 있습니다. 반면 Diffusion Policy는 미래 $T_p=16$ 스텝을 한 번에 생성(Action Chunking)해 시간적 일관성과 고주파 정밀 조작이 뛰어나지만, 인터넷 규모 VLM 의미 일반화가 부족합니다. 이 둘의 결합(VLM + Flow Matching/Diffusion Action Expert, 예: $\pi_0$, OpenVLA-OFT)이 바로 차세대 VLA의 핵심 방향입니다.

> **고민 4.** OpenVLA 학습에서 왜 텍스트 프롬프트 토큰에는 교차 엔트로피 손실을 걸지 않고 **오직 7개 액션 토큰 위치에서만 손실을 계산**하는가?
> - *해설*: 로봇 데이터셋(Open X-Embodiment)의 자연어 지시는 짧고 반복적인 템플릿(“pick up the red cup” 등)으로 구성되어 있습니다. 이 텍스트 토큰에 언어 모델링 손실을 걸면 Llama 2가 사전학습에서 얻은 풍부한 일반 언어 분포가 좁은 로봇 템플릿 분포로 과적합(Catastrophic Forgetting)될 위험이 커집니다. 액션 토큰에만 손실을 집중함으로써 LLM의 언어 이해 능력을 보존하면서 시각-언어 조건부 제어 매핑에만 기울기를 집중할 수 있습니다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **이론 기반 교재 및 비교 연구**:
  - [Modern Robotics Ch. 12 — 파지 및 조작](book-modern-robotics-ch12): 로봇 매니퓰레이터의 말단 장치 델타 포즈 제어와 접촉·그리핑의 물리적 기초를 제공합니다.
  - [Diffusion Policy (Chi et al., IJRR 2024)](paper-2024-chi-diffusion-policy): 단일 태스크 정밀 모방학습의 대표작으로, 본 논문에서 핵심 미세조정 베이스라인으로 비교되며 **정밀 단일 태스크(Diffusion) vs 다중 물체·언어 일반화(OpenVLA)**의 상호보완적 특성을 명확히 드러냈습니다.
  - **RT-2 / RT-2-X (Brohan et al., 2023)**와 **Octo (Ghosh et al., RSS 2024)**: RT-2-X의 VLA 패러다임과 Octo의 오픈소스 OpenX 데이터 큐레이션을 결합해 7B 오픈소스 VLA 표준을 정립했습니다.
- **후속 파생 흐름**:
  - **OpenVLA-OFT (Kim et al., 2025)**: 본 논문의 저자들이 한계로 지적한 6 Hz 추론 속도와 액션 청킹 부재를 해결하기 위해 **병렬 디코딩(Parallel Decoding) + 연속 L1/확산 액션 헤드 + 액션 청킹 + 손목 카메라·고유수용 입력**을 도입해 25~50 Hz 고속 제어와 LIBERO 97%+ 성능을 달성했습니다.
  - **$\pi_0$ (Black et al., 2024) / GR00T / Gemini Robotics**: VLM 백본의 의미 일반화 능력과 연속 Flow Matching / Diffusion 액션 전문가(Action Expert)를 결합하는 현대 범용 로봇 파운데이션 모델의 직접적 기틀이 되었습니다.
