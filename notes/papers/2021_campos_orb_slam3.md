---
id: "paper-2021-campos-orb-slam3"
type: "paper"
title: "ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial, and Multimap SLAM"
authors: ["Carlos Campos", "Richard Elvira", "Juan J. Gómez Rodríguez", "José M. M. Montiel", "Juan D. Tardós"]
year: 2021
venue: "IEEE T-RO"
venue_tier: "SCIE-Top"
doi: "10.1109/TRO.2021.3075644"
url: "https://arxiv.org/abs/2007.11898"
pdf_path: "library/papers/2021_campos_orb_slam3.pdf"
method: ["estimation", "slam-perception"]
platform: ["uav", "mobile"]
system_scale: ["single-agent"]
task: ["navigation"]
keywords: ["ORB-SLAM3", "Visual-Inertial SLAM", "MAP Estimation", "IMU Preintegration", "Atlas Multimap", "Place Recognition", "Bundle Adjustment", "Fisheye"]
summary: "단안·스테레오·RGB-D 및 핀홀·어안 카메라를 모두 지원하며, IMU 초기화까지 완전한 MAP 추정으로 정식화하고 다중 지도(Atlas)와 고정밀·고재현율 장소 인식을 결합해 단기·중기·장기·멀티맵 데이터 연관을 통합한 시각-관성 SLAM의 표준 라이브러리 논문."
relations:
  - target: "book-state-estimation-ch08"
    type: "textbook_foundation"
    label: "SO(3)/SE(3) 리 군·리 대수 및 매니폴드 최적화 이론 기반"
  - target: "book-state-estimation-ch10"
    type: "textbook_foundation"
    label: "번들 조정(BA) 및 희소 비선형 배치 MAP 추정 이론 기반"
  - target: "paper-2022-xu-fast-lio2"
    type: "compares_with"
    label: "특징점 기반 Visual-Inertial MAP SLAM vs. 직접 LiDAR-Inertial IESKF Odometry"
---

## 1. 한 줄 핵심 요약
> **ORB-SLAM3**는 단안(Monocular), 스테레오(Stereo), RGB-D 센서와 핀홀(Pin-hole)·어안(Fisheye) 렌즈 모델을 모두 추상화하여 지원하는 최초의 통합 시각·시각-관성·다중 지도(Multimap) SLAM 라이브러리이다. 기존 VIO/SLAM 기법들이 대수적 폐형식(Closed-Form)으로 IMU 초기화를 수행해 센서 잡음을 무시하거나(VINS-Mono), 트래킹 소실 시 전체 세션을 잃어버리는 한계를 극복하기 위해, 본 논문은 (1) **IMU 초기화 단계까지 센서 공분산을 엄밀히 반영한 3단계 최대 사후 확률(MAP) 최적화**로 정식화하여 2초 만에 스케일 오차 5%, 15초 내 1% 수렴을 달성하고, (2) 기하 일관성 검증을 선행하고 공시성 키프레임(Covisible Keyframes) 3개로 국소 검증하는 **고재현율 장소 인식(Place Recognition)**과 (3) **Atlas 다중 지도 및 Welding BA 기반 심리스 맵 병합**을 결합한다. 결과적으로 EuRoC 벤치마크에서 스테레오-관성 평균 RMS ATE **3.5 cm**(단안-관성 **4.3 cm**), TUM-VI 실내 AR/VR 시퀀스에서 **9 mm** 정확도를 기록하며 기존 SOTA 기법 대비 2~10배 높은 정밀도와 뛰어난 강인성을 입증했다.

---

