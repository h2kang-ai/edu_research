---
id: "book-modern-robotics-ch13"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 13"
title: "Ch. 13 바퀴형 모바일 로봇 (Wheeled Mobile Robots: 비홀로노믹 구속 · 제어가능성 · 오도메트리 · 모바일 매니퓰레이션)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-nonlinear", "planning"]
platform: ["mobile", "manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "navigation", "manipulation"]
keywords: ["Omnidirectional Robot", "Mecanum Wheel", "Nonholonomic Constraint", "Pfaffian Constraint", "Differential-Drive", "Ackermann Steering", "Lie Bracket", "Chow Theorem", "STLC", "Brockett Theorem", "Dubins Car", "Reeds-Shepp Car", "Odometry", "Mobile Manipulation"]
summary: "전방향 바퀴(옴니·메카넘) 기구학 H(0)와 허용 트위스트 다면체, 비홀로노믹(유니사이클·차동구동·애커만) 표준 모델, 리 괄호(Lie Bracket)·Chow 정리에 의한 비선형 제어가능성(STLC) 증명, Brockett 정리, Dubins/Reeds-Shepp 최단경로, 비선형 궤적추종 제어, SE(2) 지수사상 오도메트리, 모바일 매니퓰레이터 전신 자코비안을 수식 중심으로 심층 전개"
relations:
  - target: "book-modern-robotics-ch02"
    type: "builds_on"
    label: "Pfaffian 비홀로노믹 구속"
  - target: "book-modern-robotics-ch11"
    type: "builds_on"
    label: "모바일 피드백 제어"
---

## 1. 챕터 핵심 요약
> Ch. 13은 평면 위를 미끄러짐 없이 구르는 **바퀴형 모바일 로봇(Wheeled Mobile Robots)**의 기구학·비선형 제어가능성·최적 계획·피드백 제어·오도메트리·모바일 매니퓰레이션을 하나의 기하학적 체계로 통합한다. 수동 롤러로 횡방향 미끄럼을 허용해 3자유도 완전 이동이 가능한 **전방향 로봇(Omniwheel / Mecanum)**과 달리, 일반 바퀴를 쓰는 **비홀로노믹(Nonholonomic) 로봇**은 파피안 속도 구속($\dot{x}\sin\phi - \dot{y}\cos\phi = 0$) 때문에 즉시 옆으로 움직일 수 없다. 본 챕터는 **리 괄호(Lie Bracket)**와 **Chow 정리**로 평행주차 기동이 왜 $n$차원 전체 도달 가능성(**STLC**)을 만드는지 엄밀히 증명하고, 그럼에도 연속 시불변 피드백으로 한 점을 안정화할 수 없다는 **Brockett 정리**의 역설을 해명하며, **Dubins / Reeds–Shepp 최적 경로**, **$SE(2)$ 지수사상 오도메트리**, 그리고 이동 베이스와 로봇 팔을 결합한 **전신 자코비안 $J_e(\theta) = [J_{\text{base}}(\theta), J_{\text{arm}}(\theta)]$**까지 완성한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 13 바퀴형 모바일 로봇 기구학, 제어가능성, 계획·제어·오도메트리 통합 구조도">
    <defs>
      <marker id="arr13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Top Branch 1: Omnidirectional -->
    <rect x="18" y="16" width="398" height="104" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="217" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#065f46">전방향 바퀴 로봇 (Omniwheel / Mecanum)</text>
    <text x="217" y="59" text-anchor="middle" font-size="11.2" fill="#047857">속도 구속 없음 · u = H(0)V_b, rank(H(0)) = 3 (m ≥ 3)</text>
    <text x="217" y="79" text-anchor="middle" font-size="10.8" fill="#334155">허용 트위스트 집합: 2m면 볼록 다면체 V</text>
    <text x="217" y="99" text-anchor="middle" font-size="10.8" fill="#334155">계획·제어: 선형 가제어 → 단순 FF + PI (Ch. 9–11 직결)</text>

    <!-- Top Branch 2: Nonholonomic -->
    <rect x="444" y="16" width="398" height="104" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="643" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">비홀로노믹 로봇 (Unicycle · Diff-Drive · Car)</text>
    <text x="643" y="59" text-anchor="middle" font-size="11.2" fill="#1e40af">Pfaffian 구속: ẋ sinφ − ẏ cosφ = 0 · q̇ = g₁(q)v + g₂(q)ω</text>
    <text x="643" y="79" text-anchor="middle" font-size="10.8" fill="#334155">Lie Bracket [g₁,g₂] = 횡방향 → rank = 3 (Chow: STLC)</text>
    <text x="643" y="99" text-anchor="middle" font-size="10.8" fill="#dc2626">Brockett 정리: 연속 시불변 점 안정화 불가 → 궤적 추종 필요</text>

    <!-- Arrows down -->
    <line x1="217" y1="120" x2="217" y2="152" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>
    <line x1="560" y1="120" x2="560" y2="152" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>
    <line x1="740" y1="120" x2="740" y2="152" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>

    <!-- Middle Row: 3 Operational Modules -->
    <rect x="18" y="156" width="262" height="82" rx="9" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="149" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">오도메트리 (Odometry)</text>
    <text x="149" y="198" text-anchor="middle" font-size="10.8" fill="#c2410c">V_b = F Δθ,  T_bb' = exp([V_b6])</text>
    <text x="149" y="218" text-anchor="middle" font-size="10.5" fill="#334155">SE(2) 원호 적분 Δq_b → q_{k+1} = q_k + Δq</text>

    <rect x="298" y="156" width="268" height="82" rx="9" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="432" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#5b21b6">최적 모션 계획 (Canonical Paths)</text>
    <text x="432" y="198" text-anchor="middle" font-size="10.8" fill="#6d28d9">Dubins(6종) · Reeds–Shepp(48종)</text>
    <text x="432" y="218" text-anchor="middle" font-size="10.5" fill="#334155">Diff-Drive 최단시간(40종) · 재귀 분할</text>

    <rect x="584" y="156" width="258" height="82" rx="9" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
    <text x="713" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#991b1b">비선형 궤적 추종 제어</text>
    <text x="713" y="198" text-anchor="middle" font-size="10.8" fill="#b91c1c">오차 q_e (기준 프레임 {d})</text>
    <text x="713" y="218" text-anchor="middle" font-size="10.5" fill="#334155">FF(v_d, ω_d) + 비선형 FB (|v_d|≠0)</text>

    <!-- Arrows to bottom Mobile Manipulation -->
    <line x1="149" y1="238" x2="149" y2="262" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>
    <line x1="432" y1="238" x2="432" y2="262" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>
    <line x1="713" y1="238" x2="713" y2="262" stroke="#334155" stroke-width="1.6" marker-end="url(#arr13)"/>

    <!-- Bottom Unified Box: Mobile Manipulation -->
    <rect x="18" y="266" width="824" height="50" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/>
    <text x="430" y="287" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">모바일 매니퓰레이션 통합 전신 제어 (Mobile Manipulation)</text>
    <text x="430" y="305" text-anchor="middle" font-size="11" fill="#334155">X = T_sb(q) T_b0 T_0e(θ)   ⇒   V_e = J_e(θ)[u; θ̇] = [ [Ad_{T_0e⁻¹ T_b0⁻¹}] F_6 ,  J_arm(θ) ] [u; θ̇]   ⇒   [u; θ̇] = J_e†(θ) V_cmd</text>
  </svg>
  <p class="diagram-caption">그림 1. 전방향 vs 비홀로노믹 바퀴 로봇의 기구학·제어가능성(Lie Bracket/Brockett)·오도메트리·최적 계획·궤적 제어 및 모바일 매니퓰레이션 전신 통합</p>
</div>

## 3. 개념적 동기 및 물리적 직관
바퀴형 모바일 로봇의 차체(Chassis) 형상은 평면 강체군 $T_{sb} \in SE(2)$로 기술되며, Lynch & Park은 형상 좌표를 $q = (\phi, x, y)^\top$로 표기한다. 차체 좌표계 $\{b\}$에서의 평면 물체 트위스트 $\mathcal{V}_b = (\omega_{bz}, v_{bx}, v_{by})^\top$와 좌표 속도 $\dot{q} = (\dot\phi, \dot{x}, \dot{y})^\top$ 사이의 정확한 변환 관계는 다음과 같다(Eq. 13.1–13.2).

$$\mathcal{V}_b = \begin{bmatrix} \omega_{bz} \\ v_{bx} \\ v_{by} \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\phi & \sin\phi \\ 0 & -\sin\phi & \cos\phi \end{bmatrix} \begin{bmatrix} \dot\phi \\ \dot{x} \\ \dot{y} \end{bmatrix}, \qquad \dot{q} = \begin{bmatrix} \dot\phi \\ \dot{x} \\ \dot{y} \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\phi & -\sin\phi \\ 0 & \sin\phi & \cos\phi \end{bmatrix} \begin{bmatrix} \omega_{bz} \\ v_{bx} \\ v_{by} \end{bmatrix}$$

Ch. 13은 **"속도 공간의 차원이 2인데, 왜 형상 공간의 도달 가능 차원은 3인가? 그리고 제어가능함에도 왜 선형/연속 피드백으로 주차를 못 하는가?"**라는 비선형 기하 제어(Nonlinear Geometric Control)의 가장 심오한 질문에 명확한 대수적 해답을 제공한다.

| 기호 | 차원 | 의미 및 비고 |
| :--- | :---: | :--- |
| $q = (\phi, x, y)^\top$ | $\mathbb{R}^3$ ($SE(2)$) | 공간 프레임 $\{s\}$ 기준 차체 방위각 $\phi$ 및 기준점 위치 $(x, y)$ |
| $\mathcal{V}_b = (\omega_{bz}, v_{bx}, v_{by})^\top$ | $\mathbb{R}^3$ | 차체 프레임 $\{b\}$ 기준 평면 물체 트위스트 |
| $(\beta_i, x_i, y_i), r_i, \gamma_i$ | 스칼라 | $i$번째 바퀴의 $\{b\}$ 내 구동각·위치, 반지름, 수동 롤러 자유 미끄럼 각도 |
| $H(\phi), H(0)$ | $\mathbb{R}^{m\times 3}$ | 차체 속도 $\dot{q}$ 또는 $\mathcal{V}_b$를 $m$개 바퀴 각속도 $u$로 사상하는 행렬 |
| $F = H^\dagger(0)$ | $\mathbb{R}^{3\times m}$ | 바퀴 각속도 $u$ (또는 $\Delta\theta$)를 차체 트위스트 $\mathcal{V}_b$로 사상하는 오도메트리 행렬 |
| $g_i(q), [g_i, g_j](q)$ | $\mathbb{R}^n$ | 제어 벡터장(Control Vector Field) 및 두 벡터장의 리 괄호(Lie Bracket) |
| $\ell, \psi, d$ | $\mathbb{R}_+$ | 애커만 휠베이스 $\ell$, 전륜 조향각 $\psi$, 차동구동 바퀴 반간격 $d$ (전체 폭 $2d$) |
| $J_e(\theta) = [J_{\text{base}}, J_{\text{arm}}]$ | $\mathbb{R}^{6\times(m+n)}$ | 모바일 매니퓰레이터의 통합 말단 물체 자코비안 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 전방향 바퀴 로봇 (Omnidirectional Wheeled Robots: Omniwheel & Mecanum)

#### 단계별 유도: 단일 바퀴 구름 조건에서 전체 기구학 행렬 $u = H(0)\mathcal{V}_b$까지 (Eq. 13.3–13.8)
바퀴 중심에 고정된 바퀴 프레임 $\{\hat{x}_w, \hat{y}_w\}$에서 $\hat{x}_w$를 전진 구동 방향이라 하자. 바퀴 외주의 수동 롤러가 $\hat{y}_w$ 축으로부터 각도 $\gamma$만큼 기울어진 방향 $(-\sin\gamma, \cos\gamma)^\top$으로 자유 미끄럼($v_{\text{slide}}$)을 허용한다(옴니휠 $\gamma = 0^\circ$, 메카넘휠 $\gamma = \pm 45^\circ$).

1. **바퀴 중심 속도 분해 (Eq. 13.3)**: 구동 방향($\hat{x}_w$)으로는 미끄러짐 없이 구르므로($v_{\text{drive}} = r u$), 바퀴 중심의 선속도 $v = (v_x, v_y)^\top$는 구동 성분과 자유 미끄럼 성분의 합이다.

$$\begin{bmatrix} v_x \\ v_y \end{bmatrix} = v_{\text{drive}} \begin{bmatrix} 1 \\ 0 \end{bmatrix} + v_{\text{slide}} \begin{bmatrix} -\sin\gamma \\ \cos\gamma \end{bmatrix}$$

2. **구동 각속도 $u$ 해 구하기 (Eq. 13.4)**: 두 번째 식에서 $v_{\text{slide}} = v_y / \cos\gamma$를 구해 첫 번째 식에 대입한다.

$$v_{\text{drive}} = v_x + v_y\tan\gamma \implies u = \frac{v_{\text{drive}}}{r} = \frac{1}{r}\left(v_x + v_y\tan\gamma\right) = \begin{bmatrix} \dfrac{1}{r} & \dfrac{\tan\gamma}{r} \end{bmatrix} \begin{bmatrix} v_x \\ v_y \end{bmatrix}$$

3. **차체 속도 $\dot{q}$에서 $i$번째 바퀴 각속도 $u_i$로의 4단계 연쇄 변환 (Eq. 13.5)**:
   차체 프레임 $\{b\}$ 내 위치 $(x_i, y_i)$, 구동 방향 각도 $\beta_i$, 반지름 $r_i$, 롤러각 $\gamma_i$인 바퀴 $i$에 대해 오른쪽에서 왼쪽으로 4개의 선형 변환을 곱한다: (① $\dot{q} \to \mathcal{V}_b$) → (② 강체 속도 공식으로 $\{b\}$ 내 바퀴 중심 선속도 $(v_{bx} - y_i\omega_{bz},\; v_{by} + x_i\omega_{bz})$) → (③ 바퀴 프레임으로 $-\beta_i$ 회전) → (④ 식 (13.4) 적용).

$$u_i = h_i(\phi)\dot{q} = \begin{bmatrix} \dfrac{1}{r_i} & \dfrac{\tan\gamma_i}{r_i} \end{bmatrix} \begin{bmatrix} \cos\beta_i & \sin\beta_i \\ -\sin\beta_i & \cos\beta_i \end{bmatrix} \begin{bmatrix} -y_i & 1 & 0 \\ x_i & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\phi & \sin\phi \\ 0 & -\sin\phi & \cos\phi \end{bmatrix} \begin{bmatrix} \dot\phi \\ \dot{x} \\ \dot{y} \end{bmatrix}$$

삼각함수 덧셈정리로 정리하면 닫힌 행벡터 $h_i(\phi)$를 얻는다(Eq. 13.6).

$$h_i(\phi) = \frac{1}{r_i\cos\gamma_i} \begin{bmatrix} x_i\sin(\beta_i + \gamma_i) - y_i\cos(\beta_i + \gamma_i) & \cos(\beta_i + \gamma_i + \phi) & \sin(\beta_i + \gamma_i + \phi) \end{bmatrix}$$

4. **전체 행렬 및 $\phi$-독립 물체 트위스트 형태 (Eq. 13.7–13.8)**: $m \ge 3$개 바퀴를 수직 적층하면 $u = H(\phi)\dot{q}$, 그리고 물체 트위스트 $\mathcal{V}_b$ 기준으로는 **방위각 $\phi$에 무관한 상수 행렬**이 된다.

$$u = H(0)\mathcal{V}_b = \begin{bmatrix} h_1(0) \\ \vdots \\ h_m(0) \end{bmatrix} \begin{bmatrix} \omega_{bz} \\ v_{bx} \\ v_{by} \end{bmatrix}$$

- **3자유도 완전 이동 조건 ($\mathrm{rank}(H(0)) = 3$)**: 임의의 평면 트위스트 $\mathcal{V}_b \in \mathbb{R}^3$를 구현하려면 최소 $m \ge 3$개 바퀴가 필요하며, 모든 바퀴의 자유 미끄럼 방향이 평행하거나 특이하게 배치되지 않아 $\mathrm{rank}(H(0)) = 3$이어야 한다.
- **대표 플랫폼 2종의 정확한 $H(0)$ 행렬 (Eq. 13.9–13.10)**:
  - **3-옴니휠 삼각 배치** (중심 거리 $d$, $\beta = 0, -2\pi/3, 2\pi/3$, $\gamma_i = 0$):

$$u = \frac{1}{r}\begin{bmatrix} -d & 1 & 0 \\ -d & -1/2 & -\sin(\pi/3) \\ -d & -1/2 & \sin(\pi/3) \end{bmatrix}\mathcal{V}_b$$

  - **4-메카넘휠 직사각 배치 (KUKA youBot)** (전후 반거리 $\ell$, 좌우 반폭 $w$, $\beta_i = 0$, $\gamma = (-\pi/4, \pi/4, -\pi/4, \pi/4)$):

$$u = \frac{1}{r}\begin{bmatrix} -\ell - w & 1 & -1 \\ \ell + w & 1 & 1 \\ \ell + w & 1 & -1 \\ -\ell - w & 1 & 1 \end{bmatrix}\mathcal{V}_b$$

  - **과구동($m=4 > 3$)과 바퀴 슬립**: 4-메카넘휠은 $H(0) \in \mathbb{R}^{4\times 3}$이므로 $\mathcal{V}_b$는 3차원인데 입력 $u$는 4차원이다. 만약 $u$가 $\mathrm{col}(H(0))$ 밖에 놓이면(즉 $u_1 - u_2 + u_3 - u_4 \ne 0$) 기구학적 모순이 생겨 **바퀴들이 서로 싸우며 반드시 미끄러짐(Skidding)**이 발생한다!
- **허용 물체 트위스트 다면체**: 각 바퀴 속도 한계 $\vert u_i \vert \le u_{i,\max} \iff -u_{i,\max} \le h_i(0)\mathcal{V}_b \le u_{i,\max}$는 3차원 트위스트 공간에 평행한 두 평면 쌍을 만든다. $m$개 바퀴의 교집합은 원점 대칭인 **$2m$면 볼록 다면체 $\mathcal{V}$**가 된다(3-옴니휠: 6면체, 4-메카넘휠: 8면체).

---

### 4.2 비홀로노믹 바퀴 로봇: 파피안 구속과 표준 기구학 모델

일반 바퀴는 바퀴 면에 수직인 횡방향으로 미끄러지지 않는다($v_{by} = 0$). Eq. (13.1)의 세 번째 행을 $0$으로 놓으면 **단일 파피안 속도 구속(Pfaffian Constraint)**이 즉시 도출된다.

$$v_{by} = -\dot{x}\sin\phi + \dot{y}\cos\phi = 0 \iff A(q)\dot{q} = \begin{bmatrix} 0 & \sin\phi & -\cos\phi \end{bmatrix}\begin{bmatrix} \dot\phi \\ \dot{x} \\ \dot{y} \end{bmatrix} = 0$$

*(참고: 상태 순서를 $(x, y, \phi)^\top$로 쓸 경우 $A(q) = [-\sin\phi,\; \cos\phi,\; 0]$과 완전히 동일하다.)*

#### 표준 비홀로노믹 기구학 모델 $\dot{q} = G(q)u$ (Eq. 13.18)와 3대 플랫폼 변환
$\dot{x} = v\cos\phi,\; \dot{y} = v\sin\phi,\; \dot\phi = \omega$로 두면, 유니사이클·차동구동·자동차형 로봇의 차체 $(q = (\phi, x, y)^\top)$ 동역학은 모두 **드리프트 없는 제어-아핀(Driftless Control-Affine) 표준 모델** 하나로 통합된다.

$$\dot{q} = \begin{bmatrix} \dot\phi \\ \dot{x} \\ \dot{y} \end{bmatrix} = G(q)u = g_1(q)v + g_2(q)\omega = \begin{bmatrix} 0 & 1 \\ \cos\phi & 0 \\ \sin\phi & 0 \end{bmatrix}\begin{bmatrix} v \\ \omega \end{bmatrix}$$

세 플랫폼의 유일한 차이는 **실제 구동기 입력과 $(v, \omega)$의 변환식** 및 **허용 제어 집합 $U \subset \mathbb{R}^2$의 기하학적 모양**(Fig. 13.11)이다.

| 로봇 유형 | 전체 기구학 및 실제 입력 → $(v, \omega)$ 변환 | $(v, \omega)$ 제어 집합 $U$ 형상 |
| :--- | :--- | :--- |
| **유니사이클 (Unicycle)** | 바퀴 회전 $u_1$, 조향 회전 $u_2$: $v = r u_1,\; \omega = u_2$ (역변환: $u_1 = v/r,\; u_2 = \omega$) | 직사각형 (전후진·제자리 회전 독립) |
| **차동구동 (Diff-Drive)** | 좌우 바퀴 $(u_L, u_R)$, 반간격 $d$: $v = \frac{r}{2}(u_L + u_R),\; \omega = \frac{r}{2d}(u_R - u_L)$ (역변환: $u_L = \frac{v - \omega d}{r},\; u_R = \frac{v + \omega d}{r}$) | **마름모(Diamond)** ($\vert v \vert/v_{\max} + \vert \omega \vert/\omega_{\max} \le 1$, 고속 전진 시 최대 회전율 감소) |
| **애커만 자동차 (Ackermann Car)** | 휠베이스 $\ell$, 전륜 조향각 $\psi \in [-\psi_{\max}, \psi_{\max}]$: $\dot\phi = \frac{v}{\ell}\tan\psi$, 즉 $\omega = \frac{v}{\ell}\tan\psi$ (역변환: $\psi = \tan^{-1}(\ell\omega/v)$) | **나비넥타이(Bowtie)** ($\vert\omega\vert \le \vert v \vert / r_{\min}$, $v=0$이면 제자리 회전 불가! 후진 기어 없으면 오른쪽 삼각형) |

#### 차체 오프셋 기준점 $P = (x_r, y_r)$의 피드백 선형화 (Eq. 13.19–13.21)
차체 프레임 $\{b\}$ 위 고정점 $P = (x_r, y_r)$의 세계 좌표는 $(x_P, y_P)^\top = (x, y)^\top + R(\phi)(x_r, y_r)^\top$이다. 이를 시간 미분해 $(v, \omega)$로 풀면

$$\begin{bmatrix} v \\ \omega \end{bmatrix} = \frac{1}{x_r}\begin{bmatrix} x_r\cos\phi - y_r\sin\phi & x_r\sin\phi + y_r\cos\phi \\ -\sin\phi & \cos\phi \end{bmatrix}\begin{bmatrix} \dot{x}_P \\ \dot{y}_P \end{bmatrix}$$

즉 **$x_r \ne 0$**(바퀴 축에서 앞/뒤로 벗어난 점)이기만 하면 비홀로노믹 로봇이라도 점 $P$의 2차원 위치 속도는 완전 가제어(단일 적분기 $\dot{x}_P = \nu_x,\; \dot{y}_P = \nu_y$)가 된다! 반면 $x_r = 0$(바퀴 축 위 점)에서는 자코비안이 특이해져 횡속도를 낼 수 없다.

---

### 4.3 리 괄호(Lie Bracket)와 Chow 정리: 비선형 제어가능성(STLC) 증명

#### 비선형 제어가능성의 3단계 정의 (Def. 13.2–13.3)
초기 형상 $q$의 임의 근방 $W$를 벗어나지 않고 시간 $T > 0$ 이내에 도달 가능한 집합을 $R_W(q, \le T)$라 할 때:
1. **제어가능(Controllable)**: 임의의 $q_{\text{goal}}$로 유한 시간 내 이동 가능.
2. **소시간 국소 접근가능 (STLA, Small-Time Locally Accessible)**: 임의의 $T>0$, 근방 $W$에 대해 $R_W(q, \le T)$가 $n$차원 전체 부피(Full-Dimensional)를 가짐 (예: 후진 없는 전진 전용 자동차 — 앞으로 나아가며 3D 영역을 채우지만 자기 바로 뒤쪽은 못 감).
3. **소시간 국소 제어가능 (STLC, Small-Time Locally Controllable)**: 임의의 $T>0$, 근방 $W$에 대해 $R_W(q, \le T)$가 **$q$를 내부에 포함하는 근방**임 (예: 후진 있는 자동차 — 아무리 좁은 주차 공간이라도 사방 어느 방향으로든 이동 가능!).

#### 4단계 평행주차 기동에서 리 괄호(Lie Bracket)의 단계별 유도 (Eq. 13.26–13.28)
벡터장 $g_i(q)$를 따라 시간 $\epsilon$만큼 흘러간 흐름 사상을 $F_\epsilon^{g_i}(q)$라 하자. $q(0)$에서 출발해 **① $g_1$로 $\epsilon$ → ② $g_2$로 $\epsilon$** 이동한 상태와 **① $g_2$로 $\epsilon$ → ② $g_1$로 $\epsilon$** 이동한 상태의 차이(비가환성, Noncommutativity)를 테일러 급수로 $O(\epsilon^3)$까지 전개한다.

1. $g_1$을 따라 $\epsilon$만큼 이동 ($\dot{q} = g_1(q)$, $\ddot{q} = \frac{\partial g_1}{\partial q}\dot{q} = \frac{\partial g_1}{\partial q}g_1(q)$):

$$q(\epsilon) = q(0) + \epsilon g_1(q(0)) + \frac{1}{2}\epsilon^2 \frac{\partial g_1}{\partial q}g_1(q(0)) + O(\epsilon^3)$$

2. 이어서 $q(\epsilon)$에서 $g_2$를 따라 $\epsilon$만큼 이동하며 $g_2(q(\epsilon)) = g_2(q(0)) + \epsilon\frac{\partial g_2}{\partial q}g_1(q(0)) + O(\epsilon^2)$를 대입한다:

$$q(2\epsilon) = F_\epsilon^{g_2}\!\left(F_\epsilon^{g_1}(q(0))\right) = q(0) + \epsilon(g_1 + g_2) + \frac{1}{2}\epsilon^2\left(\frac{\partial g_1}{\partial q}g_1 + \frac{\partial g_2}{\partial q}g_2\right) + \epsilon^2 \frac{\partial g_2}{\partial q}g_1 + O(\epsilon^3)$$

3. 순서를 뒤바꾼 $F_\epsilon^{g_1}(F_\epsilon^{g_2}(q(0)))$에서는 마지막 교차항만 $\epsilon^2\frac{\partial g_1}{\partial q}g_2$로 바뀐다. 두 식을 빼면 1차항과 대칭 2차항이 모두 상쇄되고 정확히 **리 괄호(Lie Bracket)**가 튀어나온다!

$$\Delta q = F_\epsilon^{g_2}\!\left(F_\epsilon^{g_1}(q)\right) - F_\epsilon^{g_1}\!\left(F_\epsilon^{g_2}(q)\right) = \epsilon^2 \left(\frac{\partial g_2}{\partial q}g_1 - \frac{\partial g_1}{\partial q}g_2\right)\!(q) + O(\epsilon^3) = \epsilon^2 [g_1, g_2](q) + O(\epsilon^3)$$

동일하게, **4단계 평행주차 사이클** ($+g_1$으로 $\epsilon$ → $+g_2$로 $\epsilon$ → $-g_1$로 $\epsilon$ → $-g_2$로 $\epsilon$, 즉 전진 → 회전 → 후진 → 역회전)을 수행한 순변위 역시 정확히 $\Delta q = \epsilon^2 [g_1, g_2](q) + O(\epsilon^3)$이다!
- **물리적 직관**: 원래 벡터장 방향 이동은 $O(\epsilon)$ 속도지만, 리 괄호(2차) 방향 평행주차 이동은 **$O(\epsilon^2)$** 속도로 훨씬 느리다.

#### 표준 유니사이클의 리 괄호 직접 계산 및 Chow 정리 적용 (Example 13.5 & 13.8)
표준 모델 $g_1(q) = [0, \cos\phi, \sin\phi]^\top$ (전진), $g_2(q) = [1, 0, 0]^\top$ (제자리 회전)에 대해:

$$[g_1, g_2](q) = \frac{\partial g_2}{\partial q}g_1 - \frac{\partial g_1}{\partial q}g_2 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ \cos\phi \\ \sin\phi \end{bmatrix} - \begin{bmatrix} 0 & 0 & 0 \\ -\sin\phi & 0 & 0 \\ \cos\phi & 0 & 0 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ \sin\phi \\ -\cos\phi \end{bmatrix}$$

*(참고: $(x, y, \phi)^\top$ 좌표계에서 $[g_2, g_1] = -[g_1, g_2]$는 $[-\sin\phi, \cos\phi, 0]^\top$로서 정확히 차체의 **순수 횡방향 평행 이동** 벡터다!)*

세 벡터장의 행렬식을 계산하면 모든 형상 $q$에서 비특이(Full Rank 3)임이 즉시 증명된다:

$$\det\!\begin{bmatrix} g_1(q) & g_2(q) & [g_1, g_2](q) \end{bmatrix} = \det\begin{bmatrix} 0 & 1 & 0 \\ \cos\phi & 0 & \sin\phi \\ \sin\phi & 0 & -\cos\phi \end{bmatrix} = \cos^2\phi + \sin^2\phi = 1 \ne 0 \implies \mathrm{rank} = 3$$

**Chow 정리 (Theorem 13.7 — Lie Algebra Rank Condition, LARC)**:
드리프트 없는 제어-아핀 시스템 $\dot{q} = \sum_{i=1}^m g_i(q)u_i$ ($u \in U \subset \mathbb{R}^m$)에서 모든 차수의 리 괄호가 생성하는 리 대수 $\mathrm{Lie}(G)$가 $\dim(\mathrm{Lie}(G)(q)) = n$을 만족하면:
- $\mathrm{span}(U) = \mathbb{R}^m \implies$ **STLA** (전진 전용 자동차).
- $\mathrm{pos}(U) = \mathbb{R}^m \implies$ **STLC** (유니사이클, 차동구동, 후진 가능 자동차) → 따라서 파피안 구속은 **적분 불가능(Nonholonomic)**이며, 열린 자유 공간의 같은 연결 성분 안이라면 아무리 좁은 주차 공간도 도달 가능하다!

- **흥미로운 확장 사례 (Examples 13.9–13.10)**:
  - **4D 유니사이클 $q = (\phi, x, y, \theta)$**: 3차 괄호 $g_4 = [g_2, [g_1, g_2]] = (0, r\cos\phi, r\sin\phi, 0)$까지 구하면 $\det[g_1, g_2, g_3, g_4] = -r^2 \ne 0$ → **STLC** (바퀴 회전각 $\theta$까지 원하는 값으로 맞출 수 있음!).
  - **5D 차동구동 $q = (\phi, x, y, \theta_L, \theta_R)$**: 아무리 높은 차수 리 괄호를 계산해도 $\dim(\mathrm{Lie}(G)) = 4 < 5$에 멈춘다! 왜냐하면 $\dot\phi = \frac{r}{2d}(\dot\theta_R - \dot\theta_L)$이 **적분 가능한 홀로노믹 구속** $\phi(t) - \phi(0) = \frac{r}{2d}[(\theta_R(t)-\theta_R(0)) - (\theta_L(t)-\theta_L(0))]$이기 때문이다(3개 속도 구속 = 2개 비홀로노믹 + 1개 홀로노믹).

---

### 4.4 Brockett의 정리 (Theorem 13.1): 제어가능하지만 연속 시불변 안정화가 불가능한 역설

**정리 (Brockett's Necessary Condition / Theorem 13.1)**:
드리프트 없는 시스템 $\dot{q} = G(q)u$에서 원점의 제어 행렬 랭크가 상태 차원보다 작으면($\mathrm{rank}\,G(0) < \dim(q)$), **원점 $q = 0$을 점근 안정화하는 어떠한 연속 시불변 상태 피드백 제어 법칙 $u = u(q)$도 존재하지 않는다!**

- **왜 직관에 반하는가?**: 유니사이클은 STLC(아무리 작은 공간에서도 임의 방향으로 기동 가능)인데, 왜 매끄러운 피드백 함수 $u(q)$ 하나로 $q=0$에 주차할 수 없는가?
- **엄밀한 위상수학적 근거 (Brockett 1983)**: 일반 시스템 $\dot{q} = f(q, u)$가 연속 피드백 $u(q)$로 원점에 점근 안정화되려면, 사상 $(q, u) \mapsto f(q, u)$의 치역(Image)이 **$0 \in \mathbb{R}^n$의 열린 근방 전체를 덮어야 한다(Surjective onto a neighborhood of $0$)**.
  - 표준 유니사이클 $f(q, u) = [\omega,\; v\cos\phi,\; v\sin\phi]^\top$에서 목표 속도 벡터 $[0,\; 0,\; \epsilon]^\top$ ($\epsilon \ne 0$, 즉 $\dot\phi = 0, \dot{x} = 0, \dot{y} = \epsilon$)를 만들려고 시도해보자.
  - $\dot{x} = v\cos\phi = 0$이면서 $\dot{y} = v\sin\phi = \epsilon \ne 0$이 되려면 $\cos\phi = 0$ ($\phi = \pm\pi/2$)이어야 하므로 원점 근처($\phi \approx 0$)에서는 **$(q, u)$가 아무리 변해도 $[0, 0, \epsilon]^\top$을 절대 생성할 수 없다!**
  - 즉 $0$의 임의 근방에 $f(q, u)$가 닿지 못하는 구멍이 뚫려 있어 Brockett 필요조건이 정면으로 위배된다.
- **실무적 돌파구 3가지**: 점 안정화를 하려면 Brockett 정리의 가정 중 하나를 깨야 한다: (1) **시변(Time-Varying) 주기 피드백** $u(q, t)$ (진동으로 리 괄호 기동 생성), (2) **불연속(Discontinuous / Switching) 제어** (예: 극좌표 스위칭·슬라이딩 모드), 또는 (3) 점 안정화 대신 **시간 매개변수 궤적 추종(Trajectory Tracking)**으로 문제 전환!

---

### 4.5 최적 경로 계획 (Dubins · Reeds–Shepp · Diff-Drive) 및 비선형 궤적 추종 제어

#### 장애물 없는 평면의 최적 경로 정리 (Pontryagin 최대 원리 결과)
최소 회전 반경 $r_{\min} = \ell / \tan\psi_{\max}$을 갖는 원호 구간을 **`C`** (`L` 좌회전, `R` 우회전), 직진 구간을 **`S`**, 전후진 기어 전환(Cusp)을 **`|`** 로 표기할 때:
1. **Dubins 자동차 (전진 전용, Theorem 13.11)**: 최단 경로는 오직 2개 클래스 — `CSC` (4종: `LSL, LSR, RSL, RSR`)와 `CC_αC` ($\alpha > \pi$, 2종: `RL_αR, LR_αL`) — **총 6가지 유형** 중 하나다!
2. **Reeds–Shepp 자동차 (후진 가능, Theorem 13.12)**: 최단 경로는 9개 클래스 (`C|C|C`, `CC|C`, `C|CC`, `CC_a|C_aC`, `C|C_aC_a|C`, `C|C_{π/2}SC_{π/2}|C` 각 4종 + `C|C_{π/2}SC`, `CSC_{π/2}|C`, `CSC` 각 8종) — **총 $(6\times 4)+(3\times 8) = 48$가지 유형** 중 하나다!
3. **차동구동 최단 시간 경로 (Balkcom–Mason, Theorem 13.13)**: 마름모 제어 집합 $U$의 극값인 최대 전후진(`F`, `B`)과 최대 제자리 회전(`R`, `L`) 조합으로 이루어진 **40가지 유형** 중 하나다(예: Fig. 13.17에서 단순 회전-직진-회전 `LFR`보다 중간점을 거치는 `FRB`가 더 빠름).
- **장애물 환경 적용 (Fig. 13.18)**: Ch. 10의 RRT/PRM 국소 계획기로 Dubins/Reeds–Shepp 곡선을 쓰거나, 비홀로노믹 구속을 무시하고 찾은 무충돌 경로 $q(s)$를 **재귀적으로 절반씩 분할**하며 STLC 성질을 이용해 무충돌 Reeds–Shepp 부분 경로로 치환한다.

#### 비선형 궤적 추종 피드백 제어 (Eq. 13.30–13.31)
기준점 $P$만 비례 제어($\dot{x}_P = k_p(x_{Pd}-x_P)$)로 추종하면 로봇이 의도치 않게 후진 기어로 뒤집혀 따라가는 Cusp 현상(Fig. 13.19)이 생길 수 있다. 이를 해결하기 위해 **목표 프레임 $\{d\}$ 기준의 자세 오차 좌표 $q_e$**를 정의한다(Eq. 13.30).

$$q_e = \begin{bmatrix} \phi_e \\ x_e \\ y_e \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\phi_d & \sin\phi_d \\ 0 & -\sin\phi_d & \cos\phi_d \end{bmatrix}\begin{bmatrix} \phi - \phi_d \\ x - x_d \\ y - y_d \end{bmatrix}$$

목표 입력 $(v_d(t), \omega_d(t)) \in \mathrm{int}(U)$ (오차 보정 여유 확보를 위해 포화 경계 안쪽) 및 $\vert v_d \vert \ne 0,\; \vert \phi_e \vert < \pi/2$ 조건에서 비선형 피드포워드 + 피드백 제어 법칙은 다음과 같다(Eq. 13.31).

$$\begin{bmatrix} v \\ \omega \end{bmatrix} = \begin{bmatrix} \bigl(v_d - k_1 \vert v_d \vert (x_e + y_e\tan\phi_e)\bigr) / \cos\phi_e \\ \omega_d - \bigl(k_2 v_d y_e + k_3 \vert v_d \vert \tan\phi_e\bigr) \cos^2\phi_e \end{bmatrix} \qquad (k_1, k_2, k_3 > 0)$$

- **각 항의 물리적 역할**: $x_e$ 항은 속도 가감으로 종방향 오차를 줄이고, $-k_2 v_d y_e \cos^2\phi_e$는 횡방향 오차 $y_e$가 있을 때 차체 기수를 경로 쪽으로 틀어주며(후진 시 $v_d < 0$ 부호 자동 반전!), $-k_3\vert v_d\vert\tan\phi_e\cos^2\phi_e$는 방위각 오차 $\phi_e$를 소거한다. 단, $v_d = 0$이면 모든 피드백 항이 사라지므로(Brockett 정리의 직접적 발현!) 정지점 안정화나 제자리 회전에는 사용할 수 없다.

---

### 4.6 휠 오도메트리 ($SE(2)$ 행렬 지수 적분) 및 모바일 매니퓰레이션

#### 정확한 원호 적분 오도메트리 (Eq. 13.32–13.36)
시간 구간 $[t_k, t_{k+1}]$ 동안 엔코더로 측정된 바퀴 회전량 증분 $\Delta\theta$가 주어졌을 때, 구간 내 바퀴 속도가 일정하다고 가정하면($\Delta t = 1$ 정규화) 차체 물체 트위스트는 의사역행렬 $F = H^\dagger(0)$로 구한다.

$$\mathcal{V}_b = F\,\Delta\theta$$

- 3-옴니휠: $F = r\begin{bmatrix} -1/(3d) & -1/(3d) & -1/(3d) \\ 2/3 & -1/3 & -1/3 \\ 0 & -1/(2\sin\frac{\pi}{3}) & 1/(2\sin\frac{\pi}{3}) \end{bmatrix}$
- 4-메카넘휠: $F = \frac{r}{4}\begin{bmatrix} -1/(\ell+w) & 1/(\ell+w) & 1/(\ell+w) & -1/(\ell+w) \\ 1 & 1 & 1 & 1 \\ -1 & 1 & -1 & 1 \end{bmatrix}$
- 차동구동 / 자동차 후륜: $F = r\begin{bmatrix} -1/(2d) & 1/(2d) \\ 1/2 & 1/2 \\ 0 & 0 \end{bmatrix}$

단순 오일러 적분($\Delta x = v_{bx}\cos\phi_k$) 대신 **상수 트위스트 $\mathcal{V}_{b6} = (0,0,\omega_{bz}, v_{bx}, v_{by}, 0)^\top$의 정확한 $SE(3)$ / $SE(2)$ 행렬 지수 $T_{bb'} = e^{[\mathcal{V}_{b6}]}$** (Ch. 3 Rodrigues 공식)를 전개하면, 차체 프레임 $\{b\}$ 기준의 정확한 원호 변위 $\Delta q_b$를 얻는다(Eq. 13.35).

$$\Delta q_b = \begin{bmatrix} \Delta\phi_b \\ \Delta x_b \\ \Delta y_b \end{bmatrix} = \begin{cases} \begin{bmatrix} 0 \\ v_{bx} \\ v_{by} \end{bmatrix}, & \text{if } \omega_{bz} = 0 \\[14pt] \begin{bmatrix} \omega_{bz} \\ \dfrac{v_{bx}\sin\omega_{bz} + v_{by}(\cos\omega_{bz} - 1)}{\omega_{bz}} \\ \dfrac{v_{by}\sin\omega_{bz} + v_{bx}(1 - \cos\omega_{bz})}{\omega_{bz}} \end{bmatrix}, & \text{if } \omega_{bz} \ne 0 \end{cases}$$

마지막으로 현재 방위각 $\phi_k$로 공간 프레임 $\{s\}$에 회전 변환해 누적 갱신한다(Eq. 13.36).

$$q_{k+1} = q_k + \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\phi_k & -\sin\phi_k \\ 0 & \sin\phi_k & \cos\phi_k \end{bmatrix} \Delta q_b$$

#### 모바일 매니퓰레이션: 전신 자코비안 $J_e(\theta)$ 유도 (Sec. 13.5)
모바일 베이스 $\{b\}$ 위에 오프셋 $T_{b0}$로 $n$관절 로봇 팔($T_{0e}(\theta)$)이 탑재된 모바일 매니퓰레이터의 말단 자세는 다음과 같다.

$$X(q, \theta) = T_{se}(q, \theta) = T_{sb}(q)\, T_{b0}\, T_{0e}(\theta) \in SE(3)$$

목표는 바퀴 속도 $u \in \mathbb{R}^m$과 관절 속도 $\dot\theta \in \mathbb{R}^n$을 동시에 결합해 말단 프레임 $\{e\}$의 물체 트위스트 $\mathcal{V}_e \in \mathbb{R}^6$을 제어하는 **전신 자코비안 $J_e(\theta) \in \mathbb{R}^{6\times(m+n)}$**을 구하는 것이다.
1. 팔 관절 속도 $\dot\theta$의 기여는 Ch. 5의 팔 물체 자코비안 $J_{\text{arm}}(\theta) = J_b(\theta) \in \mathbb{R}^{6\times n}$ 그대로다.
2. 바퀴 속도 $u$가 만드는 차체의 6차원 공간 트위스트는 $F \in \mathbb{R}^{3\times m}$의 위아래에 영행을 채운 $F_6 \in \mathbb{R}^{6\times m}$으로 $\mathcal{V}_{b6} = F_6 u$이다(여기서 $F_6 = [\mathbf{0}_m^\top;\; \mathbf{0}_m^\top;\; F^\top;\; \mathbf{0}_m^\top]^\top$).
3. 이 차체 트위스트 $\mathcal{V}_{b6}$를 말단 프레임 $\{e\}$로 옮기려면 상대 변환 $T_{eb}(\theta) = (T_{b0}T_{0e}(\theta))^{-1} = T_{0e}^{-1}(\theta)T_{b0}^{-1}$의 수반 행렬 $[\mathrm{Ad}_{T_{eb}(\theta)}]$를 곱하면 된다!

$$J_{\text{base}}(\theta) = \left[\mathrm{Ad}_{T_{0e}^{-1}(\theta)T_{b0}^{-1}}\right] F_6 \in \mathbb{R}^{6\times m}$$

$$\mathcal{V}_e = J_e(\theta)\begin{bmatrix} u \\ \dot\theta \end{bmatrix} = \begin{bmatrix} J_{\text{base}}(\theta) & J_{\text{arm}}(\theta) \end{bmatrix}\begin{bmatrix} u \\ \dot\theta \end{bmatrix}$$

- **주목할 기하학적 불변성**: $J_e(\theta)$는 **모바일 베이스의 전역 위치/자세 $q = (\phi, x, y)$에 전혀 의존하지 않는다!** (물체 프레임 $\{e\}$ 기준 상대 속도는 강체 전체의 평행·회전 이동에 불변이기 때문).
- **통합 $SE(3)$ 궤적 추종 실행 (Eq. 13.37)**: Ch. 11의 $SE(3)$ 속도 제어기 $\mathcal{V}(t) = [\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d(t) + K_p X_{\text{err}}(t) + K_i\int X_{\text{err}} dt$로 요구 트위스트 $\mathcal{V}$를 구한 뒤, 가중 의사역행렬(바퀴와 팔 관절의 속도 비용을 다르게 배분 가능)로 전신 명령을 동시 산출한다.

$$\begin{bmatrix} u \\ \dot\theta \end{bmatrix} = J_e^\dagger(\theta)\,\mathcal{V}$$

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. 4-메카넘휠(예: KUKA youBot)은 3-옴니휠보다 바퀴가 하나 더 많은데($m=4 > 3$), 왜 오히려 "슬립 없는 유효 바퀴 속도 집합"에 추가 제약이 생기는가?**
> - *생각해볼 점*: Eq. (13.10)의 4개 행 $h_1, h_2, h_3, h_4$ 사이에 선형 종속 관계($c^\top H(0) = 0$)를 직접 찾아보라.
> - *핵심 힌트 및 해설*: Eq. (13.10)에서 행들을 교대로 더하고 빼면 $h_1 - h_2 + h_3 - h_4 = \frac{1}{r}[(-\ell-w)-(\ell+w)+(\ell+w)-(-\ell-w),\; 1-1+1-1,\; -1-1-1+1] \dots$ 잠깐, 부호를 정확히 확인해보자! $h_1 = [-\ell-w, 1, -1]$, $h_2 = [\ell+w, 1, 1]$, $h_3 = [\ell+w, 1, -1]$, $h_4 = [-\ell-w, 1, 1]$이므로 **$h_1 + h_2 - h_3 - h_4 = [0, 0, 0]$**이 성립한다! 즉 슬립 없이 굴러가려면 항상 **$u_1 + u_2 = u_3 + u_4$** (전륜 합 = 후륜 합)를 만족해야 한다. 따라서 독립적으로 $u_1, u_2, u_3, u_4$를 아무렇게나 주면 4차원 공간에서 3차원 부분공간 $\mathrm{col}(H(0))$을 벗어나 바퀴가 지면에서 미끄러지며, 대신 $u = H(0)\mathcal{V}_b$로 $\mathcal{V}_b$에서 $u$를 계산하면 자동으로 제약이 만족된다.

> **고민 2. 차동구동의 전체 5차원 형상 $q = (\phi, x, y, \theta_L, \theta_R)$은 왜 리 괄호를 아무리 취해도 $\dim(\mathrm{Lie}(G)) = 4$를 넘지 못하는가? (Example 13.10 직접 검증)**
> - *생각해볼 점*: Eq. (13.14)의 첫 번째 행 $\dot\phi = -\frac{r}{2d}u_L + \frac{r}{2d}u_R$와 마지막 두 행 $\dot\theta_L = u_L, \dot\theta_R = u_R$를 결합해보라.
> - *핵심 힌트 및 해설*: $\dot\phi = \frac{r}{2d}(\dot\theta_R - \dot\theta_L)$은 양변을 시간에 대해 직접 적분할 수 있다:
>   $\phi(t) - \frac{r}{2d}\bigl(\theta_R(t) - \theta_L(t)\bigr) = \text{const}$.
>   즉 5차원 형상 공간 전체가 아니라 4차원 초곡면(Submanifold) 위에 로봇이 영원히 갇혀 있다! 반면 유니사이클의 4차원 $q = (\phi, x, y, \theta)$는 바퀴 회전 $u_1$과 조향 $u_2$가 분리되어 있어 이러한 적분 가능 관계가 없으므로 4차원 전체에서 STLC가 성립한다.

> **고민 3. 왜 차동구동·자동차 로봇은 "한 점 $q_d$에 안정화"는 연속 시불변 피드백으로 불가능한데(Brockett 정리), "움직이는 궤적 $q_d(t)$ 추종"(Eq. 13.31)은 연속 피드백으로 가능한가?**
> - *생각해볼 점*: Eq. (13.31)의 제어 법칙에 $v_d = 0$을 대입하면 어떤 식이 남는가? 반대로 $v_d \ne 0$일 때 횡방향 오차 $y_e$가 어떻게 제어되는가?
> - *핵심 힌트 및 해설*: $v_d = 0$을 Eq. (13.31)에 대입하면 피드백 항이 전부 $0$이 되어 $(v, \omega) = (0, \omega_d)$만 남고 오차를 전혀 고칠 수 없다. 반면 $v_d \ne 0$으로 **전진/후진 운동이 지속(Persistency of Excitation)**되고 있으면, 차체를 미세하게 회전($\omega$)시키는 것만으로 전진 속도 $v_d$의 성분이 횡방향($\dot{y}_e \approx v_d\sin\phi_e$)으로 투영되어 $y_e$를 직접 제어할 수 있게 된다! 수학적으로는 궤적 주변 선형화 시 $v_d \ne 0$ 덕분에 시스템이 시변 선형 제어가능(Linearly Controllable along the Trajectory)해지기 때문이다.

> **고민 4. $SE(2)$ 오도메트리 Eq. (13.35)에서 $\omega_{bz} \to 0$ 극한을 취하면 왜 $\omega_{bz} = 0$ 분기식과 연속적으로 일치하며, 단순 오일러 적분($\Delta x_b = v_{bx}, \Delta y_b = v_{by}$) 대비 어떤 물리적 오차를 없애는가?**
> - *생각해볼 점*: 로피탈 정리 또는 테일러 전개 $\sin\omega \approx \omega - \omega^3/6$, $1 - \cos\omega \approx \omega^2/2$를 Eq. (13.35)에 대입해보라.
> - *핵심 힌트 및 해설*: $\lim_{\omega \to 0} \frac{\sin\omega}{\omega} = 1$, $\lim_{\omega \to 0} \frac{\cos\omega - 1}{\omega} = 0$이므로 $\Delta x_b \to v_{bx},\; \Delta y_b \to v_{by}$로 정확히 일치한다. 물리적으로 단순 오일러 적분은 $\Delta t$ 동안 차체가 처음 방향 $\phi_k$로 직선 이동한 뒤 끝에서 한꺼번에 회전한다고 근사하므로, 회전하면서 전진할 때 생기는 **$O(\omega_{bz}^2)$ 횡방향 원호 편차($\frac{v_{bx}\omega_{bz}}{2}$)**를 매 스텝 누락해 드리프트가 커진다. 반면 $e^{[\mathcal{V}_{b6}]}$는 상수 속도 가정 하에서 정확한 원호(Circular Arc) 변위를 해석적으로 적분한다.

> **고민 5. 직접 검증해보기 — 차동구동 모바일 매니퓰레이터(Fig. 13.24)에서 1R 평면 팔의 끝점 프레임 $\{e\}$가 $x_r = 0$이 되는 자세에 놓이면 전신 자코비안 $J_e(\theta)$에 어떤 현상이 발생하는가?**
> - *생각해볼 점*: Fig. 13.24의 3자유도 평면 작업 $(x_e, y_e, \alpha_e)$에 대해 입력은 $(u_L, u_R, \dot\theta_1)$ 총 3개다. 팔 끝점 $\{e\}$가 정확히 두 바퀴 중심을 잇는 축 위($x_e$의 차체 좌표 $= 0$)에 오면, 차체와 팔이 말단 위치의 횡방향 속도 $v_{ey}$를 만들 수 있는가?
> - *핵심 힌트 및 해설*: 차동구동 베이스는 바퀴 축 위의 점에 대해 횡속도를 만들 수 없다(Eq. 13.21의 $x_r=0$ 특이점). 만약 팔의 1R 관절 회전축도 바퀴 축 위에 있고 팔이 횡방향으로 뻗어 있지 않거나, 팔 끝이 바퀴 축 위에서 팔 링크와 직교 방향 속도를 상쇄하는 자세가 되면 $J_e(\theta)$의 랭크가 $3$에서 $2$로 떨어져 **기구학적 특이점(Kinematic Singularity)**이 발생한다. 따라서 모바일 매니퓰레이터의 $J_e^\dagger(\theta)$ 제어 시에는 Ch. 6의 감쇠 최소자승법(DLS)이나 작업 공간 특이점 회피(Manipulability Maximization)를 반드시 결합해야 한다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **상태 추정 및 SLAM과의 직결**: Ch. 13.4에서 강조하듯 휠 오도메트리는 미끄러짐과 적분 오차로 드리프트가 누적되므로, 반드시 **칼만 필터(EKF/IEKF)**, **IMU**, **LiDAR/카메라 SLAM**([[book-state-estimation-ch01|Barfoot Ch. 1]], [[paper-2022-xu-fast-lio2|FAST-LIO2]])과 융합해 전역 위치를 보정한다. 특히 본 챕터의 $SE(2)$ 지수사상 적분은 리 군 기반 상태추정(Barfoot *State Estimation for Robotics*)의 가장 기초적인 모션 모델이다.
- **자율주행 및 모바일 로봇 최적 제어(MPC / CBF)**:
  - 애커만/차동구동 비홀로노믹 모델과 제어 집합 $U$는 현대 자율주행 **NMPC** 및 **데이터 기반 MPC**([[paper-2021-berberich-data-driven-mpc|Berberich et al., 2021]])의 표준 예측 모델이며, 장애물 회피 제약은 **CBF-QP**([[paper-2019-ames-cbf-theory|Ames et al., 2019]])와 결합해 실시간 안전 주행을 보장한다.
- **전신 모바일 매니퓰레이션(Whole-Body Mobile Manipulation)**: 본 챕터의 전신 자코비안 $J_e(\theta) = [J_{\text{base}}(\theta), J_{\text{arm}}(\theta)]$는 현대 모바일 매니퓰레이터 및 바퀴형 휴머노이드의 **WBC-QP**와 모방학습/VLA 기반 이동 조작 정책([[paper-2024-chi-diffusion-policy|Diffusion Policy]])의 기구학 토대다.

## 7. 핵심 정리 체크리스트
- [ ] 단일 옴니/메카넘 바퀴의 롤러각 $\gamma_i$ 구름 조건에서 $u = H(0)\mathcal{V}_b$와 3-옴니휠·4-메카넘휠 행렬을 직접 유도하고, $\mathrm{rank}(H(0))=3$ 및 과구동 슬립 조건을 설명할 수 있다.
- [ ] 유니사이클·차동구동·애커만 자동차의 기구학을 표준 모델 $\dot{q} = g_1(q)v + g_2(q)\omega$로 통일하고 각 제어 집합 $U$의 형상 차이를 그릴 수 있다.
- [ ] 4단계 평행주차 기동의 테일러 전개로 리 괄호 $[g_1, g_2]$를 유도하고, 유니사이클의 $\mathrm{rank}[g_1, g_2, [g_1, g_2]] = 3$과 Chow 정리(STLA vs STLC)를 증명할 수 있다.
- [ ] Brockett 정리에 의해 비홀로노믹 로봇이 왜 제어가능함에도 연속 시불변 피드백으로 한 점을 안정화할 수 없는지 설명할 수 있다.
- [ ] $SE(2)$ 행렬 지수 오도메트리 식 (13.35)와 모바일 매니퓰레이터 전신 자코비안 $J_{\text{base}}(\theta) = [\mathrm{Ad}_{T_{0e}^{-1}T_{b0}^{-1}}]F_6$를 직접 유도할 수 있다.
