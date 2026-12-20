---
id: "book-modern-robotics-ch11"
type: "book_chapter"
book_title: "Modern Robotics: Mechanics, Planning, and Control"
chapter: "Ch. 11"
title: "Ch. 11 로봇 제어 (Robot Control: 오차 동역학 · Computed Torque · 힘/하이브리드/임피던스 제어)"
authors: ["Kevin M. Lynch", "Frank C. Park"]
year: 2017
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/lynch_park_2017_modern_robotics.pdf"
method: ["control-nonlinear", "control-wbc"]
platform: ["general", "manipulator"]
system_scale: ["single-agent"]
task: ["foundation", "manipulation"]
keywords: ["Error Dynamics", "PID Control", "Routh-Hurwitz", "SE(3) Task-Space Control", "PD Plus Gravity Compensation", "LaSalle Invariance Principle", "Computed Torque Control", "Feedback Linearization", "Hybrid Motion-Force Control", "Impedance Control", "Admittance Control"]
summary: "선형 오차 동역학(2차 과도응답·3차 PID 안정성 조건), 관절/SE(3) 작업공간 속도제어, PD+중력보상의 리아푸노프-라살 전역 안정성 증명, 계산 토크(역동역학 피드백 선형화) 제어, 동역학 정합 투영행렬 P(θ) 기반 하이브리드 모션-힘 제어, 임피던스 대 어드미턴스 제어를 수식 중심으로 심층 전개"
relations:
  - target: "book-modern-robotics-ch08"
    type: "builds_on"
    label: "역동역학 피드백 선형화"
  - target: "book-modern-robotics-ch09"
    type: "builds_on"
    label: "목표 궤적 추종"
---

## 1. 챕터 핵심 요약
> Ch. 8의 라그랑주/뉴턴-오일러 동역학과 Ch. 9–10의 목표 궤적이 주어졌을 때, **Ch. 11은 실제 로봇 구동기에 인가할 속도 또는 토크 명령을 계산하는 피드백 제어(Feedback Control) 체계**를 완성한다. 핵심 철학은 "비선형·다관절 결합 동역학을 피드백과 모델 보상으로 원하는 **선형 오차 동역학(Linear Error Dynamics)**으로 빚어내는 것"이다. 2차·3차 오차 미분방정식의 과도응답·정상상태 오차·Routh–Hurwitz 안정성 해석에서 출발해, $SE(3)$ 다양체 위 속도 제어, **PD + 중력보상**의 리아푸노프–라살(Krasovskii–LaSalle) 전역 안정성 증명, **계산 토크(Computed Torque / 피드백 선형화)** 제어, 그리고 환경 접촉 시 힘과 운동을 동역학적으로 직교 분리하는 **하이브리드 모션-힘 제어**와 **임피던스/어드미턴스 제어**까지 일관된 수학적 틀로 유도한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 11 Computed Torque 및 하이브리드 모션-힘 제어 폐루프 블록다이어그램">
    <defs>
      <marker id="arr11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Top Band: Computed Torque Feedback Linearization -->
    <rect x="14" y="12" width="832" height="162" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="28" y="34" font-size="12.5" font-weight="700" fill="#0f172a">A. 계산 토크 제어 (Computed Torque / 역동역학 피드백 선형화 루프)</text>

    <!-- Reference Input -->
    <rect x="26" y="54" width="96" height="58" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="74" y="76" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">목표 궤적</text>
    <text x="74" y="96" text-anchor="middle" font-size="11" fill="#1e40af">θ_d, θ̇_d, θ̈_d</text>

    <!-- Error Sum -->
    <circle cx="164" cy="83" r="14" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
    <text x="164" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Σ</text>
    <text x="145" y="74" font-size="10.5" fill="#0f172a">+</text>
    <text x="152" y="109" font-size="11" fill="#dc2626">−</text>
    <line x1="122" y1="83" x2="150" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>

    <!-- Feedforward branch for ddtheta_d -->
    <polyline points="74,54 74,44 362,44 362,69" fill="none" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arr11)"/>
    <text x="220" y="39" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">피드포워드 가속도 θ̈_d</text>

    <!-- PID block -->
    <rect x="206" y="57" width="122" height="52" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>
    <text x="267" y="78" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">선형 PID 피드백</text>
    <text x="267" y="97" text-anchor="middle" font-size="10.5" fill="#047857">K_p θ_e + K_i∫ + K_d θ̇_e</text>
    <line x1="178" y1="83" x2="206" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>
    <text x="192" y="76" text-anchor="middle" font-size="10" fill="#475569">θ_e</text>

    <!-- Accel Sum -->
    <circle cx="362" cy="83" r="14" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
    <text x="362" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Σ</text>
    <line x1="328" y1="83" x2="348" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>

    <!-- M_tilde block -->
    <rect x="404" y="57" width="96" height="52" rx="8" fill="#fff7ed" stroke="#ea580c" stroke-width="1.8"/>
    <text x="452" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412">M̃(θ) · (·)</text>
    <text x="452" y="97" text-anchor="middle" font-size="10" fill="#c2410c">관성 행렬 스케일</text>
    <line x1="376" y1="83" x2="404" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>
    <text x="390" y="75" text-anchor="middle" font-size="10" fill="#475569">θ̈_cmd</text>

    <!-- Torque Sum -->
    <circle cx="534" cy="83" r="14" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
    <text x="534" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Σ</text>
    <line x1="500" y1="83" x2="520" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>

    <!-- h_tilde block -->
    <rect x="478" y="122" width="112" height="34" rx="7" fill="#fff7ed" stroke="#ea580c" stroke-width="1.5"/>
    <text x="534" y="143" text-anchor="middle" font-size="11" font-weight="600" fill="#9a3412">비선형 보상 h̃(θ, θ̇)</text>
    <line x1="534" y1="122" x2="534" y2="97" stroke="#ea580c" stroke-width="1.6" marker-end="url(#arr11)"/>

    <!-- Disturbance injection -->
    <text x="580" y="56" text-anchor="middle" font-size="10" font-weight="600" fill="#dc2626">외란 τ_dist</text>
    <line x1="580" y1="60" x2="580" y2="81" stroke="#dc2626" stroke-width="1.5" marker-end="url(#arr11)"/>

    <!-- Robot Dynamics Plant -->
    <rect x="614" y="53" width="176" height="60" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
    <text x="702" y="76" text-anchor="middle" font-size="11.5" font-weight="700" fill="#991b1b">로봇 플랜트 (Ch. 8)</text>
    <text x="702" y="96" text-anchor="middle" font-size="11" fill="#b91c1c">M(θ)θ̈ + h(θ, θ̇) = τ</text>
    <line x1="548" y1="83" x2="614" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>
    <text x="564" y="75" font-size="10.5" font-weight="600" fill="#334155">τ</text>

    <!-- Output & Feedback line -->
    <line x1="790" y1="83" x2="834" y2="83" stroke="#334155" stroke-width="1.6" marker-end="url(#arr11)"/>
    <text x="816" y="74" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">θ, θ̇</text>
    <polyline points="810,83 810,164 164,164 164,97" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arr11)"/>
    <line x1="590" y1="164" x2="590" y2="139" stroke="#ea580c" stroke-width="1.3"/>
    <line x1="452" y1="164" x2="452" y2="109" stroke="#ea580c" stroke-width="1.3" stroke-dasharray="3 2" marker-end="url(#arr11)"/>

    <!-- Bottom Band: Interaction Control Spectrum -->
    <rect x="14" y="188" width="832" height="128" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.8"/>
    <text x="28" y="210" font-size="12.5" font-weight="700" fill="#5b21b6">B. 환경 접촉 상호작용 제어 스펙트럼 (모션 ↔ 하이브리드 ↔ 임피던스 / 어드미턴스)</text>

    <rect x="28" y="224" width="246" height="78" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
    <text x="151" y="244" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">하이브리드 모션-힘 제어</text>
    <text x="151" y="264" text-anchor="middle" font-size="10.5" fill="#334155">P = I − Aᵀ(AΛ⁻¹Aᵀ)⁻¹AΛ⁻¹</text>
    <text x="151" y="282" text-anchor="middle" font-size="10" fill="#1d4ed8">P(모션 공간) ⊕ (I−P)(구속 힘 공간)</text>

    <rect x="304" y="224" width="252" height="78" rx="8" fill="#ffffff" stroke="#059669" stroke-width="1.5"/>
    <text x="430" y="244" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065f46">임피던스 제어 (Z(s) = F/X)</text>
    <text x="430" y="264" text-anchor="middle" font-size="10.5" fill="#334155">측정: 변위 x, ẋ → 출력: 토크 τ</text>
    <text x="430" y="282" text-anchor="middle" font-size="10" fill="#047857">저임피던스·역구동성(Backdrivable) 팔 강점</text>

    <rect x="586" y="224" width="244" height="78" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="1.5"/>
    <text x="708" y="244" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">어드미턴스 제어 (Y(s) = X/F)</text>
    <text x="708" y="264" text-anchor="middle" font-size="10.5" fill="#334155">측정: 손목 힘 f_ext → 출력: 가속도 ẍ_d</text>
    <text x="708" y="282" text-anchor="middle" font-size="10" fill="#c2410c">고감속비(고임피던스) 산업용 팔 강점</text>

    <line x1="274" y1="263" x2="304" y2="263" stroke="#7c3aed" stroke-width="1.5" marker-start="url(#arr11)" marker-end="url(#arr11)"/>
    <line x1="556" y1="263" x2="586" y2="263" stroke="#7c3aed" stroke-width="1.5" marker-start="url(#arr11)" marker-end="url(#arr11)"/>
  </svg>
  <p class="diagram-caption">그림 1. (A) 역동역학 피드백 선형화(Computed Torque) 폐루프 구조와 외란 주입 지점, (B) 환경 접촉 시 하이브리드·임피던스·어드미턴스 제어 스펙트럼</p>
