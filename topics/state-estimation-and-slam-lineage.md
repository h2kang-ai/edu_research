---
id: "topic-state-estimation-and-slam-lineage"
type: "topic"
title: "행렬 리 군 상태추정 이론에서 실시간 직접 LiDAR-관성 오도메트리(FAST-LIO2) 및 연속시간 STEAM으로의 흐름"
updated: "2026-12-21"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
summary: "확률론·선형 칼만 필터(Barfoot Ch. 2–3)와 비선형 IEKF·변분추론(Ch. 4–6), 행렬 리 군 SO(3)/SE(3)/SE_2(3) 불확실성 기하학(Ch. 7–11, Modern Robotics Ch. 3)이 실제 고속 드론·모바일 로봇 항법 시스템인 FAST-LIO2(Xu 2022)로 구현되는 이론-시스템 직결 계보를 정리합니다."
---

## 1. 전체 흐름 요약 (Executive Summary)
현대 로봇 상태추정과 SLAM은 더 이상 유클리드 공간 $\mathbb{R}^n$의 단순 선형 칼만 필터에 머물지 않습니다. 3차원 회전과 자세가 비선형 다양체(Manifold)인 $SO(3), SE(3)$ 위에 살고, LiDAR·카메라·IMU가 서로 다른 주기와 비동기 타임스탬프로 들어오기 때문에 **확률적 추론 + 행렬 리 군 기하학 + 희소 선형대수 자료구조**의 삼박자가 필수입니다.

1. **선형-가우시안 배치·재귀 통합 관점**: [[book-state-estimation-ch02]]와 [[book-state-estimation-ch03]]은 칼만 필터(KF), RTS 스무더, 연속시간 GP 회귀가 사실 모두 **하나의 블록 삼중대각(Block-Tridiagonal) 배치 MAP 최적화**의 서로 다른 인수분해임을 밝힙니다.
2. **비선형 필터링에서 변분 추론으로**: [[book-state-estimation-ch04]]는 **IEKF가 매니폴드/비선형 공간에서의 Gauss-Newton MAP 추정기와 수학적으로 동치**임을 보이며, [[book-state-estimation-ch05]]의 NEES/NIS·M-Estimation·바이어스 추정과 [[book-state-estimation-ch06]]의 **정확 희소 가우시안 변분 추론(ESGVI)**으로 비이상성·불확실성 근사를 한 단계 끌어올립니다.
3. **행렬 리 군 $SO(3)/SE(3)/SE_2(3)$ & 연속시간 SLAM**: [[book-modern-robotics-ch03]]과 [[book-state-estimation-ch07]], [[book-state-estimation-ch08]]은 지수사상·BCH·좌측 자코비안 $\mathcal{J}(\xi)$·집중 가우시안을 정립하고, [[book-state-estimation-ch09]]–[[book-state-estimation-ch11]]은 이를 포인트클라우드 정합(ICP), $SE_2(3)$ IMU 사전적분, 슈어 보완 번들 조정(BA), 연속시간 **STEAM**으로 완성합니다.
4. **고속 실시간 시스템 구현 (FAST-LIO2)**: [[paper-2022-xu-fast-lio2]]는 이 이론의 교과서적 구현체입니다. 매니폴드 $\mathcal{M}$ 상의 **IESKF**(MAP 동치) + **Sherman-Morrison-Woodbury(SMW) 역행렬 정리**로 칼만 게인 연산을 $O(m^3)$에서 $O(n^3)$으로 축소하고, IMU 역방향 전파로 스캔 왜곡을 보정하며, 증분형 **`ikd-Tree`**로 특징점 추출 없이 원시 포인트 클라우드를 100 Hz 이상 실시간 정합합니다.

