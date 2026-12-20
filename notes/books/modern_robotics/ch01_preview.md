---
id: "book-modern-robotics-ch01"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 1"
title: "Ch. 1 로보틱스 개관 (Preview: 메커니즘 · 구동기 · 센서 · 시스템 구조)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-wbc"]
platform: ["general", "manipulator", "mobile"]
system_scale: ["single-agent"]
task: ["foundation"]
keywords: ["Mechanism", "Actuator", "Transmission", "Gear Ratio", "Backlash", "Sensors", "Open-Chain", "Closed-Chain", "Reflected Inertia"]
summary: "로봇을 구성하는 물리적 3요소(메커니즘·구동기/감속기·센서)의 공학적 원리와 감속비·반사관성·백래시의 수학적 직관을 정리하고, Modern Robotics 전 권(Ch. 2–13)의 역학·계획·제어 통합 로드맵을 조망하는 입문 장."
relations: []
---

## 1. 챕터 핵심 요약
> 인공지능과 인지가 결합되더라도 모든 로봇을 정의하는 본질적 특징은 **물리 세계에서 직접 움직이고 힘을 가한다는 점**이다. 본 장은 로봇을 강체 링크(Links)와 관절(Joints)로 이루어진 **메커니즘(Mechanism)**으로 추상화하고, 이를 구동하는 **액추에이터·감속기(Actuators & Transmissions)**와 상태를 측정하는 **센서(Sensors)**의 하드웨어적 제약과 물리적 트레이드오프를 개관한다. 나아가 형상 공간(Ch. 2)과 강체 기하학(Ch. 3)에서 출발해 기구학(Ch. 4–7), 동역학(Ch. 8), 궤적·모션 계획(Ch. 9–10), 제어(Ch. 11), 파지·조작(Ch. 12), 모바일 로봇(Ch. 13)으로 이어지는 *Modern Robotics* 전체의 수학적·알고리즘적 아키텍처를 조망한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 1 로보틱스 시스템 구조 및 Modern Robotics 전체 로드맵">
    <defs>
      <marker id="arrow-ch1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
    </defs>

    <!-- Upper Section Title -->
    <text x="20" y="22" font-size="12" font-weight="700" fill="#334155">A. 물리 로봇 폐루프 시스템 (Physical Robot Feedback Loop)</text>

    <!-- Reference / Planner -->
    <rect x="20" y="36" width="160" height="72" rx="9" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="100" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5b21b6">Planning &amp; Trajectory</text>
    <text x="100" y="79" text-anchor="middle" font-size="10.5" fill="#6d28d9">Ch. 9–10 (경로 · 시간 스케일링)</text>
    <text x="100" y="96" text-anchor="middle" font-size="10" fill="#475569">목표 궤적 q_d(t), F_d(t)</text>

    <line x1="180" y1="72" x2="218" y2="72" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Controller -->
    <rect x="223" y="36" width="175" height="72" rx="9" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="310" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e40af">Robot Controller</text>
    <text x="310" y="79" text-anchor="middle" font-size="10.5" fill="#1d4ed8">Ch. 11 (Motion · Force · Impedance)</text>
    <text x="310" y="96" text-anchor="middle" font-size="10" fill="#475569">토크/힘 지령 τ, f 산출</text>

    <line x1="398" y1="72" x2="436" y2="72" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Actuator + Transmission -->
    <rect x="441" y="36" width="185" height="72" rx="9" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
    <text x="533" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400e">Actuator &amp; Transmission</text>
    <text x="533" y="79" text-anchor="middle" font-size="10.5" fill="#b45309">모터 + 감속기 (기어비 G)</text>
    <text x="533" y="96" text-anchor="middle" font-size="10" fill="#78350f">비이상성: Backlash · 마찰 · 탄성</text>

    <line x1="626" y1="72" x2="664" y2="72" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Plant: Mechanism + Env -->
    <rect x="669" y="36" width="190" height="72" rx="9" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="764" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">Robot Mechanism &amp; Env</text>
    <text x="764" y="79" text-anchor="middle" font-size="10.5" fill="#047857">Open / Closed Chain + 접촉</text>
    <text x="764" y="96" text-anchor="middle" font-size="10" fill="#334155">Ch. 2–8, 12–13 (운동 &amp; 외력)</text>

    <!-- Feedback Loop to Sensors -->
    <path d="M 764 108 L 764 150 L 620 150" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Sensors -->
    <rect x="330" y="124" width="285" height="52" rx="9" fill="#ecfeff" stroke="#0891b2" stroke-width="2"/>
    <text x="472" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#155e75">Sensors (고유수용 · 외수용)</text>
    <text x="472" y="164" text-anchor="middle" font-size="10" fill="#0e7490">Encoder · Resolver · F/T · Vision/RGB-D · LiDAR</text>

    <path d="M 330 150 L 310 150 L 310 112" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>
    <path d="M 310 150 L 100 150 L 100 112" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#arrow-ch1)"/>

    <!-- Divider -->
    <line x1="20" y1="196" x2="860" y2="196" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,4"/>

    <!-- Lower Section Title -->
    <text x="20" y="218" font-size="12" font-weight="700" fill="#334155">B. Modern Robotics 전 권 이론 계층 로드맵 (Ch. 2 → Ch. 13)</text>

    <!-- Roadmap Layer 1 -->
    <rect x="20" y="232" width="190" height="80" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.8"/>
    <text x="115" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="#166534">1. 기하 · 기구학 기초</text>
    <text x="115" y="271" text-anchor="middle" font-size="10" fill="#334155">Ch. 2 C-space / Grübler</text>
    <text x="115" y="286" text-anchor="middle" font-size="10" fill="#334155">Ch. 3 SO(3) · SE(3) · Twist</text>
    <text x="115" y="301" text-anchor="middle" font-size="10" fill="#334155">Ch. 4–7 PoE FK · J · IK · 폐쇄</text>

    <line x1="210" y1="272" x2="236" y2="272" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Roadmap Layer 2 -->
    <rect x="241" y="232" width="180" height="80" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="331" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e40af">2. 동역학 모델링</text>
    <text x="331" y="271" text-anchor="middle" font-size="10" fill="#334155">Ch. 8 Open-Chain Dynamics</text>
    <text x="331" y="286" text-anchor="middle" font-size="10" fill="#334155">Euler–Lagrange 방정식</text>
    <text x="331" y="301" text-anchor="middle" font-size="10" fill="#334155">재귀 Newton–Euler (RNEA)</text>

    <line x1="421" y1="272" x2="447" y2="272" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Roadmap Layer 3 -->
    <rect x="452" y="232" width="185" height="80" rx="8" fill="#faf5ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="544" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b21b6">3. 계획 및 제어</text>
    <text x="544" y="271" text-anchor="middle" font-size="10" fill="#334155">Ch. 9 궤적 생성 · 시간최적화</text>
    <text x="544" y="286" text-anchor="middle" font-size="10" fill="#334155">Ch. 10 충돌 회피 모션 계획</text>
    <text x="544" y="301" text-anchor="middle" font-size="10" fill="#334155">Ch. 11 위치·힘·임피던스 제어</text>

    <line x1="637" y1="272" x2="663" y2="272" stroke="#475569" stroke-width="2" marker-end="url(#arrow-ch1)"/>

    <!-- Roadmap Layer 4 -->
    <rect x="668" y="232" width="192" height="80" rx="8" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="764" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">4. 물리 상호작용 · 이동</text>
    <text x="764" y="271" text-anchor="middle" font-size="10" fill="#334155">Ch. 12 접촉 · 파지 · 조작</text>
    <text x="764" y="286" text-anchor="middle" font-size="10" fill="#334155">(Form / Force Closure)</text>
    <text x="764" y="301" text-anchor="middle" font-size="10" fill="#334155">Ch. 13 바퀴형 모바일 · 이동조작</text>
  </svg>
  <p class="diagram-caption">그림 1. 물리 로봇의 하드웨어·제어 폐루프 구조(상단)와 Modern Robotics 전 권(Ch. 2–13)의 이론 계층 로드맵(하단)</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 강체(Rigid Body) 모델링 가정과 현실 하드웨어의 경계