## 2. 대표 블록다이어그램 (ORB-SLAM3 Multi-Thread & Atlas Architecture)
<div class="diagram-card">
  <svg viewBox="0 0 880 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ORB-SLAM3 3-스레드 및 Atlas 다중 지도 MAP 추정 아키텍처">
    <defs>
      <marker id="arrow-orbslam3-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
      </marker>
      <marker id="arrow-orbslam3-emerald" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrow-orbslam3-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
      <marker id="arrow-orbslam3-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#7c3aed"/>
      </marker>
    </defs>

    <!-- Sensor Inputs -->
    <rect x="14" y="28" width="120" height="52" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="1.5"/>
    <text x="74" y="50" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e293b">Camera Frame</text>
    <text x="74" y="67" text-anchor="middle" font-size="10" fill="#475569">Pin-hole / Fisheye</text>

    <rect x="14" y="96" width="120" height="48" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
    <text x="74" y="117" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400e">IMU (200 Hz)</text>
    <text x="74" y="133" text-anchor="middle" font-size="10" fill="#b45309">Manifold Preinteg.</text>

    <!-- Thread 1: Tracking -->
    <rect x="164" y="18" width="210" height="136" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="269" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">1. Tracking Thread (Real-Time)</text>
    <text x="269" y="59" text-anchor="middle" font-size="10.5" fill="#1e40af">• ORB 특징 추출 &amp; IMU 적분</text>
    <text x="269" y="78" text-anchor="middle" font-size="10.5" fill="#1e40af">• Local Map 추종 (단기·중기 연관)</text>
    <text x="269" y="97" text-anchor="middle" font-size="10.5" fill="#1e40af">• Visual-Inertial 자세·속도·바이어스 최적화</text>
    <text x="269" y="116" text-anchor="middle" font-size="10.5" fill="#1e40af">• Lost 시: ML-PnP 재위치 / 새 Active Map 생성</text>
    <text x="269" y="135" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">→ New KeyFrame 결정</text>

    <line x1="134" y1="54" x2="160" y2="54" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arrow-orbslam3-blue)"/>
    <line x1="134" y1="120" x2="160" y2="120" stroke="#d97706" stroke-width="1.8" marker-end="url(#arrow-orbslam3-amber)"/>

    <!-- Thread 2: Local Mapping -->
    <rect x="410" y="18" width="218" height="136" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="519" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">2. Local Mapping Thread</text>
    <text x="519" y="59" text-anchor="middle" font-size="10.5" fill="#047857">• KeyFrame 삽입 &amp; 삼각측량 (MapPoints)</text>
    <text x="519" y="78" text-anchor="middle" font-size="10.5" fill="#047857">• 3단계 MAP IMU 초기화 (Vision→Inertial→VI)</text>
    <text x="519" y="97" text-anchor="middle" font-size="10.5" fill="#047857">• Local Visual-Inertial BA (Sliding Window)</text>
    <text x="519" y="116" text-anchor="middle" font-size="10.5" fill="#047857">• 10초 주기 Scale Refinement (s, R_wg)</text>
    <text x="519" y="135" text-anchor="middle" font-size="10.5" fill="#047857">• 중복 KeyFrame / MapPoint Culling</text>

    <line x1="374" y1="84" x2="406" y2="84" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-orbslam3-emerald)"/>

    <!-- Atlas Multi-Map Representation -->
    <rect x="658" y="18" width="208" height="162" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="762" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">ATLAS (다중 지도 저장소)</text>
    <rect x="672" y="48" width="180" height="46" rx="6" fill="#ede9fe" stroke="#8b5cf6" stroke-width="1.2"/>
    <text x="762" y="67" text-anchor="middle" font-size="11" font-weight="700" fill="#4c1d95">Active Map (M_a)</text>
    <text x="762" y="83" text-anchor="middle" font-size="10" fill="#6d28d9">KeyFrames · MapPoints · Covisibility</text>
    <rect x="672" y="102" width="180" height="36" rx="6" fill="#ffffff" stroke="#a78bfa" stroke-width="1.2"/>
    <text x="762" y="124" text-anchor="middle" font-size="10.5" fill="#5b21b6">Non-Active Maps {M_m}</text>
    <text x="762" y="156" text-anchor="middle" font-size="10.5" font-weight="600" fill="#4c1d95">통합 DBoW2 Keyframe DB</text>
    <text x="762" y="171" text-anchor="middle" font-size="9.5" fill="#6d28d9">(재위치 · 루프폐쇄 · 맵병합 공용)</text>

    <line x1="628" y1="84" x2="654" y2="84" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-orbslam3-purple)"/>

    <!-- Thread 3: Loop & Map Merging -->
    <rect x="164" y="196" width="464" height="136" rx="10" fill="#fff7ed" stroke="#d97706" stroke-width="2"/>
    <text x="396" y="216" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">3. Loop Closing &amp; Map Merging Thread (장기·멀티맵 연관)</text>

    <rect x="180" y="228" width="142" height="90" rx="6" fill="#ffffff" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="251" y="246" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">고재현율 장소 인식</text>
    <text x="251" y="264" text-anchor="middle" font-size="9.8" fill="#92400e">1) DBoW2 Top-3 후보</text>
    <text x="251" y="280" text-anchor="middle" font-size="9.8" fill="#92400e">2) 3D RANSAC (Sim3/SE3)</text>
    <text x="251" y="296" text-anchor="middle" font-size="9.8" fill="#92400e">3) 공시 KF 3개 국소 검증</text>
    <text x="251" y="311" text-anchor="middle" font-size="9.8" fill="#92400e">4) VI 중력 방향(Roll/Pitch) 확인</text>

    <rect x="338" y="228" width="136" height="90" rx="6" fill="#ffffff" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="406" y="246" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">맵 병합 (Map Merging)</text>
    <text x="406" y="264" text-anchor="middle" font-size="9.8" fill="#92400e">• M_a → M_m 좌표 정렬</text>
    <text x="406" y="280" text-anchor="middle" font-size="9.8" fill="#92400e">• Welding Window 구성</text>
    <text x="406" y="296" text-anchor="middle" font-size="9.8" fill="#92400e">• Welding BA (중복 점 융합)</text>
    <text x="406" y="311" text-anchor="middle" font-size="9.8" fill="#92400e">• Essential Graph 전파</text>

    <rect x="488" y="228" width="126" height="90" rx="6" fill="#ffffff" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="551" y="246" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">루프 폐쇄 &amp; Full BA</text>
    <text x="551" y="264" text-anchor="middle" font-size="9.8" fill="#92400e">• 동일 맵 내 Loop Fusion</text>
    <text x="551" y="280" text-anchor="middle" font-size="9.8" fill="#92400e">• Pose-Graph 최적화</text>
    <text x="551" y="296" text-anchor="middle" font-size="9.8" fill="#92400e">• 독립 스레드 Full BA</text>
    <text x="551" y="311" text-anchor="middle" font-size="9.8" fill="#92400e">(전역 MAP 정밀 보정)</text>

    <!-- Connecting arrows for Loop/Atlas -->
    <path d="M 762 180 L 762 264 L 632 264" fill="none" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arrow-orbslam3-purple)"/>
    <path d="M 519 154 L 519 192" fill="none" stroke="#059669" stroke-width="1.8" marker-end="url(#arrow-orbslam3-emerald)"/>
    <path d="M 269 196 L 269 158" fill="none" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arrow-orbslam3-amber)"/>
    <text x="72" y="246" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">4종 데이터 연관 통합</text>
    <text x="72" y="264" text-anchor="middle" font-size="10" fill="#475569">1. 단기 (최근 프레임)</text>
    <text x="72" y="280" text-anchor="middle" font-size="10" fill="#475569">2. 중기 (공시 맵 재사용)</text>
    <text x="72" y="296" text-anchor="middle" font-size="10" fill="#475569">3. 장기 (루프 폐쇄)</text>
    <text x="72" y="312" text-anchor="middle" font-size="10" fill="#475569">4. 멀티맵 (세션 간 융합)</text>
  </svg>
  <p class="diagram-caption">그림 1. ORB-SLAM3의 3-스레드 병렬 구조, Atlas 다중 지도 저장소, 3단계 MAP IMU 초기화 및 고재현율 장소 인식·Welding BA 흐름</p>
