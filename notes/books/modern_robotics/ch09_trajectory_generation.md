---
id: "book-modern-robotics-ch09"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 9"
title: "Ch. 9 궤적 생성 (Trajectory Generation: 다항식 · 스크류 보간 · 시간최적 시간할당)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["planning", "control-optimal"]
platform: ["general", "manipulator", "mobile"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation", "navigation"]
keywords: ["Trajectory Generation", "Time Scaling", "Screw Interpolation", "Quintic Polynomial", "Trapezoidal Profile", "S-Curve", "TOPP", "Phase Plane", "Bang-Bang Control"]
summary: "궤적 θ(t)를 기하학적 경로 θ(s)와 시간 할당 s(t)로 분리하는 원리, SE(3) 스크류·분리 보간, 3차·5차 다항식 및 사다리꼴·S-커브 속도 프로파일, 그리고 로봇 동역학 토크 제약을 (s, ṡ) 위상평면의 1차원 경로 동역학으로 환원해 최단 시간 궤적을 구하는 시간최적 시간할당(TOPP) 알고리즘을 전개합니다."
relations:
  - target: "book-modern-robotics-ch08"
    type: "builds_on"
    label: "동역학 토크 제약 반영"
---

## 1. 챕터 핵심 요약
> 경로 계획기(Path Planner)가 장애물을 피해 시작점에서 목표점까지의 기하학적 곡선 $\theta(s)$를 찾아주더라도, 실제 로봇 제어기가 추종하려면 **매 시각 $t$에 어디에 어떤 속도와 가속도로 있어야 하는지**를 규정하는 **궤적(Trajectory)** $\theta(t) = \theta(s(t))$가 필요합니다. 본 챕터는 궤적을 **기하학적 경로 $\theta(s)$**와 **시간 할당(Time Scaling) $s(t)$**으로 깔끔하게 분리함으로써, $SE(3)$ 다양체 위의 매끄러운 스크류/분리 보간, 저크(Jerk)와 진동을 억제하는 3차·5차 다항식 및 사다리꼴·S-커브 프로파일을 체계적으로 도출합니다. 나아가 Ch. 8의 비선형 다관절 동역학과 구동기 토크 한계를 1차원 경로 매개변수 $s$에 투영해 **$(s, \dot{s})$ 위상평면(Phase Plane)**에서 최단 시간 뱅-뱅(Bang–Bang) 궤적을 구하는 **시간최적 시간할당(Time-Optimal Time Scaling, TOPP)** 알고리즘까지 완벽히 유도합니다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="궤적 생성 파이프라인과 시간최적 시간할당 (s, ṡ) 위상평면 다이어그램">
    <defs>
      <marker id="arr-ch9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Left Column: Path + Time Scaling Decoupling -->
    <rect x="16" y="16" width="380" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="206" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">1. 기하학적 경로 (Geometric Path)  θ(s), s ∈ [0, 1]</text>
    <line x1="30" y1="48" x2="382" y2="48" stroke="#bfdbfe" stroke-width="1.2"/>
    <text x="28" y="69" font-size="11.2" fill="#1e40af">• Joint 직선: θ(s) = θ_start + s(θ_end − θ_start) (볼록 제약 보장)</text>
    <text x="28" y="89" font-size="11.2" fill="#1e40af">• SE(3) 스크류: X(s) = X_start exp(log(X_start⁻¹ X_end) s)</text>
    <text x="28" y="109" font-size="11.2" fill="#1e40af">• 분리 보간: p(s) 직선 + R(s) = R_start exp(log(R_startᵀ R_end) s)</text>
    <text x="28" y="128" font-size="10.5" fill="#3b82f6">  연쇄 법칙: θ̇ = θ'(s) ṡ,   θ̈ = θ'(s) s̈ + θ''(s) ṡ²</text>

    <rect x="16" y="156" width="380" height="148" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="206" y="178" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">2. 시간 할당 (Time Scaling)  s(t), t ∈ [0, T]</text>
    <line x1="30" y1="188" x2="382" y2="188" stroke="#a7f3d0" stroke-width="1.2"/>
    <text x="28" y="209" font-size="11.2" fill="#047857">• 3차(Cubic): C¹ 연속, 양 끝 가속도 불연속 (무한 저크)</text>
    <text x="28" y="229" font-size="11.2" fill="#047857">• 5차(Quintic): C² 연속, 양 끝 s̈(0)=s̈(T)=0 (유한 저크)</text>
    <text x="28" y="249" font-size="11.2" fill="#047857">• 사다리꼴 / 7단계 S-커브: 가속–정속–감속 (저크 제한)</text>
    <text x="28" y="269" font-size="11.2" font-weight="700" fill="#065f46">• 시간최적(TOPP): m(s)s̈ + c(s)ṡ² + g(s) = τ  ⇒  L ≤ s̈ ≤ U</text>
    <text x="28" y="291" font-size="10.8" fill="#059669">  최소 시간 T = ∫₀¹ ṡ(s)⁻¹ ds  ⇔  위상평면 곡선 높이 최대화</text>

    <!-- Arrow from left to right -->
    <line x1="396" y1="162" x2="432" y2="162" stroke="#334155" stroke-width="2" marker-end="url(#arr-ch9)"/>

    <!-- Right Panel: (s, s_dot) Phase Plane Diagram -->
    <rect x="436" y="16" width="408" height="288" rx="12" fill="#ffffff" stroke="#475569" stroke-width="1.8"/>
    <text x="640" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">3. 시간최적 시간할당: (s, ṡ) 위상평면 &amp; 뱅-뱅 스위칭</text>

    <!-- Inadmissible Region (above Velocity Limit Curve) -->
    <path d="M 480 68 L 814 68 L 814 140 C 770 112, 725 148, 678 168 C 632 186, 595 110, 545 128 C 512 138, 492 115, 480 105 Z" fill="#fee2e2" opacity="0.75"/>
    <!-- Velocity Limit Curve -->
    <path d="M 480 105 C 492 115, 512 138, 545 128 C 595 110, 632 186, 678 168 C 725 148, 770 112, 814 140" fill="none" stroke="#dc2626" stroke-width="2.2" stroke-dasharray="6,3"/>
    <text x="646" y="92" text-anchor="middle" font-size="10.8" font-weight="700" fill="#b91c1c">비허용 영역 (Inadmissible: L(s,ṡ) &gt; U(s,ṡ))</text>
    <text x="748" y="114" text-anchor="middle" font-size="10.2" font-weight="700" fill="#dc2626">속도 한계 곡선 ṡ_lim(s)</text>

    <!-- Axes -->
    <line x1="480" y1="264" x2="824" y2="264" stroke="#0f172a" stroke-width="1.8" marker-end="url(#arr-ch9)"/>
    <line x1="480" y1="264" x2="480" y2="56" stroke="#0f172a" stroke-width="1.8" marker-end="url(#arr-ch9)"/>
    <text x="826" y="280" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">s (0 → 1)</text>
    <text x="466" y="64" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">ṡ</text>
    <text x="480" y="280" text-anchor="middle" font-size="11" fill="#475569">0</text>
    <text x="814" y="280" text-anchor="middle" font-size="11" fill="#475569">1</text>

    <!-- Optimal Bang-Bang Trajectory: Acc (A0) -> Dec (A1) -> tangent (s_tan) -> Acc (A2) -> Dec (F) -->
    <!-- A0: (480,264) -> s1 (576, 152) -->
    <path d="M 480 264 Q 520 185, 576 152" fill="none" stroke="#059669" stroke-width="2.8"/>
    <!-- A1: s1 (576, 152) -> s_tan (658, 174) -->
    <path d="M 576 152 Q 618 166, 658 174" fill="none" stroke="#2563eb" stroke-width="2.8"/>
    <!-- A2: s_tan (658, 174) -> s3 (746, 146) -->
    <path d="M 658 174 Q 702 152, 746 146" fill="none" stroke="#059669" stroke-width="2.8"/>
    <!-- F: s3 (746, 146) -> (814, 264) -->
    <path d="M 746 146 Q 786 192, 814 264" fill="none" stroke="#2563eb" stroke-width="2.8"/>

    <!-- Motion Cone Illustration at (532, 232) -->
    <polygon points="532,232 564,210 564,244" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>
    <text x="532" y="255" font-size="9.8" font-weight="700" fill="#b45309">허용 원뿔 [L, U]</text>

    <!-- Switching Points -->
    <circle cx="576" cy="152" r="4.5" fill="#0f172a"/>
    <circle cx="658" cy="174" r="5" fill="#dc2626"/>
    <circle cx="746" cy="146" r="4.5" fill="#0f172a"/>

    <text x="568" y="143" text-anchor="middle" font-size="10.2" font-weight="700" fill="#0f172a">s₁ (가속→감속)</text>
    <text x="662" y="196" text-anchor="middle" font-size="10.2" font-weight="700" fill="#dc2626">s₂ = s_tan (접점)</text>
    <text x="752" y="137" text-anchor="middle" font-size="10.2" font-weight="700" fill="#0f172a">s₃ (F 교차)</text>

    <!-- Legend -->
    <line x1="494" y1="294" x2="518" y2="294" stroke="#059669" stroke-width="2.8"/>
    <text x="524" y="298" font-size="10.2" font-weight="600" fill="#065f46">최대 가속 U(s,ṡ)</text>
    <line x1="636" y1="294" x2="660" y2="294" stroke="#2563eb" stroke-width="2.8"/>
    <text x="666" y="298" font-size="10.2" font-weight="600" fill="#1e40af">최대 감속 L(s,ṡ)</text>
  </svg>
  <p class="diagram-caption">그림 1. 기하학적 경로 θ(s)와 시간 할당 s(t)의 분리 구조 및 시간최적 시간할당(TOPP)의 (s, ṡ) 위상평면 뱅-뱅 스위칭 원리</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 3.1 왜 궤적 $\theta(t)$를 경로 $\theta(s)$와 시간 할당 $s(t)$로 분리하는가?
로봇을 시작 형상 $\theta_{\text{start}}$에서 목표 형상 $\theta_{\text{end}}$로 옮길 때, "어떤 공간적 선로를 따라갈 것인가(충돌 회피·기하학적 요구)"와 "그 선로를 얼마나 빠르고 부드럽게 주행할 것인가(속도·가속도·저크·토크 제약)"는 성격이 전혀 다른 문제입니다. 이 둘을 한 번에 최적화하면 고차원 비볼록 문제가 되지만, **스칼라 경로 매개변수(Path Parameter)** $s \in [0, 1]$를 매개로 분리하면 두 단계로 우아하게 풀립니다.

- **기하학적 경로(Path)**: $\theta: [0, 1] \to \Theta$, $s=0$이 시작, $s=1$이 끝.
- **시간 할당(Time Scaling)**: $s: [0, T] \to [0, 1]$, 시각 $t$에 경로 위의 어느 지점 $s$에 있을지 결정.
- **궤적(Trajectory)**: 두 함수의 합성 $\theta(t) \triangleq \theta(s(t))$.

**연쇄 법칙(Chain Rule)**으로 관절 속도와 가속도를 구하면 다음 두 기본 식을 얻습니다($\theta'(s) \triangleq \frac{d\theta}{ds}$, $\theta''(s) \triangleq \frac{d^2\theta}{ds^2}$).

$$\dot{\theta}(t) = \frac{d\theta}{ds}\,\dot{s} = \theta'(s)\,\dot{s}$$

$$\ddot{\theta}(t) = \frac{d\theta}{ds}\,\ddot{s} + \frac{d^2\theta}{ds^2}\,\dot{s}^2 = \theta'(s)\,\ddot{s} + \theta''(s)\,\dot{s}^2$$

- **물리적 의미**: 가속도 $\ddot{\theta}$는 경로 접선 방향의 가감속 항 $\theta'(s)\ddot{s}$과 경로 곡률 때문에 발생하는 **구심 가속도 항** $\theta''(s)\dot{s}^2$으로 정확히 갈라집니다! 동역학이 잘 정의되려면 $\theta(s)$와 $s(t)$ 모두 **2회 미분 가능($C^2$)**해야 하며, 커브가 급한 구간($\Vert\theta''(s)\Vert$가 큰 구간)에서는 $\dot{s}^2$에 비례하는 원심 하중이 커지므로 속도를 줄여야 합니다.

### 3.2 주요 기호 및 공간 정의 요약표
| 기호 | 차원 / 공간 | 물리적 의미 |
| :--- | :--- | :--- |
| $s \in [0, 1]$ | $\mathbb{R}$ | 무차원 기하학적 경로 진행도 ($s=0$ 시작, $s=1$ 종료) |
| $s(t),\; \dot{s}(t),\; \ddot{s}(t)$ | $\mathbb{R}$ | 시간 할당 함수 및 경로 속도 $[1/\text{s}]$, 경로 가속도 $[1/\text{s}^2]$ |
| $\theta'(s),\; \theta''(s)$ | $\mathbb{R}^n$ | 경로의 $s$에 대한 1차(접선)·2차(곡률) 기하 도함수 |
| $X(s) = (R(s), p(s))$ | $SE(3)$ | 작업공간 말단 자세 경로 (회전 $R \in SO(3)$, 위치 $p \in \mathbb{R}^3$) |
| $T,\; t_a,\; v,\; a,\; J$ | $\mathbb{R}_{>0}$ | 총 이동 시간, 가감속 시간, 경로 최고 속도, 최대 가속도, 최대 저크(Jerk) |
| $m(s),\; c(s),\; g(s)$ | $\mathbb{R}^n$ | 경로 투영 유효 관성, 속도 이차항(곡률+코리올리), 중력 토크 벡터 |
| $L(s,\dot{s}),\; U(s,\dot{s})$ | $\mathbb{R}$ | 모든 구동기 토크 한계를 동시에 만족하는 허용 경로 가속도 하한·상한 |
| $\dot{s}_{\text{lim}}(s)$ | $\mathbb{R}_{\ge 0}$ | $L(s,\dot{s}) = U(s,\dot{s})$를 만족하는 위상평면 속도 한계 곡선(Velocity Limit Curve) |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 관절 공간 vs 작업 공간 vs $SE(3)$ 스크류·분리 보간 경로

#### 1) 관절 공간 직선 경로 (Joint-Space Straight-Line Path)

$$\theta(s) = \theta_{\text{start}} + s(\theta_{\text{end}} - \theta_{\text{start}}), \qquad s \in [0, 1]$$

이 경우 $\theta'(s) = \theta_{\text{end}} - \theta_{\text{start}}$ (상수), $\theta''(s) = 0$입니다.
- **장점**: 각 관절의 한계 $\theta_{i,\min} \le \theta_i \le \theta_{i,\max}$가 만드는 허용 공간 $\Theta_{\text{free}}$는 **볼록 집합(Convex Set)**(초직육면체)이므로, 양 끝점이 관절 한계 안에 있으면 직선 경로 위의 모든 점도 자동으로 관절 한계를 만족합니다! 또한 역기구학을 매 스텝 풀 필요가 없고 특이점에서도 관절 속도가 폭주하지 않습니다.
- **단점**: 말단 장치는 작업공간에서 구부러진 예측하기 어려운 곡선을 그리며 움직입니다.

#### 2) 작업 공간 직선 경로 (Task-Space Straight-Line Path)의 함정
최소 좌표 $X \in \mathbb{R}^m$에서 $X(s) = X_{\text{start}} + s(X_{\text{end}} - X_{\text{start}})$로 보간하면 말단은 깔끔한 직선으로 움직이지만 두 가지 치명적 문제가 발생합니다(교재 Fig. 9.1).
1. **비볼록성(Non-Convexity)**: 관절 한계 때문에 도달 가능한 작업공간이 비볼록(예: 도넛/초승달 모양)하므로, 시작점과 끝점이 모두 도달 가능해도 둘을 잇는 작업공간 직선이 **도달 불가 영역(또는 관절 한계 밖)**을 뚫고 지나갈 수 있습니다.
2. **기구학적 특이점 통과**: 경로가 특이점($\det J \approx 0$) 근처를 스치면 아무리 느린 시간 할당을 써도 관절 속도 $\dot{\theta} = J^{-1}\dot{X}$가 무한대로 발산합니다.

#### 3) $SE(3)$ 위의 "직선" 보간: 스크류 경로(Screw Path) vs 분리 경로(Decoupled Path)
말단 자세가 $X_{\text{start}}, X_{\text{end}} \in SE(3)$인 $4 \times 4$ 동차 변환 행렬일 때, 단순 선형 결합 $X_{\text{start}} + s(X_{\text{end}} - X_{\text{start}})$은 $R^\top R = I$를 깨뜨려 **$SE(3)$ 다양체 밖으로 이탈**합니다! 리 군 $SE(3)$ 위에 머무르는 두 가지 표준 보간법이 있습니다.

**방법 A: $SE(3)$ 스크류 운동 경로 (Constant-Screw-Axis Interpolation)**
고정 프레임 $\{s\}$ 기준 $X_{s,\text{start}}$와 $X_{s,\text{end}}$에 대해, 시작 프레임 $\{\text{start}\}$에서 본 목표 자세는 아래첨자 소거 규칙으로 $X_{\text{start},\text{end}} = X_{\text{start}}^{-1} X_{\text{end}}$입니다. 행렬 로그 $\log(X_{\text{start}}^{-1} X_{\text{end}}) = [\mathcal{S}]\theta \in se(3)$는 $\{\text{start}\}$ 프레임에서 표현된, 단위 시간($s: 0 \to 1$)에 시작에서 목표로 이동시키는 일정한 스크류 트위스트입니다. 이 트위스트가 $\{\text{start}\}$(바디) 프레임 표현이므로 **우측 곱(Post-Multiplication)**으로 지수 사상을 적용합니다([[book-modern-robotics-ch03]]).

$$X(s) = X_{\text{start}} \exp\!\left( \log\!\left( X_{\text{start}}^{-1} X_{\text{end}} \right) s \right), \qquad s \in [0, 1]$$

- 검증: $s=0 \implies X(0) = X_{\text{start}} I = X_{\text{start}}$, $s=1 \implies X(1) = X_{\text{start}}(X_{\text{start}}^{-1} X_{\text{end}}) = X_{\text{end}}$, 모든 $s$에서 $X(s) \in SE(3)$, 바디 트위스트는 $\mathcal{V}_b(t) = \mathcal{S}\theta \dot{s}(t)$로 **스크류 축이 일정**합니다!
- 한계: 스크류 운동은 고정 스크류 축 주위를 나선형으로 회전하며 이동하므로, 말단 원점 $p(s)$ 자체는 데카르트 공간에서 직선이 아니라 **원호/나선 곡선**을 그립니다(교재 Fig. 9.2).

**방법 B: 병진·회전 분리 경로 (Decoupled Translation & Rotation on $\mathbb{R}^3 \times SO(3)$)**
용접·절단·픽앤플레이스처럼 말단 원점이 정확히 직선을 따라가면서 자세만 최단 회전(SLERP과 동치)하기를 원할 때는 $X=(R, p)$를 분리해 보간합니다.

$$p(s) = p_{\text{start}} + s(p_{\text{end}} - p_{\text{start}})$$

$$R(s) = R_{\text{start}} \exp\!\left( \log\!\left( R_{\text{start}}^\top R_{\text{end}} \right) s \right)$$

여기서 $R_{\text{start}}^\top R_{\text{end}} \in SO(3)$의 행렬 로그는 바디 프레임 기준 일정 회전축 $[\hat{\omega}]\phi \in so(3)$이므로, 원점은 순수 직선을 따라 움직이고 자세는 $SO(3)$ 위의 측지선(Geodesic, 일정 각속도 축)을 따라 가장 부드럽게 회전합니다.

---

### 4.2 다항식(3차·5차), 사다리꼴, S-커브 및 경유점 시간 할당

정지 상태에서 출발해 총 시간 $T$ 후 정지 상태로 도착하는 점대점(Point-to-Point) 운동의 대표적 시간 할당 $s(t)$를 정확히 유도합니다.

#### 1) 3차 다항식 (Cubic Polynomial Time Scaling — $C^1$ 연속)
**경계 조건 (4개)**: $s(0) = 0,\; \dot{s}(0) = 0,\; s(T) = 1,\; \dot{s}(T) = 0$.
자유도 4개를 맞추기 위해 3차 다항식 $s(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$과 도함수 $\dot{s}(t) = a_1 + 2a_2 t + 3a_3 t^2$를 세웁니다.
- $t = 0$ 조건: $s(0) = a_0 = 0$, $\dot{s}(0) = a_1 = 0$.
- $t = T$ 조건에서 $a_2 T^2 + a_3 T^3 = 1$ 및 $2 a_2 T + 3 a_3 T^2 = 0 \implies a_2 = -\frac{3}{2} a_3 T$를 얻습니다. 첫 식에 대입하면 $(-\frac{3}{2} + 1)a_3 T^3 = 1 \implies a_3 = -\frac{2}{T^3},\; a_2 = \frac{3}{T^2}$입니다.

따라서 닫힌 공식과 도함수는 다음과 같습니다.

$$s(t) = \frac{3}{T^2} t^2 - \frac{2}{T^3} t^3, \qquad \dot{s}(t) = \frac{6}{T^2} t - \frac{6}{T^3} t^2, \qquad \ddot{s}(t) = \frac{6}{T^2} - \frac{12}{T^3} t$$

- **극값 및 한계**:
  - 최고 속도: 중간 시점 $t = T/2$에서 $\dot{s}_{\max} = \frac{3}{2T}$.
  - 최대 가감속: 양 끝점 $t=0, T$에서 $\ddot{s}(0) = +\frac{6}{T^2}$, $\ddot{s}(T) = -\frac{6}{T^2}$.
  - **결함 (무한 저크)**: 출발 직전($t=0^-$)과 도착 직후($t=T^+$)의 가속도는 $0$인데 $t=0^+, T^-$에서 $\pm \frac{6}{T^2}$로 **계단형 불연속 점프**가 발생합니다! 이는 가속도의 미분인 **저크(Jerk, $\dddot{s}$)가 디랙 델타($\infty$) 임펄스**가 됨을 뜻하며, 로봇 링크와 감속기에 기계적 충격과 진동을 유발합니다.

#### 2) 5차 다항식 (Quintic Polynomial Time Scaling — $C^2$ 연속, 유한 저크)
양 끝점의 가속도 불연속을 없애기 위해 **2개 조건을 추가**합니다: $\ddot{s}(0) = 0,\; \ddot{s}(T) = 0$ (총 6개 경계 조건 $\implies$ 5차 다항식 $s(t) = \sum_{k=0}^{5} a_k t^k$).
- $t = 0$ 조건 ($s(0)=\dot{s}(0)=\ddot{s}(0)=0$): 즉시 $a_0 = a_1 = a_2 = 0$.
- $t = T$ 조건 ($s(T)=1, \dot{s}(T)=0, \ddot{s}(T)=0$)을 행렬로 세우면 다음과 같습니다.

$$\begin{bmatrix} T^3 & T^4 & T^5 \\ 3T^2 & 4T^3 & 5T^4 \\ 6T & 12T^2 & 20T^3 \end{bmatrix} \begin{bmatrix} a_3 \\ a_4 \\ a_5 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$$

2·3번째 행을 정리하면 $3a_3 + 4a_4 T + 5a_5 T^2 = 0$과 $3a_3 + 6a_4 T + 10a_5 T^2 = 0$입니다. 두 식을 빼면 $2a_4 T + 5a_5 T^2 = 0 \implies a_4 = -\frac{5}{2}a_5 T$, 이를 2번째 식에 대입하면 $a_3 = \frac{5}{3}a_5 T^2$입니다. 마지막으로 1번째 식 $(\frac{5}{3} - \frac{5}{2} + 1)a_5 T^5 = \frac{1}{6}a_5 T^5 = 1$에서 $a_5 = \frac{6}{T^5}$를 얻습니다!

$$s(t) = \frac{10}{T^3} t^3 - \frac{15}{T^4} t^4 + \frac{6}{T^5} t^5$$

$$\dot{s}(t) = \frac{30}{T^3} t^2 - \frac{60}{T^4} t^3 + \frac{30}{T^5} t^4, \qquad \ddot{s}(t) = \frac{60}{T^3} t - \frac{180}{T^4} t^2 + \frac{120}{T^5} t^3$$

- **극값 비교 ($u = t/T$ 치환 검증)**:
  - 최고 속도: $t = T/2$에서 $\dot{s}_{\max} = \frac{15}{8T} = \frac{1.875}{T}$ (3차 $\frac{1.5}{T}$보다 $25\%$ 더 높음 — 양 끝을 천천히 가속하는 대신 중간에 더 빨리 달려야 같은 시간 $T$에 도달!).
  - 최대 가속도: $\dddot{s} = 0 \iff 6u^2 - 6u + 1 = 0 \iff u = \frac{1}{2} \pm \frac{1}{2\sqrt{3}}$에서 $\ddot{s}_{\max} = \frac{10}{\sqrt{3}\,T^2} \approx \frac{5.774}{T^2}$ (오히려 3차의 $\frac{6}{T^2}$보다 살짝 작으면서 가속도가 전 구간 연속이고 저크도 전 구간 유한합니다!).

#### 3) 사다리꼴 속도 프로파일 (Trapezoidal / Bang–Coast–Bang Profile)
관절 속도 상한 $|\dot{\theta}| \le \dot{\theta}_{\text{limit}}$과 가속도 상한 $|\ddot{\theta}| \le \ddot{\theta}_{\text{limit}}$이 일정 상수로 주어질 때, 직선 경로에서 $|\theta_{\text{end}} - \theta_{\text{start}}|v \le \dot{\theta}_{\text{limit}}$와 $|\theta_{\text{end}} - \theta_{\text{start}}|a \le \ddot{\theta}_{\text{limit}}$을 만족하는 최대 $(v, a)$로 움직이는 **시간 최적 직선 궤적**입니다.
- **3단계 구조** ($t_a = v/a$ 가속, $t_v = T - 2t_a$ 정속, $t_a$ 감속; 단 $v^2/a \le 1$일 때 정속 구간 존재, $v^2/a > 1$이면 최고 속도 $v$에 도달하기 전에 감속을 시작하는 **삼각형 뱅-뱅 프로파일**이 됨):

$$s(t) = \begin{cases} \dfrac{1}{2} a t^2, & 0 \le t \le \dfrac{v}{a} \quad (\ddot{s} = a) \\[8pt] v t - \dfrac{v^2}{2a}, & \dfrac{v}{a} < t \le T - \dfrac{v}{a} \quad (\ddot{s} = 0) \\[8pt] \dfrac{2 a v T - 2 v^2 - a^2 (t - T)^2}{2a}, & T - \dfrac{v}{a} < t \le T \quad (\ddot{s} = -a) \end{cases}$$

- **면적 조건 $s(T) = 1$에서 나오는 3가지 파라미터 쌍 공식** (사다리꼴 넓이 $= v(T - t_a) = vT - v^2/a = 1$):
  1. $(v, a)$ 지정 ($v^2/a \le 1$): 최단 시간 $T = \dfrac{a + v^2}{v a}$.
  2. $(v, T)$ 지정 ($1 < vT \le 2$): 필요 가속도 $a = \dfrac{v^2}{vT - 1}$.
  3. $(a, T)$ 지정 ($aT^2 \ge 4$): 순항 속도 $v = \dfrac{1}{2}\left(aT - \sqrt{a(aT^2 - 4)}\right)$.

#### 4) 7단계 S-커브(S-Curve) 및 경유점(Via-Point) 보간
- **S-커브 프로파일**: 사다리꼴은 4개 시점($0, t_a, T-t_a, T$)에서 가속도가 불연속입니다. S-커브는 가속도 변화율인 **저크 $\dddot{s} = \pm J$를 상수로 제한**해 7단계((1) $+J$ → (2) $+a$ → (3) $-J$ → (4) 정속 $v$ → (5) $-J$ → (6) $-a$ → (7) $+J$)로 속도 곡선의 모서리를 둥글게 깎아 산업용 서보 모터의 진동을 방지합니다.
- **경유점 3차 다항식 보간 (Cubic Via-Point Splines)**: 지정 시각 $T_1, \dots, T_k$에 위치 $\beta_j$와 속도 $\dot{\beta}_j$를 통과할 때, 각 구간 $\Delta T_j = T_{j+1} - T_j$의 3차 Hermite 다항식 $\beta(T_j + \Delta t) = a_{j0} + a_{j1}\Delta t + a_{j2}\Delta t^2 + a_{j3}\Delta t^3$ 계수는 다음과 같습니다.

$$a_{j0} = \beta_j, \quad a_{j1} = \dot{\beta}_j, \quad a_{j2} = \frac{3\beta_{j+1} - 3\beta_j - (2\dot{\beta}_j + \dot{\beta}_{j+1})\Delta T_j}{\Delta T_j^2}, \quad a_{j3} = \frac{2\beta_j - 2\beta_{j+1} + (\dot{\beta}_j + \dot{\beta}_{j+1})\Delta T_j}{\Delta T_j^3}$$

(경유점을 정확히 지나는 대신 제어점의 **볼록 껍질(Convex Hull)** 안에 경로가 항상 갇히길 원하면 **B-스플라인(B-Spline)**을 사용합니다.)

| 시간 할당 방식 | 연속성 | 저크(Jerk) 유한 여부 | 장점 / 주 용도 |
| :--- | :---: | :---: | :--- |
| **3차 다항식 (Cubic)** | $C^1$ | 양 끝 $\infty$ | 수식 가장 단순, 경유점 속도 연결 용이 |
| **5차 다항식 (Quintic)** | $C^2$ | 전 구간 유한 | 부드러운 가감속, 진동 민감 정밀 조작 |
| **사다리꼴 (Trapezoidal)** | $C^1$ | 4개 전환점 $\infty$ | 상수 속도·가속도 한계 하 **최단 시간 직선 궤적** |
| **7단계 S-커브** | $C^2$ | 상수 $\pm J$로 유계 | 산업용 서보·CNC 고속 저진동 표준 |
| **시간최적 (TOPP)** | 동역학 제약 $C^1$ | 스위칭점 $\infty$ | 비선형 동역학·토크 한계 하 **물리적 최단 시간** |

---

### 4.3 시간최적 시간할당 (Time-Optimal Time Scaling, TOPP: Bobrow–Dubowsky–Gibson / Shin–McKay / Shiller–Lu)

실제 다관절 로봇에서는 관절의 최대 가속도가 상수가 아니라 **현재 형상 $\theta$와 속도 $\dot{\theta}$에 강하게 의존**합니다(팔이 접혀 있으면 관성이 작아 빨리 가속되고, 중력 방향으로 떨어질 때는 더 세게 가속되며, DC 모터는 속도가 빠를수록 역기전력 때문에 최대 토크가 줄어듭니다). 이제 임의의 주어진 곡선 경로 $\theta(s)$ 위에서 로봇의 정확한 동역학과 구동기 토크 한계를 지키며 **이동 시간 $T$를 절대 최소화**하는 이론을 유도합니다.

#### Step 1: 다관절 동역학을 1차원 스칼라 경로 동역학으로 투영
Ch. 8([[book-modern-robotics-ch08]])의 로봇 동역학 방정식에서 출발합니다.

$$M(\theta)\ddot{\theta} + \dot{\theta}^\top \Gamma(\theta)\dot{\theta} + g(\theta) = \tau$$

여기에 경로 연쇄 법칙 $\dot{\theta} = \theta'(s)\dot{s}$와 $\ddot{\theta} = \theta'(s)\ddot{s} + \theta''(s)\dot{s}^2$을 그대로 대입합니다! ($\dot{\theta}^\top \Gamma \dot{\theta}$는 $\dot{\theta}$에 대해 2차 동차이므로 $\dot{s}^2$이 앞으로 깔끔하게 묶여 나옵니다!)

$$\underbrace{\left( M(\theta(s))\,\theta'(s) \right)}_{m(s) \in \mathbb{R}^n} \ddot{s} + \underbrace{\left( M(\theta(s))\,\theta''(s) + (\theta'(s))^\top \Gamma(\theta(s))\,\theta'(s) \right)}_{c(s) \in \mathbb{R}^n} \dot{s}^2 + \underbrace{g(\theta(s))}_{g(s) \in \mathbb{R}^n} = \tau$$

놀랍게도 $n$차원 비선형 연립 미분방정식이 **스칼라 변수 $(s, \dot{s}, \ddot{s})$에 대한 선형 가속도 식**으로 압축됩니다!

$$m(s)\ddot{s} + c(s)\dot{s}^2 + g(s) = \tau(s)$$

- **각 벡터 항의 물리적 의미**:
  - $m(s) \in \mathbb{R}^n$: 경로를 따라 단위 경로 가속도 $\ddot{s}=1$을 낼 때 각 관절이 부담하는 유효 관성 벡터.
  - $c(s)\dot{s}^2 \in \mathbb{R}^n$: 경로의 기하학적 곡률($M\theta''$)과 로봇 자체의 코리올리·원심력($(\theta')^\top \Gamma \theta'$)이 합쳐진 속도 제곱 비례 토크.
  - $g(s) \in \mathbb{R}^n$: 경로 위의 위치 $s$에서 중력을 버티는 정적 토크.

#### Step 2: 구동기 토크 한계로부터 허용 가속도 구간 $L(s,\dot{s}) \le \ddot{s} \le U(s,\dot{s})$ 유도
각 구동기 $i \in \{1, \dots, n\}$의 상태 의존적 토크 한계가 $\tau_i^{\min}(s,\dot{s}) \le \tau_i \le \tau_i^{\max}(s,\dot{s})$로 주어졌다고 합시다. 경로 동역학의 $i$번째 성분을 대입하면:

$$\tau_i^{\min}(s,\dot{s}) \le m_i(s)\ddot{s} + c_i(s)\dot{s}^2 + g_i(s) \le \tau_i^{\max}(s,\dot{s})$$

$m_i(s)$의 부호에 따라 부등호 방향이 뒤집히므로 세 경우로 나누어 $\ddot{s}$의 하한 $L_i$와 상한 $U_i$를 풉니다.

$$L_i(s,\dot{s}) = \begin{cases} \dfrac{\tau_i^{\min}(s,\dot{s}) - c_i(s)\dot{s}^2 - g_i(s)}{m_i(s)}, & m_i(s) > 0 \\[8pt] \dfrac{\tau_i^{\max}(s,\dot{s}) - c_i(s)\dot{s}^2 - g_i(s)}{m_i(s)}, & m_i(s) < 0 \end{cases}, \qquad U_i(s,\dot{s}) = \begin{cases} \dfrac{\tau_i^{\max}(s,\dot{s}) - c_i(s)\dot{s}^2 - g_i(s)}{m_i(s)}, & m_i(s) > 0 \\[8pt] \dfrac{\tau_i^{\min}(s,\dot{s}) - c_i(s)\dot{s}^2 - g_i(s)}{m_i(s)}, & m_i(s) < 0 \end{cases}$$

- **$m_i(s) < 0$일 때**: 음수로 나누므로 $\tau_i^{\min}$과 $\tau_i^{\max}$의 역할이 맞바뀝니다.
- **$m_i(s) = 0$인 경우 (영관성점, Zero-Inertia Point)**: $\ddot{s}$ 항이 소거되어 $\tau_i^{\min} \le c_i(s)\dot{s}^2 + g_i(s) \le \tau_i^{\max}$라는 **순수 속도 제약**을 직접 부여합니다.

모든 $n$개 구동기의 제약을 **동시에** 만족하려면 하한은 가장 큰 값, 상한은 가장 작은 값을 취하는 **교집합**을 구해야 합니다!

$$L(s,\dot{s}) = \max_{i=1,\dots,n} L_i(s,\dot{s}), \qquad U(s,\dot{s}) = \min_{i=1,\dots,n} U_i(s,\dot{s})$$

$$L(s,\dot{s}) \le \ddot{s} \le U(s,\dot{s})$$

#### Step 3: $(s, \dot{s})$ 위상평면 기하학 — 허용 원뿔, 속도 한계 곡선, 그리고 뱅-뱅 최적성 증명
경로가 단조 증가($\dot{s} \ge 0$)하므로 모든 시간 할당은 $(s, \dot{s})$ 위상평면에서 $(0, 0)$에서 출발해 $(1, 0)$에 도달하는 양의 반평면 곡선 $\dot{s}(s)$로 표현됩니다.

1. **허용 운동 원뿔(Motion Cone)과 속도 한계 곡선(Velocity Limit Curve)**:
   - 위상평면의 한 점 $(s, \dot{s})$에서 곡선의 기울기는 $\frac{d\dot{s}}{ds} = \frac{\ddot{s}}{\dot{s}}$이므로, 허용 가능한 접선 방향 벡터는 $(\dot{s}, L(s,\dot{s}))$와 $(\dot{s}, U(s,\dot{s}))$ 사이의 부채꼴 원뿔입니다.
   - 속도 $\dot{s}$가 커지면 원심/곡률 항 $c_i(s)\dot{s}^2$이 커져 구간 $[L, U]$가 점점 좁아지다가 마침내 **$L(s, \dot{s}) = U(s, \dot{s})$**가 되는 경계에 도달합니다. 이 경계 곡선을 **속도 한계 곡선 $\dot{s}_{\text{lim}}(s)$**이라 합니다.
   - $\dot{s} > \dot{s}_{\text{lim}}(s)$이면 $L > U$가 되어 **어떤 토크 조합을 써도 로봇을 경로 위에 유지할 수 없는 비허용 영역(Inadmissible Region)**입니다(예: 너무 빠른 속도로 급커브에 진입하면 구동기가 구심력을 못 버텨 경로를 이탈!).
   - 속도 한계 곡선 위($L=U$)에서는 허용 원뿔이 **단 하나의 접선 벡터**로 붕괴합니다.

2. **왜 시간최적 궤적은 항상 최대 가속 $U$와 최대 감속 $L$만 오가는 뱅-뱅(Bang–Bang)인가?**
   총 이동 시간 $T$를 경로 매개변수 $s$에 대한 적분으로 변수 치환합니다($dt = \frac{ds}{\dot{s}}$).

$$T = \int_{0}^{T} 1\,dt = \int_{0}^{1} \frac{dt}{ds}\,ds = \int_{0}^{1} \frac{1}{\dot{s}(s)}\,ds$$

피적분 함수 $\dot{s}(s)^{-1}$을 최소화하려면 **모든 $s \in [0, 1]$에서 위상평면 곡선 $\dot{s}(s)$의 높이를 가능한 한 최대한 높게 띄워야** 합니다! 만약 어떤 구간에서 $L < \ddot{s} < U$인 내부 가속도를 쓰고 있다면 그 구간에서 $\ddot{s}$를 더 높여 곡선을 위로 끌어올림으로써 이동 시간 $T$를 엄밀히 더 줄일 수 있습니다. 따라서 시간최적 궤적은 항상 **$\ddot{s} = U(s,\dot{s})$(최대 가속)와 $\ddot{s} = L(s,\dot{s})$(최대 감속) 사이를 스위칭하는 뱅-뱅 제어**로만 구성됩니다(단, 특이 호인 영관성 구간 제외).

#### Step 4: 전방–후방 뱅-뱅 적분 알고리즘 (Forward–Backward Integration Algorithm)
단순한 경우(속도 한계 곡선이 높을 때)는 $(0,0)$에서 $\ddot{s}=U$로 전방 적분한 곡선과 $(1,0)$에서 $\ddot{s}=L$로 후방 적분한 곡선의 **단일 교점 $s^*$**에서 한 번만 스위칭하면 끝납니다. 그러나 커브가 급해 속도 한계 곡선이 아래로 푹 꺼져 있다면(그림 1 우측), 전방 적분 곡선이 후방 곡선 $F$를 만나기 전에 속도 한계 곡선과 충돌합니다! 이때 다음 6단계 알고리즘으로 모든 스위칭점 $S = \{s_1, s_2, \dots\}$을 정확히 찾습니다.

1. **초기화**: 스위칭 리스트 $S = \{\}$, 카운터 $i = 0$, 현재 시작점 $(s_0, \dot{s}_0) = (0, 0)$.
2. **최종 제동 곡선 $F$ 구축**: 종점 $(1, 0)$에서 최대 감속 $\ddot{s} = L(s,\dot{s})$을 **시간 역방향(Backward)**으로 적분하여 속도 한계 곡선($L > U$)이나 $s=0$에 닿을 때까지 곡선 $F$를 그립니다.
3. **최대 가속 전방 적분**: $(s_i, \dot{s}_i)$에서 최대 가속 $\ddot{s} = U(s,\dot{s})$을 **전방(Forward)**으로 적분해 곡선 $A_i$를 생성합니다.
   - 만약 $A_i$가 속도 한계 곡선에 닿기 전에 **$F$와 교차**하면, 교점을 스위칭점(가속→감속)으로 $S$에 추가하고 **알고리즘 종료**!
   - 대신 **속도 한계 곡선과 $(s_{\text{lim}}, \dot{s}_{\text{lim}})$에서 충돌**하면 4단계로 이동합니다.
4. **접점(Tangent Point) $(s_{\text{tan}}, \dot{s}_{\text{tan}})$ 탐색**:
   - **이진 탐색 방식(교재 9.4.2)**: $s = s_{\text{lim}}$에서 속도 $\dot{s}' \in [0, \dot{s}_{\text{lim}}]$을 이진 탐색하며 $\ddot{s} = L(s,\dot{s})$을 전방 적분했을 때, 속도 한계 곡선을 뚫고 나가지도 않고 $\dot{s}=0$에 떨어지지도 않으면서 **정확히 스치고 지나가는 접점 $(s_{\text{tan}}, \dot{s}_{\text{tan}})$**을 찾습니다.
   - **직접 접선 조건 탐색(Shiller–Lu 변형, 교재 9.4.3)**: 속도 한계 곡선 $\dot{s}_{\text{lim}}(s)$ 위에서 유일한 허용 벡터 $(\dot{s}, U=L)$의 기울기가 곡선의 기울기 $\frac{d\dot{s}_{\text{lim}}}{ds}$와 일치하는 점(접선 조건)을 직접 찾습니다.
5. **감속 곡선 역적분 (가속→감속 스위칭점 $s_1$ 발견)**: 접점 $(s_{\text{tan}}, \dot{s}_{\text{tan}})$에서 최대 감속 $\ddot{s} = L(s,\dot{s})$을 **역방향(Backward)**으로 적분하여 이전 가속 곡선 $A_i$와 만나는 교점 $(s_{i+1}, \dot{s}_{i+1})$을 찾아 $S$에 추가합니다(가속→감속 전환점).
6. **접점에서 재가속 (감속→가속 스위칭점 $s_2$ 등록)**: $(s_{\text{tan}}, \dot{s}_{\text{tan}})$을 $S$에 추가하고(감속→가속 전환점), 새 시작점을 $(s_{\text{tan}}, \dot{s}_{\text{tan}})$으로 설정한 뒤 **3단계로 복귀**하여 $F$와 만날 때까지 반복합니다!

- **실무 적용 시 핵심 주의점 (Assumptions & Caveats)**:
  1. **피드백 제어 여유(Control Margin) 전무**: 시간최적 궤적은 매 순간 최소 하나 이상의 구동기가 **100% 토크 포화** 상태입니다. 모델 오차나 외란으로 로봇이 경로에서 조금만 벗어나도 피드백 제어기가 교정할 여유 토크가 전혀 없으므로, 실무에서는 실제 토크 한계의 70~80% 정도로 보수적 상한을 두어 TOPP를 풉니다.
  2. **불연속 토크·가속도**: 뱅-뱅 스위칭점에서 토크가 계단형으로 급변하므로 진동을 피하려면 토크 변화율($\dot{\tau}$) 제약이나 스무딩을 추가해야 합니다(현대 TOPP-RA / 볼록 최적화 확장).
  3. **정적 자세 유지 가정**: 위 기본 알고리즘은 모든 $s$에서 $\dot{s}=0$일 때 중력을 버틸 수 있다고 가정하지만, 약한 구동기로 무거운 팔을 휘둘러 올리는(Swing-Up) 경우에는 운동량($\dot{s} > 0$)을 이용해야만 통과 가능한 구간이 생길 수 있습니다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. $SE(3)$ 스크류 보간 $X(s) = X_{\text{start}}\exp(\log(X_{\text{start}}^{-1} X_{\text{end}})s)$에서 왜 행렬 지수를 $X_{\text{start}}$의 오른쪽(Post-Multiply)에 곱해야 하며, 왼쪽(Pre-Multiply)에 곱하면 식이 어떻게 바뀌는가?**
> - *생각해볼 점*: 만약 공간 프레임 $\{s\}$ 기준의 스크류 트위스트를 쓰고 싶다면 $X_{\text{start}}^{-1} X_{\text{end}}$ 대신 무엇의 로그를 취해 어느 쪽에 곱해야 $X(0)=X_{\text{start}}, X(1)=X_{\text{end}}$가 성립하며, 두 경로는 기하학적으로 같을까요 다를까요?
> - *핵심 힌트 및 해설*: $X_{\text{start}}^{-1} X_{\text{end}}$는 $\{\text{start}\}$ 프레임에서 본 상대 변환이므로 그 로그는 바디(시작) 프레임 기준 트위스트입니다. 반면 공간 프레임 $\{s\}$ 기준 트위스트는 $X_{\text{end}} X_{\text{start}}^{-1}$의 로그이며, 이때는 **좌측 곱** $X_{\text{left}}(s) = \exp(\log(X_{\text{end}} X_{\text{start}}^{-1})s)\,X_{\text{start}}$로 씁니다! 흥미롭게도 행렬 지수의 켤레 항등식 $A \exp(B) A^{-1} = \exp(A B A^{-1})$을 적용하면 $X_{\text{start}} \exp(\log(X_{\text{start}}^{-1} X_{\text{end}})s) = \exp(X_{\text{start}} \log(X_{\text{start}}^{-1} X_{\text{end}}) X_{\text{start}}^{-1}\,s) X_{\text{start}} = \exp(\log(X_{\text{end}} X_{\text{start}}^{-1})s) X_{\text{start}}$가 항등적으로 성립합니다. 즉, **좌측 곱과 우측 곱 공식은 기하학적으로 100% 동일한 스크류 경로**를 생성합니다! 단, $X_{\text{start}}^{-1} X_{\text{end}}$의 로그를 잘못해서 왼쪽에 곱하면 $s=1$에서 $X_{\text{start}}^{-1} X_{\text{end}} X_{\text{start}} \neq X_{\text{end}}$가 되어 목표점에 아예 도달하지 못합니다.

> **고민 2. 같은 이동 시간 $T$에 대해 5차 다항식(Quintic)의 최고 속도($\frac{15}{8T}$)는 3차 다항식(Cubic, $\frac{3}{2T}$)보다 $25\%$ 크지만, 최대 가속도는 오히려 5차($\frac{10}{\sqrt{3}T^2} \approx \frac{5.77}{T^2}$)가 3차($\frac{6}{T^2}$)보다 작다! 직관적으로 왜 이런 일이 가능한가?**
> - *생각해볼 점*: 5차 다항식은 출발과 도착 순간 가속도가 0에서 천천히 출발하므로 중간에 더 세게 가속해야 할 것 같은데, 왜 최대 가속도 피크 값은 오히려 3차보다 낮을까요?
> - *핵심 힌트 및 해설*: 3차 다항식의 가속도 $\ddot{s}(t) = \frac{6}{T^2} - \frac{12}{T^3}t$는 **삼각형(직선 감소)** 모양이라 $t=0$에서 뾰족하게 $\frac{6}{T^2}$를 찍자마자 곧바로 선형으로 떨어집니다. 반면 5차 다항식의 가속도는 **부드러운 종(포물선형) 모양**으로 $t \approx 0.211 T$ 부근에서 넓고 완만한 봉우리를 유지하며, 가속 구간 $[0, T/2]$ 전체의 넓이(즉, $\dot{s}(T/2) = \int_0^{T/2}\ddot{s}\,dt$)를 비교하면 3차는 $\frac{1}{2} \cdot \frac{T}{2} \cdot \frac{6}{T^2} = \frac{1.5}{T}$, 5차는 종 모양 면적이 더 통통해 더 낮은 피크($5.77/T^2$)로도 더 큰 최고 속도($1.875/T$)를 만들어 냅니다! 즉, **5차 다항식은 저크가 유한할 뿐 아니라 최대 가속도 요구치까지 줄여주는** 우수한 성질을 지닙니다(단, 최고 속도는 더 높으므로 속도 한계는 더 빡빡해짐).

> **고민 3. 시간최적 시간할당의 경로 동역학 $m(s)\ddot{s} + c(s)\dot{s}^2 + g(s) = \tau$에서, 직선 경로($\theta''(s) = 0$)임에도 $c(s) \neq 0$이 되는 이유는 무엇이며, 반대로 2축 직교 로봇(PP, $M=\text{const}, \Gamma=0$)에서도 원호 경로를 따라가면 $c(s) \neq 0$이 되는 이유는 무엇인가?**
> - *생각해볼 점*: $c(s) = M(\theta(s))\theta''(s) + (\theta'(s))^\top \Gamma(\theta(s))\theta'(s)$의 두 항이 각각 어떤 물리적 원천에서 나오는지 극단적 두 사례로 분해해 보세요!
> - *핵심 힌트 및 해설*:
>   1. **다관절 회전 로봇의 관절 직선 경로 ($\theta'' = 0$, $\Gamma \neq 0$)**: 관절 공간에서는 직선이지만 말단과 링크들은 회전 운동을 하므로 링크 자체의 원심력·코리올리 항 $(\theta')^\top \Gamma(\theta)\theta'$이 살아남아 $c(s) \neq 0$이 됩니다.
>   2. **평면 직교(Cartesian) PP 로봇의 원호 경로 ($\Gamma = 0$, $\theta'' \neq 0$)**: 로봇 자체의 질량 행렬은 상수 $M = \text{diag}(m_x, m_y)$라 코리올리/원심력 $\Gamma=0$이지만, 반지름 $R$인 원호 경로를 따라가므로 기하학적 곡률 $\theta''(s) \neq 0$이 존재합니다! 이때 $M\theta''(s)\dot{s}^2$은 정확히 원운동의 **구심력 $m v^2 / R$**을 나타내며, 이것이 코너링 최고 속도 $\dot{s}_{\text{lim}}(s)$를 결정합니다(자동차가 커브길에서 마찰력 한계 때문에 속도를 줄여야 하는 원리와 100% 동일!).

> **고민 4. 위상평면 속도 한계 곡선 $\dot{s}_{\text{lim}}(s)$ 위에서 왜 아무 점이나 시간최적 궤적이 스치고 지나갈 수 없고, 오직 허용 벡터가 곡선에 접하는(Tangential) 점 $(s_{\text{tan}}, \dot{s}_{\text{tan}})$만 가능한가?**
> - *생각해볼 점*: 속도 한계 곡선 위의 어떤 점 $p$에서 유일한 허용 벡터 $(\dot{s}, L=U)$가 곡선의 위쪽(비허용 영역 방향)을 가리키거나 아래쪽을 가리킨다고 가정해 보세요. 곡선 위를 따라 계속 주행할 수 있을까요?
> - *핵심 힌트 및 해설*:
>   - 허용 벡터가 **위쪽(비허용 영역)**을 가리키면: 그 점에 도달하는 순간 다음 무한소 시간 $dt$ 뒤에 반드시 비허용 영역($L>U$)으로 뚫고 들어가 버리므로 물리적으로 도달해서는 안 되는 점입니다.
>   - 허용 벡터가 **아래쪽(허용 영역 내부)**을 가리키면: 반대로 시간 역방향으로 거슬러 올라가면 방금 전에 비허용 영역에서 내려왔다는 뜻이므로, 허용 영역 안에서 출발해 그 점에 도달하는 것 자체가 불가능합니다!
>   - 따라서 허용 영역 안에서 접근해 속도 한계 곡선에 닿았다가 다시 허용 영역으로 빠져나갈 수 있는 유일한 기하학적 조건은 **유일한 허용 벡터가 속도 한계 곡선에 정확히 접하는(Tangential) 임계점**뿐입니다! 이것이 Shiller–Lu 알고리즘이 이진 탐색 없이 접선 조건만으로 모든 후보 스위칭점을 찾아내는 원리입니다.

> **고민 5. 시간최적 시간할당의 치명적 단점인 "스위칭 시 토크 불연속 & 100% 포화"를 현대 로보틱스(예: TOPP-RA, 볼록 최적화)는 어떻게 확장·개선하는가?**
> - *생각해볼 점*: 경로 동역학 식 $m(s)\ddot{s} + c(s)\dot{s}^2 + g(s) = \tau$를 자세히 보면, 상태 변수를 $\dot{s}$ 대신 **$x(s) \triangleq \dot{s}^2$**로 치환하고 제어 변수를 **$u(s) \triangleq \ddot{s}$**로 두면 동역학과 제약식이 어떤 수학적 구조를 띠게 될까요?
> - *핵심 힌트 및 해설*: **매우 놀라운 볼록화(Convexification, Verscheure et al., 2009 / Pham & Pham, 2018 TOPP-RA)**가 일어납니다! $\frac{dx}{ds} = \frac{d(\dot{s}^2)}{ds} = 2\dot{s}\frac{d\dot{s}}{ds} = 2\ddot{s} = 2u(s)$로 **완전한 선형 미분방정식**이 되고, 토크 식 $\tau(s) = m(s)u(s) + c(s)x(s) + g(s)$도 $(x, u)$에 대해 **완전 선형**이 됩니다! 게다가 목적함수 $T = \int_0^1 x(s)^{-1/2}\,ds$는 $x > 0$에서 **엄밀 볼록(Strictly Convex)** 함수입니다! 따라서 다관절 로봇의 시간최적 궤적 문제는 사실 **전역 최적해가 보장되는 볼록 최적화(SOCP/LP)** 문제로 정확히 변환되며, 여기에 에너지 소비($\int \tau^\top \tau\,dt$)나 토크 변화율($|\dot{\tau}| \le \dot{\tau}_{\max}$) 정규화 항을 추가해 부드럽고 실전적인 최적 궤적을 밀리초 단위로 풀 수 있습니다!

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **충돌 회피 모션 계획([[book-modern-robotics-ch10]])과의 파이프라인**: 실제 로봇 파이프라인은 **Ch. 10(RRT / PRM 등 샘플링 기반 계획기로 충돌 없는 경로 $\theta(s)$ 생성) → 경로 평활화(B-spline/Shortcut) → Ch. 9(시간 할당 $s(t)$ 또는 TOPP로 동역학·토크 한계를 만족하는 시간 궤적 $\theta(t)$ 생성) → Ch. 11(피드백+피드포워드 제어기로 추종)**의 3단 계층 구조를 따릅니다.
- **최적 제어 · MPC([[paper-2021-berberich-data-driven-mpc]]) 및 안전 필터([[paper-2019-ames-cbf-theory]])**: 본 챕터의 TOPP는 사전에 고정된 경로 위에서 시간 최적화를 푸는 오프라인 궤적 생성기인 반면, 동적 환경에서 매 스텝 재계획하며 상태·입력 제약을 온라인으로 만족시키는 확장이 **MPC**이며, 생성된 명목 궤적에 안전 집합 불변성을 덧씌우는 것이 **CBF-QP**입니다.
- **모방학습 · Diffusion Policy([[paper-2024-chi-diffusion-policy]])와의 대비**: 고전적 궤적 생성은 명시적 다항식/스크류/동역학 모델로 단일 점대점·경유점 궤적을 생성하는 반면, [[paper-2024-chi-diffusion-policy]]는 비정형 다중모달 조작 태스크에서 시각 관측에 조건화된 행동 궤적 청크(Action Chunk) 분포 자체를 확산 모델로 직접 생성합니다.

---

## 7. 핵심 정리 체크리스트
- [ ] 궤적 $\theta(t) = \theta(s(t))$의 연쇄 법칙 $\dot{\theta} = \theta'\dot{s}$, $\ddot{\theta} = \theta'\ddot{s} + \theta''\dot{s}^2$을 유도하고, 관절 공간 직선 경로와 작업 공간 직선 경로의 장단점(볼록성·특이점)을 비교할 수 있다.
- [ ] $SE(3)$ 스크류 보간 $X(s) = X_{\text{start}}\exp(\log(X_{\text{start}}^{-1} X_{\text{end}})s)$과 병진·회전 분리 보간의 수식 및 기하학적 차이를 설명할 수 있다.
- [ ] 3차(Cubic)와 5차(Quintic) 다항식 시간 할당의 계수를 경계 조건으로부터 직접 유도하고, 사다리꼴 및 7단계 S-커브 프로파일과 연속성·저크·최고 속도·가속도 특성을 비교할 수 있다.
- [ ] 로봇 동역학에 $\theta(s(t))$를 대입해 1차원 경로 동역학 $m(s)\ddot{s} + c(s)\dot{s}^2 + g(s) = \tau$와 허용 가속도 구간 $L(s,\dot{s}) \le \ddot{s} \le U(s,\dot{s})$을 유도할 수 있다.
- [ ] $(s, \dot{s})$ 위상평면에서 $T = \int_0^1 \dot{s}^{-1} ds$로부터 뱅-뱅 최적성을 설명하고, 속도 한계 곡선 및 접점 $(s_{\text{tan}}, \dot{s}_{\text{tan}})$을 이용한 전방–후방 적분 알고리즘의 6단계를 추적할 수 있다.