*Modern Robotics* 교재의 핵심 모델링 출발점은 로봇을 **변형되지 않는 강체 링크(Rigid Links)**들이 **이상적인 관절(Ideal Joints)**로 연결된 기구학·동역학 시스템으로 추상화하는 것이다. 실제 물리 로봇에는 다음과 같은 비이상적 현상이 항상 공존한다.
- **링크·관절 탄성(Elasticity / Compliance)**: 하중 하에서 링크가 휘거나 하모닉 드라이브·벨트에서 비틀림 탄성이 발생한다.
- **백래시(Backlash)**: 기어 이빨 사이 유격 때문에 입력축이 정지해도 출력축이 미세하게 흔들린다.
- **마찰(Friction) 및 히스테리시스(Hysteresis)**: 정지 마찰(Stiction), 쿨롱 마찰, 점성 마찰, 방향 전환 시 이력 현상이 나타난다.

그럼에도 강체 역학부터 철저히 정식화하는 이유는, (1) 기하학·기구학·동역학의 지배 방정식을 명쾌한 선형대수·리 군(Lie Group) 구조로 구축할 수 있고, (2) 실제 제어 단계(Ch. 11)에서 모델 오차와 마찰·탄성·외란을 **피드백 제어(Feedback Control)**와 모델 기반 보상(Computed Torque 등)의 결합으로 극복하는 체계적 기반이 되기 때문이다.