</div>

---

## 3. 문제 정의, 기호 체계 및 동기 (Problem Statement & Notation)

### 3.1 기존 시각/시각-관성 SLAM의 한계와 데이터 연관 분류
논문은 시각 기반 시스템의 정확도를 결정짓는 핵심 요인을 **데이터 연관(Data Association)의 시간적·공간적 범위**로 규정한다.
1. **단기 연관 (Short-Term)**: 최근 수 초 이내 관측된 랜드마크만 매칭(대부분의 VIO: MSCKF, OKVIS, ROVIO, VI-DSO). 시야를 벗어난 점을 잊어버려 같은 공간을 맴돌아도 드리프트가 누적된다.
2. **중기 연관 (Mid-Term)**: 드리프트가 작은 범위 내에서 이전에 구축한 맵의 랜드마크를 투영·재매칭해 BA에 투입. **루프 폐쇄 없이도 이미 방문한 영역에서 제로 드리프트(Zero Drift)를 달성하는 핵심 비결**이다.
3. **장기 연관 (Long-Term)**: 누적 드리프트가 클 때 Bag-of-Words(DBoW2) 장소 인식으로 루프 폐쇄·재위치를 수행. 기존 DBoW2는 3개 연속 키프레임의 시간 일관성(Temporal Consistency)을 먼저 요구해 재현율(Recall)이 30~40%로 낮고 검출이 지연되었다.
4. **멀티맵 연관 (Multimap)**: 트래킹 소실로 생성된 분리된 서브맵이나 이전 주행 세션의 지도를 매끄럽게 병합·재사용.

또한 기존 시각-관성 시스템들은 (a) ORB-SLAM-VI처럼 IMU 초기화에 15초 이상 걸리거나, (b) VINS-Mono처럼 폐형식 대수 해법으로 초기화해 센서 잡음 공분산을 무시하고 3D 공간 오차를 최소화해 스케일 오차가 크게 흔들리거나, (c) 핀홀 모델과 스테레오 정류(Rectification)를 강제해 광각 어안(Fisheye) 렌즈의 넓은 FOV를 버려야 하는 한계가 있었다.

### 3.2 핵심 기호 체계 (Notation Table)

| 기호 | 차원 / 공간 | 물리적·수학적 의미 |
| :--- | :--- | :--- |
| $\mathbf{T}_i = [\mathbf{R}_i, \mathbf{p}_i]$ | $\mathrm{SE}(3)$ | 키프레임 $i$ 시점의 월드 좌표계 기준 바디(IMU) 자세 ($\mathbf{R}_i \in \mathrm{SO}(3)$, $\mathbf{p}_i \in \mathbb{R}^3$) |
| $\mathbf{v}_i,\; \mathbf{b}_i^g,\; \mathbf{b}_i^a$ | $\mathbb{R}^3$ | 키프레임 $i$의 월드 속도, 자이로스코프 및 가속도계 바이어스 (브라운 운동 진화) |
| $\mathcal{S}_i \doteq \{\mathbf{T}_i, \mathbf{v}_i, \mathbf{b}_i^g, \mathbf{b}_i^a\}$ | 15 DoF 상태 | 키프레임 $i$의 시각-관성 상태 벡터 ($\bar{\mathcal{S}}_k = \{\mathcal{S}_0, \dots, \mathcal{S}_k\}$) |
| $\mathcal{X} \doteq \{\mathbf{x}_0, \dots, \mathbf{x}_{l-1}\}$ | $\mathbf{x}_j \in \mathbb{R}^3$ | $l$개의 3D 맵 포인트(랜드마크) 집합 |
| $\Delta \mathbf{R}_{i,i+1}, \Delta \mathbf{v}_{i,i+1}, \Delta \mathbf{p}_{i,i+1}$ | $\mathrm{SO}(3), \mathbb{R}^3, \mathbb{R}^3$ | 연속 키프레임 $i, i+1$ 사이의 매니폴드 IMU 사전적분(Preintegration) 측정값 |
| $\mathbf{r}_{\mathcal{I}_{i,i+1}},\; \Sigma_{\mathcal{I}_{i,i+1}}$ | $\mathbb{R}^9,\; \mathbb{R}^{9\times 9}$ | IMU 사전적분 잔차 벡터 및 해당 공분산 행렬 |
| $\Pi : \mathbb{R}^3 \to \mathbb{R}^n$ | 추상 투영 함수 | 카메라 모델 독립적 투영 함수(핀홀 / Kannala-Brandt 어안 모델 교체 가능) |
| $\mathbf{T}_{\text{CB}} \in \mathrm{SE}(3)$ | 보정된 외부 파라미터 | 바디(IMU)에서 좌/우 카메라로의 강체 변환 |
| $\mathcal{Y}_k = \{s, \mathbf{R}_{\text{wg}}, \mathbf{b}, \bar{\mathbf{v}}_{0:k}\}$ | 관성 초기화 변수 | 단안 스케일 $s \in \mathbb{R}^+$, 중력 회전 $\mathbf{R}_{\text{wg}} \in \mathrm{SO}(3)$, 상수 바이어스 $\mathbf{b} \in \mathbb{R}^6$, 스케일 전 속도 |

