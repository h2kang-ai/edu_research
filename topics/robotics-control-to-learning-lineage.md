---
id: "topic-control-to-learning-lineage"
type: "topic"
title: "고전 로봇 동역학·제어에서 안전제어(CBF), 데이터 기반 MPC, Sim-to-Real RL 및 Diffusion Policy로의 흐름"
updated: "2026-12-21"
method: ["control-nonlinear", "control-optimal", "control-safety", "control-wbc", "rl", "imitation-vla"]
platform: ["general", "manipulator", "mobile", "quadruped"]
system_scale: ["single-agent"]
summary: "Modern Robotics의 스크류 기구학·강체 동역학·Computed Torque 제어 기반 위에서, 수학적 안전성 보장(CBF-QP, Ames 2019), 무모델 안정성 보장(Data-Driven MPC, Berberich 2021), 물리·학습 하이브리드 보행(Hwangbo 2019), 다봉 행동 생성 모방학습(Diffusion Policy, Chi 2024)으로 확장·융합되는 전체 계보를 정리합니다."
---

## 1. 전체 흐름 요약 (Executive Summary)
로보틱스 제어 이론은 **정확한 기구학·강체 동역학 모델**([[book-modern-robotics-ch03]], [[book-modern-robotics-ch04]], [[book-modern-robotics-ch08]])을 세우고 이를 피드백 선형화로 상쇄하는 **고전 모델 기반 제어**([[book-modern-robotics-ch11]])에서 출발했습니다. 그러나 실제 로봇이 비선형 구동기, 불확실한 모델, 엄격한 안전 제약, 다봉(Multimodal) 접촉 조작 환경에 직면하면서 현대 로보틱스·제어·AI 연구는 네 갈래 핵심 축으로 도약했습니다.

1. **안전성 보장 축 (Safety-Critical Control)**: 고전 피드백 제어는 안정성(Stability)에 집중하지만 상태 제약(충돌·전복 방지)을 직접 보장하지 못합니다. [[paper-2019-ames-cbf-theory]]는 **CLF-CBF-QP / ASIF**로 기존 제어기 뒤에 실시간 안전 필터를 결합해 전방 불변성(Forward Invariance)을 수학적으로 보장하는 표준 체계를 정립했습니다.
2. **이론 보장 데이터 기반 제어 축 (Data-Driven Optimal Control)**: 명시적 시스템 식별 없이도 입출력 궤적 데이터만으로 제어할 수 없을까? [[paper-2021-berberich-data-driven-mpc]]는 **Willems의 기본 보조정리(Fundamental Lemma)**와 정규화·슬랙 변수를 결합해, 측정 잡음이 있는 환경에서도 **실질적 지수 안정성과 강인성**을 증명한 **Data-Driven MPC**를 제시하며 모델 기반 제어와 학습 기반 제어 사이의 이론적 가교를 세웠습니다.
3. **고속 물리·학습 하이브리드 RL 축 (Sim-to-Real RL)**: 다중 접촉과 SEA 구동기 비선형성이 극심한 4족 보행에서는 해석적 모델만으로는 한계가 뚜렷합니다. [[paper-2019-hwangbo-legged-rl]]은 **강체 시뮬레이터(RaiSim) + 실물 데이터 기반 Actuator Network + TRPO** 결합으로 모델 기반 WBC를 능가하는 고속 보행(1.5 m/s)과 자가 기립을 Zero-shot 실증했습니다.
4. **생성형 시각-운동 모방학습 축 (Visuomotor Action Diffusion)**: 보상 설계와 시뮬레이터 구현이 어려운 비정형 접촉 조작([[book-modern-robotics-ch12]])에서는 전문가 시연의 **다봉 행동 분포(Multimodal Action Distribution)** 표현이 핵심입니다. [[paper-2024-chi-diffusion-policy]]는 행동 시퀀스(Action Chunk)를 조건부 잡음 제거 확산 과정(**DDPM/DDIM**)으로 생성함으로써 기존 모방학습의 평균화 붕괴(Mode Averaging)와 EBM 학습 불안정성을 동시에 돌파했습니다.