### 주요 물리 기호 및 파라미터 요약표

| 기호 | 의미 | 단위 (SI) | 물리적 직관 |
| :--- | :--- | :--- | :--- |
| $G$ | 감속비 (Gear Ratio) | 무차원 ($G > 1$ 감속) | 출력축 1회전당 모터축 회전수 ($\dot{\theta}_m / \dot{\theta}_\ell$) |
| $\eta$ | 동력 전달 효율 (Transmission Efficiency) | 무차원 ($0 < \eta \le 1$) | 감속기 마찰 손실을 반영한 동력 전달 비율 |
| $\tau_m, \tau_\ell$ | 모터 토크 / 부하(관절) 출력 토크 | $\text{N}\cdot\text{m}$ | 감속기를 거쳐 증폭되기 전·후의 회전력 |
| $\dot{\theta}_m, \dot{\theta}_\ell$ | 모터 각속도 / 관절 출력 각속도 | $\text{rad/s}$ | 모터는 수천 RPM, 로봇 관절은 수십~수백 RPM 영역 |
| $J_m, J_\ell$ | 모터 회전자 관성 / 링크 부하 관성 | $\text{kg}\cdot\text{m}^2$ | 감속비 제곱($G^2$)을 통해 출력축 유효 관성 결정 |
| $\delta_b$ | 백래시 각도 (Backlash Deadband) | $\text{rad}$ (또는 $\text{arcmin}$) | 입력축 고정 상태에서 출력축이 헛도는 유격 각도 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 메커니즘 구조: 개방 연쇄(Open-Chain) vs 폐쇄 연쇄(Closed-Chain)

로봇 메커니즘은 링크와 관절의 연결 그래프(위상 구조)에 따라 크게 두 부류로 나뉜다.

| 비교 항목 | 개방 연쇄 (Open-Chain / Serial) | 폐쇄 연쇄 (Closed-Chain / Parallel · Hybrid) |
| :--- | :--- | :--- |
| **구조적 특징** | 링크들이 직렬(트리 형태)로 연결되어 폐쇄 루프가 없음 | 지면 → 다리 → 상판 → 다른 다리 → 지면으로 **하나 이상의 폐쇄 루프** 형성 |
| **대표 사례** | 산업용 6R 매니퓰레이터 (Figure 1.1a), UR5, Franka Panda | **Stewart–Gough 플랫폼** (Figure 1.1b), Delta 로봇, 4절 링크, 양발 지지 휴머노이드 |
| **관절 구동 방식** | 원칙적으로 **모든 관절이 독립 구동(Actuated)** | **일부 관절만 구동**, 나머지 관절은 수동(Passive / Unactuated) |
| **순기구학(FK) / 역기구학(IK)** | **FK가 유일하고 단순**(PoE 공식), **IK는 다중해·복잡** | **IK가 상대적으로 단순**(각 다리 길이 계산), **FK는 비선형 연립·다중해** |
| **강성 · 정밀도 · 작업공간** | 넓은 작업공간, 단 관절 오차·처짐이 말단으로 누적됨 | 하중이 여러 다리로 분산되어 **높은 강성·정밀도·고하중**, 단 작업공간 협소 |
| **구동기 배치** | 원위 관절 모터가 링크 무게로 작용(관성 증가) | 구동기를 무거운 고정 베이스에 집중 배치 가능(경량 고속 동작 유리) |

---

### 4.2 구동기(Actuators)와 동력 전달 장치(Transmissions)의 수학적 원리