---

## 4. 핵심 이론 및 주요 수식 단계별 유도 (Step-by-Step Derivation)

### 4.1 시각-관성 통합 MAP 추정 및 잔차 정식화
ORB-SLAM3는 Forster et al. (2017)의 매니폴드 IMU 사전적분(Preintegration)을 채택해, 연속된 두 키프레임 $i$와 $i+1$ 사이의 고속 IMU 측정을 회전·속도·위치 증분 $(\Delta \mathbf{R}_{i,i+1}, \Delta \mathbf{v}_{i,i+1}, \Delta \mathbf{p}_{i,i+1})$과 공분산 $\Sigma_{\mathcal{I}_{i,i+1}}$로 압축한다. 상태 $\mathcal{S}_i, \mathcal{S}_{i+1}$에 대한 9차원 **관성 잔차(Inertial Residual)** $\mathbf{r}_{\mathcal{I}_{i,i+1}} = [\mathbf{r}_{\Delta \mathbf{R}_{i,i+1}}, \mathbf{r}_{\Delta \mathbf{v}_{i,i+1}}, \mathbf{r}_{\Delta \mathbf{p}_{i,i+1}}]$는 다음과 같이 정의된다.

$$
\mathbf{r}_{\Delta \mathbf{R}_{i,i+1}} = \mathrm{Log}\!\left(\Delta \mathbf{R}_{i,i+1}^\top \mathbf{R}_i^\top \mathbf{R}_{i+1}\right)
$$

$$
\mathbf{r}_{\Delta \mathbf{v}_{i,i+1}} = \mathbf{R}_i^\top \bigl(\mathbf{v}_{i+1} - \mathbf{v}_i - \mathbf{g}\Delta t_{i,i+1}\bigr) - \Delta \mathbf{v}_{i,i+1}
$$

$$
\mathbf{r}_{\Delta \mathbf{p}_{i,i+1}} = \mathbf{R}_i^\top \!\left(\mathbf{p}_{i+1} - \mathbf{p}_i - \mathbf{v}_i \Delta t_{i,i+1} - \frac{1}{2}\mathbf{g}\Delta t_{i,i+1}^2\right) - \Delta \mathbf{p}_{i,i+1}
$$

여기서 $\mathrm{Log} : \mathrm{SO}(3) \to \mathbb{R}^3$는 리 군에서 리 대수(접공간)로의 로그 사상이다. 한편 키프레임 $i$에서 3D 랜드마크 $\mathbf{x}_j$의 픽셀 관측 $\mathbf{u}_{ij}$(공분산 $\Sigma_{ij}$)에 대한 **시각 재투영 잔차(Reprojection Residual)**는 추상 투영 함수 $\Pi$를 이용해 다음과 같이 표현된다.

$$
\mathbf{r}_{ij} = \mathbf{u}_{ij} - \Pi\!\left(\mathbf{T}_{\text{CB}} \mathbf{T}_i^{-1} \oplus \mathbf{x}_j\right)
$$

관성 오차(오매칭이 없으므로 순수 이차 마할라노비스 노름)와 시각 재투영 오차(이상치 억제를 위해 Huber 강인 손실 $\rho_{\text{Hub}}$ 적용)를 결합하면 전체 시각-관성 키프레임 기반 MAP 최적화 문제를 얻는다.

$$
\min_{\bar{\mathcal{S}}_k, \mathcal{X}} \left( \sum_{i=1}^{k} \left\Vert \mathbf{r}_{\mathcal{I}_{i-1,i}} \right\Vert_{\Sigma_{\mathcal{I}_{i-1,i}}^{-1}}^2 + \sum_{j=0}^{l-1} \sum_{i \in \mathcal{K}^j} \rho_{\text{Hub}}\!\left( \left\Vert \mathbf{r}_{ij} \right\Vert_{\Sigma_{ij}^{-1}} \right) \right)
$$