</div>

## 3. 개념적 동기 및 물리적 직관
로봇 제어의 근본 제약은 역학 법칙이 부과하는 **힘-운동 배타성**이다: **동일한 방향에서 로봇은 위치(운동)와 힘을 동시에 독립적으로 제어할 수 없다.** 로봇이 위치를 강제하면 환경이 반력을 결정하고, 로봇이 힘을 강제하면 환경이 변위를 결정한다.

- **왜 단순 개루프(피드포워드)만으로는 부족한가?**: 링크 질량·마찰·외란의 미세 오차만 있어도 가속도 오차가 두 번 적분되어 위치 오차가 시간에 따라 발산한다.
- **왜 단순 독립 관절 PID만으로는 부족한가?**: 다관절 매니퓰레이터의 질량 행렬 $M(\theta)$은 비대각 결합(Coupling)과 형상 의존성을 가지며, 코리올리/중력 항 $h(\theta,\dot\theta)$이 강한 비선형성을 만든다. 모델 기반 피드백 선형화를 결합해야 전 작업 영역에서 일관된 응답 속도와 감쇠비를 얻을 수 있다.

| 기호 | 차원 | 의미 및 단위 |
| :--- | :---: | :--- |
| $\theta_e = \theta_d - \theta$ | $\mathbb{R}^n$ | 관절 위치/각도 추종 오차 ($\text{rad}$ 또는 $\text{m}$) |
| $\zeta, \omega_n, \omega_d$ | $\mathbb{R}_+$ | 감쇠비(무차원), 고유진동수($\text{rad/s}$), 감쇠진동수 $\omega_n\sqrt{1-\zeta^2}$ |
| $X, X_d \in SE(3)$ | $4\times 4$ | 실제 및 목표 말단 자세(동차변환행렬) |
| $X_e \in \mathbb{R}^6$ | $\mathbb{R}^6$ | $[X_e] = \log(X^{-1}X_d) \in \mathfrak{se}(3)$로 정의되는 물체 좌표계 자세 오차 트위스트 |
| $M(\theta), h(\theta,\dot\theta)$ | $\mathbb{R}^{n\times n}, \mathbb{R}^n$ | 관절 공간 질량 행렬 및 코리올리·원심·중력·마찰 합벡터 ($\tilde{M}, \tilde{h}$는 모델 추정치) |
| $\Lambda(\theta), \eta(\theta, \mathcal{V}_b)$ | $\mathbb{R}^{6\times 6}, \mathbb{R}^6$ | 작업 공간 유효 관성 행렬 및 비선형 렌치 항 ($\mathcal{F}_b = \Lambda\dot{\mathcal{V}}_b + \eta$) |
| $A(\theta), P(\theta)$ | $\mathbb{R}^{k\times 6}, \mathbb{R}^{6\times 6}$ | 강체 환경 파피안 속도 구속 행렬($A\mathcal{V}=0$) 및 동역학 정합 투영 행렬 |
| $M_d, B_d, K_d$ | $\mathbb{R}^{n\times n} \succ 0$ | 임피던스/어드미턴스 제어의 목표 가상 질량·감쇠·강성 행렬 |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 선형 오차 동역학 (Linear Error Dynamics)과 안정성 기준
단일 관절 오차 $\theta_e(t) = \theta_d(t) - \theta(t)$의 $p$차 선형 상미분방정식 $a_p \theta_e^{(p)} + \dots + a_1 \dot\theta_e + a_0 \theta_e = 0$ (정규화 계수 $a'_i = a_i / a_p$)은 상태 벡터 $x = [\theta_e, \dot\theta_e, \dots, \theta_e^{(p-1)}]^\top$을 도입해 $\dot{x} = Ax$ (해 $x(t) = e^{At}x(0)$)로 변환되며, 특성방정식은 다음과 같다.

$$\det(sI - A) = s^p + a'_{p-1} s^{p-1} + \dots + a'_1 s + a'_0 = 0$$

모든 특성근 $s_i$가 좌반평면($\mathrm{Re}(s_i) < 0$)에 놓일 때 오차 동역학은 지수 안정(Exponentially Stable)이다.
- **Routh–Hurwitz 안정성 필요충분조건**:
  - $p = 1$: $a'_0 > 0$.
  - $p = 2$: $a'_1 > 0,\; a'_0 > 0$.
  - $p = 3$: $a'_2 > 0,\; a'_1 > 0,\; a'_0 > 0$ **그리고** $a'_2 a'_1 > a'_0$.

#### 2차 표준 오차 동역학의 단계별 해석 (Eq. 11.8–11.10)
질량-스프링-댐퍼 $m\ddot\theta_e + b\dot\theta_e + k\theta_e = 0$을 정규화하면 표준 2차 오차 동역학을 얻는다.

$$\ddot\theta_e + 2\zeta\omega_n \dot\theta_e + \omega_n^2 \theta_e = 0, \qquad \omega_n = \sqrt{\frac{k}{m}}, \qquad \zeta = \frac{b}{2\sqrt{km}}$$

특성방정식 $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$의 두 근은 $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$이며, 단위 초기 오차($\theta_e(0) = 1,\; \dot\theta_e(0) = 0$)에 대한 해석적 응답은 감쇠비 $\zeta$에 따라 3가지로 갈린다.

1. **과감쇠 (Overdamped, $\zeta > 1$)**: 서로 다른 음의 실근 $s_1, s_2$, 느린 시정수 $\tau_1 = -1/s_1$이 응답 속도를 지배. 오버슈트 $0\%$.

$$\theta_e(t) = c_1 e^{s_1 t} + c_2 e^{s_2 t}, \qquad c_1 = \frac{1}{2} + \frac{\zeta}{2\sqrt{\zeta^2 - 1}},\quad c_2 = \frac{1}{2} - \frac{\zeta}{2\sqrt{\zeta^2 - 1}}$$

2. **임계감쇠 (Critically Damped, $\zeta = 1$)**: 중근 $s_{1,2} = -\omega_n$, 오버슈트 없이 가장 빠른 무진동 수렴.

$$\theta_e(t) = (1 + \omega_n t) e^{-\omega_n t}$$

3. **부족감쇠 (Underdamped, $0 < \zeta < 1$)**: 켤레 복소근 $s_{1,2} = -\zeta\omega_n \pm j\omega_d$ ($\omega_d = \omega_n\sqrt{1-\zeta^2}$).

$$\theta_e(t) = \left(\cos\omega_d t + \frac{\zeta}{\sqrt{1-\zeta^2}}\sin\omega_d t\right) e^{-\zeta\omega_n t}$$

#### 오버슈트($M_p$)와 2% 정착시간($t_s$) 공식 유도
- **피크 시간 $t_p$ 및 오버슈트 $M_p$**: 부족감쇠 응답을 미분해 $\dot\theta_e(t) = 0$을 풀면,

$$\dot\theta_e(t) = -\frac{\omega_n^2}{\omega_d} \sin(\omega_d t)\, e^{-\zeta\omega_n t} = 0 \implies t_p = \frac{\pi}{\omega_d}$$

이 $t_p$를 $\theta_e(t)$에 대입하면 $\cos\pi = -1,\; \sin\pi = 0$이므로 최초 반대 부호 극값은 $\theta_e(t_p) = -e^{-\pi\zeta/\sqrt{1-\zeta^2}}$이 된다. 따라서 백분율 오버슈트는 오직 감쇠비 $\zeta$만의 함수다!

$$M_p = \left|\frac{\theta_{e,\min} - e_{\text{ss}}}{\theta_e(0) - e_{\text{ss}}}\right| = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)$$