로봇 관절을 움직이는 액추에이터로는 **전기 모터**(DC/BLDC, AC 서보, 스테퍼 모터), **유압/공압 실린더**(Hydraulic/Pneumatic Cylinders — 높은 출력밀도), **형상기억합금(SMA)** 등이 쓰인다. 가장 보편적인 회전형 전기 모터가 로봇에 이상적이려면 (i) 가볍고, (ii) 수백 RPM 이하의 저속에서, (iii) 큰 토크를 내야 한다.

그러나 물리적 전자기학 한계(자기 포화·발열 제한) 때문에 대부분의 상용 전기 모터는 **수천 RPM의 고속·저토크** 영역에서 최대 효율을 낸다. 따라서 속도를 낮추고 토크를 증폭하는 **감속기(Transmission / Speed Reducer)** — 기어(Gears, 하모닉/유성/사이클로이드), 케이블 드라이브(Cable Drives), 벨트-풀리(Belts & Pulleys), 체인-스프로킷(Chains & Sprockets) — 가 필수적이다.

#### (1) 감속비 $G$에 따른 속도–토크 트레이드오프 유도
모터축 각도 $\theta_m$과 관절(부하) 출력축 각도 $\theta_\ell$이 기어비(감속비) $G > 1$로 이상적 결합되어 있다고 하자. 기구학적 변위 및 속도 관계는 다음과 같다.

$$\theta_\ell = \frac{1}{G}\theta_m \quad \Longrightarrow \quad \dot{\theta}_\ell = \frac{1}{G}\dot{\theta}_m, \qquad \ddot{\theta}_\ell = \frac{1}{G}\ddot{\theta}_m$$

이상적 무손실 전달(효율 $\eta = 1$)에서는 기계적 일률(Power)이 보존되어야 한다.

$$P_{\text{in}} = \tau_m \dot{\theta}_m = \tau_\ell \dot{\theta}_\ell = P_{\text{out}}$$

여기에 $\dot{\theta}_m = G\dot{\theta}_\ell$을 대입하고, 실제 마찰 손실 효율 $\eta \in (0, 1]$을 반영하면 출력 토크 관계가 유도된다.

$$\tau_\ell = \eta G \tau_m$$

- **물리적 의미 (속도–토크 상보성)**: 감속비 $G$를 키우면 출력 토크는 $G$배 커지지만, 최대 관절 속도는 $1/G$로 줄어든다. 즉 감속기는 일률 $P = \tau\dot{\theta}$을 생성하는 장치가 아니라 **임피던스(속도 대 토크 비율)를 변환하는 기계적 변압기(Transformer)**이다.

#### (2) 반사 관성(Reflected Inertia) 단계별 유도
감속기가 동역학(Ch. 8)에 미치는 가장 극적인 효과는 **반사 관성(Reflected Inertia)**이다. 모터 회전자 관성 모멘트를 $J_m$, 링크(부하) 관성 모멘트를 $J_\ell$이라 할 때 전체 회전 운동 에너지 $K$를 출력축 각속도 $\dot{\theta}_\ell$로 표현하자.

$$K = \frac{1}{2} J_m \dot{\theta}_m^2 + \frac{1}{2} J_\ell \dot{\theta}_\ell^2 = \frac{1}{2} J_m (G \dot{\theta}_\ell)^2 + \frac{1}{2} J_\ell \dot{\theta}_\ell^2 = \frac{1}{2}\underbrace{\left(J_\ell + G^2 J_m\right)}_{J_{\text{eff},\ell}} \dot{\theta}_\ell^2$$

이를 토크 균형(라그랑주 방정식 $\frac{d}{dt}\frac{\partial K}{\partial \dot{\theta}_\ell} = \tau_\ell$)으로 미분하면 출력축 기준 유효 관성 모멘트를 얻는다.

$$J_{\text{eff},\ell} = J_\ell + G^2 J_m$$

- **차원 확인**: $G$는 무차원이고 $J_m, J_\ell$은 $\text{kg}\cdot\text{m}^2$이므로 $J_{\text{eff},\ell}$의 단위는 $\text{kg}\cdot\text{m}^2$로 일치한다.
- **극한 검증 ($G = 1$ vs $G = 100$)**:
  - 직접 구동(Direct Drive, $G=1$): $J_{\text{eff},\ell} = J_\ell + J_m$. 링크 관성과 다관절 원심력/코리올리 결합이 그대로 드러나지만, 외부 힘에 부드럽게 밀리는 **역구동성(Backdrivability)**이 극대화된다.
  - 고감속 산업용 매니퓰레이터 ($G = 100$): 모터 회전자 관성 $J_m$이 **$G^2 = 10{,}000$배**로 증폭되어 출력축에 반사된다! 그 결과 $G^2 J_m \gg J_\ell$이 되어 링크 자세 변화에 따른 비선형 관성 변화를 덮어버리고 각 관절이 거의 독립된 1자유도 선형 시스템처럼 거동한다(독립 PID 제어가 잘 작동하는 이유). 반면 외부 충격이 가해질 때 링크가 감속기를 거꾸로 돌리기 매우 어려워(비역구동, Non-backdrivable) 충격 파손 위험이 커진다.