## 2. 발전 계보 블록다이어그램
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="고전 제어에서 안전제어, 데이터기반 MPC, Sim-to-Real RL, Diffusion Policy로의 발전 계보">
    <defs>
      <marker id="arr-t1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569" />
      </marker>
    </defs>
    <!-- Column 1: Textbook Foundations -->
    <rect x="14" y="24" width="215" height="82" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="121" y="50" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">기구학 · 동역학 (교재 기반)</text>
    <text x="121" y="71" text-anchor="middle" font-size="11" fill="#047857">Modern Robotics Ch. 3–8</text>
    <text x="121" y="90" text-anchor="middle" font-size="10.5" fill="#475569">SE(3) · PoE · RNEA · 강체 동역학</text>

    <rect x="14" y="124" width="215" height="82" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="121" y="150" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">고전 로봇 제어 (교재 기반)</text>
    <text x="121" y="171" text-anchor="middle" font-size="11" fill="#047857">Modern Robotics Ch. 9, 11</text>
    <text x="121" y="190" text-anchor="middle" font-size="10.5" fill="#475569">Computed Torque · 힘/임피던스</text>

    <rect x="14" y="224" width="215" height="82" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="121" y="250" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">접촉 · 조작 물리 (교재 기반)</text>
    <text x="121" y="271" text-anchor="middle" font-size="11" fill="#047857">Modern Robotics Ch. 12</text>
    <text x="121" y="290" text-anchor="middle" font-size="10.5" fill="#475569">마찰 원뿔 · Force Closure · 조작</text>

    <!-- Column 2: 4 Research Pillars -->
    <rect x="292" y="16" width="265" height="66" rx="11" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="424" y="39" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a8a">Sim-to-Real RL (Hwangbo 2019)</text>
    <text x="424" y="57" text-anchor="middle" font-size="10.5" fill="#1d4ed8">RaiSim + Actuator Net + TRPO (4족 보행)</text>
    <text x="424" y="72" text-anchor="middle" font-size="10" fill="#475569">구동기 비선형·다중 접촉 한계 돌파</text>

    <rect x="292" y="94" width="265" height="66" rx="11" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
    <text x="424" y="117" text-anchor="middle" font-size="12.5" font-weight="800" fill="#991b1b">안전 제어 CBF (Ames 2019)</text>
    <text x="424" y="135" text-anchor="middle" font-size="10.5" fill="#b91c1c">CLF-CBF-QP · ASIF 실시간 안전 필터</text>
    <text x="424" y="150" text-anchor="middle" font-size="10" fill="#475569">Forward Invariance 수학적 보장</text>

    <rect x="292" y="172" width="265" height="66" rx="11" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="424" y="195" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">Data-Driven MPC (Berberich 2021)</text>
    <text x="424" y="213" text-anchor="middle" font-size="10.5" fill="#b45309">Willems Fundamental Lemma + Hankel QP</text>
    <text x="424" y="228" text-anchor="middle" font-size="10" fill="#475569">무모델 MPC 안정성·잡음 강인성 증명</text>

    <rect x="292" y="250" width="265" height="66" rx="11" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="424" y="273" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4c1d95">Diffusion Policy (Chi 2024)</text>
    <text x="424" y="291" text-anchor="middle" font-size="10.5" fill="#6d28d9">조건부 DDPM/DDIM · Receding Action Chunk</text>
    <text x="424" y="306" text-anchor="middle" font-size="10" fill="#475569">다봉 시각-운동 조작 정책 안정 학습</text>

    <!-- Column 3: Next Frontier -->
    <rect x="615" y="90" width="230" height="148" rx="12" fill="#f8fafc" stroke="#334155" stroke-width="2" stroke-dasharray="6,3"/>
    <text x="730" y="118" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">최신 융합 프론티어</text>
    <text x="730" y="144" text-anchor="middle" font-size="11" fill="#1e3a8a">• Safe RL / CBF + Diffusion</text>
    <text x="730" y="166" text-anchor="middle" font-size="11" fill="#92400e">• Nonlinear Data-Driven MPC</text>
    <text x="730" y="188" text-anchor="middle" font-size="11" fill="#4c1d95">• VLA 파운데이션 모델 &amp; Flow</text>
    <text x="730" y="210" text-anchor="middle" font-size="11" fill="#065f46">• 휴머노이드 전신 Loco-Manip</text>

    <!-- Arrows -->
    <line x1="229" y1="54" x2="292" y2="49" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <line x1="229" y1="150" x2="292" y2="127" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <line x1="229" y1="176" x2="292" y2="205" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <line x1="229" y1="270" x2="292" y2="283" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>

    <path d="M 557 49 L 615 120" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <path d="M 557 127 L 615 148" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <path d="M 557 205 L 615 180" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
    <path d="M 557 283 L 615 208" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-t1)"/>
  </svg>
  <p class="diagram-caption">그림 1. 고전 동역학·제어 교과서 이론에서 안전제어(CBF), 데이터 기반 MPC, Sim-to-Real RL, Diffusion Policy로 분화·융합되는 계보</p>