($\zeta = 0.1 \Rightarrow 73\%$, $\zeta = 0.5 \Rightarrow 16\%$, $\zeta = 0.8 \Rightarrow 1.5\%$, $\zeta \ge 1 \Rightarrow 0\%$.)
- **2% 정착시간 ($t_s$)**: 포락선 $e^{-\zeta\omega_n t} = 0.02 \implies \zeta\omega_n t_s = -\ln(0.02) \approx 3.912 \approx 4$이므로,

$$t_s \approx \frac{4}{\zeta\omega_n} = 4\tau \qquad \text{(시정수 } \tau = \frac{1}{\zeta\omega_n}\text{)}$$

#### 상수 외란 $\tau_{\text{dist}}$ 하의 정상상태 오차와 3차 PID 안정성 한계 (Eq. 11.27–11.30)
단일 회전 링크 $M\ddot\theta + b\dot\theta + \tau_{\text{dist}} = \tau$ (예: 중력 $\tau_{\text{dist}} = mgr\cos\theta$)에서 정지 목표($\dot\theta_d = \ddot\theta_d = 0$)를 추종하자.
- **PD 제어 ($\tau = K_p\theta_e + K_d\dot\theta_e$)**: 오차 동역학은 $M\ddot\theta_e + (b + K_d)\dot\theta_e + K_p\theta_e = \tau_{\text{dist}}$. 정상상태($\ddot\theta_e = \dot\theta_e = 0$)에서

$$e_{\text{ss}} = \frac{\tau_{\text{dist}}}{K_p} \ne 0$$

가 남는다(정지 상태에서 중력을 버틸 토크를 만들려면 $K_p \theta_e \ne 0$이어야 하기 때문).
- **PID 제어 ($\tau = K_p\theta_e + K_i\int\theta_e dt + K_d\dot\theta_e$)**:

$$M\ddot\theta_e + (b + K_d)\dot\theta_e + K_p\theta_e + K_i\int_0^t \theta_e(\tau)\,d\tau = \tau_{\text{dist}}$$

양변을 시간 미분하면 상수 외란의 도함수 $\dot\tau_{\text{dist}} = 0$이 되어 **동차 3차 오차 동역학**으로 바뀐다!

$$M\theta_e^{(3)} + (b + K_d)\ddot\theta_e + K_p\dot\theta_e + K_i\theta_e = 0 \implies s^3 + \frac{b + K_d}{M}s^2 + \frac{K_p}{M}s + \frac{K_i}{M} = 0$$

안정하다면 정상상태에서 $\theta_e \to 0$이 되어 적분항 $K_i\int \theta_e dt$가 $\tau_{\text{dist}}$를 전담하고 **$e_{\text{ss}} = 0$**이 달성된다. 단, 3차 Routh–Hurwitz 조건 $a'_2 a'_1 > a'_0$를 적용하면 $K_i$에 **엄격한 상한**이 생긴다!

$$K_d > -b, \qquad K_p > 0, \qquad 0 < K_i < \frac{(b + K_d) K_p}{M} \quad \left(b=0\text{일 때 } K_i < \frac{K_p K_d}{M}\right)$$

근궤적(Root Locus, Fig. 11.14)에서 $K_i$를 키우면 3개 극점 중 두 복소극점이 오른쪽으로 휘다가 $K_i = (b+K_d)K_p/M$에서 허수축을 넘어 **즉시 불안정**해진다. 이 때문에 실무에서는 안정성이 최우선일 때 $K_i = 0$으로 두고 중력 보상을 쓰거나, 적분 와인드업 방지(Anti-Windup)를 반드시 적용한다.

