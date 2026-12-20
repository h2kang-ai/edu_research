---
id: "book-modern-robotics-ch11-13-control-mobile"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 11 & 13"
title: "Ch. 11 & 13 로봇 제어 (Computed Torque · 힘/임피던스 제어) & 모바일 로봇"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-nonlinear", "control-wbc"]
platform: ["general", "manipulator", "mobile"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation", "navigation"]
keywords: ["PID", "Computed Torque", "Impedance Control", "Nonholonomic", "UGV"]
summary: "PID 피드백과 역동역학 기반 Computed Torque 제어, 접촉 환경을 위한 힘·하이브리드·임피던스 제어(Ch. 11), 그리고 비홀로노믹 바퀴형 모바일 로봇 기구학·제어(Ch. 13)를 정리한 챕터입니다."
relations:
  - target: "book-modern-robotics-ch08-dynamics"
    type: "builds_on"
    label: "동역학 기반 제어"
  - target: "book-modern-robotics-ch10-motion-planning"
    type: "builds_on"
    label: "목표 궤적 추종"
---

## 1. 챕터 핵심 요약
> 모션 계획이 만든 목표 궤적을 실제 로봇이 정확히 따라가려면 **피드백(PID) + 모델 기반 피드포워드(Computed Torque Control)**가 필요합니다. 나아가 환경과 접촉하는 작업에서는 **힘 제어 / 하이브리드 모션-힘 제어 / 임피던스 제어**를 쓰며, 바퀴형 모바일 로봇(UGV)에서는 **비홀로노믹(Nonholonomic) 구속 조건**을 고려한 기구학·제어가 필수입니다.

## 2. 대표 블록다이어그램 (Computed Torque & 하이브리드/임피던스 제어)
<div class="diagram-card">
  <svg viewBox="0 0 820 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Computed Torque 제어 블록다이어그램">
    <defs>
      <marker id="arr-ctrl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
      </marker>
    </defs>
    <!-- Trajectory -->
    <rect x="18" y="68" width="135" height="64" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>
    <text x="85" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">목표 궤적</text>
    <text x="85" y="116" text-anchor="middle" font-size="11.5" fill="#475569">θ_d, θ̇_d, θ̈_d</text>

    <!-- PID Error Block -->
    <rect x="190" y="68" width="165" height="64" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="272" y="94" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">PID 피드백 보정</text>
    <text x="272" y="114" text-anchor="middle" font-size="11" fill="#1d4ed8">θ̈_d + K_p e + K_i ∫e + K_d ė</text>

    <!-- Inverse Dynamics Linearization -->
    <rect x="395" y="54" width="210" height="92" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2.2"/>
    <text x="500" y="81" text-anchor="middle" font-size="13.5" font-weight="800" fill="#065f46">Inverse Dynamics 모델</text>
    <text x="500" y="102" text-anchor="middle" font-size="11.5" fill="#047857">τ = M̃(θ)(·) + h̃(θ, θ̇)</text>
    <text x="500" y="124" text-anchor="middle" font-size="10.5" fill="#065f46">비선형·중력·코리올리 상쇄</text>

    <!-- Robot Plant -->
    <rect x="650" y="68" width="150" height="64" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="725" y="95" text-anchor="middle" font-size="13.5" font-weight="700" fill="#4c1d95">Robot Plant</text>
    <text x="725" y="115" text-anchor="middle" font-size="11" fill="#6d28d9">실제 관절/모바일 동역학</text>

    <!-- Contact / Impedance note -->
    <rect x="395" y="178" width="405" height="50" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="1.8"/>
    <text x="597" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">접촉/안전 확장: Force · Hybrid Motion-Force · Impedance 제어</text>
    <text x="597" y="217" text-anchor="middle" font-size="11" fill="#b45309">자유 방향은 위치 제어, 구속 방향은 힘 제어 / 가상 스프링-댐퍼 부여</text>

    <!-- Arrows -->
    <line x1="153" y1="100" x2="190" y2="100" stroke="#334155" stroke-width="2" marker-end="url(#arr-ctrl)"/>
    <line x1="355" y1="100" x2="395" y2="100" stroke="#334155" stroke-width="2" marker-end="url(#arr-ctrl)"/>
    <line x1="605" y1="100" x2="650" y2="100" stroke="#334155" stroke-width="2" marker-end="url(#arr-ctrl)"/>
    <text x="627" y="90" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">τ</text>

    <!-- Feedback -->
    <path d="M 725 132 L 725 162 L 272 162 L 272 132" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-ctrl)"/>
    <path d="M 500 162 L 500 146" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-ctrl)"/>
    <text x="380" y="156" text-anchor="middle" font-size="10.5" fill="#475569">현재 상태 (θ, θ̇) 피드백</text>
  </svg>
  <p class="diagram-caption">그림 1. 역동역학 선형화(Computed Torque Control)와 접촉 작업용 힘·임피던스 제어 확장 구조</p>