</div>

## 3. 접근법 비교표 (Comparison Matrix)
| 접근법 | 대표 자료 | 모델 의존도 | 이론적 보장 | 핵심 강점 | 주요 한계 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **역동역학 기반 제어** | [[book-modern-robotics-ch08]], [[book-modern-robotics-ch11]] | 높음 (해석적 $M, C, g$) | 리아푸노프 안정성 | 정밀 추종, 물리적 해석 가능성 | 다중 접촉·구동기 비선형성·모델 오차에 취약 |
| **CBF 안전 필터 (ASIF)** | [[paper-2019-ames-cbf-theory]] | 높음 (제어 아핀 $f, g$) | 전방 불변성(Forward Invariance) | 0.4 ms 실시간 QP, 모듈형 안전 계층 | 입력 포화 시 유효 CBF 설계 및 Infeasibility 난제 |
| **Data-Driven MPC** | [[paper-2021-berberich-data-driven-mpc]] | 무모델 (I/O 데이터 Hankel) | 실질적 지수 안정성·강인성 | 시스템 식별 없이 제약·안정성 동시 보장 | 선형(LTI) 가정 기반, 비선형·대규모 시 Hankel 차원 증가 |
| **하이브리드 Sim-to-Real RL** | [[paper-2019-hwangbo-legged-rl]] | 하이브리드 (강체 + Actuator Net) | 경험적/확률적 최적화 | 복잡한 접촉·구동기 극복, 고속 보행·자가 기립 | 보상 설계 및 시뮬레이터 의존, 명시적 안전 보장 부재 |
| **Diffusion Policy** | [[paper-2024-chi-diffusion-policy]] | 무모델 (전문가 시연 데이터) | 스코어 매칭 기반 분포 근사 | 다봉(Multimodal) 고차원 조작, 학습 안정성 | 전문가 데이터 의존, 다스텝 디노이징 지연(DDIM 완화) |

## 4. 향후 채워 넣을 핵심 논문 방향 (Open Problems)
- **Safe RL / CBF + Diffusion Policy**: 생성형 정책(Diffusion / VLA) 출력에 [[paper-2019-ames-cbf-theory]] 계열의 안전 필터나 제약 가이던스(Classifier/Barrier-Guided Diffusion)를 결합한 연구.
- **Nonlinear / Koopman Data-Driven MPC**: [[paper-2021-berberich-data-driven-mpc]]의 선형 Willems 보조정리를 비선형 로봇 동역학(Koopman / LPV / 온라인 적응 Hankel)으로 확장하는 제어 이론 연구.
- **VLA & Flow Matching**: [[paper-2024-chi-diffusion-policy]]를 멀티태스크 언어 조건부 파운데이션 모델(RT-2, OpenVLA, $\pi_0$ Flow Matching)로 확장하는 계보.