---

### 4.2 속도 입력 모션 제어: 관절 공간 및 $SE(3)$ 작업 공간

스테퍼 모터나 속도 제어 모드 서보 드라이브처럼 관절 속도 $\dot\theta$를 직접 명령할 수 있는 경우:
- **관절 공간 피드포워드 + PI 피드백 (Eq. 11.15)**:

$$\dot\theta(t) = \dot\theta_d(t) + K_p\theta_e(t) + K_i\int_0^t \theta_e(\tau)\,d\tau$$

일정 목표 속도 $\dot\theta_d = c$에서 P 제어만 쓰면 $e_{\text{ss}} = c/K_p$의 추종 지연이 생기지만, 피드포워드 $\dot\theta_d$와 적분항 $K_i$를 더하면 동차 2차 오차 동역학 $\ddot\theta_e + K_p\dot\theta_e + K_i\theta_e = 0$ ($\omega_n = \sqrt{K_i}$, $\zeta = K_p/(2\sqrt{K_i})$)을 얻어 **임계감쇠 조건 $K_i = K_p^2 / 4$**에서 오차 $0$으로 최속 수렴한다.

#### $SE(3)$ 리 군 위 작업 공간 모션 제어 (Eq. 11.16)
말단 자세 $X(t) \in SE(3)$와 목표 자세 $X_d(t) \in SE(3)$는 행렬 리 군 원소이므로 $X_d - X$라는 단순 뺄셈은 $SE(3)$를 벗어나 수학적으로 무의미하다. 대신 물체 좌표계 $\{b\}$에서 현재 $X$를 단위 시간 안에 $X_d$로 데려가는 **트위스트 오차(Screw Error)** $X_e(t) \in \mathbb{R}^6$를 행렬 로그(Ch. 3)로 정의한다.

$$[X_e(t)] = \log\!\left(X^{-1}(t)\, X_d(t)\right) \in \mathfrak{se}(3)$$

또한 목표 궤적의 물체 트위스트 $[\mathcal{V}_d] = X_d^{-1}\dot{X}_d$는 **목표 프레임 $\{d\}$**에 표현되어 있으므로, 이를 **실제 말단 프레임 $\{b\}$**로 옮기기 위해 수반 표현 $[\mathrm{Ad}_{X^{-1}X_d}]$ (Ch. 3)를 곱해 피드포워드 항을 일치시킨다!

$$\mathcal{V}_b(t) = [\mathrm{Ad}_{X^{-1}X_d}]\,\mathcal{V}_d(t) + K_p X_e(t) + K_i \int_0^t X_e(\tau)\,d\tau$$

최종 관절 속도 명령은 물체 자코비안의 의사역행렬(Ch. 6)로 계산한다: $\dot\theta = J_b^\dagger(\theta)\mathcal{V}_b(t)$.
- **하이브리드 $(R, p)$ 분리 제어 (Eq. 11.18)와의 비교**: 위 $SE(3)$ 제어기(Eq. 11.16)는 $X$에서 $X_d$로 가는 **스크류 궤적(곡선 병진 + 동시 회전)**을 따른다(Fig. 11.10 좌). 반면 회전 오차 $\log(R^\top R_d)$와 위치 오차 $p_d - p$를 분리하면 말단 원점이 완벽한 **유클리드 직선**을 따라 이동한다(Fig. 11.10 우).

---

### 4.3 토크 입력 모션 제어: PD + 중력보상 안정성 증명과 계산 토크(Computed Torque)

다관절 매니퓰레이터 동역학 (Ch. 8):

$$\tau = M(\theta)\ddot\theta + C(\theta,\dot\theta)\dot\theta + g(\theta) = M(\theta)\ddot\theta + h(\theta,\dot\theta)$$

#### 1) PD 정지점 제어 + 중력보상: 리아푸노프 & 라살(Krasovskii–LaSalle) 전역 안정성 증명 (Eq. 11.38–11.43)
복잡한 $M(\theta), C(\theta,\dot\theta)$ 계산 없이 중력 모델 $\tilde{g}(\theta) = g(\theta)$만 정확히 보상하고 PD 제어를 적용한다($\dot\theta_d = \ddot\theta_d = 0$, $K_p, K_d \succ 0$ 대칭 양정치).

$$\tau = K_p \theta_e - K_d \dot\theta + g(\theta)$$

이를 마찰 없는 로봇 동역학에 대입하면 폐루프 동역학은 다음과 같다.

$$M(\theta)\ddot\theta + C(\theta,\dot\theta)\dot\theta = K_p \theta_e - K_d \dot\theta \quad \text{(Eq. 11.39)}$$

**단계별 전역 점근 안정성 증명 (Global Asymptotic Stability)**:
1. **리아푸노프 후보 함수(가상 총 오차 에너지) 선정**: 가상 스프링 $K_p$의 위치에너지와 로봇의 실제 운동에너지 합으로 정의한다($\dot\theta_d = 0 \implies \dot\theta_e = -\dot\theta$).

$$V(\theta_e, \dot\theta) = \frac{1}{2}\dot\theta^\top M(\theta)\dot\theta + \frac{1}{2}\theta_e^\top K_p \theta_e$$

$M(\theta) \succ 0$이고 $K_p \succ 0$이므로 $V(\theta_e, \dot\theta) \ge 0$이며, $V = 0 \iff (\theta_e, \dot\theta) = (0, 0)$이고 $\Vert(\theta_e, \dot\theta)\Vert \to \infty$일 때 $V \to \infty$ (Radially Unbounded).

2. **시간 미분 $\dot{V}$ 계산**: $\dot\theta_e = -\dot\theta$와 대칭성($K_p = K_p^\top,\; M = M^\top$)을 사용한다.

$$\dot{V} = \dot\theta^\top M(\theta)\ddot\theta + \frac{1}{2}\dot\theta^\top \dot{M}(\theta)\dot\theta - \dot\theta^\top K_p \theta_e$$

3. **폐루프 동역학 (Eq. 11.39) 대입**: $M(\theta)\ddot\theta = K_p\theta_e - K_d\dot\theta - C(\theta,\dot\theta)\dot\theta$를 치환한다.

$$\dot{V} = \dot\theta^\top \bigl(K_p\theta_e - K_d\dot\theta - C(\theta,\dot\theta)\dot\theta\bigr) + \frac{1}{2}\dot\theta^\top \dot{M}(\theta)\dot\theta - \dot\theta^\top K_p\theta_e$$

4. **Ch. 8 핵심 성질 ($\dot{M} - 2C$ 반대칭성) 적용**: $\dot\theta^\top K_p \theta_e$ 항이 정확히 상쇄되고, Proposition 8.1.2에 의해 $\dot{M}(\theta) - 2C(\theta,\dot\theta)$가 반대칭(Skew-Symmetric) 행렬이므로 임의의 벡터 $\dot\theta$에 대해 이차형식 $\frac{1}{2}\dot\theta^\top(\dot{M} - 2C)\dot\theta \equiv 0$이 항등적으로 사라진다!