### 4.2 3단계 MAP 기반 고속 IMU 초기화 유도
기존 시스템들이 비선형 VI-BA를 초기값 없이 바로 풀면(예: VI-DSO) 스케일 수렴에 20~30초가 걸리거나 국소 최솟값에 빠진다. ORB-SLAM3는 세 가지 통찰—(1) 순수 단안 SLAM은 스케일만 모를 뿐 상대 기하가 매우 정확하고, (2) 스케일 $s$를 명시적 최적화 변수로 두면 훨씬 빠르게 수렴하며, (3) 센서 공분산을 반드시 반영해야 함—에 근거해 초기화를 3단계 MAP 추정으로 분해한다.

- **1단계 (Vision-Only MAP Estimation)**: 순수 단안 SLAM을 2초간 실행(4 Hz로 $k=10$개 키프레임 삽입)하고 순수 시각 BA를 풀어 스케일이 미정인(Up-to-Scale) 바디 궤적 $\bar{\mathbf{T}}_{0:k} = [\mathbf{R}, \bar{\mathbf{p}}]_{0:k}$를 얻는다.
- **2단계 (Inertial-Only MAP Estimation)**: 시각 궤적 $\bar{\mathbf{T}}_{0:k}$를 고정한 채 관성 변수 $\mathcal{Y}_k = \{s, \mathbf{R}_{\text{wg}}, \mathbf{b}, \bar{\mathbf{v}}_{0:k}\}$만의 사후 확률 $p(\mathcal{Y}_k \mid \mathcal{I}_{0:k}) \propto p(\mathcal{I}_{0:k} \mid \mathcal{Y}_k) p(\mathcal{Y}_k)$를 최대화한다. 독립 측정과 가우시안 사전분포(바이어스 사전 공분산 $\Sigma_b$)를 가정하고 음의 로그를 취하면 다음 MAP 최적화 문제로 귀결된다.

$$
\mathcal{Y}_k^* = \arg\min_{\mathcal{Y}_k} \left( \Vert \mathbf{b} \Vert_{\Sigma_b^{-1}}^2 + \sum_{i=1}^{k} \left\Vert \mathbf{r}_{\mathcal{I}_{i-1,i}}\!\left(s, \mathbf{R}_{\text{wg}}, \mathbf{b}, \bar{\mathbf{v}}_{i-1}, \bar{\mathbf{v}}_i\right) \right\Vert_{\Sigma_{\mathcal{I}_{i-1,i}}^{-1}}^2 \right)
$$

  여기서 중력 벡터는 $\mathbf{g} = \mathbf{R}_{\text{wg}} \mathbf{g}_I$ ($\mathbf{g}_I = (0,0,G)^\top$)로 표현된다. 중력 축 주위의 요(Yaw) 회전은 중력 방향을 바꾸지 않으므로 2자유도 접공간 리트랙션(Retraction)을 사용하고, 스케일 $s$는 양수성($s > 0$)을 보장하기 위해 지수 사상으로 갱신한다.

$$
\mathbf{R}_{\text{wg}}^{\text{new}} = \mathbf{R}_{\text{wg}}^{\text{old}} \mathrm{Exp}(\delta\alpha_{\mathbf{g}}, \delta\beta_{\mathbf{g}}, 0), \qquad s^{\text{new}} = s^{\text{old}} \exp(\delta s)
$$

  (스테레오-관성 모드에서는 스케일이 이미 관측되므로 $s=1$로 고정하고 변수에서 제외한다.)
- **3단계 (Joint Visual-Inertial MAP Estimation)**: 2단계에서 구한 $(s, \mathbf{R}_{\text{wg}})$로 궤적과 맵 포인트를 스케일링 및 z축 중력 정렬한 뒤, 바이어스 사전 항을 포함해 시각+관성 결합 BA를 수행한다. 초기 5초와 15초에 VI-BA를 추가 실행해 맵을 성숙(Mature)시키며, 저속 운동으로 가관측성이 떨어질 때는 매 10초마다(키프레임 100개 또는 75초 도달 전까지) **$(s, \mathbf{R}_{\text{wg}})$만 최적화하는 경량 Scale Refinement**를 수행한다.

### 4.3 카메라 모델 추상화, 비정류 스테레오 및 ML-PnP
- **추상 카메라 인터페이스**: SLAM 파이프라인 전체에서 투영 $\Pi$, 역투영(Unprojection) 광선 함수, 야코비안을 별도 모듈로 분리해 핀홀 모델과 **Kannala-Brandt 어안 모델**을 코드 변경 없이 교체한다.
- **ML-PnP 재위치**: 기존 ePnP는 보정된 핀홀 모델을 가정하므로 어안 렌즈에 쓸 수 없다. ORB-SLAM3는 3D 투영 광선(Projective Rays)만을 입력으로 받는 **Maximum Likelihood PnP (ML-PnP)**를 도입해 카메라 모델과 재위치 알고리즘을 완전히 분리했다.
- **비정류 스테레오 (Nonrectified Stereo)**: 두 카메라 간 상대 강체 변환 $\mathrm{SE}(3)$만을 제약으로 사용해 광각 어안 스테레오의 정류(Cropping)로 인한 시야 손실을 없앤다. 중첩 시야 영역의 특징은 단일 프레임 스테레오 삼각측량으로 즉시 스케일을 확보하고, 비중첩 주변부 영역은 단안 다중 시점 삼각측량으로 활용한다.