#### (3) 백래시(Backlash)와 브레이크(Brakes)
- **백래시(Backlash)**: Ch. 1 정의에 따르면 **입력축의 움직임 없이 출력축에서 허용되는 회전(또는 변위) 유격량**이다. 폭 $2\delta_b$의 데드존(Deadzone)이 존재하면 입력 방향이 반전될 때마다 토크 전달이 잠시 끊겨 위치 오차와 제어 진동을 유발한다. 따라서 정밀 로봇 감속기는 무미끄럼(Zero Slippage) 및 극저 백래시(하모닉 드라이브, 프리로드 케이블 드라이브 등)를 핵심 설계 지표로 삼는다.
- **브레이크(Brakes)**: 비상 정지 시 로봇을 신속히 제동하거나, 정지 자세 유지 중 중력 보상용 모터 전류(발열·전력 소모)를 차단하기 위해 관절에 장착된다.

---

### 4.3 로봇 센서 체계 (Proprioceptive vs Exteroceptive)

피드백 제어와 상태추정의 눈과 귀 역할을 하는 센서는 측정 대상에 따라 두 범주로 구분된다.

| 분류 | 센서 종류 | 측정 물리량 | 공학적 특징 및 주의점 |
| :--- | :--- | :--- | :--- |
| **고유 수용 센서** (Proprioceptive: 로봇 내부 상태) | **엔코더 (Encoder)**, 포텐셔미터 (Potentiometer), **리졸버 (Resolver)** | 회전/직동 관절 변위 $\theta, d$ | 광학/자기 엔코더는 디지털 펄스 출력(증분형 vs 절대형); 리졸버는 고온·진동 환경에 강인 |
| | **타코미터 (Tachometer)** | 관절 각속도 $\dot{\theta}$ | 엔코더 수치 미분 $\hat{\dot{\theta}}_k = \frac{\theta_k - \theta_{k-1}}{\Delta t}$은 샘플링 주기 $\Delta t$가 작을수록 양자화 잡음이 $\frac{\Delta\theta_{\text{res}}}{\Delta t}$로 증폭되므로 필터링이나 속도 센서 병용 필요 |
| | **힘–토크 센서 (Force–Torque Sensor)** | 관절 토크 $\tau$ 또는 말단 6축 렌치 $\mathcal{F} = (m, f)$ | 스트레인 게이지(Strain Gauge) 기반. 힘 제어, 임피던스 제어, 접촉 감지의 핵심 |
| **외수용 센서** (Exteroceptive: 외부 환경·자기 위치) | **비전 카메라 (Vision Camera)** | 2D 영상 (RGB) | 풍부한 의미 정보 제공, 단 단안 카메라는 절대 깊이(Scale) 모호성 존재 |
| | **RGB-D 카메라** | 픽셀별 컬러(RGB) + 깊이(Depth) | 근거리 3D 조작·물체 인식에 강점, 직사광선·투명/반사 물체에 취약 |
| | **레이저 거리 측정기 (Laser Range Finder / LiDAR)** | 정밀 2D/3D 거리 포인트 클라우드 | 장거리·고정밀 환경 지도 작성(SLAM) 및 장애물 회피에 핵심 |
| | **음향 / 초음파 센서 (Acoustic Sensor)** | 음파 비행시간(ToF) 거리 | 저비용·투명체 감지 가능, 각도 분해능 낮고 다중 반사 오차 존재 |

---

### 4.4 *Modern Robotics* 전체 학습 로드맵 (Ch. 2 ~ Ch. 13)

Lynch & Park은 고전 로보틱스의 좌표계 종속적 접근(D–H 파라미터, 오일러 각) 대신 **스크류 이론(Screw Theory)과 행렬 지수(Matrix Exponential)**라는 현대 기하학적 언어 하나로 전 권을 일관되게 관통한다.