$$\dot{V} = -\dot\theta^\top K_d \dot\theta + \underbrace{\frac{1}{2}\dot\theta^\top \bigl(\dot{M}(\theta) - 2C(\theta,\dot\theta)\bigr)\dot\theta}_{=\, 0} = -\dot\theta^\top K_d \dot\theta \le 0$$

5. **Krasovskii–LaSalle 불변성 원리(Invariance Principle) 완성**: $\dot{V}$는 $\theta_e$에 대해 음정치(Negative Definite)가 아니라 **음반정치(Negative Semidefinite)**이므로 ($\dot\theta = 0, \theta_e \ne 0$에서도 $\dot{V} = 0$), 리아푸노프 직접법만으로는 안정성(Stability)까지만 보장된다. 여기서 **$\dot{V} \equiv 0$인 집합 $S = \{(\theta_e, \dot\theta) \mid \dot\theta = 0\}$ 안의 최대 불변 집합(Largest Invariant Set)**을 찾는다:
   - 궤적이 $S$ 안에 머물려면 모든 시간에서 $\dot\theta \equiv 0 \implies \ddot\theta \equiv 0$이어야 한다.
   - 이를 폐루프 동역학 (Eq. 11.39)에 대입하면 $0 + 0 = K_p\theta_e - 0 \implies K_p\theta_e = 0$.
   - $K_p \succ 0$(가역)이므로 **$\theta_e = 0$이 유일한 불변점**이다!
   - 따라서 LaSalle 불변성 원리에 의해 **임의의 초기 상태 $(\theta(0), \dot\theta(0))$에서 로봇은 반드시 전역적으로 $(\theta_e, \dot\theta) = (0, 0)$에 수렴**한다! $\blacksquare$

#### 2) 계산 토크 제어 (Computed Torque Control / 역동역학 피드백 선형화, Eq. 11.35 & 11.37)
임의의 빠른 목표 궤적 $(\theta_d(t), \dot\theta_d(t), \ddot\theta_d(t))$을 추종하기 위해, 원하는 선형 분리(Decoupled) 오차 동역학을 먼저 선언한다.

$$\ddot\theta_e + K_d\dot\theta_e + K_p\theta_e + K_i\int_0^t \theta_e(\tau)\,d\tau = 0$$

$\ddot\theta_e = \ddot\theta_d - \ddot\theta$이므로, 이를 달성하기 위한 가상 가속도 명령 $\ddot\theta_{\text{cmd}}$는 다음과 같다.

$$\ddot\theta_{\text{cmd}} = \ddot\theta_d + K_p\theta_e + K_i\int_0^t \theta_e(\tau)\,d\tau + K_d\dot\theta_e$$

이 가상 가속도를 로봇의 역동역학 모델 $\{\tilde{M}(\theta), \tilde{h}(\theta,\dot\theta)\}$에 통과시켜 토크를 생성한다(Ch. 8 RNEA로 $O(n)$ 실시간 계산 가능).

$$\tau = \tilde{M}(\theta)\!\left(\ddot\theta_d + K_p\theta_e + K_i\int_0^t \theta_e(\tau)\,d\tau + K_d\dot\theta_e\right) + \tilde{h}(\theta, \dot\theta)$$

- **정확한 모델($\tilde{M}=M,\; \tilde{h}=h$) 대입 검증**: $M(\theta)\ddot\theta + h(\theta,\dot\theta) = M(\theta)\ddot\theta_{\text{cmd}} + h(\theta,\dot\theta)$에서 $h$가 소거되고 $M(\theta) \succ 0$의 역행렬을 양변에 곱하면, **강하게 결합된 비선형 다관절 동역학이 $n$개의 완전히 독립된 2차(또는 3차) 선형 오차 방정식으로 정확히 붕괴(Exact Feedback Linearization)**한다!
  - 게인을 $K_p = \omega_n^2 I,\; K_d = 2\omega_n I,\; K_i = 0$으로 두면, **로봇이 어떤 자세에 있든 모든 관절이 동일한 고유진동수 $\omega_n$과 임계감쇠 $\zeta = 1$로 거동**한다.
- **작업 공간 역동역학 제어 (Operational Space Control, Eq. 11.47)**:
  Ch. 8의 작업 공간 동역학 $\mathcal{F}_b = \Lambda(\theta)\dot{\mathcal{V}}_b + \eta(\theta, \mathcal{V}_b)$와 $\tau = J_b^\top(\theta)\mathcal{F}_b$에 동일한 피드백 선형화를 적용한다.