### 4.4 고재현율 장소 인식 및 Welding BA 기반 맵 병합
1. **장소 인식 (Geometry-First, Local-Consistency Verification)**:
   - DBoW2에서 활성 키프레임 $K_a$와 가장 유사한 Top-3 후보 $K_m$을 추출하고, $K_m$과 공시 키프레임들로 국소 윈도우를 구성한다.
   - 3D-3D 매칭에 Horn 알고리즘 + RANSAC을 적용해 정렬 변환 $\mathbf{T}_{am} \in \mathrm{Sim}(3)$ (또는 성숙 VI 맵이면 $\mathrm{SE}(3)$)을 추정하고, 양방향 재투영 오차(Huber 손실)로 2회 Guided Matching 비선형 정밀화를 수행한다.
   - 기존 DBoW2처럼 미래 3개 연속 키프레임을 기다리지 않고, **이미 활성 맵에 존재하는 $K_a$의 공시 키프레임 2개**에서 국소 윈도우 맵 포인트와의 매칭 수가 임계치를 넘는지 즉시 검증한다(부족 시에만 다음 키프레임 대기). VI 모드에서는 $\mathbf{T}_{am} \in \mathrm{SE}(3)$의 Roll/Pitch 각도가 임계치 이하인지 중력 방향 일관성을 추가 확인한다.
2. **2단계 맵 병합 (Welding BA + Essential Graph)**:
   - $K_a$(활성 맵 $M_a$)와 $K_m$(저장 맵 $M_m$)의 공시 키프레임들로 **Welding Window**를 구성하고 $M_a$를 $\mathbf{T}_{ma}$로 정렬한 뒤 중복 맵 포인트를 융합한다.
   - **Welding BA**: Welding Window 내부의 키프레임·포인트(VI 모드는 $K_a, K_m$ 및 각 이전 5개 키프레임의 자세·속도·바이어스 포함)만 국소 BA로 정밀 최적화하여 트래킹 스레드가 즉시 $M_m$을 재사용할 수 있게 한다.
   - **Essential Graph 최적화**: Welding Window 키프레임을 고정한 채 포즈 그래프 최적화로 보정량을 나머지 전체 맵에 신속히 전파한다(루프 폐쇄 시에는 이후 독립 스레드에서 Full BA 수행).

---

## 5. 이론적 검증 및 증명 구조 분석 (Theoretical Verification & Proof Logic)

ORB-SLAM3는 시스템·추정 논문으로서 다음과 같은 수학적·알고리즘적 일관성과 가관측성(Observability) 구조를 설계 근거로 삼는다.

1. **MAP 최적화의 통계적 일관성 (Covariance-Weighted Consistency)**:
   - 기존 폐형식 초기화(Martinelli, Qin et al.)가 3D 좌표 오차를 등방성(Isotropic)으로 최소화해 발생하는 비일관성(Campos et al. 2019에서 분석)을 제거하기 위해, IMU 사전적분 공분산 $\Sigma_{\mathcal{I}_{i-1,i}}^{-1}$과 픽셀 재투영 공분산 $\Sigma_{ij}^{-1}$, 바이어스 사전 정보 $\Sigma_b^{-1}$를 정확히 가중하여 가우시안 잡음 하 **최대 사후 확률(MAP)** 해를 구한다.
2. **게이지 자유도(Gauge Freedom) 고정 및 매니폴드 제약**:
   - 중력 방향 추정 시 $\mathbf{R}_{\text{wg}}$를 3자유도가 아닌 2자유도 접공간 $(\delta\alpha_{\mathbf{g}}, \delta\beta_{\mathbf{g}}, 0)$으로 리트랙션하여 관측 불가능한 중력 축 Yaw 자유도의 수치 퇴화(Rank Deficiency)를 원천 차단한다.
   - 스케일 $s^{\text{new}} = s^{\text{old}} \exp(\delta s)$ 파라미터화로 최적화 도중 음수 스케일로의 발산을 방지한다.
   - Welding BA에서 Welding Window 바깥의 $M_m$ 공시 키프레임 자세를 고정함으로써 병합 국소 BA의 게이지 자유도를 고정한다.
3. **2단계 트래킹 소실 강인성 메커니즘**:
   - 추종 맵 포인트가 15개 미만이면 **Short-Term Lost**(최대 5초간 IMU 예측 자세로 넓은 윈도우 재투영 탐색) $\to$ 복구 실패 시 **Long-Term Lost**(기존 맵을 Non-Active로 보관하고 새 Active Map 초기화; 단 초기화 후 15초 내 소실된 미성숙 맵은 폐기해 오염 방지).

---

## 6. 주요 가정과 한계 (Assumptions & Limitations)
- **정적 환경 가정**: ORB 특징점 매칭과 Huber 손실로 소수의 동적 이상치는 억제하지만, 화면 대부분을 차지하는 동적 객체가 많은 환경에서는 별도의 의미론적 마스킹이나 동적 SLAM 확장이 필요하다.
- **저텍스처·심한 모션 블러 취약성**: 특징점(ORB 디스크립터) 기반이므로 극단적 저텍스처 구간(예: TUM-VI `outdoors3` 등)에서는 Lucas-Kanade 광류 추종 기반(VINS-Mono, BASALT)이나 직접법(VI-DSO)보다 추종이 일시적으로 불리할 수 있다.
- **Full BA의 대규모 확장성 한계**: 루프 폐쇄 후 실행되는 Full BA는 키프레임 수가 일정 임계치를 초과하면 계산량 폭증을 막기 위해 생략된다(Table VII 기준 V201-203 345개 KF에서 단안 Full BA 약 4.0초 소요).
- **순수 기하-관성 바이어스 모델**: 카메라-IMU 시간 동기화 오차(Time Offset) 온라인 보정이나 롤링 셔터(Rolling Shutter) 모델링은 기본 프레임워크에 포함되어 있지 않다.