| 파트 | 챕터 | 핵심 수학 도구 및 문제 정의 | 핵심 산출물 / 알고리즘 |
| :--- | :--- | :--- | :--- |
| **기하 및 기구학** | **Ch. 2** Configuration Space | 강체 DoF, Grübler 공식, 위상, Explicit vs Implicit, Holonomic vs Nonholonomic | C-space 차원/위상 판별, Pfaffian 구속 $A(q)\dot{q}=0$ |
| | **Ch. 3** Rigid-Body Motions | 리 군 $SO(3), SE(3)$, 리 대수 $\mathfrak{so}(3), \mathfrak{se}(3)$, Rodrigues, Adjoint | 행렬 지수 $e^{[\mathcal{S}]\theta}$, Twist $\mathcal{V}$, Wrench $\mathcal{F}$ |
| | **Ch. 4** Forward Kinematics | 개방 연쇄 순기구학 (링크별 중간 좌표계 불필요!) | **지수곱 공식 (PoE)**: $T(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_n]\theta_n} M$ |
| | **Ch. 5** Velocity Kinematics & Statics | 공간/물체 자코비안 $J_s(\theta), J_b(\theta)$, 가상 일의 원리 | $\mathcal{V} = J(\theta)\dot{\theta}$, $\tau = J^\top(\theta)\mathcal{F}$, 특이점·조작성 타원체 |
| | **Ch. 6** Inverse Kinematics | 해석적 6R 해 + 수치적 Newton–Raphson 반복법 | 자코비안 의사역행렬 $J^\dagger$ 기반 수치 IK, 잉여 자유도 처리 |
| | **Ch. 7** Closed-Chain Kinematics | 능동/수동 관절 분리, 루프 구속 자코비안 | 5절 링크·Stewart–Gough FK/IK, 폐쇄 연쇄 특이점 분류 |
| **동역학** | **Ch. 8** Dynamics of Open Chains | Euler–Lagrange 방정식 vs 재귀 Newton–Euler | $M(\theta)\ddot{\theta} + c(\theta,\dot{\theta}) + g(\theta) = \tau$, $O(n)$ **RNEA** |
| **계획 및 제어** | **Ch. 9** Trajectory Generation | 경로(기하) + 시간 스케일링(시간) 분리 | 직선/다항식/스플라인 보간, 동역학·토크 제약 하 **시간 최적 궤적** |
| | **Ch. 10** Motion Planning | $\mathcal{C}_{\text{free}}$ 내 충돌 회피 경로 탐색 | 격자 탐색(A*), 샘플링 기반(**PRM**, **RRT**), 가상 퍼텐셜 장 |
| | **Ch. 11** Robot Control | 모델 기반 + 피드백 결합, 기계적 쌍대성 제약 | PID, Computed Torque, 힘 제어, **하이브리드 위치–힘 제어**, 임피던스 제어 |
| **조작 및 이동** | **Ch. 12** Grasping & Manipulation | 접촉 구속, 쿨롱 마찰 원뿔(Friction Cone) | Form Closure / Force Closure 파지, 밀기·동적 운반·안정성 해석 |
| | **Ch. 13** Wheeled Mobile Robots | 옴니/메카넘 바퀴 vs 논홀로노믹 차동/조향 바퀴 | 오도메트리(Odometry), 논홀로노믹 계획, 이동 매니퓰레이터 통합 자코비안 |