$$\tau = J_b^\top(\theta)\!\left[\tilde{\Lambda}(\theta)\!\left(\frac{d}{dt}\bigl([\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d\bigr) + K_p X_e + K_i\int_0^t X_e\,dt + K_d \mathcal{V}_e\right) + \tilde{\eta}(\theta, \mathcal{V}_b)\right]$$

여기서 속도 오차는 목표 트위스트를 현재 물체 프레임으로 변환해 뺀 $\mathcal{V}_e = [\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d - \mathcal{V}_b$이다.

---

### 4.4 힘 제어 (Force Control)와 하이브리드 모션-힘 제어 (Hybrid Motion–Force Control)

#### 순수 힘 제어 (Eq. 11.48–11.54)
말단이 환경에 가하는 렌치 $\mathcal{F}_{\text{tip}}$을 포함한 동역학은 $M(\theta)\ddot\theta + c(\theta,\dot\theta) + g(\theta) + b(\dot\theta) + J^\top(\theta)\mathcal{F}_{\text{tip}} = \tau$이다. 접촉 상태에서 속도와 가속도가 거의 $0$인 준정적 근사 $g(\theta) + J^\top(\theta)\mathcal{F}_{\text{tip}} = \tau$ 하에서, 손목 6축 힘-토크 센서로 $\mathcal{F}_{\text{tip}}$을 측정($\mathcal{F}_e = \mathcal{F}_d - \mathcal{F}_{\text{tip}}$)하면 **PI 힘 제어 + 중력보상 + 속도 감쇠** 법칙을 얻는다.

$$\tau = \tilde{g}(\theta) + J^\top(\theta)\!\left(\mathcal{F}_d + K_{fp}\mathcal{F}_e + K_{fi}\int_0^t \mathcal{F}_e(\tau)\,d\tau - K_{\text{damp}}\mathcal{V}\right)$$

- **왜 힘 제어에는 미분항(D)을 거의 쓰지 않는가?**: (1) 힘-토크 센서 측정치는 잡음이 커서 미분 시 극심하게 증폭되고, (2) 강체 모델에서 관절 토크는 적분 과정 없이 말단 힘으로 즉각 전달되므로(대수적 관계) 위치 제어와 달리 위상 지연 보상을 위한 D항이 필요 없다. 대신 자유 공간으로 미끄러져 급가속하는 위험을 막기 위해 속도 감쇠 $-K_{\text{damp}}\mathcal{V}$가 필수적이다.

#### 자연 구속 vs 인공 구속, 그리고 동역학 정합 투영 행렬 $P(\theta)$의 단계별 유도 (Eq. 11.55–11.61)
강체 환경이 말단 트위스트 $\mathcal{V} \in \mathbb{R}^6$에 $k$개의 파피안 속도 구속(**자연 구속, Natural Constraints**)을 부과한다고 하자(예: 칠판 지우개 Fig. 11.22에서는 $\omega_x=\omega_y=v_z=0$의 $k=3$개 운동 구속과 $m_z=f_x=f_y=0$의 $3$개 힘 구속).

$$A(\theta)\mathcal{V} = 0, \qquad A(\theta) \in \mathbb{R}^{k \times 6} \quad (\text{행 풀랭크})$$

구속 반력 렌치 $\mathcal{F}_{\text{tip}} = A^\top(\theta)\lambda$ ($\lambda \in \mathbb{R}^k$는 라그랑주 승수)를 포함한 작업 공간 구속 동역학은 다음과 같다.

$$\mathcal{F} = \Lambda(\theta)\dot{\mathcal{V}} + \eta(\theta, \mathcal{V}) + A^\top(\theta)\lambda \quad \text{(Eq. 11.56)}$$

**투영 행렬 $P(\theta)$ 4단계 유도**:
1. 속도 구속 $A(\theta)\mathcal{V} = 0$을 시간 미분해 가속도 구속을 얻는다.

$$A(\theta)\dot{\mathcal{V}} + \dot{A}(\theta)\mathcal{V} = 0 \implies A\dot{\mathcal{V}} = -\dot{A}\mathcal{V}$$

2. 구속 동역학 (Eq. 11.56)을 $\dot{\mathcal{V}}$에 대해 푼다($\Lambda \succ 0$ 가역).

$$\dot{\mathcal{V}} = \Lambda^{-1}\!\left(\mathcal{F} - \eta - A^\top\lambda\right)$$

3. 이를 1단계 가속도 구속 $A\dot{\mathcal{V}} = -\dot{A}\mathcal{V}$에 대입해 라그랑주 승수 $\lambda$를 구한다.

$$A\Lambda^{-1}(\mathcal{F} - \eta) - (A\Lambda^{-1}A^\top)\lambda = -\dot{A}\mathcal{V} = A\dot{\mathcal{V}}$$

$$\implies \lambda = (A\Lambda^{-1}A^\top)^{-1}\!\left(A\Lambda^{-1}(\mathcal{F} - \eta) - A\dot{\mathcal{V}}\right) \quad \text{(Eq. 11.58)}$$

4. 이 $\lambda$를 (Eq. 11.56)의 $A^\top\lambda$에 대입해 정리하면, 양변에 동일한 행렬 $P(\theta)$가 묶여 나온다!

$$\mathcal{F} - A^\top(A\Lambda^{-1}A^\top)^{-1}A\Lambda^{-1}\mathcal{F} = \left(I - A^\top(A\Lambda^{-1}A^\top)^{-1}A\Lambda^{-1}\right)(\Lambda\dot{\mathcal{V}} + \eta)$$

$$\implies P(\theta)\mathcal{F} = P(\theta)\!\left(\Lambda(\theta)\dot{\mathcal{V}} + \eta(\theta, \mathcal{V})\right), \qquad P(\theta) \triangleq I - A^\top(A\Lambda^{-1}A^\top)^{-1}A\Lambda^{-1}$$

*(참고: 관절 공간 구속 $A_q(\theta)\dot\theta = 0$과 관절 질량 행렬 $M(\theta)$에 대해 동일한 유도를 수행하면 정확히 같은 형태의 투영 행렬 $P_q(\theta) = I - A_q^\top(A_q M^{-1} A_q^\top)^{-1}A_q M^{-1}$이 얻어진다.)*

- **$P(\theta)$의 3가지 핵심 대수 성질**:
  1. **멱등성(Idempotence)**: $P^2 = P$ (투영 연산자).
  2. **직교 공간 분할**: $\mathrm{rank}(P) = n - k$ (환경 구속에 접하는 **자유 운동 렌치 공간**), $\mathrm{rank}(I - P) = k$ (구속면에 수직으로 미는 **구속 힘 공간** $\mathrm{col}(A^\top)$).
  3. **동역학적 비간섭(Dynamic Decoupling)**: 구속 힘 공간의 임의 렌치 $(I - P)\mathcal{F}_{\text{force}}$는 $P(I - P) = 0$이므로 자유 운동 가속도 $\dot{\mathcal{V}}$를 **전혀 교란하지 않으며**, 운동 제어 렌치 $P\mathcal{F}_{\text{motion}}$은 $A\Lambda^{-1}P = 0$이므로 구속 반력 $\lambda$에 **전혀 간섭하지 않는다**!

- **최종 하이브리드 모션-힘 제어 법칙 (Eq. 11.61)**:

$$\tau = J_b^\top(\theta)\!\left[P(\theta)\,\tilde{\Lambda}(\theta)\!\left(\frac{d}{dt}\bigl([\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d\bigr) + K_p X_e + K_i\int X_e\,dt + K_d \mathcal{V}_e\right) + \bigl(I - P(\theta)\bigr)\!\left(\mathcal{F}_d + K_{fp}\mathcal{F}_e + K_{fi}\int \mathcal{F}_e\,dt\right) + \tilde{\eta}(\theta, \mathcal{V}_b)\right]$$

---

### 4.5 임피던스 제어 (Impedance) vs 어드미턴스 제어 (Admittance)
하이브리드 제어는 환경 기하학 $A(\theta)$를 완벽히 알아야 하고, 운동 방향에는 무한 강성(고임피던스), 힘 방향에는 무한 순응(저임피던스)이라는 극단을 요구한다. 환경 모델이 불확실하거나 인간과 상호작용(햅틱·협동 로봇)할 때는 **힘과 변위 사이의 동적 관계(기계적 임피던스)** 자체를 원하는 질량-스프링-댐퍼로 프로그래밍한다(Eq. 11.64).

$$M_d \ddot{x} + B_d \dot{x} + K_d x = f_{\text{ext}}$$

라플라스 영역에서 **임피던스(Impedance)**는 변위 → 힘 전달함수 $Z(s) = F(s)/X(s) = M_d s^2 + B_d s + K_d$이며, **어드미턴스(Admittance)**는 그 역함수인 힘 → 변위 전달함수 $Y(s) = Z^{-1}(s) = X(s)/F(s)$다.

| 비교 항목 | 임피던스 제어 (Impedance Control, Eq. 11.65) | 어드미턴스 제어 (Admittance Control, Eq. 11.66) |
| :--- | :--- | :--- |
| **입출력 인과관계** | 입력: 변위/속도 $(x, \dot{x}, \ddot{x})$ 측정 → 출력: 토크 $\tau$ 생성 | 입력: 외력 $f_{\text{ext}}$ (손목 F/T 센서) 측정 → 출력: 목표 가속도 $\ddot{x}_d$ 생성 |
| **핵심 제어 수식** | $\tau = J^\top\!\bigl[\tilde{\Lambda}\ddot{x} + \tilde{\eta} - (M_d\ddot{x} + B_d\dot{x} + K_d x)\bigr]$ | $\ddot{x}_d = M_d^{-1}(f_{\text{ext}} - B_d\dot{x} - K_d x),\; \ddot\theta_d = J^\dagger(\ddot{x}_d - \dot{J}\dot\theta)$ → 역동역학/위치제어 |
| **적합한 환경** | **어드미턴스형 환경** (강성이 높은 벽, 자유 공간 이동) | **임피던스형 환경** (유연한 대상, 사람 손) |
| **적합한 하드웨어** | 경량·역구동성(Backdrivable) 팔, Direct-Drive, SEA | 고감속비(기어 마찰 큰) 위치 제어 기반 산업용 로봇 팔 |
| **불안정해지는 극한** | **매우 높은 강성($K_d$ 대)** 모사 시 (엔코더 양자화·지연으로 발진) | **매우 낮은 질량($M_d$ 소)** 모사 시 ($M_d^{-1}$ 폭증으로 힘 잡음 발산) |

> **하위 관절 토크 제어 하드웨어 스펙트럼 (Sec. 11.8)**:
> 1. **Direct-Drive 전류 제어** ($\tau = k_t I$): 백래시·기어 마찰 없음, 최고 토크 정밀도, 단 모터 대형화.
> 2. **감속기(기어) 전류 제어** ($\tau \approx G k_t I$): 소형 고토크이나 기어 마찰·백래시로 토크 오차 큼.
> 3. **하모닉 드라이브 + 출력측 스트레인 게이지**: 기어 마찰을 출력측 토크 피드백으로 보상.
> 4. **직렬 탄성 구동기(SEA, Series Elastic Actuator)**: 출력단에 의도적 비틀림 스프링($\tau = k\Delta\phi$) 삽입 → 충격 보호·고정밀 힘 제어·인간-로봇 안전성 우수, 단 고주파 위치 제어 대역폭 제한.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. PD + 중력보상 안정성 증명에서 $\dot{V} = -\dot\theta^\top K_d \dot\theta \le 0$인데, 왜 리아푸노프 직접법만으로 점근 안정성($\theta_e \to 0$)을 결론짓지 못하고 반드시 LaSalle 불변성 원리가 필요한가?**
> - *생각해볼 점*: 만약 $\theta_e = 10^\circ$로 오차가 크게 남아 있는 순간에 로봇의 속도 $\dot\theta = 0$이 되었다면, 그 순간 $\dot{V}$의 값은 얼마인가?
> - *핵심 힌트 및 해설*: $\dot{V} = -\dot\theta^\top K_d \dot\theta$에는 위치 오차 $\theta_e$가 전혀 들어있지 않다! 따라서 $(\theta_e \ne 0, \dot\theta = 0)$인 모든 점에서 $\dot{V} = 0$이 되어 $\dot{V}$가 음정치가 아니다. 리아푸노프 직접법은 $\dot{V} < 0$ (원점 제외)일 때만 점근 안정성을 보장한다. 이때 **LaSalle 불변성 원리**는 "$\dot{V} = 0$인 점에 순간적으로 스쳐 지나갈 수는 있어도, 거기에 **계속 머물(Invariant)** 수는 없다"는 동역학 사실($\ddot\theta = M^{-1}K_p\theta_e \ne 0$)을 이용해 최종 수렴 집합이 오직 원점 $(\theta_e = 0, \dot\theta = 0)$뿐임을 증명한다. (또한 이 증명이 **정지점 제어 $\dot\theta_d = 0$**에서만 성립하고, 움직이는 궤적 $\dot\theta_d(t) \ne 0$에서는 그대로 적용되지 않는 이유도 $\dot\theta_e = -\dot\theta$ 가정에서 명확히 드러난다!)

> **고민 2. 하이브리드 모션-힘 제어의 투영 행렬 $P(\theta) = I - A^\top(A\Lambda^{-1}A^\top)^{-1}A\Lambda^{-1}$은 왜 단순 유클리드 직교 투영 $P_{\text{euclid}} = I - A^\top(AA^\top)^{-1}A$와 다른가?**
> - *생각해볼 점*: $P_{\text{euclid}}$를 쓰면 구속 방향 힘 $(I - P_{\text{euclid}})\mathcal{F}_{\text{force}}$가 로봇의 가속도 $\dot{\mathcal{V}} = \Lambda^{-1}\mathcal{F}$를 어떻게 만드는지 확인해보라!
> - *핵심 힌트 및 해설*: 힘(렌치) 공간과 가속도(트위스트) 공간은 **관성 행렬 $\Lambda(\theta)$**로 연결된다($\dot{\mathcal{V}} = \Lambda^{-1}\mathcal{F}$). $\Lambda(\theta)$가 항등행렬의 스칼라 배가 아닌 비등방성(Anisotropic) 행렬이면, 유클리드 의미로 직교하는 힘 $A\mathcal{F}_{\text{motion}} = 0$이라도 실제 발생하는 가속도는 $A\dot{\mathcal{V}} = A\Lambda^{-1}\mathcal{F}_{\text{motion}} \ne 0$이 되어 **구속면 방향으로 파고들거나 떨어지려 하며 힘 제어기와 싸우게 된다(Dynamic Coupling)**! 반면 $\Lambda^{-1}$ 가중 투영 $P$는 $A\Lambda^{-1}P \equiv 0$을 만족해, 모션 제어 렌치가 구속 방향 가속도를 정확히 $0$으로 만드는 **동역학 정합 투영(Dynamically Consistent Projection)**이다. ($\Lambda = m I$인 등방성 질점일 때만 $P = P_{\text{euclid}}$로 환원된다.)

> **고민 3. $SE(3)$ 작업 공간 제어식 $\mathcal{V}_b = [\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d + K_p X_e$에서 왜 $\mathcal{V}_d$ 앞에 굳이 수반 행렬 $[\mathrm{Ad}_{X^{-1}X_d}]$를 곱해야 하는가?**
> - *생각해볼 점*: $X$와 $X_d$가 서로 $90^\circ$ 회전된 자세에 있다고 하자. $\mathcal{V}_d$는 어느 좌표계 기준 성분이고, 우리가 명령하려는 $\mathcal{V}_b$는 어느 좌표계 기준 성분인가?
> - *핵심 힌트 및 해설*: $[\mathcal{V}_d] = X_d^{-1}\dot{X}_d$는 **목표 프레임 $\{d\}$의 축 방향**으로 표현된 트위스트인 반면, $\mathcal{V}_b$는 **현재 말단 프레임 $\{b\}$의 축 방향**으로 표현된 트위스트다. 두 벡터는 서로 다른 좌표계(기저)에 속하므로 그대로 더하거나 뺄 수 없다! 현재 프레임 $\{b\}$에서 본 목표 프레임 $\{d\}$의 상대 변환이 $T_{bd} = X^{-1}X_d$이므로, Ch. 3의 트위스트 좌표 변환 공식 $\mathcal{V}_b = [\mathrm{Ad}_{T_{bd}}]\mathcal{V}_d$를 적용해 두 트위스트를 동일한 $\{b\}$ 프레임으로 정렬해야 비로소 올바른 피드포워드와 속도 오차 $\mathcal{V}_e = [\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d - \mathcal{V}_b$를 계산할 수 있다.

> **고민 4. 계산 토크 제어기에서 모델 오차($\tilde{M} \ne M,\; \tilde{h} \ne h$)가 존재하면 오차 동역학은 어떻게 변하며, 왜 PID 단독보다 여전히 우수한가?**
> - *생각해볼 점*: $\tau = \tilde{M}\ddot\theta_{\text{cmd}} + \tilde{h}$를 실제 동역학 $M\ddot\theta + h = \tau$에 대입해 $\ddot\theta_e + K_d\dot\theta_e + K_p\theta_e + K_i\int\theta_e = (\text{잔차})$ 형태로 정리해보라.
> - *핵심 힌트 및 해설*: 정리하면 다음과 같은 비동차 방정식을 얻는다:
>   $\ddot\theta_e + K_d\dot\theta_e + K_p\theta_e + K_i\int\theta_e = \tilde{M}^{-1}\bigl[(M - \tilde{M})\ddot\theta + (h - \tilde{h})\bigr]$.
>   우변은 **모델링 잔차 오차(Residual Disturbance)**이며, 모델이 대략적으로라도 맞으면($\tilde{M} \approx M,\; \tilde{h} \approx h$) 우변 외란이 PID 단독 대비 압도적으로 작아진다. 덕분에 훨씬 작은 피드백 게인 $(K_p, K_d)$과 적은 제어 토크($\int \tau^2 dt$)만으로도 정밀 추종이 가능하다(Fig. 11.19). 다만 $\tilde{M}$이 실제 $M$과 너무 크게 어긋나 $M^{-1}\tilde{M}$의 고유값이 과도하게 왜곡되면 안정성이 깨질 수 있으므로 강인 제어(Robust Control)나 적응 제어(Adaptive Control)로 보완한다.

> **고민 5. 직접 검증해보기 — 3차 PID 안정성 조건 $K_i < (b + K_d)K_p / M$을 Routh 표(또는 허수축 대입 $s = j\omega$)로 직접 유도해보라.**
> - *생각해볼 점*: 특성방정식 $s^3 + a_2 s^2 + a_1 s + a_0 = 0$의 근이 안정과 불안정의 경계인 허수축 $s = j\omega$ ($\omega > 0$)를 통과할 때 실수부와 허수부가 동시에 $0$이 될 조건을 구하라.
> - *핵심 힌트 및 해설*: $s = j\omega$를 대입하면 $(-j\omega^3 - a_2\omega^2 + j a_1 \omega + a_0) = (a_0 - a_2\omega^2) + j\omega(a_1 - \omega^2) = 0$.
>   - 허수부 $= 0$ ($\omega \ne 0$) $\implies \omega^2 = a_1$.
>   - 실수부 $= 0$ $\implies a_0 = a_2 \omega^2 = a_2 a_1$.
>   따라서 $a_0 = a_2 a_1$이 정확히 근이 허수축을 통과하는 임계값이며, $a_0 < a_2 a_1$일 때 모든 근이 좌반평면에 머문다. 여기에 $a_2 = (b+K_d)/M,\; a_1 = K_p/M,\; a_0 = K_i/M$을 대입하면
>   $\frac{K_i}{M} < \frac{b+K_d}{M}\cdot\frac{K_p}{M} \implies K_i < \frac{(b+K_d)K_p}{M}$
>   가 단 두 줄로 검증된다!

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **전신 제어(WBC) 및 최적화 기반 제어(QP / MPC)**: 본 챕터의 작업 공간 역동역학(Operational Space Control)과 동역학 정합 투영 $P(\theta)$는 휴머노이드·4족 로봇의 **계층적 전신 제어(WBC-QP)**에서 우선순위 태스크 투영 및 접촉력 최적화로 직접 일반화된다.
- **[[book-modern-robotics-ch12|Ch. 12 파지·조작]]과의 연동**: Ch. 11의 하이브리드 모션-힘 제어와 임피던스 제어는 Ch. 12의 접촉 모드(R/S/B), 마찰원뿔 제약, 페그 삽입(Jamming/Wedging 회피)을 실제로 물리 로봇에서 구현하는 실행 엔진이다.
- **최신 안전·학습 제어 논문과의 연결**:
  - **안전 필터(CBF-QP, [[paper-2019-ames-cbf-theory|Ames et al., 2019]])**: Computed Torque로 얻은 명목 토크 $\tau_{\text{nom}}$을 안전 집합 불변 조건으로 최소 보정하는 ASIF 구조의 기반이 된다.
  - **강화학습 및 데이터 기반 제어 ([[paper-2019-hwangbo-legged-rl|Hwangbo et al., 2019]], [[paper-2021-berberich-data-driven-mpc|Berberich et al., 2021]])**: 현대 보행 RL 정책은 관절 토크를 직접 출력하기보다 하위 PD/임피던스 제어기의 목표 관절각을 출력해 안정적 상호작용(순응성)을 확보한다.

## 7. 핵심 정리 체크리스트
- [ ] 2차 표준 오차 동역학 $\ddot\theta_e + 2\zeta\omega_n\dot\theta_e + \omega_n^2\theta_e = 0$에서 오버슈트 $M_p$와 2% 정착시간 $t_s$를 유도하고, 3차 PID 안정성 상한 $K_i < (b+K_d)K_p/M$을 증명할 수 있다.
- [ ] $SE(3)$ 작업 공간 속도 제어식에서 $[X_e] = \log(X^{-1}X_d)$와 $[\mathrm{Ad}_{X^{-1}X_d}]\mathcal{V}_d$가 왜 필요한지 좌표계 관점에서 설명할 수 있다.
- [ ] PD + 중력보상 제어기의 전역 점근 안정성을 리아푸노프 함수, $\dot{M}-2C$ 반대칭성, LaSalle 불변성 원리로 처음부터 끝까지 증명할 수 있다.
- [ ] 계산 토크(Computed Torque) 제어기가 비선형 결합 동역학을 선형 분리 오차 동역학으로 붕괴시키는 과정을 관절 공간과 작업 공간 모두에서 전개할 수 있다.
- [ ] 하이브리드 모션-힘 제어의 투영 행렬 $P(\theta) = I - A^\top(A\Lambda^{-1}A^\top)^{-1}A\Lambda^{-1}$을 유도하고, 임피던스 제어와 어드미턴스 제어의 인과관계 및 하드웨어 적합성을 구분할 수 있다.