---

## 7. 실험 검증, Ablation 및 실무 포인트

모든 실험은 **Intel Core i7-7700 CPU (3.6 GHz, 32 GB RAM, CPU-Only)** 환경에서 수행되었으며, 단안은 $\mathrm{Sim}(3)$ 정렬, 스테레오 및 시각-관성은 $\mathrm{SE}(3)$ 정렬 후 **RMS ATE (Absolute Trajectory Error, m)**와 **스케일 오차($\lvert 1 - s\rvert$, %)**의 중앙값(EuRoC 10회, TUM-VI 3회, 멀티세션 5회 반복)으로 평가했다.

### 7.1 EuRoC MAV 단일 세션 벤치마크 요약 (Table II, 11개 시퀀스 평균 RMS ATE)

| 센서 구성 | 비교 알고리즘 | 평균 RMS ATE (m) | 평균 스케일 오차 (%) | 비고 |
| :--- | :--- | :---: | :---: | :--- |
| **Monocular** | ORB-SLAM / DSO / DSM | 0.047* / 0.601 / 0.126 | - | `*`은 일부 시퀀스 미완료 |
| **Monocular** | **ORB-SLAM3 (Ours)** | **0.041*** | - | V203 제외 10개 완료 (V103 포함) |
| **Stereo** | ORB-SLAM2 / VINS-Fusion / SVO | 0.044* / 0.424* / 0.159 | - | ORB-SLAM2는 V203 실패 |
| **Stereo** | **ORB-SLAM3 (Ours)** | **0.084** (11개 전체) | - | **전 시퀀스 완료** (V203: 0.521 m) |
| **Mono-Inertial** | MCSKF / OKVIS / ROVIO | 0.414 / 0.231 / 0.224 | - | 단기 연관만 사용 (5~10배 큰 오차) |
| **Mono-Inertial** | VINS-Mono / VI-DSO / ORBSLAM-VI | 0.110 / 0.089 / 0.075* | - / 0.7 / 1.1* | ORBSLAM-VI는 15초 초기화 한계 |
| **Mono-Inertial** | **ORB-SLAM3 (Ours)** | **0.043** | **0.9** | VINS-Mono 대비 **2.6배 정확** |
| **Stereo-Inertial** | VINS-Fusion / Kimera / BASALT | 0.138 / 0.119 / 0.051* | - | BASALT는 V203 미완료 |
| **Stereo-Inertial** | **ORB-SLAM3 (Ours)** | **0.035** | **0.6** | **최고 정밀도 및 100% 완주** |

### 7.2 TUM-VI 어안(Fisheye) 벤치마크 및 멀티세션(Table III, IV, V)
- **TUM-VI Room 시퀀스 (AR/VR 핸드헬드, Table IV)**: 6개 `room` 시퀀스 평균 RMS ATE는 단안 0.039 m, 스테레오 0.068 m, 단안-관성 **0.011 m**, 스테레오-관성 **0.009 m (9 mm)**를 달성했다.
- **TUM-VI 장거리 시퀀스 (Table III)**: 루프가 있는 `corridor1~5`에서 스테레오-관성 ORB-SLAM3는 0.02~0.21 m로 OKVIS(0.13~0.57 m)·ROVIO(0.21~2.09 m)를 압도하며, 대규모 야외 `outdoors1~8`(최대 2.6 km)에서도 트래킹 소실 없이 일관된 궤적을 유지한다.
- **EuRoC 멀티세션 (Table V)**: `MH01-05` 연속 주행에서 단안-관성 ORB-SLAM3는 **0.065 m**로 VINS-Mono(0.210 m) 대비 **3.2배 높은 정확도**를 보이며, `V201-203`에서도 스테레오-관성 **0.046 m**로 다중 세션 지도를 정밀 융합한다.

### 7.3 실시간 실행 시간 분석 (Table VI, EuRoC V202, 20 Hz 카메라 / 200 Hz IMU)
- **Tracking 스레드 총 소요 시간**: 단안 **21.52 ms**, 스테레오 **31.48 ms**, 단안-관성 **23.22 ms**, 스테레오-관성 **33.05 ms** (기존 ORB-SLAM2 스테레오 37.87 ms보다 빠르며, 20 Hz 프레임 주기 50 ms 이내 실시간 동작).
- **Local Mapping 스레드**: 키프레임 주기당 단안-관성 **191.50 ms**, 스테레오-관성 **196.61 ms** (LBA가 약 121~153 ms 차지).
- **Place Recognition & Map Merging (Table VII)**: DBoW2 질의 + $\mathrm{Sim}(3)/\mathrm{SE}(3)$ 계산은 **3.45~5.89 ms**에 불과하며, 맵 병합 전체(Welding BA + Essential Graph 포함)도 **120~287 ms** 내에 완료된다.

---

## 8. 수식·이론 스스로 점검하기 (Think & Verify)

