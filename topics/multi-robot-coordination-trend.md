---
id: "topic-multi-robot-coordination"
type: "topic"
title: "단일 로봇 모션 계획에서 이종 멀티에이전트 협업·안전제어로의 확장"
updated: "2026-12-21"
method: ["planning", "multi-agent-theory", "control-safety", "rl"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent", "multi-homogeneous", "multi-heterogeneous"]
summary: "단일 로봇의 C-space 모션 계획(Modern Robotics Ch. 10)과 모바일 기구학(Ch. 13)이 동종 멀티로봇의 연속 안전·생존성 제어(Ames 2019)와 이종 멀티에이전트의 그래프 주의집중 기반 실시간 작업 스케줄링(Dai 2025)으로 계층화·확장되는 흐름을 정리합니다."
---

## 1. 전체 흐름 요약 (Executive Summary)
로봇 시스템이 단일 에이전트(Single-Agent)에서 **멀티에이전트(MAS)**, 특히 능력과 동역학이 서로 다른 **이종(Heterogeneous) 팀**으로 확장되면 이산적 작업 배정과 연속적 충돌 회피를 단일 최적화로 풀기 어렵습니다. 현대 멀티로봇 아키텍처는 자연스럽게 계층적 분업 구조로 발전하고 있습니다.

- **상위 계층 (이산 작업 할당·스케줄링, MRTA)**: 어떤 이종 로봇 연합(Coalition)이 동시 도착·협업 조건(ST-MR-TA) 하에 어떤 순서로 작업을 수행할지 결정 → [[paper-2025-dai-hetero-mrta]] (Self/Cross-Attention + Constrained Flashforward Mechanism(CFM) + POMO-REINFORCE로 대규모 실시간 일반화).
- **중간 계층 (단일·팀 경로 및 궤적 계획)**: 형상 공간(C-space) 장애물 회피 및 비홀로노믹 구속 조건을 고려한 경로 생성 → [[book-modern-robotics-ch10]], [[book-modern-robotics-ch13]].
- **하위 계층 (연속 궤적·충돌 회피·생존성 안전제어)**: 배정된 목표를 향해 이동하면서 로봇 간 충돌과 배터리 고갈을 원천 차단 → [[paper-2019-ames-cbf-theory]] (Robotarium 다중 로봇 Nonsmooth Boolean CBF-QP).

## 2. 계층적 멀티에이전트 아키텍처 블록다이어그램
<div class="diagram-card">
  <svg viewBox="0 0 820 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="이종 멀티에이전트 상위 MRTA와 하위 모션계획·CBF 안전제어 계층도">
    <defs>
      <marker id="arr-t2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
      </marker>
    </defs>
    <!-- Top Layer -->
    <rect x="160" y="16" width="500" height="68" rx="12" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.2"/>
    <text x="410" y="43" text-anchor="middle" font-size="13.5" font-weight="800" fill="#4c1d95">상위 계층: 이종 작업 할당 · 스케줄링 (Dai et al., IEEE RA-L 2025)</text>
    <text x="410" y="65" text-anchor="middle" font-size="11.5" fill="#6d28d9">ST-MR-TA + Robot Traits → Attention + CFM + POMO-REINFORCE → 실시간 연합 배정</text>

    <!-- Bottom Left: Motion Planning -->
    <rect x="40" y="128" width="330" height="82" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="205" y="154" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">중간 계층: 경로 · 모바일 기구학 (Ch. 10, 13)</text>
    <text x="205" y="176" text-anchor="middle" font-size="11" fill="#047857">C-space 충돌 회피 · RRT* / PRM / Dubins 경로</text>
    <text x="205" y="195" text-anchor="middle" font-size="10.5" fill="#475569">비홀로노믹 UGV / 3D UAV 기구학 제약 반영</text>

    <!-- Bottom Right: Multi-Robot CBF -->
    <rect x="450" y="128" width="330" height="82" rx="12" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
    <text x="615" y="154" text-anchor="middle" font-size="13" font-weight="800" fill="#991b1b">하위 계층: 다중 로봇 안전제어 (Ames et al., ECC 2019)</text>
    <text x="615" y="176" text-anchor="middle" font-size="11" fill="#b91c1c">상호 충돌 회피 CBF + 배터리 생존성 CBF (QP)</text>
    <text x="615" y="195" text-anchor="middle" font-size="10.5" fill="#475569">장기 자율 임무(Long-Duration Autonomy) 보장</text>

    <!-- Arrows -->
    <path d="M 310 84 L 220 128" fill="none" stroke="#334155" stroke-width="2" marker-end="url(#arr-t2)"/>
    <path d="M 510 84 L 600 128" fill="none" stroke="#334155" stroke-width="2" marker-end="url(#arr-t2)"/>
    <line x1="370" y1="169" x2="450" y2="169" stroke="#334155" stroke-width="2" marker-end="url(#arr-t2)"/>
    <text x="410" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">명목 궤적</text>
  </svg>
  <p class="diagram-caption">그림 1. 상위 이종 작업 스케줄링(RL)과 하위 모션 계획·CBF 안전제어가 결합되는 멀티로봇 계층 구조</p>
</div>

## 3. 계층별 비교표
| 계층 | 대표 자료 | 에이전트 구성 | 의사결정 공간 | 핵심 알고리즘 |
| :--- | :--- | :--- | :--- | :--- |
| **경로·모션 계획 & 모바일 기구학** | [[book-modern-robotics-ch10]], [[book-modern-robotics-ch13]] | 단일 시스템 | 연속 C-space | $A^*$, RRT, PRM, Dubins/Reeds-Shepp |
| **연속 안전·생존성 제어** | [[paper-2019-ames-cbf-theory]] | 동종 멀티에이전트 | 연속 제어 입력 $u_i$ | Multi-Agent CBF-QP (Boolean 합성) |
| **이종 작업 할당·스케줄링** | [[paper-2025-dai-hetero-mrta]] | 이종 멀티에이전트 | 이산 작업 연합 & 스케줄링 | Self/Cross-Attention + CFM + POMO-REINFORCE |

## 4. 향후 채워 넣을 핵심 논문 방향 (Open Problems)
- **분산 MPC (DMPC) 및 통신 지연 대응**: 중앙 스케줄러 없이 에이전트끼리 국소 통신만으로 충돌 회피와 편대 협업을 달성하는 IEEE T-RO / ICRA 논문.
- **이종 UAV-UGV 통합 계층 실증**: 상위 MRTA 스케줄링과 하위 DMPC/CBF 및 [[paper-2022-xu-fast-lio2]] 기반 협업 상태추정을 실제 이종 하드웨어 팀에서 통합 검증한 연구.