> **Ch. 11 미리보기 — 역학의 근본 제약 (Motion–Force Duality)**:
> 로봇은 **동일한 방향(축)에서 위치(운동)와 힘을 동시에 독립적으로 제어할 수 없다.** 로봇이 특정 방향의 변위를 강제하면 반력은 환경의 강성이 결정하고, 반대로 로봇이 힘을 강제하면 변위는 환경의 운동 방정식이 결정한다. 칠판에 분필로 글씨를 쓸 때 법선 방향(수직)은 힘 제어, 접선 방향(칠판 평면)은 위치 제어로 직교 분리하는 **하이브리드 위치–힘 제어(Hybrid Motion–Force Control)**가 필요한 물리적 이유이다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 반사 관성 $J_{\text{eff},\ell} = J_\ell + G^2 J_m$의 양면성: 왜 산업용 로봇 팔은 $G \approx 100$을 쓰는데, 4족 보행 로봇(MIT Cheetah, ANYmal 등)은 $G \approx 6\text{–}10$의 저감속(QDD)을 택하는가?**
> - *생각해볼 점*: 지면 착지 순간 발끝이 받는 충격 속도 변화 $\Delta \dot{\theta}_\ell$이 발생했을 때, 관절이 흡수해야 할 충격 에너지는 $J_{\text{eff},\ell}$에 어떻게 비례하는가? 반대로 정밀 반복 위치 제어에서는 $G^2 J_m \gg J_\ell$이 왜 유리한가?
> - *핵심 힌트 및 해설*: 착지 충격으로 링크가 급정지할 때 감속기 치면에 걸리는 충격 토크는 반사 관성 $J_{\text{eff},\ell} = J_\ell + G^2 J_m$에 비례한다. $G=100$이면 모터 회전자 관성이 $10{,}000$배 커져 기어가 사실상 "벽"처럼 굳어 버리고(비역구동) 착지 충격에 기어 이빨이 파손된다. 반면 $G=6\text{–}9$ 수준의 준직접구동(Quasi-Direct Drive, QDD)은 $G^2 \approx 36\text{–}81$로 반사 관성이 작아 외부 충격을 모터 전류·역기전력으로 부드럽게 흡수하고, 별도 토크 센서 없이 모터 전류만으로 지면 반력을 추정할 수 있다. 반대로 고속·고정밀 용접·조립 산업용 팔은 충돌이 없는 정형 환경이므로 큰 $G$를 통해 높은 토크 밀도와 관절 동역학 디커플링(Decoupling)을 취한다.

> **고민 2. 개방 연쇄(6R 팔)는 FK가 쉽고 IK가 어려운 반면, 폐쇄 연쇄(Stewart–Gough 플랫폼)는 왜 정반대로 IK가 쉽고 FK가 극도로 어려운가?**
> - *생각해볼 점*: Stewart–Gough 플랫폼의 상판 위치·자세 $T \in SE(3)$가 주어졌을 때 6개 다리(직동 관절)의 길이 $\ell_1, \dots, \ell_6$를 구하는 식을 떠올려 보라. 반대로 $\ell_1, \dots, \ell_6$가 주어졌을 때 상판 $T$를 구하려면 어떤 방정식을 풀어야 하는가?
> - *핵심 힌트 및 해설*: **IK**는 상판 자세 $T$가 주어지면 상판의 6개 구면 관절 좌표 $b_i(T) = R b_i^{\text{top}} + p$가 즉시 계산되고, 고정 바닥의 관절 $a_i$와의 유클리드 거리 $\ell_i = \Vert b_i(T) - a_i \Vert$만 취하면 되므로 **단순 대수식으로 유일하게** 풀린다! 반면 **FK**는 6개의 비선형 이차 거리 방정식 $\Vert R b_i^{\text{top}} + p - a_i \Vert^2 = \ell_i^2$ ($i=1,\dots,6$)과 $R \in SO(3)$ 구속을 연립해야 하며, 일반 Stewart–Gough 플랫폼은 복소 영역까지 최대 **40개의 서로 다른 FK 해**를 가질 수 있음이 대수기하학적으로 증명되어 있다.

> **고민 3. 감속기 출력축에 백래시(Backlash) $2\delta_b$가 존재할 때, 모터 측에만 엔코더를 달고 고이득(High-Gain) 위치 제어를 하면 어떤 현상이 벌어지는가?**
> - *생각해볼 점*: 링크가 목표 위치 $\theta_d$에 도달하려 할 때 관성 때문에 유격 $\delta_b$ 내부로 튕겨 들어갔다가 반대편 기어 벽에 부딪히는 과정을 상상해보라. 모터 엔코더는 이 순간 링크의 실제 움직임을 알 수 있는가?
> - *핵심 힌트 및 해설*: 모터 측 엔코더는 모터축 $\theta_m$만 보므로 링크가 백래시 틈 안에서 자유롭게 흔들리는 동안 위치 오차를 감지하지 못한다(관측 불능 구간). 반대로 링크 측에만 엔코더를 달아 고이득 피드백을 걸면, 데드존을 통과하는 동안 모터가 가속된 뒤 기어 벽에 충돌하며 에너지를 주입해 지속적인 진동인 **리미트 사이클(Limit Cycle)**이 발생한다. 실무에서는 (i) 제로-백래시 감속기(하모닉 드라이브 등) 채택, (ii) 모터+링크 **듀얼 엔코더(Dual-Encoder)** 기반 상태 피드백, 또는 (iii) SEA(직렬 탄성 구동기)처럼 의도적 탄성과 토크 제어로 이를 해결한다.