## 2. 이론 → 시스템 발전 계보 블록다이어그램
<div class="diagram-card">
  <svg viewBox="0 0 850 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="상태추정 교과서 이론에서 FAST-LIO2 및 연속시간 STEAM으로의 계보">
    <defs>
      <marker id="arr-est" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569" />
      </marker>
    </defs>
    <!-- Col 1: Core Estimation & Geometry -->
    <rect x="14" y="20" width="218" height="96" rx="11" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="123" y="46" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">확률 · 선형/비선형 추정</text>
    <text x="123" y="67" text-anchor="middle" font-size="11" fill="#047857">Barfoot Ch. 2–6</text>
    <text x="123" y="86" text-anchor="middle" font-size="10.5" fill="#475569">SMW · Batch MAP · IEKF · ESGVI</text>
    <text x="123" y="103" text-anchor="middle" font-size="10" fill="#059669">IEKF ≡ Gauss-Newton MAP</text>

    <rect x="14" y="144" width="218" height="96" rx="11" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="123" y="170" text-anchor="middle" font-size="12.5" font-weight="800" fill="#065f46">3D 기하 · 행렬 리 군</text>
    <text x="123" y="191" text-anchor="middle" font-size="11" fill="#047857">Modern Robotics Ch. 3 · Barfoot Ch. 7–8</text>
    <text x="123" y="210" text-anchor="middle" font-size="10.5" fill="#475569">SO(3)/SE(3) · exp/ln · BCH · 𝒥(ξ)</text>
    <text x="123" y="227" text-anchor="middle" font-size="10" fill="#059669">매니폴드 섭동 · 집중 가우시안</text>

    <!-- Col 2: Pose/SLAM/CT Theory -->
    <rect x="296" y="20" width="246" height="96" rx="11" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="419" y="46" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a8a">자세 · 관성 · 배치 SLAM</text>
    <text x="419" y="67" text-anchor="middle" font-size="11" fill="#1d4ed8">Barfoot Ch. 9–10</text>
    <text x="419" y="86" text-anchor="middle" font-size="10.5" fill="#475569">ICP · SE₂(3) IMU 사전적분 · BA 슈어 보완</text>
    <text x="419" y="103" text-anchor="middle" font-size="10" fill="#2563eb">희소 선형대수 기반 대규모 정합</text>

    <rect x="296" y="144" width="246" height="96" rx="11" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="419" y="170" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4c1d95">연속시간 궤적 추정 (STEAM)</text>
    <text x="419" y="191" text-anchor="middle" font-size="11" fill="#6d28d9">Barfoot Ch. 11</text>
    <text x="419" y="210" text-anchor="middle" font-size="10.5" fill="#475569">SE(3) WNOA SDE · 비동기 O(1) GP 보간</text>
    <text x="419" y="227" text-anchor="middle" font-size="10" fill="#7c3aed">스캐닝 LiDAR · 롤링셔터 정밀 대응</text>

    <!-- Col 3: Real-time System -->
    <rect x="606" y="62" width="230" height="146" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>
    <text x="721" y="90" text-anchor="middle" font-size="13.5" font-weight="800" fill="#92400e">FAST-LIO2 (Xu et al., 2022)</text>
    <text x="721" y="114" text-anchor="middle" font-size="11" fill="#b45309">• 매니폴드 IESKF (⊞ / ⊟)</text>
    <text x="721" y="135" text-anchor="middle" font-size="11" fill="#b45309">• SMW 신칼만 게인 O(m³)→O(n³)</text>
    <text x="721" y="156" text-anchor="middle" font-size="11" fill="#b45309">• IMU 역전파 스캔 왜곡 보정</text>
    <text x="721" y="177" text-anchor="middle" font-size="11" fill="#b45309">• 증분형 ikd-Tree 직접 원시 정합</text>
    <text x="721" y="198" text-anchor="middle" font-size="10.5" font-weight="700" fill="#92400e">UAV 고속 비행 실시간 LIO 표준</text>

    <!-- Arrows -->
    <line x1="232" y1="68" x2="296" y2="68" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-est)"/>
    <line x1="232" y1="192" x2="296" y2="192" stroke="#475569" stroke-width="1.8" marker-end="url(#arr-est)"/>
    <path d="M 232 94 L 296 168" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arr-est)"/>
    <path d="M 232 168 L 296 94" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arr-est)"/>
    <path d="M 542 68 L 606 112" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arr-est)"/>
    <path d="M 542 192 L 606 156" fill="none" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-est)"/>
  </svg>
  <p class="diagram-caption">그림 1. 행렬 리 군 상태추정·배치 SLAM·연속시간 STEAM 이론이 실시간 FAST-LIO2 시스템으로 집약되는 흐름</p>
</div>

## 3. 접근법 비교표 (Filtering vs Batch vs Continuous-Time)
| 패러다임 | 대표 자료 | 상태 표현 | 계산 복잡도 | 핵심 장점 | 주요 한계 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **재귀적 매니폴드 IESKF** | [[book-state-estimation-ch04]], [[paper-2022-xu-fast-lio2]] | 현재 시점 $x_k \in \mathcal{M}$ | $O(m n^2 + n^3)$ (SMW 적용) | 초고속 실시간(100 Hz+), 저지연, 임베디드 적합 | 과거 선형화점 고정, 전역 루프 클로저 별도 필요 |
| **배치 MAP / 포즈 그래프 / BA** | [[book-state-estimation-ch09]], [[book-state-estimation-ch10]] | 전체 궤적 $T_{0:K}$ + 맵 | 슈어 보완 $O(K^3 + K^2 M)$ | 전역 일관성·루프 클로저 최적화, 재선형화 가능 | 대규모 장기 주행 시 실시간성 확보를 위한 키프레임/SWF 필요 |
| **연속시간 STEAM (GP on $SE(3)$)** | [[book-state-estimation-ch11]] | 매듭점 $(T_k, \varpi_k)$ + 연속 보간 | 블록 삼중대각 $O(K)$ | 비동기 LiDAR·롤링셔터 카메라 자연 통합, 임의 시각 $O(1)$ 질의 | WNOA 등 연속시간 모션 사전분포 모델링 선택 민감 |

## 4. 향후 채워 넣을 핵심 논문 방향 (Open Problems)
- **LiDAR-Visual-Inertial Odometry (R3LIVE / FAST-LIVO2)**: [[paper-2022-xu-fast-lio2]]의 기하학적 LiDAR 정합에 카메라 광도(Photometric) 오차를 결합해 기하학적 퇴화(긴 복도·평면) 환경을 극복하는 연구.
- **Invariant EKF (IEKF) 및 Equivariant Filter**: [[book-state-estimation-ch08]]의 대칭성·불변성 이론을 다족 보행 로봇 접촉 상태추정 및 $SE_2(3)$ 관성 항법에 적용한 Barrau & Bonnabel (IEEE T-AC 2017) 및 Hartley et al. (IJRR 2020) 계보.
- **Neural / Gaussian Splatting SLAM**: 희소 랜드마크·`ikd-Tree` 맵을 넘어 실시간 조밀 3D Gaussian Splatting(3DGS) 표현과 결합하는 최신 매핑 연구.