</div>

## 3. 핵심 이론 및 수학적 구조

### 3.1 Computed Torque Control (역동역학 피드백 선형화)
단순 관절별 PID 제어는 링크 간 커플링과 비선형 중력/코리올리 항 때문에 고속 추종 성능이 떨어집니다. 추정 동역학 모델 $(\tilde{M}, \tilde{h})$을 결합하면 오차 동역학이 선형 2차 시스템으로 정리됩니다.

$$\tau = \tilde{M}(\theta)\left(\ddot{\theta}_d + K_p \theta_e + K_i \int \theta_e\,dt + K_d \dot{\theta}_e\right) + \tilde{h}(\theta, \dot{\theta})$$

### 3.2 접촉 제어 (Force / Hybrid / Impedance)
- **힘 제어(Force Control)**: PI 피드백과 중력·속도 보상을 통해 목표 접촉력 $\mathcal{F}_d$를 유지.
- **하이브리드 모션-힘 제어**: 환경이 구속하는 방향(예: 벽면 수직)에는 힘 제어, 자유 방향(벽면 평행)에는 위치 제어를 직교 투영 행렬 $P$로 분리해 동시 수행.
- **임피던스 제어(Impedance Control)**: 로봇이 외력에 대해 원하는 질량-댐퍼-스프링($M_d, B_d, K_d$)처럼 순응적으로 반응하게 설계.

### 3.3 바퀴형 모바일 로봇 (Ch. 13)
- 표준 바퀴는 측면 미끄러짐이 없으므로 **비홀로노믹(Nonholonomic) 구속** $A(q)\dot{q} = 0$이 걸립니다(예: 차동 구동, 자동차형).
- 반면 메카넘·옴니휠 로봇은 3자유도 평면 속도를 즉시 생성하는 **전방향(Omnidirectional)** 제어가 가능합니다.
- 비홀로노믹 차량은 임의 자세로 이동 가능(Controllable, Chow's Theorem)하지만 연속 시불변 피드백만으로는 한 점에 안정화할 수 없어(Brockett's Theorem) 궤적 추종 또는 불연속/시변 제어가 필요합니다.

## 4. 논문 읽을 때 연결되는 포인트
- **안전 필터(CBF)로 확장**: 고전 제어기($u_{\text{des}}$)는 안정성과 추종에 초점을 맞추지만 상태 제약(충돌·전복 방지)을 직접 보장하지 못합니다. [[paper-2019-ames-cbf-theory]]의 ASIF/CBF-QP가 이 제어기 출력을 최소한으로 수정해 안전을 보장합니다.
- **강화학습(RL) 제어로 확장**: [[paper-2019-hwangbo-legged-rl]]은 접촉 전환이 복잡한 4족 보행에서 상위 정책은 RL로 학습하고, 최하위 관절 추종에만 단순 PD 제어를 남겨두어 모델링 한계를 돌파합니다.