> **고민 4. 왜 고전적인 Denavit–Hartenberg(D–H) 방식 대신 Modern Robotics는 지수곱(PoE) 공식을 주력 표현으로 채택했는가?**
> - *생각해볼 점*: Ch. 1의 Ch. 4 미리보기에서 저자들이 강조한 PoE의 실용적 장점은 무엇이며, 링크마다 특수한 규칙으로 좌표계를 붙여야 하는 D–H 방식의 불편함은 어디서 오는가?
> - *핵심 힌트 및 해설*: D–H 파라미터는 관절당 4개의 최소 파라미터만 쓰는 장점이 있지만, 모든 중간 링크마다 엄격한 기하학적 규칙(공통 수선 찾기 등)에 따라 좌표계를 일일이 부착해야 하며, 인접한 두 축이 거의 평행할 때 공통 수선 위치가 무한대로 날아가는 수치적 불연속성이 발생한다. 반면 PoE 공식 $T(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_n]\theta_n} M$은 오직 **임의의 고정 베이스 좌표계 `{s}`와 말단 좌표계 `{b}` 두 개만** 정의하면 되고, 각 관절의 스크류 축 $\mathcal{S}_i$가 직관적인 기하학적 의미를 그대로 유지하며 Ch. 5 자코비안과 Ch. 8 동역학으로 매끄럽게 확장된다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **후속 챕터 연결**:
  - **[Ch. 2 형상 공간](file:///home/robot/projects/edu_ws/notes/books/modern_robotics/ch02_configuration_space.md)**: 본 장에서 직관적으로 소개한 개방/폐쇄 연쇄와 관절 개념을 자유도(Grübler 공식), C-space 위상, 구속 방정식으로 수학화한다.
  - **[Ch. 3 강체 운동](file:///home/robot/projects/edu_ws/notes/books/modern_robotics/ch03_rigid_body_motions.md)**: 본 장에서 예고한 행렬 지수, Twist, Wrench의 리 군/리 대수 수학적 체계를 완전히 구축한다.
- **최신 로보틱스 연구 및 논문과의 접점**:
  - **보행 로봇 액추에이터·학습 제어 ([Hwangbo et al., 2019](file:///home/robot/projects/edu_ws/notes/papers/hwangbo_2019_legged_rl.md))**: 실제 ANYmal 4족 로봇의 **SEA(직렬 탄성 구동기)** 내부에는 본 장에서 지적한 마찰·히스테리시스·감속기 지연 등 강체 모델이 포착하지 못하는 비선형성이 강하게 존재하며, 이를 신경망 기반 액추에이터 네트워크(Actuator Net)로 학습해 Sim-to-Real 격차를 해소한 대표 사례이다.
  - **로봇 기술 표준 (URDF) 및 물리 시뮬레이터 (MuJoCo, Isaac Gym)**: 본 장의 강체 링크 + 관절 트리(개방 연쇄) + 감속비/반사관성(`armature` 파라미터) 모델링은 현대 모든 물리 시뮬레이터와 URDF/MJCF 모델의 기본 스키마를 이룬다.

## 7. 핵심 정리 체크리스트
- [ ] 개방 연쇄(Open-Chain)와 폐쇄 연쇄(Closed-Chain) 메커니즘의 구조·구동 관절 비율·FK/IK 난이도·강성 차이를 설명할 수 있다.
- [ ] 감속비 $G$에 따른 속도($\dot{\theta}_\ell = \dot{\theta}_m/G$), 토크($\tau_\ell = \eta G \tau_m$), 반사 관성($J_{\text{eff},\ell} = J_\ell + G^2 J_m$) 공식을 에너지/일률 보존으로부터 직접 유도할 수 있다.
- [ ] 백래시(Backlash)의 정의와 고감속 vs 저감속(역구동성)의 트레이드오프를 물리적으로 설명할 수 있다.
- [ ] 고유수용 센서(Encoder, Resolver, F/T)와 외수용 센서(Vision, RGB-D, LiDAR)의 역할과 측정 한계를 구분할 수 있다.
- [ ] *Modern Robotics* Ch. 2~13이 기하/기구학 → 동역학 → 계획/제어 → 조작/모바일로 어떻게 계층적으로 연결되는지 큰 그림을 그릴 수 있다.