> **고민 1.** 단안-관성 초기화(2단계)에서 중력 회전 $\mathbf{R}_{\text{wg}}$를 업데이트할 때 왜 3자유도 $\mathrm{Exp}(\delta\phi_x, \delta\phi_y, \delta\phi_z)$가 아니라 2자유도 $\mathrm{Exp}(\delta\alpha_{\mathbf{g}}, \delta\beta_{\mathbf{g}}, 0)$을 쓰는가?
> - *해설*: 중력 벡터는 $\mathbf{g} = \mathbf{R}_{\text{wg}} (0, 0, G)^\top$로 정의되므로, $z$축(중력 방향) 주위 회전은 $\mathbf{g}$를 전혀 변화시키지 않는다. 즉 $\delta\phi_z$ 방향의 야코비안 열이 영벡터가 되어 Gauss-Newton 헤시안 $J^\top J$가 특이(Singular)해지므로, 2자유도 리트랙션으로 게이지 자유도를 제거해야 수치적으로 안정하다.

> **고민 2.** Table IV의 TUM-VI `room` 시퀀스에서 순수 단안(0.039 m)이 순수 스테레오(0.068 m)보다 RMS ATE가 더 낮게 나왔다. 단안이 스테레오보다 정말 더 정확한가?
> - *해설*: 그렇지 않다. 순수 단안은 절대 스케일을 관측하지 못해 평가 시 7-DoF $\mathrm{Sim}(3)$ 정렬(스케일 $s$ 보정 포함)을 적용하는 반면, 스테레오는 실제 스케일을 직접 추정하므로 6-DoF $\mathrm{SE}(3)$ 정렬로 평가한다. 단안의 겉보기 낮은 오차는 스케일 자유도 1개를 평가 정렬에서 흡수했기 때문이며, 실제 물리 스케일까지 고려하면 스테레오 및 시각-관성이 훨씬 유용하다.

> **고민 3.** 왜 ORB-SLAM3는 루프 폐쇄가 없는 시퀀스에서도 VINS-Mono나 VI-DSO 같은 최신 VIO보다 2배 이상 높은 정확도를 보이는가?
> - *해설*: VIO 시스템들은 슬라이딩 윈도우 밖으로 나간 특징점을 주변화(Marginalize)하고 버리는 **단기 데이터 연관**만 수행하므로, 로봇이 좁은 공간에서 고개를 돌렸다 돌아오면 같은 물체를 새 랜드마크로 취급해 드리프트가 쌓인다. 반면 ORB-SLAM3는 맵을 유지하며 공시성 그래프 기반의 **중기 데이터 연관**을 통해 이미 본 맵 포인트를 Local BA에 재투입하므로 루프 폐쇄 없이도 제로 드리프트에 가까운 정확도를 얻는다.

> **고민 4.** 시각 잔차에는 Huber 강인 손실 $\rho_{\text{Hub}}$를 적용하지만, 관성 사전적분 잔차 $\mathbf{r}_{\mathcal{I}_{i-1,i}}$에는 Huber 손실을 적용하지 않는 이유는?
> - *해설*: 시각 특징점 매칭에는 동적 물체나 반복 텍스처로 인한 **오매칭(Data Association Outlier)**이 빈번히 발생하므로 강인 손실(M-Estimation)이 필수적이다. 반면 IMU 사전적분은 연속된 두 키프레임 사이의 시간적으로 확정된 물리 측정이므로 데이터 연관 오류가 존재하지 않으며, 가우시안 백색 잡음 모델 하에서 순수 이차 마할라노비스 노름이 정확한 MAP 추정량이다.

---

## 9. 연관 연구 및 발전 흐름에서의 위치
- **교재 및 이론적 기반**: 매니폴드 $\mathrm{SO}(3)/\mathrm{SE}(3)$ 리 군 미분 및 상태추정([Barfoot Ch. 8](file:///home/robot/projects/edu_ws/notes/books/state_estimation_ch08.md)), 비선형 배치 번들 조정(BA) 및 희소 최적화([Barfoot Ch. 10](file:///home/robot/projects/edu_ws/notes/books/state_estimation_ch10.md)), Forster et al. (2017)의 매니폴드 IMU 사전적분.
- **직계 선행 연구**: PTAM (2007), ORB-SLAM (2015), ORB-SLAM2 (2017), ORB-SLAM-VI (2017), ORB-SLAM Atlas (2019).
- **비교 및 현대 SLAM 발전 흐름**:
  - **LiDAR-Inertial 패러다임과의 비교**: [FAST-LIO2 (Xu et al., 2022)](file:///home/robot/projects/edu_ws/notes/papers/2022_xu_fast_lio2.md)가 3D LiDAR 원시 포인트와 IMU를 매니폴드 IESKF 및 `ikd-Tree`로 고속 필터링하는 반면, ORB-SLAM3는 저가·경량 카메라와 IMU로 키프레임 기반 배치 MAP/BA 및 다중 지도 재사용을 극대화하는 시각 SLAM의 표준 기준선(Baseline) 역할을 한다.
  - **후속 흐름**: 딥러닝 기반 특징점(SuperPoint/LightGlue) 결합, 3D Gaussian Splatting / NeRF 기반 밀집 시각 SLAM, 그리고 카메라-LiDAR-IMU 다중 모달 융합(R3LIVE, FAST-LIVO 등)의 핵심 비교 대상으로 계속 인용되고 있다.
