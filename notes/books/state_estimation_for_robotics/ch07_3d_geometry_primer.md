---
id: "book-state-estimation-ch07"
type: "book_chapter"
book_title: "State Estimation for Robotics (2nd Edition)"
chapter: "Ch. 7"
title: "Ch. 7 3차원 기하학 기초 (Primer on 3D Geometry: 회전 · 자세 · 미소 섭동 · 카메라/LiDAR/IMU 센서 모델)"
authors: ["Timothy D. Barfoot"]
year: 2024
venue: "Cambridge University Press"
venue_tier: "Book"
pdf_path: "library/books/barfoot_2024_state_estimation_for_robotics_2ed.pdf"
method: ["estimation", "slam-perception"]
platform: ["general", "mobile", "uav"]
system_scale: ["single-agent"]
task: ["foundation", "navigation"]
keywords: ["Vectrix", "Rotation Matrix", "Euler Angles", "Gimbal Lock", "Axis-Angle", "Rodrigues Formula", "Unit Quaternion", "Poisson Kinematics", "Perturbing Rotations", "Transformation Matrix", "Frenet-Serret Frame", "Pinhole Camera", "Stereo Camera", "RAE LiDAR", "IMU Specific Force"]
summary: "3차원 강체 상태추정의 기하학적 출발점으로서 벡트릭스 기반 좌표계 표현, Barfoot 수동(Passive) 회전행렬과 Lynch & Park 능동(Active) 표기의 비교, 회전 매개변수화(오일러 각·축-각·단위 쿼터니언), 푸아송 회전 기구학 및 곱셈 미소 섭동, 4x4 자세 변환행렬·프레네-세레 프레임, 그리고 핀홀/스테레오 카메라·RAE LiDAR·IMU(2판 개정) 센서 모델과 야코비안을 수식 중심으로 단계별 유도"
relations:
  - target: "book-modern-robotics-ch03"
    type: "compares_with"
    label: "좌표계·회전 표기 비교"
---

## 1. 챕터 핵심 요약
> 1부(Ch. 2~6)에서 유클리드 벡터 공간($\mathbb{R}^N$) 위의 확률론·선형/비선형 필터링·배치 최적화·변분 추론을 확립했다면, **Ch. 7은 2부(3차원 상태추정 기계장치)의 문을 여는 기하학적 기반**이다. 물리적 벡터와 그 좌표 표현을 엄밀히 분리하는 **벡트릭스(Vectrix)** 표기법에서 출발해 회전행렬의 직교성·합성 법칙, 오일러 각(짐벌 락 특이점)·축-각(로드리게스 공식)·단위 쿼터니언(이중 피복)의 장단점을 대수적으로 검증한다. 이어서 이동 기저의 시간 미분으로부터 **푸아송(Poisson) 회전 기구학**과 직교성을 보존하는 **곱셈 미소 섭동(Multiplicative Perturbation)**을 도출하고, $4\times 4$ 동차 자세 행렬·프레네-세레(Frenet-Serret) 프레임·3D 로보틱스 핵심 센서(단안/스테레오 카메라, RAE LiDAR, 2판에서 대폭 강화된 IMU 비력 모델)의 관측 방정식과 야코비안까지 완성함으로써, **Ch. 8 행렬 리 군($SO(3), SE(3)$)으로 도약하기 위한 모든 물리적·기하학적 동기를 구축**한다.

## 2. 대표 블록다이어그램 (Core Concept Map)
<div class="diagram-card">
  <svg viewBox="0 0 880 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ch. 7 3차원 기하학 기초 핵심 개념 연결 구조도">
    <defs>
      <marker id="arr07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Title Banner -->
    <rect x="18" y="12" width="844" height="36" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="440" y="35" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0f172a">Ch. 7 3차원 기하학 기초: 벡트릭스 → 회전·섭동 → 4×4 자세 → 3D 센서 모델 파이프라인</text>

    <!-- Block 1: Vectrices & Reference Frames -->
    <rect x="18" y="66" width="194" height="140" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="115" y="88" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1e3a8a">1. 벡트릭스 &amp; 기준좌표계</text>
    <text x="115" y="110" text-anchor="middle" font-size="11" fill="#1e40af">v→ = Fₐᵀ vₐ (물리/좌표 분리)</text>
    <text x="115" y="130" text-anchor="middle" font-size="11" fill="#334155">수동 회전: C_ba = F_b · F_aᵀ</text>
    <text x="115" y="148" text-anchor="middle" font-size="11" fill="#334155">C_baᵀ C_ba = 1, det = +1</text>
    <text x="115" y="168" text-anchor="middle" font-size="10.5" fill="#475569">Barfoot C_ba = (L&amp;P R_ab)ᵀ</text>
    <text x="115" y="190" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1d4ed8">외적 연산자: (·)× / (·)∧</text>

    <!-- Arrow 1->2 -->
    <line x1="212" y1="136" x2="236" y2="136" stroke="#334155" stroke-width="1.8" marker-end="url(#arr07)"/>

    <!-- Block 2: Rotations & Perturbation -->
    <rect x="238" y="66" width="206" height="140" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
    <text x="341" y="88" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065f46">2. 회전 매개화 &amp; 미소 섭동</text>
    <text x="341" y="110" text-anchor="middle" font-size="11" fill="#047857">Euler (짐벌 락) · Axis-Angle</text>
    <text x="341" y="128" text-anchor="middle" font-size="11" fill="#047857">Unit Quaternion (q ≡ −q)</text>
    <text x="341" y="148" text-anchor="middle" font-size="11" fill="#334155">푸아송: Ċ_ba = −ω_b^(ba)× C_ba</text>
    <text x="341" y="168" text-anchor="middle" font-size="11" fill="#334155">곱셈 섭동: (1 − δφ×) C̄_ba</text>
    <text x="341" y="190" text-anchor="middle" font-size="10.5" font-weight="600" fill="#047857">덧셈 섭동은 직교성 파괴!</text>

    <!-- Arrow 2->3 -->
    <line x1="444" y1="136" x2="468" y2="136" stroke="#334155" stroke-width="1.8" marker-end="url(#arr07)"/>

    <!-- Block 3: 4x4 Poses & Frenet-Serret -->
    <rect x="470" y="66" width="192" height="140" rx="10" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <text x="566" y="88" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9a3412">3. 4×4 자세 &amp; 궤적 프레임</text>
    <text x="566" y="110" text-anchor="middle" font-size="11" fill="#c2410c">T_ba (변환) vs T_ab (로보틱스)</text>
    <text x="566" y="130" text-anchor="middle" font-size="11" fill="#334155">동차점: p_b = T_ba p_a</text>
    <text x="566" y="150" text-anchor="middle" font-size="11" fill="#334155">Frenet-Serret (곡률 κ, 비틀림 τ)</text>
    <text x="566" y="170" text-anchor="middle" font-size="11" fill="#334155">Ṫ_vi = Ξ_v T_vi (차체 속도)</text>
    <text x="566" y="190" text-anchor="middle" font-size="10.5" font-weight="600" fill="#c2410c">Unicycle 2D 모델 특수화</text>

    <!-- Arrow 3->4 -->
    <line x1="662" y1="136" x2="686" y2="136" stroke="#334155" stroke-width="1.8" marker-end="url(#arr07)"/>

    <!-- Block 4: 3D Sensor Models -->
    <rect x="688" y="66" width="174" height="140" rx="10" fill="#fdf2f8" stroke="#db2777" stroke-width="2"/>
    <text x="775" y="88" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9d174d">4. 3D 센서 모델 &amp; 야코비안</text>
    <text x="775" y="110" text-anchor="middle" font-size="11" fill="#be185d">• Pinhole (K, E, F, H)</text>
    <text x="775" y="130" text-anchor="middle" font-size="11" fill="#be185d">• Stereo (베이스라인 b, 시차 d)</text>
    <text x="775" y="150" text-anchor="middle" font-size="11" fill="#be185d">• RAE / LiDAR (r, α, ε)</text>
    <text x="775" y="170" text-anchor="middle" font-size="11" fill="#be185d">• IMU (비력 a, 레버암, 바이어스)</text>
    <text x="775" y="190" text-anchor="middle" font-size="10.5" font-weight="600" fill="#9d174d">y = s(T·p) + n 선형화</text>

    <!-- Bottom Bridge to Ch. 8 -->
    <line x1="341" y1="206" x2="341" y2="244" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr07)"/>
    <line x1="566" y1="206" x2="566" y2="244" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr07)"/>
    <line x1="775" y1="206" x2="775" y2="244" stroke="#7c3aed" stroke-width="1.8" marker-end="url(#arr07)"/>

    <rect x="18" y="248" width="844" height="76" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="440" y="272" text-anchor="middle" font-size="13" font-weight="700" fill="#5b21b6">Ch. 8 행렬 리 군(SO(3), SE(3))으로의 도약 동기</text>
    <text x="440" y="294" text-anchor="middle" font-size="11.5" fill="#4c1d95">오일러 각의 특이점(Gimbal Lock)과 회전행렬의 비선형 제약(CᵀC=1)을 동시에 극복하기 위해,</text>
    <text x="440" y="313" text-anchor="middle" font-size="11.5" fill="#4c1d95">미소 곱셈 섭동 (1 − δφ×)C̄ 을 지수 사상 exp(δφ∧)C̄ 으로 일반화하여 매니폴드 위 최적화·확률론으로 확장한다.</text>
  </svg>
  <p class="diagram-caption">그림 1. Ch. 7의 3차원 기하학 구성 요소와 Ch. 8 행렬 리 군(SO(3), SE(3))으로의 이론적 연결</p>
</div>

## 3. 개념적 동기 및 물리적 직관

### 왜 3차원 상태추정은 벡터 공간 $\mathbb{R}^N$과 근본적으로 다른가?
Ch. 2~6까지의 추정기(Kalman Filter, EKF, Batch MAP, GVI)는 상태 벡터가 **벡터 공간(Vector Space)** $x \in \mathbb{R}^N$에 산다고 가정한다. 벡터 공간에서는 임의의 두 상태의 덧셈($x_1 + x_2$)과 스칼라 곱이 다시 그 공간 안에 머무르므로, 오차 $e = x - \hat{x}$, 섭동 $x = \bar{x} + \delta x$, 가우시안 분포 $x \sim \mathcal{N}(\mu, \Sigma)$를 아무 제약 없이 정의할 수 있다.

그러나 3차원 공간에서 로봇의 **자세(Pose)**는 위치 $r \in \mathbb{R}^3$와 **회전(Orientation/Attitude)** $C \in SO(3)$의 결합이다. 회전은 구부러진 비선형 매니폴드 위에 놓여 있으며, 다음과 같은 근본적인 장벽이 존재한다.
1. **비교환성(Non-commutativity)**: 3차원 회전은 순서를 바꾸면 결과가 달라진다($C_1 C_2 \neq C_2 C_1$). 따라서 두 회전을 단순히 각도 벡터처럼 더할 수 없다.
2. **최소 표현의 위상적 특이점(Singularity)**: 회전의 자유도는 3이지만, 3개의 실수(오일러 각 등)만으로 전역적(Global)이고 특이점 없는 일대일 표현을 만드는 것은 위상수학적으로 불가능하다(Hopf 정리 / 3차원 회전군 $SO(3) \cong \mathbb{RP}^3$).
3. **과잉 표현의 제약조건(Constraint)**: 특이점을 피하려고 9개 원소의 회전행렬 $C$나 4개 원소의 단위 쿼터니언 $q$를 쓰면 $C^\top C = \mathbf{1}$ 또는 $q^\top q = 1$이라는 비선형 제약이 붙어, 표준 덧셈 업데이트 $\bar{C} + \delta C$가 상태를 회전 공간 밖으로 이탈시킨다.

Barfoot는 Ch. 7에서 먼저 항공우주 동역학 전통(Hughes, D'Eleuterio, Damaren)의 **엄밀한 좌표계 표기법(Vectrix)**을 도입해 "물리적 벡터"와 "특정 좌표계에서의 숫자 성분" 사이의 혼동을 원천 차단하고, 회전의 미소 섭동이 자연스럽게 **곱셈적 구조**를 띠어야 함을 증명한다.

### 주요 기호 및 표기 규약 요약표 (Barfoot vs. Lynch & Park 비교 포함)

| 개념 | Barfoot Ch. 7 (초반 수동/항공우주 규약) | Barfoot 7.3.2 & Ch. 8 (로보틱스 규약) | Lynch & Park (*Modern Robotics* Ch. 3) | 차원 / 비고 |
| :--- | :--- | :--- | :--- | :--- |
| 물리 벡터 / 기준 좌표계 | $\underrightarrow{v} = \underrightarrow{\mathcal{F}}_a^\top v_a$ | 동일 | 기하 벡터 $p$, 좌표 $p_a$ | $\underrightarrow{\mathcal{F}}_a$: $3\times 1$ 벡트릭스 |
| 프레임 $a \to b$ 좌표 변환 회전 | $C_{ba} = \underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top$ | $C_{vi} = C_{iv}^\top$ | $R_{ba} = R_{ab}^\top$ | $3\times 3$, $v_b = C_{ba} v_a$ |
| 로봇(차체 $b$)의 월드($a$) 기준 자세 | $C_{ba}$ (수동 변환 기준) | $C_{iv} = C_{vi}^\top$ (능동 회전과 일치) | $R_{ab}$ (열벡터가 $b$의 축) | $C_{ba} = R_{ab}^\top$ (전치 관계!) |
| 외적(반대칭) 행렬 연산자 | $v^\times$ | $v^\wedge$ (Ch. 8 통일) | $[v]$ 또는 $[\omega]$ | $3\times 3$ skew-symmetric |
| 축-각 로드리게스 공식 | $\cos\phi\mathbf{1} + (1-\cos\phi)aa^\top - \sin\phi a^\times$ | $\cos\theta\mathbf{1} + (1-\cos\theta)aa^\top + \sin\theta a^\wedge$ | $I + \sin\theta[\hat{\omega}] + (1-\cos\theta)[\hat{\omega}]^2$ | 부호 차이 주의 ($\phi = -\theta$ 대응) |
| $4\times 4$ 자세 변환 행렬 | $T_{ba} = \begin{bmatrix} C_{ba} & -C_{ba}r_a^{ba} \\ 0^\top & 1 \end{bmatrix}$ | $T_{iv} = \begin{bmatrix} C_{iv} & r_i^{vi} \\ 0^\top & 1 \end{bmatrix}$ | $T_{ab} = \begin{bmatrix} R_{ab} & p_{ab} \\ 0^\top & 1 \end{bmatrix}$ | $T_{vi} = T_{iv}^{-1}$ |
| 각속도 벡터 표기 | $\omega_b^{ba}$ ($a$ 대비 $b$의 각속도를 $b$에서 표현) | $\omega_v^{vi}$ | $\omega_b$ (Body), $\omega_s$ (Space) | $\mathbb{R}^3$ ($\text{rad/s}$) |

---

## 4. 핵심 이론 및 수식 단계별 유도

### 4.1 벡트릭스(Vectrices)와 기준 좌표계(Reference Frames)

물리적 3차원 벡터 $\underrightarrow{v}$(예: 로봇의 속도, 중력 가속도)는 어떤 좌표계로 보든 무관한 **기하학적 실체**이다. 반면 우리가 컴퓨터에 저장하는 $3\times 1$ 열벡터 $v_a = [v_{a1}, v_{a2}, v_{a3}]^\top \in \mathbb{R}^3$는 특정 오른손 직교 기준 좌표계 $\underrightarrow{\mathcal{F}}_a$에 사영한 **성분(Coordinates)**에 불과하다.

좌표계 $\underrightarrow{\mathcal{F}}_a$의 세 단위 기저 벡터 $\underrightarrow{a}_1, \underrightarrow{a}_2, \underrightarrow{a}_3$를 하나의 $3\times 1$ 열 배열로 묶은 객체를 **벡트릭스(Vectrix)**라 정의한다.

$$\underrightarrow{\mathcal{F}}_a = \begin{bmatrix} \underrightarrow{a}_1 \\ \underrightarrow{a}_2 \\ \underrightarrow{a}_3 \end{bmatrix}$$

그러면 물리 벡터 $\underrightarrow{v}$는 기저 벡터와 성분 벡터의 선형결합으로 표현된다.

$$\underrightarrow{v} = v_{a1}\underrightarrow{a}_1 + v_{a2}\underrightarrow{a}_2 + v_{a3}\underrightarrow{a}_3 = \underrightarrow{\mathcal{F}}_a^\top v_a = v_a^\top \underrightarrow{\mathcal{F}}_a$$

여기서 $\underrightarrow{\mathcal{F}}_a$는 오른손 정규직교 기저(Right-Handed Orthonormal Basis)이므로 다음 내적(Dot Product) 및 외적(Cross Product) 항등식을 만족한다.

$$\underrightarrow{\mathcal{F}}_a \cdot \underrightarrow{\mathcal{F}}_a^\top = \begin{bmatrix} \underrightarrow{a}_1 \cdot \underrightarrow{a}_1 & \underrightarrow{a}_1 \cdot \underrightarrow{a}_2 & \underrightarrow{a}_1 \cdot \underrightarrow{a}_3 \\ \underrightarrow{a}_2 \cdot \underrightarrow{a}_1 & \underrightarrow{a}_2 \cdot \underrightarrow{a}_2 & \underrightarrow{a}_2 \cdot \underrightarrow{a}_3 \\ \underrightarrow{a}_3 \cdot \underrightarrow{a}_1 & \underrightarrow{a}_3 \cdot \underrightarrow{a}_2 & \underrightarrow{a}_3 \cdot \underrightarrow{a}_3 \end{bmatrix} = \mathbf{1}$$

$$\underrightarrow{\mathcal{F}}_a \times \underrightarrow{\mathcal{F}}_a^\top = \begin{bmatrix} \underrightarrow{0} & \underrightarrow{a}_3 & -\underrightarrow{a}_2 \\ -\underrightarrow{a}_3 & \underrightarrow{0} & \underrightarrow{a}_1 \\ \underrightarrow{a}_2 & -\underrightarrow{a}_1 & \underrightarrow{0} \end{bmatrix}$$

이제 두 물리 벡터 $\underrightarrow{u} = \underrightarrow{\mathcal{F}}_a^\top u_a$와 $\underrightarrow{v} = \underrightarrow{\mathcal{F}}_a^\top v_a$의 내적과 외적을 계산해 보자.

$$\underrightarrow{u} \cdot \underrightarrow{v} = u_a^\top \underbrace{(\underrightarrow{\mathcal{F}}_a \cdot \underrightarrow{\mathcal{F}}_a^\top)}_{\mathbf{1}} v_a = u_a^\top v_a$$

외적은 위 기저 외적 행렬을 그대로 대입하면 다음처럼 정리된다.

$$\underrightarrow{u} \times \underrightarrow{v} = u_a^\top (\underrightarrow{\mathcal{F}}_a \times \underrightarrow{\mathcal{F}}_a^\top) v_a = \underrightarrow{\mathcal{F}}_a^\top (u_a^\times v_a)$$

여기서 $3\times 1$ 벡터 $u = [u_1, u_2, u_3]^\top$을 $3\times 3$ 반대칭(Skew-Symmetric) 행렬로 매핑하는 **외적 연산자(Cross Operator)** $(\cdot)^\times$가 자연스럽게 등장한다.

$$u^\times = \begin{bmatrix} 0 & -u_3 & u_2 \\ u_3 & 0 & -u_1 \\ -u_2 & u_1 & 0 \end{bmatrix}, \qquad (u^\times)^\top = -u^\times$$

- **핵심 대수 항등식** (이후 모든 유도에서 반복 사용됨):
  1. $u^\times v = -v^\times u$ (반교환성), $u^\times u = 0$.
  2. $u^\times v^\times = v u^\top - (u^\top v)\mathbf{1}$ (벡터 삼중곱: $u \times (v \times w) = (u^\top w)v - (u^\top v)w$).
  3. $(C u)^\times = C u^\times C^\top$ (임의의 $C \in SO(3)$에 대한 직교 유사변환).

---

### 4.2 회전행렬 $C_{ba}$와 Barfoot(수동) vs. Lynch & Park(능동) 표기 비교

#### 1) 벡트릭스로부터 회전행렬 $C_{ba}$ 유도
동일한 물리 벡터 $\underrightarrow{v}$를 두 기준 좌표계 $\underrightarrow{\mathcal{F}}_a$와 $\underrightarrow{\mathcal{F}}_b$로 각각 표현할 수 있다.

$$\underrightarrow{v} = \underrightarrow{\mathcal{F}}_b^\top v_b = \underrightarrow{\mathcal{F}}_a^\top v_a$$

양변의 왼쪽에 $\underrightarrow{\mathcal{F}}_b$를 내적(Dot Product)하면 $\underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_b^\top = \mathbf{1}$이므로 다음을 얻는다.

$$v_b = \underbrace{(\underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top)}_{C_{ba}} v_a = C_{ba} v_a$$

따라서 **회전행렬(Rotation Matrix / Direction Cosine Matrix)** $C_{ba} \in \mathbb{R}^{3\times 3}$는 두 벡트릭스 기저 사이의 방향 코사인 내적 행렬로 정의된다.

$$C_{ba} \triangleq \underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top = \begin{bmatrix} \underrightarrow{b}_1 \cdot \underrightarrow{a}_1 & \underrightarrow{b}_1 \cdot \underrightarrow{a}_2 & \underrightarrow{b}_1 \cdot \underrightarrow{a}_3 \\ \underrightarrow{b}_2 \cdot \underrightarrow{a}_1 & \underrightarrow{b}_2 \cdot \underrightarrow{a}_2 & \underrightarrow{b}_2 \cdot \underrightarrow{a}_3 \\ \underrightarrow{b}_3 \cdot \underrightarrow{a}_1 & \underrightarrow{b}_3 \cdot \underrightarrow{a}_2 & \underrightarrow{b}_3 \cdot \underrightarrow{a}_3 \end{bmatrix}$$

- **기저 변환 관계**: $\underrightarrow{\mathcal{F}}_a^\top = \underrightarrow{\mathcal{F}}_b^\top C_{ba}$ 또는 전치하여 $\underrightarrow{\mathcal{F}}_b = C_{ba} \underrightarrow{\mathcal{F}}_a$.
- **역변환 및 직교성(Orthogonality)**: $a$와 $b$의 역할을 바꾸면 $v_a = C_{ab} v_b$이고, 동시에 $C_{ab} = \underrightarrow{\mathcal{F}}_a \cdot \underrightarrow{\mathcal{F}}_b^\top = (\underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top)^\top = C_{ba}^\top$이다. $v_b = C_{ba} v_a = C_{ba} C_{ab} v_b$가 모든 $v_b$에 대해 성립하므로:

$$C_{ba}^\top C_{ba} = C_{ba} C_{ba}^\top = \mathbf{1}, \qquad C_{ba}^{-1} = C_{ba}^\top = C_{ab}$$

- **행렬식(Determinant)**: 양변의 행렬식을 취하면 $(\det C_{ba})^2 = 1 \implies \det C_{ba} = \pm 1$이다. 두 좌표계가 모두 오른손 좌표계이므로 반사(Reflection, $-1$)가 아닌 **고유 회전(Proper Rotation)**만 허용되어 $\det C_{ba} = +1$이다. 즉 $C_{ba} \in SO(3)$이다.
- **합성 법칙(Composition, 아래첨자 소거 규칙)**: 세 좌표계 $a, b, c$에 대해 $v_c = C_{cb} v_b = C_{cb} C_{ba} v_a = C_{ca} v_a$이므로 안쪽 첨자 $b$가 자연스럽게 맞물려 소거된다.

$$C_{ca} = C_{cb} C_{ba}$$

#### 2) 결정적 혼동 방지: Barfoot 수동(Passive) $C_{ba}$ vs. Lynch & Park 능동(Active) $R_{ab}$
로보틱스 교과서와 논문을 넘나들 때 **부호 오류의 90%가 여기서 발생**한다. 두 규약의 관계를 정확히 짚고 넘어가자.

> **상황 설정**: 기준 좌표계 $\underrightarrow{\mathcal{F}}_a$의 $z$축을 중심으로 **반시계 방향(오른손 법칙 $+ \theta$)**으로 프레임 $\underrightarrow{\mathcal{F}}_b$가 회전했다고 하자.
> - **기하학적 기저 관계**: $\underrightarrow{b}_1 = \cos\theta\,\underrightarrow{a}_1 + \sin\theta\,\underrightarrow{a}_2$, $\underrightarrow{b}_2 = -\sin\theta\,\underrightarrow{a}_1 + \cos\theta\,\underrightarrow{a}_2$, $\underrightarrow{b}_3 = \underrightarrow{a}_3$.
> - **Barfoot의 $C_{ba} = \underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top$ (수동/좌표 변환 관점)**: 고정된 물리 벡터 $\underrightarrow{v}$의 좌표를 프레임 $a$에서 프레임 $b$로 바꿀 때($v_b = C_{ba} v_a$) 사용하는 행렬이다. $C_{ba}$의 **행(Row)**들이 $\underrightarrow{b}_i$를 $a$로 표현한 벡터가 된다.
> - **Lynch & Park의 $R_{ab}$ (능동/프레임 자세 관점)**: 프레임 $b$의 기저 축들을 프레임 $a$에서 표현하여 **열(Column)**로 세운 행렬이다($v_a = R_{ab} v_b$).

$$C_{ba} = C_z(\theta) = \begin{bmatrix} \cos\theta & \sin\theta & 0 \\ -\sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad R_{ab} = \mathrm{Rot}(\hat{z}, \theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix} = C_{ba}^\top = C_{ab}$$

핵심 통찰은 다음과 같다.
- **첨자 소거 규칙은 두 교재 모두 완벽히 같다** ($v_b = C_{ba} v_a$, $v_a = R_{ab} v_b$)! 즉 **기호 정의 자체는 모순이 없으며 $C_{ab} \equiv R_{ab}$이고 $C_{ba} \equiv R_{ba} = R_{ab}^\top$**이다.
- **차이가 생기는 지점은 "회전각 $+\theta$를 어느 방향 행렬에 붙이는가"**이다.
  - Barfoot Ch. 7.2(항공우주 수동 규약)는 **변환 행렬 $C_{ba}$**를 기본 변수로 두고 $C_3(\theta_3)$처럼 우상단에 $+\sin\theta$를 쓴다(따라서 로드리게스 공식에 $-\sin\phi\, a^\times$, 푸아송 방정식에 $-\omega^\times C$가 나온다).
  - 반면 Lynch & Park Ch. 3 및 **Barfoot Ch. 7.3.2(로보틱스 규약) 이후와 Ch. 8**에서는 로봇(차체 $v$)의 관성계($i$) 기준 자세 $C_{iv} = C_{vi}^\top$ 또는 지수 사상 $C = \exp(\phi^\wedge)$를 기본 객체로 두어 **로드리게스 공식에 $+\sin\phi\, a^\wedge$**가 나오도록 통일한다!

---

### 4.3 대체 회전 매개변수화 (Alternate Rotation Parameterizations)

#### 1) 주회전(Principal Rotations)과 오일러 각(Euler Angles), 그리고 짐벌 락(Gimbal Lock)
단일 좌표축 $1(x), 2(y), 3(z)$ 주위로 각도 $\theta_1, \theta_2, \theta_3$만큼 좌표계가 회전했을 때의 수동 주회전 행렬(Barfoot 7.2.2)은 다음과 같다.

$$C_1(\theta_1) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta_1 & \sin\theta_1 \\ 0 & -\sin\theta_1 & \cos\theta_1 \end{bmatrix}, \quad C_2(\theta_2) = \begin{bmatrix} \cos\theta_2 & 0 & -\sin\theta_2 \\ 0 & 1 & 0 \\ \sin\theta_2 & 0 & \cos\theta_2 \end{bmatrix}, \quad C_3(\theta_3) = \begin{bmatrix} \cos\theta_3 & \sin\theta_3 & 0 \\ -\sin\theta_3 & \cos\theta_3 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

임의의 3차원 회전은 연속된 3번의 주회전(총 12가지 조합: 6가지 Proper Euler + 6가지 Tait-Bryan / Cardan)으로 합성할 수 있다. 예를 들어 Barfoot이 대표 예시로 드는 **1-2-3 (Roll-Pitch-Yaw, $x \to y' \to z''$ 순서)** 시퀀스는 다음과 같다.

$$C_{ba}(\theta_1, \theta_2, \theta_3) = C_3(\theta_3) C_2(\theta_2) C_1(\theta_1)$$

이 행렬을 직접 전개하면 다음과 같다($c_i = \cos\theta_i, s_i = \sin\theta_i$).

$$C_{ba} = \begin{bmatrix} c_2 c_3 & c_1 s_3 + s_1 s_2 c_3 & s_1 s_3 - c_1 s_2 c_3 \\ -c_2 s_3 & c_1 c_3 - s_1 s_2 s_3 & s_1 c_3 + c_1 s_2 s_3 \\ s_2 & -s_1 c_2 & c_1 c_2 \end{bmatrix}$$

- **극한 검증 — 짐벌 락(Gimbal Lock) 특이점**: 피치 각 $\theta_2 = +\frac{\pi}{2}$를 대입하면 $c_2 = 0, s_2 = 1$이 되어 행렬이 다음처럼 붕괴한다.

$$C_{ba}\!\left(\theta_1, \frac{\pi}{2}, \theta_3\right) = \begin{bmatrix} 0 & \sin(\theta_1 + \theta_3) & -\cos(\theta_1 + \theta_3) \\ 0 & \cos(\theta_1 + \theta_3) & \sin(\theta_1 + \theta_3) \\ 1 & 0 & 0 \end{bmatrix}$$

$\theta_1$과 $\theta_3$가 오직 합 $\theta_1 + \theta_3$ 형태로만 등장한다! 즉 첫 번째 축($a_1$)과 세 번째 축($b_3$)이 일직선으로 정렬되면서 회전 자유도 하나가 퇴화(Degenerate)하고, 역변환 $(\theta_1, \theta_3)$이 유일하게 결정되지 않으며 4.4절에서 보듯 각속도 역매핑 $S^{-1}$이 무한대로 발산한다.

#### 2) 축-각(Axis-Angle)과 오일러의 회전 정리, 로드리게스 공식 유도
**오일러의 회전 정리(Euler's Theorem)**에 따르면, 임의의 3차원 회전 $C \in SO(3)$는 반드시 변하지 않는 단위 회전축 $a \in \mathbb{R}^3$ ($\Vert a \Vert = 1$)을 갖는다. 이를 대수적으로 증명하자.

$$\det(C - \mathbf{1}) = \det(C - C C^\top) = \det(C)\det(\mathbf{1} - C^\top) = (+1)\det\big((\mathbf{1} - C)^\top\big) = \det(\mathbf{1} - C) = (-1)^3 \det(C - \mathbf{1})$$

따라서 $\det(C - \mathbf{1}) = -\det(C - \mathbf{1}) \implies \det(C - \mathbf{1}) = 0$이다. 즉 $\lambda = 1$은 모든 $C \in SO(3)$의 고유값이며, 이에 대응하는 단위 고유벡터 $a$가 $C a = a$를 만족하는 회전축이다!

이제 단위축 $a$와 회전각 $\phi$로부터 수동 회전행렬 $C_{ba}$를 기하학적으로 유도하자. 프레임 $a$의 임의 벡터 $v_a$를 회전축 $a$에 **평행한 성분**과 **수직인 성분**으로 직교 분해한다.

$$v_\parallel = (a^\top v_a) a = (a a^\top) v_a, \qquad v_\perp = v_a - v_\parallel = (\mathbf{1} - a a^\top) v_a$$

프레임 $b$가 $a$축 주위로 $+\phi$ 회전했을 때, 고정된 벡터 $\underrightarrow{v}$는 프레임 $b$에서 보기에 $a$축 주위로 $-\phi$만큼 돌아간 것처럼 보인다(수동 관점). 평행 성분 $v_\parallel$은 불변이고, 수직 성분 $v_\perp$은 평면 내에서 $v_\perp$ 방향과 $(-a \times v_\perp) = -a^\times v_a$ 방향으로 회전한다.

$$v_b = v_\parallel + \cos\phi\, v_\perp - \sin\phi\, (a^\times v_a) = (a a^\top) v_a + \cos\phi(\mathbf{1} - a a^\top) v_a - \sin\phi\, a^\times v_a$$

모든 $v_a \in \mathbb{R}^3$에 대해 성립하므로 **로드리게스 회전 공식(Rodrigues' Formula, 수동 규약 Barfoot Eq. 7.12)**을 얻는다.

$$C_{ba} = \cos\phi\,\mathbf{1} + (1 - \cos\phi)\, a a^\top - \sin\phi\, a^\times$$

여기에 외적 항등식 $(a^\times)^2 = a a^\top - (a^\top a)\mathbf{1} = a a^\top - \mathbf{1}$을 대입하면 동치 형태인 $C_{ba} = \mathbf{1} - \sin\phi\, a^\times + (1 - \cos\phi)(a^\times)^2$를 얻는다. 그리고 **전치(능동 / 로보틱스 규약 $C_{ab} = C_{ba}^\top$)**를 취하면 $(a^\times)^\top = -a^\times$이므로 부호가 반전된다.

$$C_{ab} = C_{ba}^\top = \cos\phi\,\mathbf{1} + (1 - \cos\phi)\, a a^\top + \sin\phi\, a^\wedge = \mathbf{1} + \sin\phi\, a^\wedge + (1 - \cos\phi)(a^\wedge)^2$$

- **역변환(회전행렬 $\to$ 축-각)**: 양변의 대각합(Trace)을 취하면 $\mathrm{tr}(\mathbf{1}) = 3$, $\mathrm{tr}(a a^\top) = a^\top a = 1$, $\mathrm{tr}(a^\times) = 0$이므로:

$$\mathrm{tr}(C_{ba}) = 3\cos\phi + (1 - \cos\phi) = 1 + 2\cos\phi \implies \phi = \cos^{-1}\!\left(\frac{\mathrm{tr}(C_{ba}) - 1}{2}\right)$$

축 $a$는 $C_{ba} - C_{ba}^\top = -2\sin\phi\, a^\times$로부터 구할 수 있으나, $\phi = 0$ 또는 $\phi = \pi$ 근처에서는 $\sin\phi \to 0$이 되어 수치적으로 불안정해지므로 $\phi = \pi$ 부근에서는 $(C_{ba} + \mathbf{1})/2 = a a^\top$의 최대 노름 열벡터로 추출해야 한다.

#### 3) 단위 쿼터니언(Unit Quaternions / Euler Parameters)과 깁스 벡터(Gibbs Vector)
Barfoot은 단위 쿼터니언(Euler Parameters)을 **벡터부 $\varepsilon \in \mathbb{R}^3$를 앞, 스칼라부 $\eta \in \mathbb{R}$를 뒤**에 놓는 Hamilton/JPL 혼용이 아닌 Barfoot/Shuster-스타일 $4\times 1$ 열벡터로 정의한다.

$$q = \begin{bmatrix} \varepsilon \\ \eta \end{bmatrix} = \begin{bmatrix} a \sin(\phi / 2) \\ \cos(\phi / 2) \end{bmatrix} \in \mathbb{R}^4, \qquad q^\top q = \varepsilon^\top \varepsilon + \eta^2 = 1$$

- **이중 피복(Double Cover, $q \equiv -q$)**: $\phi$를 $\phi + 2\pi$로 바꾸면 $\cos((\phi+2\pi)/2) = -\cos(\phi/2)$, $\sin((\phi+2\pi)/2) = -\sin(\phi/2)$가 되어 $-q$가 되지만 물리적 회전은 동일하다. 즉 단위 초구 $S^3$의 대척점(Antipodal Points) $q$와 $-q$가 $SO(3)$의 동일한 한 점으로 매핑된다(2-to-1 covering).
- **행렬 연산자 $q^+, q^\oplus$와 쿼터니언 곱**: Barfoot은 쿼터니언 곱셈을 $4\times 4$ 행렬 곱으로 표현한다.

$$q^+ = \begin{bmatrix} \eta\mathbf{1} - \varepsilon^\times & \varepsilon \\ -\varepsilon^\top & \eta \end{bmatrix}, \qquad q^\oplus = \begin{bmatrix} \eta\mathbf{1} + \varepsilon^\times & \varepsilon \\ -\varepsilon^\top & \eta \end{bmatrix}$$

두 회전 $q_1, q_2$의 합성은 $q_3 = q_2^+ q_1 = q_1^\oplus q_2$이며, 역쿼터니언은 $q^{-1} = [-\varepsilon^\top, \eta]^\top$이다. 이를 이용하면 회전행렬과의 직접 관계가 단 한 줄로 도출된다.

$$\begin{bmatrix} C_{ba}(q) & 0 \\ 0^\top & 1 \end{bmatrix} = q^+ (q^{-1})^\oplus = (q^\oplus)^\top q^+$$

우변을 블록 곱으로 직접 전개하면 반각 공식($\cos\phi = \eta^2 - \varepsilon^\top\varepsilon$, $1 - \cos\phi = 2\sin^2(\phi/2)$, $\sin\phi = 2\eta\sin(\phi/2)$)과 정확히 일치하는 수동 회전행렬 공식을 얻는다.

$$C_{ba}(q) = (\eta^2 - \varepsilon^\top\varepsilon)\mathbf{1} + 2\varepsilon\varepsilon^\top - 2\eta\varepsilon^\times$$

능동(로보틱스) 규약에서는 전치를 취해 마지막 항의 부호가 $+2\eta\varepsilon^\wedge$로 바뀐다. 쿼터니언은 **특이점이 전혀 없고**($S^3$ 전체에서 매끄러움) 4개 숫자만 저장하면 되지만, **단위 노름 제약 $q^\top q = 1$**과 **$q \equiv -q$ 부호 모호성**을 항상 관리해야 한다.

- **깁스 벡터(Gibbs Vector / Rodrigues Parameters)**: 스칼라부로 벡터부를 나눈 3변수 최소 표현 $g = \varepsilon / \eta = a \tan(\phi/2)$를 정의하면 **케일리 변환(Cayley Transform)**을 통해 삼각함수 없이 유리함수만으로 회전행렬을 표현할 수 있다.

$$C_{ba}(g) = (\mathbf{1} + g^\times)^{-1}(\mathbf{1} - g^\times) = \frac{(1 - g^\top g)\mathbf{1} + 2 g g^\top - 2 g^\times}{1 + g^\top g}$$

단, $\phi = \pm \pi$에서 $\tan(\phi/2) \to \infty$로 발산하는 특이점이 존재한다.

---

### 4.4 회전 기구학(Poisson's Kinematical Equation)과 미소 섭동(Perturbing Rotations)

#### 1) 푸아송(Poisson) 회전 기구학 방정식 단계별 유도
관성 좌표계 $\underrightarrow{\mathcal{F}}_a$에 대해 회전하는 차체 좌표계 $\underrightarrow{\mathcal{F}}_b(t)$를 생각하자. $C_{ba}(t) = \underrightarrow{\mathcal{F}}_b(t) \cdot \underrightarrow{\mathcal{F}}_a^\top$을 시간 $t$에 대해 미분하면 $\underrightarrow{\mathcal{F}}_a$는 고정되어 있으므로 다음을 얻는다.

$$\dot{C}_{ba} = \underrightarrow{\mathcal{F}}_b^{\bullet} \cdot \underrightarrow{\mathcal{F}}_a^\top$$

여기서 $\underrightarrow{\mathcal{F}}_b^{\bullet}$은 관성계 $a$에서 관측한 이동 기저 벡터 $\underrightarrow{b}_i(t)$의 시간 변화율이다. 직교성 항등식 $C_{ba} C_{ba}^\top = \mathbf{1}$을 시간 미분해 보자.

$$\dot{C}_{ba} C_{ba}^\top + C_{ba} \dot{C}_{ba}^\top = 0 \implies \dot{C}_{ba} C_{ba}^\top = -\big(\dot{C}_{ba} C_{ba}^\top\big)^\top$$

놀랍게도 행렬 $\dot{C}_{ba} C_{ba}^\top$는 **반대칭(Skew-Symmetric) 행렬**이다! 모든 $3\times 3$ 반대칭 행렬은 유일한 $3\times 1$ 벡터의 $(\cdot)^\times$로 쓸 수 있으므로, 프레임 $a$에 대한 프레임 $b$의 각속도(프레임 $b$에서 표현)를 $\omega_b^{ba}$라 정의하면(오른손 법칙의 기저 속도 $\underrightarrow{b}_i^{\bullet} = \underrightarrow{\omega}^{ba} \times \underrightarrow{b}_i$로부터 부호 확인!):

$$\underrightarrow{\mathcal{F}}_b^{\bullet} = \begin{bmatrix} \underrightarrow{\omega}^{ba} \times \underrightarrow{b}_1 \\ \underrightarrow{\omega}^{ba} \times \underrightarrow{b}_2 \\ \underrightarrow{\omega}^{ba} \times \underrightarrow{b}_3 \end{bmatrix} = -\omega_b^{ba\times} \underrightarrow{\mathcal{F}}_b$$

부호를 반드시 확인하자! 첫 번째 성분 $\underrightarrow{\omega}^{ba} \times \underrightarrow{b}_1 = (\omega_1 \underrightarrow{b}_1 + \omega_2 \underrightarrow{b}_2 + \omega_3 \underrightarrow{b}_3) \times \underrightarrow{b}_1 = \omega_3 \underrightarrow{b}_2 - \omega_2 \underrightarrow{b}_3$이다. 한편 $-\omega_b^{ba\times} \underrightarrow{\mathcal{F}}_b$의 첫 번째 행은 $[0, \omega_3, -\omega_2] [\underrightarrow{b}_1, \underrightarrow{b}_2, \underrightarrow{b}_3]^\top = \omega_3 \underrightarrow{b}_2 - \omega_2 \underrightarrow{b}_3$로 **정확히 일치**한다!

이제 이 식을 $\dot{C}_{ba} = \underrightarrow{\mathcal{F}}_b^{\bullet} \cdot \underrightarrow{\mathcal{F}}_a^\top$에 대입하면 **푸아송 기구학 방정식(Poisson's Kinematical Equation, Barfoot Eq. 7.45)**이 완성된다.

$$\dot{C}_{ba} = -\omega_b^{ba\times} \underbrace{(\underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top)}_{C_{ba}} = -\omega_b^{ba\times} C_{ba}$$

- **능동/로보틱스 규약($C_{ab} = C_{ba}^\top$)으로의 변환**: 양변을 전치하면 $(-\omega_b^{ba\times})^\top = +\omega_b^{ba\wedge}$이므로 Lynch & Park Ch. 3의 친숙한 바디 각속도 방정식이 즉시 복원된다!

$$\dot{C}_{ab} = C_{ab}\, \omega_b^{ba\wedge}$$

- **오일러 각 속도와의 관계 ($S$ 행렬)**: 1-2-3 오일러 시퀀스 $C_{ba} = C_3(\theta_3) C_2(\theta_2) C_1(\theta_1)$를 시간 미분하여 $\omega_b^{ba\times} = -\dot{C}_{ba} C_{ba}^\top$을 전개하면:

$$\omega_b^{ba} = \underbrace{\begin{bmatrix} c_2 c_3 & s_3 & 0 \\ -c_2 s_3 & c_3 & 0 \\ s_2 & 0 & 1 \end{bmatrix}}_{S(\theta_2, \theta_3)} \begin{bmatrix} \dot{\theta}_1 \\ \dot{\theta}_2 \\ \dot{\theta}_3 \end{bmatrix} \implies \dot{\theta} = S(\theta_2, \theta_3)^{-1} \omega_b^{ba}$$

여기서 $\det S(\theta_2, \theta_3) = c_2(c_3^2 + s_3^2) = \cos\theta_2$이다. 따라서 피치 각 $\theta_2 = \pm \pi/2$에서 $\det S = 0$이 되어 $S^{-1}$이 존재하지 않으며, 유한한 각속도 $\omega_b^{ba}$를 만들어내기 위해 오일러 각속도 $\dot{\theta}$가 무한대로 발산한다(동역학적 짐벌 락).

#### 2) 회전의 미소 섭동(Perturbing Rotations) — 왜 덧셈 섭동이 실패하는가?
비선형 상태추정(EKF, Gauss-Newton)에서는 동작점(Operating Point) $\bar{C}_{ba}$ 근방에서 회전을 미소하게 섭동시켜 선형화해야 한다. 만약 유클리드 공간처럼 **덧셈 섭동** $C_{ba} = \bar{C}_{ba} + \delta C$를 시도하면 어떤 일이 벌어질까?

$$C_{ba}^\top C_{ba} = (\bar{C}_{ba} + \delta C)^\top (\bar{C}_{ba} + \delta C) = \mathbf{1} + \bar{C}_{ba}^\top \delta C + \delta C^\top \bar{C}_{ba} + \delta C^\top \delta C$$

1차 근사에서 직교성을 유지하려면 $\bar{C}_{ba}^\top \delta C$가 반대칭 행렬이어야 한다는 6개의 비자명한 제약이 붙고, 2차 항 $\delta C^\top \delta C \neq 0$ 때문에 **아무리 작은 $\delta C$라도 $\bar{C}_{ba} + \delta C$는 절대로 $SO(3)$ 위에 놓이지 않는다!**

반면, 오일러 각 섭동 $\theta = \bar{\theta} + \delta\theta$에서 출발하여 정확한 1차 테일러 전개를 수행해 보자. 먼저 단일 축 회전 $C_i(\theta_i)$의 미분은 $\frac{d C_i}{d\theta_i} = -1_i^\times C_i(\theta_i)$이다(푸아송 방정식에서 $\omega = 1_i \dot{\theta}_i$인 경우). 이를 연쇄 법칙으로 $C_{ba}(\theta) = C_3(\theta_3) C_2(\theta_2) C_1(\theta_1)$에 적용하고 $\delta\phi \triangleq S(\bar{\theta}_2, \bar{\theta}_3)\delta\theta \in \mathbb{R}^3$를 정의하면:

$$C_{ba}(\bar{\theta} + \delta\theta) = C_3(\bar{\theta}_3 + \delta\theta_3) C_2(\bar{\theta}_2 + \delta\theta_2) C_1(\bar{\theta}_1 + \delta\theta_1) \approx (\mathbf{1} - \delta\theta_3 1_3^\times) C_3 (\mathbf{1} - \delta\theta_2 1_2^\times) C_2 (\mathbf{1} - \delta\theta_1 1_1^\times) C_1$$

행렬 곱의 1차 항만 모으고 $(C u)^\times = C u^\times C^\top \implies C u^\times = (C u)^\times C$ 항등식을 써서 모든 반대칭 행렬을 맨 왼쪽으로 끌어내면:

$$C_{ba}(\bar{\theta} + \delta\theta) \approx \Big(\mathbf{1} - \big(\delta\theta_3 1_3 + \delta\theta_2 C_3 1_2 + \delta\theta_1 C_3 C_2 1_1\big)^\times\Big) C_3 C_2 C_1 = (\mathbf{1} - \delta\phi^\times) \bar{C}_{ba}$$

이것이 Ch. 7에서 가장 중요한 결과 중 하나인 **곱셈 미소 섭동(Multiplicative Infinitesimal Perturbation)**이다!
- **물리적 의미**: $\delta\phi \in \mathbb{R}^3$는 프레임 $b$에서 표현된 3자유도 미소 회전 벡터(제약 없음!)이며, $(\mathbf{1} - \delta\phi^\times)$는 미소 회전행렬의 1차 근사이다(실제로 $(\mathbf{1} - \delta\phi^\times)^\top(\mathbf{1} - \delta\phi^\times) = \mathbf{1} + O(\Vert\delta\phi\Vert^2)$로 1차까지 직교성을 자동 만족한다!).
- **회전된 벡터의 야코비안**: 임의의 고정 벡터 $v$에 대해 $C_{ba} v$를 섭동하면:

$$C_{ba} v \approx (\mathbf{1} - \delta\phi^\times) \bar{C}_{ba} v = \bar{C}_{ba} v - \delta\phi^\times (\bar{C}_{ba} v) = \bar{C}_{ba} v + (\bar{C}_{ba} v)^\times \delta\phi$$

따라서 벡터 함수 $f(\theta) = C_{ba}(\theta)v$의 야코비안은 $\frac{\partial (C_{ba} v)}{\partial \delta\phi} = (\bar{C}_{ba} v)^\times$, 그리고 오일러 각에 대해서는 $\frac{\partial (C_{ba} v)}{\partial \theta} = (\bar{C}_{ba} v)^\times S(\bar{\theta}_2, \bar{\theta}_3)$가 된다.
- **Ch. 8로의 직결**: Ch. 8에서는 이 1차 근사 $(\mathbf{1} - \delta\phi^\times)$를 정확한 지수 사상 $\exp(-\delta\phi^\times)$ (또는 로보틱스 규약 $\exp(\delta\phi^\wedge)$)으로 끌어올려 오일러 각 $S$ 자체를 완전히 제거한다!

---

### 4.5 3차원 자세(Poses: $4\times 4$ Transformation Matrices)와 프레네-세레 프레임

#### 1) $4\times 4$ 동차 변환 행렬: 수동 변환 $T_{ba}$ vs. 로보틱스 규약 $T_{ab}$
공간상의 점 $P$의 위치 벡터를 좌표계 $\underrightarrow{\mathcal{F}}_a$의 원점에서 잰 벡터를 $\underrightarrow{r}^{pa}$, 좌표계 $\underrightarrow{\mathcal{F}}_b$의 원점에서 잰 벡터를 $\underrightarrow{r}^{pb}$, 그리고 $a$의 원점에서 $b$의 원점까지 벡터를 $\underrightarrow{r}^{ba}$라 하자. 벡터 삼각형 합성에 의해:

$$\underrightarrow{r}^{pb} = \underrightarrow{r}^{pa} - \underrightarrow{r}^{ba}$$

좌변은 $\underrightarrow{\mathcal{F}}_b$로, 우변은 $\underrightarrow{\mathcal{F}}_a$로 성분 표현한 뒤 $C_{ba}$를 적용하면:

$$r_b^{pb} = C_{ba}(r_a^{pa} - r_a^{ba}) = C_{ba} r_a^{pa} - C_{ba} r_a^{ba}$$

이 아핀 변환(Affine Transformation: 회전 + 평행이동)을 **동차 좌표(Homogeneous Coordinates)** $p_a = \begin{bmatrix} r_a^{pa} \\ 1 \end{bmatrix} \in \mathbb{R}^4$를 써서 단일 행렬 곱으로 통합하면 다음과 같은 $4\times 4$ **변환 행렬(Transformation Matrix)** $T_{ba}$를 얻는다.

$$\begin{bmatrix} r_b^{pb} \\ 1 \end{bmatrix} = \underbrace{\begin{bmatrix} C_{ba} & -C_{ba} r_a^{ba} \\ 0^\top & 1 \end{bmatrix}}_{T_{ba}} \begin{bmatrix} r_a^{pa} \\ 1 \end{bmatrix} \iff p_b = T_{ba} p_a$$

이제 양변의 역변환을 취하거나, $r_a^{pa} = C_{ab} r_b^{pb} + r_a^{ba}$를 직접 동차 행렬로 쓰면 **로보틱스 규약(Robotics Convention, Barfoot 7.3.2 & Lynch & Park Ch. 3)**의 $T_{ab}$를 얻는다.

$$T_{ab} = T_{ba}^{-1} = \begin{bmatrix} C_{ab} & r_a^{ba} \\ 0^\top & 1 \end{bmatrix} = \begin{bmatrix} C_{ba}^\top & r_a^{ba} \\ 0^\top & 1 \end{bmatrix}$$

> **주의 (Barfoot 책 전체에서의 표기 전환!)**:
> Barfoot Ch. 7.3.2부터 관성계 $i$와 로봇 차체 $v$에 대해 두 형태를 모두 명시한다.
> - $T_{iv} = \begin{bmatrix} C_{iv} & r_i^{vi} \\ 0^\top & 1 \end{bmatrix}$: 로봇의 위치 $r_i^{vi}$와 자세 $C_{iv}$가 행렬 블록에 그대로 보이므로 **로봇 상태를 직관적으로 읽고 그릴 때** 편리하다(Lynch & Park의 $T_{sb}$와 동일).
> - $T_{vi} = T_{iv}^{-1} = \begin{bmatrix} C_{vi} & -C_{vi} r_i^{vi} \\ 0^\top & 1 \end{bmatrix} = \begin{bmatrix} C_{vi} & r_v^{iv} \\ 0^\top & 1 \end{bmatrix}$: 관성계 랜드마크 $p_i$를 로봇/센서 좌표계로 직접 변환($p_v = T_{vi} p_i$)할 수 있어 **카메라/LiDAR 관측 모델과 Ch. 8~10의 SLAM 수식**에서 압도적으로 자주 쓰인다!

#### 2) 프레네-세레 프레임(Frenet-Serret Frame)과 자세 기구학
3차원 공간 곡선 $\underrightarrow{r}(s)$(호의 길이 $s$로 매개화)를 따라 움직이는 로봇 차체 좌표계 $\underrightarrow{\mathcal{F}}_v$를 곡선의 **접선(Tangent $\underrightarrow{v}_1$)**, **주법선(Normal $\underrightarrow{v}_2$)**, **종법선(Binormal $\underrightarrow{v}_3 = \underrightarrow{v}_1 \times \underrightarrow{v}_2$)**으로 정의하면, 미분기하학의 **프레네-세레 공식**은 다음과 같다($\kappa$: 곡률 Curvature, $\tau$: 비틀림 Torsion).

$$\frac{d}{ds} \begin{bmatrix} \underrightarrow{v}_1 \\ \underrightarrow{v}_2 \\ \underrightarrow{v}_3 \end{bmatrix} = \begin{bmatrix} 0 & \kappa & 0 \\ -\kappa & 0 & \tau \\ 0 & -\tau & 0 \end{bmatrix} \begin{bmatrix} \underrightarrow{v}_1 \\ \underrightarrow{v}_2 \\ \underrightarrow{v}_3 \end{bmatrix} = -\begin{bmatrix} \tau \\ 0 \\ \kappa \end{bmatrix}^\times \underrightarrow{\mathcal{F}}_v$$

시간 $t$에 대한 호의 길이 변화율(전진 속력)을 $v(t) = \dot{s}(t)$라 하면 연쇄 법칙 $\frac{d}{dt} = v \frac{d}{ds}$에 의해 차체 좌표계에서 표현한 선속도와 각속도가 깔끔하게 도출된다.

$$\nu_v^{vi} = \begin{bmatrix} v \\ 0 \\ 0 \end{bmatrix}, \qquad \omega_v^{vi} = \begin{bmatrix} v\tau \\ 0 \\ v\kappa \end{bmatrix}$$

일반적인 6자유도 강체 운동($\nu_v^{vi} \in \mathbb{R}^3, \omega_v^{vi} \in \mathbb{R}^3$)으로 확장하여 $T_{vi} = \begin{bmatrix} C_{vi} & -C_{vi} r_i^{vi} \\ 0^\top & 1 \end{bmatrix}$를 시간 미분해 보자. 우상단 블록의 미분은 다음과 같다.

$$\frac{d}{dt}(-C_{vi} r_i^{vi}) = -\dot{C}_{vi} r_i^{vi} - C_{vi} \dot{r}_i^{vi} = \omega_v^{vi\wedge} C_{vi} r_i^{vi} - \nu_v^{vi} = -\omega_v^{vi\wedge}(-C_{vi} r_i^{vi}) - \nu_v^{vi}$$

따라서 $4\times 4$ **자세 기구학 방정식(Pose Kinematics)**이 두 쌍대 형태로 완결된다(Barfoot Eq. 7.97–7.99).

$$\dot{T}_{vi} = \underbrace{\begin{bmatrix} -\omega_v^{vi\wedge} & -\nu_v^{vi} \\ 0^\top & 0 \end{bmatrix}}_{\varpi_v^{vi\wedge} \text{ (부호 주의)}} T_{vi}, \qquad \dot{T}_{iv} = T_{iv} \begin{bmatrix} \omega_v^{vi\wedge} & \nu_v^{vi} \\ 0^\top & 0 \end{bmatrix}$$

- **특수 경우 검증 — 2D 유니사이클(Unicycle) 모델**: 평면 운동($\tau = 0, \omega_v^{vi} = [0, 0, \omega]^\top, \nu_v^{vi} = [v, 0, 0]^\top$)과 $C_{iv} = R_z(\theta)$, $r_i^{vi} = [x, y, 0]^\top$을 $\dot{T}_{iv}$에 대입하면:

$$\dot{x} = v\cos\theta, \qquad \dot{y} = v\sin\theta, \qquad \dot{\theta} = \omega$$

고전적인 2D 차동구동/유니사이클 기구학이 3D 자세 기구학의 정확한 부분집합으로 환원됨을 확인할 수 있다!

---

### 4.6 3차원 로보틱스 센서 모델(Sensor Models) 및 야코비안

3D 상태추정에서 관측 모델은 보통 관성계 랜드마크 $p_i$를 센서 좌표계로 옮긴 점 $\rho = [x, y, z]^\top \in \mathbb{R}^3$ (동차형 $p_s = T_{si} p_i$)을 입력받아 센서 측정치 $y = s(\rho) + n$을 출력한다. EKF와 Gauss-Newton 최적화를 위해서는 관측 방정식뿐 아니라 **야코비안 $\frac{\partial s}{\partial \rho}$**를 정확히 구해야 한다.

#### 1) 원근 핀홀 카메라(Perspective Pinhole Camera)
카메라 좌표계($z$축: 광축 전방, $x$축: 우측, $y$축: 하방)의 3D 점 $\rho = [x, y, z]^\top$ ($z > 0$)가 초점거리 $f$의 이미지 평면에 투영될 때, 닮음 삼각형에 의해 **정규화 이미지 좌표(Normalized Image Coordinates)** $p$는 다음과 같다.

$$p = \begin{bmatrix} x_n \\ y_n \\ 1 \end{bmatrix} = \frac{1}{z} \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \frac{1}{z}\rho$$

여기에 픽셀 스케일($f_u, f_v$), 주점 오프셋($c_u, c_v$), 비대칭 왜곡(Skew, 보통 $0$)을 포함하는 **내부 파라미터 행렬(Intrinsic Matrix)** $K$를 곱하면 픽셀 동차 좌표 $q = [u, v, 1]^\top$이 된다.

$$q = \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = K p = \frac{1}{z} \underbrace{\begin{bmatrix} f_u & 0 & c_u \\ 0 & f_v & c_v \\ 0 & 0 & 1 \end{bmatrix}}_{K} \begin{bmatrix} x \\ y \\ z \end{bmatrix}$$

따라서 2D 픽셀 관측 모델 $y = [u, v]^\top = P K \frac{1}{z}\rho$ (단, $P = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$)와 그 **$2\times 3$ 야코비안**은 다음과 같다.

$$y = \begin{bmatrix} f_u \frac{x}{z} + c_u \\ f_v \frac{y}{z} + c_v \end{bmatrix}, \qquad \frac{\partial y}{\partial \rho} = \begin{bmatrix} \frac{f_u}{z} & 0 & -\frac{f_u x}{z^2} \\ 0 & \frac{f_v}{z} & -\frac{f_v y}{z^2} \end{bmatrix}$$

- **기하학적 직관 (단안 스케일 모호성)**: $\rho$를 $\alpha\rho$ ($\alpha > 0$)로 스케일링해도 $y$는 불변이다. 실제로 야코비안의 영공간(Nullspace)을 계산하면 $\frac{\partial y}{\partial \rho}\rho = 0$이므로 깊이 방향($\rho$ 방향) 정보는 단안 카메라 1장만으로는 관측 불가능(Unobservable)하다.
- **다중 시점 기하(Two-View Geometry: Essential, Fundamental, Homography)**:
  - 두 카메라 프레임 $a, b$가 같은 3D 점을 관측할 때 $\rho_b = C_{ba}\rho_a + r_b^{ab}$이므로 양변에 $r_b^{ab\wedge}$를 곱해 평행이동 성분을 소거하고 $\rho_b^\top$를 곱하면 **에피폴라 제약(Epipolar Constraint)**이 유도된다.

$$p_a^\top E_{ab} p_b = 0, \qquad E_{ab} = C_{ba}^\top r_b^{ab\wedge} \quad (\text{Essential Matrix, rank } 2)$$

  - 정규화 좌표 $p = K^{-1} q$를 대입하면 픽셀 좌표에 대한 **기본 행렬(Fundamental Matrix)**을 얻는다.

$$q_a^\top F_{ab} q_b = 0, \qquad F_{ab} = K_a^{-\top} E_{ab} K_b^{-1}$$

  - 관측된 점들이 법선 $n_a$, 원점 거리 $d_a$인 단일 평면($n_a^\top \rho_a = d_a$) 위에 놓여 있다면 $1 = \frac{1}{d_a} n_a^\top \rho_a$를 대입해 $\rho_b = C_{ba}\left(\mathbf{1} + \frac{1}{d_a} r_a^{ba} n_a^\top\right)\rho_a$가 되고, 픽셀 간 1대1 사영 변환인 **호모그래피(Homography)** $p_b = H_{ba} p_a$가 도출된다.

#### 2) 스테레오 카메라(Stereo Camera)
정렬된(Rectified) 두 평행 카메라(좌측 $\ell$, 우측 $r$, 중심 간 거리 베이스라인 $b$)를 사용하면 단안 카메라의 깊이 모호성이 즉시 해소된다. Barfoot은 두 가지 모델을 제시한다.

1. **중점 기준 스테레오 모델(Midpoint Model, Barfoot Ch. 7.4.2 & Ch. 8.3.7)**: 센서 프레임 원점을 두 카메라 정중앙에 둘 때, 좌측 카메라는 $x = -b/2$, 우측 카메라는 $x = +b/2$에 위치한다.

$$y = \begin{bmatrix} u_\ell \\ v_\ell \\ u_r \\ v_r \end{bmatrix} = \underbrace{\begin{bmatrix} f_u & 0 & c_u & f_u \frac{b}{2} \\ 0 & f_v & c_v & 0 \\ f_u & 0 & c_u & -f_u \frac{b}{2} \\ 0 & f_v & c_v & 0 \end{bmatrix}}_{M} \frac{1}{z} \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix}$$

2. **좌측 카메라 기준 모델 & 시차(Disparity)**: 원점을 좌측 카메라에 두면 $u_\ell = f_u\frac{x}{z} + c_u$, $u_r = f_u\frac{x - b}{z} + c_u$이므로 **시차(Disparity)** $d$와 깊이 $z$의 역산 관계가 얻어진다.

$$d \triangleq u_\ell - u_r = \frac{f_u b}{z} \implies z = \frac{f_u b}{d}$$

- **중점 모델의 $4\times 3$ 야코비안**:

$$\frac{\partial y}{\partial \rho} = \begin{bmatrix} \frac{f_u}{z} & 0 & -\frac{f_u (x + b/2)}{z^2} \\ 0 & \frac{f_v}{z} & -\frac{f_v y}{z^2} \\ \frac{f_u}{z} & 0 & -\frac{f_u (x - b/2)}{z^2} \\ 0 & \frac{f_v}{z} & -\frac{f_v y}{z^2} \end{bmatrix}$$

- **물리적 통찰 (깊이 오차의 제곱 법칙)**: $z = f_u b / d$를 미분하면 $|\delta z| \approx \frac{z^2}{f_u b} |\delta d|$이다. 즉 스테레오 카메라의 깊이 표준편차는 거리의 **제곱($z^2$)**에 비례해 폭증하므로 원거리 랜드마크에서는 시차가 0에 수렴해 단안 카메라처럼 퇴화한다.

#### 3) 거리-방위각-고도각 센서(Range-Azimuth-Elevation, RAE / 3D LiDAR)
3D LiDAR나 레이더는 센서 좌표계 점 $\rho = [x, y, z]^\top$을 구면좌표계 $(r, \alpha, \epsilon)$로 측정한다(여기서 $r$: 거리 Range, $\alpha$: 방위각 Azimuth, $\epsilon$: 고도각 Elevation).

$$y = \begin{bmatrix} r \\ \alpha \\ \epsilon \end{bmatrix} = \begin{bmatrix} \sqrt{x^2 + y^2 + z^2} \\ \mathrm{atan2}(y, x) \\ \mathrm{atan2}\!\left(z, \sqrt{x^2 + y^2}\right) \end{bmatrix}$$

역변환은 $\rho = [r\cos\epsilon\cos\alpha,\; r\cos\epsilon\sin\alpha,\; r\sin\epsilon]^\top$이며, $d_{xy} \triangleq \sqrt{x^2 + y^2}$로 둘 때 **$3\times 3$ 야코비안**은 연쇄 법칙으로 다음과 같이 깔끔하게 유도된다.

$$\frac{\partial y}{\partial \rho} = \begin{bmatrix} \frac{x}{r} & \frac{y}{r} & \frac{z}{r} \\ -\frac{y}{d_{xy}^2} & \frac{x}{d_{xy}^2} & 0 \\ -\frac{xz}{r^2 d_{xy}} & -\frac{yz}{r^2 d_{xy}} & \frac{d_{xy}}{r^2} \end{bmatrix}$$

- **특수 경우 검증**: $z = 0$ 평면의 2D 레이저 스캐너(Range-Bearing)에서는 위 2개 행만 남아 $\frac{\partial r}{\partial (x,y)} = [\frac{x}{r}, \frac{y}{r}]$, $\frac{\partial \alpha}{\partial (x,y)} = [-\frac{y}{r^2}, \frac{x}{r^2}]$로 환원된다. 또한 $d_{xy} \to 0$($z$축 극점)에서 방위각 $\alpha$의 야코비안이 발산하는 구면좌표 특이점도 확인할 수 있다.

#### 4) 관성측정장치(Inertial Measurement Unit, IMU — 2판 개정)
IMU는 3축 자이로스코프(Gyroscope)와 3축 가속도계(Accelerometer)로 구성되며, 외부 랜드마크 없이 자기수용(Proprioceptive) 고속 측정을 제공한다. Barfoot 2판(Sec. 7.4.4)은 **IMU 센서 프레임 $s$가 로봇 차체 프레임 $v$와 일치하지 않는 경우(Extrinsic 오프셋 $C_{sv}, r_v^{sv}$)**까지 엄밀히 유도한다.

1. **자이로스코프 모델**: 관성계 $i$ 대비 차체 $v$의 각속도 $\omega_v^{vi}$를 센서 프레임 $s$로 회전시켜 측정하며, 실제 센서에서는 서서히 표류하는 바이어스 $b_g$와 백색 잡음 $n_g$가 더해진다.

$$\omega_s = C_{sv} \omega_v^{vi} + b_g + n_g$$

2. **가속도계 모델 — 비력(Specific Force)과 레버암(Lever-Arm) 효과 단계별 유도**:
   가속도계 내부의 질량-스프링 구조는 중력 자체가 아니라 **중력을 제외한 지지 반력(비중력 가속도), 즉 비력(Specific Force)** $a_s = C_{si}(\ddot{r}_i^{si} - g_i)$를 측정한다(여기서 $g_i \approx [0, 0, -9.81]^\top \text{m/s}^2$는 관성계 중력 벡터).
   먼저 관성계에서 본 IMU 위치는 $r_i^{si} = r_i^{vi} + C_{iv} r_v^{sv}$이다. 이를 시간에 대해 두 번 미분하자($r_v^{sv}$는 차체 고정 상수 벡터, $\dot{C}_{iv} = C_{iv}\omega_v^{vi\wedge}$).

   - 1차 미분:
$$\dot{r}_i^{si} = \dot{r}_i^{vi} + \dot{C}_{iv} r_v^{sv} = \dot{r}_i^{vi} + C_{iv} \omega_v^{vi\wedge} r_v^{sv}$$

   - 2차 미분:
$$\ddot{r}_i^{si} = \ddot{r}_i^{vi} + \dot{C}_{iv} \omega_v^{vi\wedge} r_v^{sv} + C_{iv} \dot{\omega}_v^{vi\wedge} r_v^{sv} = \ddot{r}_i^{vi} + C_{iv}\big(\omega_v^{vi\wedge}\omega_v^{vi\wedge} r_v^{sv} + \dot{\omega}_v^{vi\wedge} r_v^{sv}\big)$$

   이제 양변에서 중력 $g_i$를 빼고 왼쪽에 $C_{si} = C_{sv} C_{vi}$를 곱한 뒤, 바이어스 $b_a$와 백색 잡음 $n_a$를 추가하면 **완전한 IMU 가속도계 관측 방정식**을 얻는다.

$$a_s = C_{si}(\ddot{r}_i^{si} - g_i) + b_a + n_a = C_{sv}\Big(C_{vi}(\ddot{r}_i^{vi} - g_i) + \underbrace{\dot{\omega}_v^{vi\wedge} r_v^{sv}}_{\text{오일러(접선) 가속도}} + \underbrace{\omega_v^{vi\wedge}\omega_v^{vi\wedge} r_v^{sv}}_{\text{구심 가속도}}\Big) + b_a + n_a$$

- **물리적 극한 검증**:
  - **정지 상태** ($\ddot{r}_i^{si} = 0$, $b_a = n_a = 0$): $a_s = -C_{si} g_i$. 즉 탁자 위에 평평하게 놓인 IMU는 중력 방향이 아니라 **위쪽($+9.81\,\text{m/s}^2$)**을 출력한다(탁자가 질량체를 위로 떠받치는 비력).
  - **자유낙하 상태** ($\ddot{r}_i^{si} = g_i$): $a_s = 0$! 자유낙하하는 엘리베이터 안에서 무중력을 느끼는 일반상대성이론의 등가원리(Equivalence Principle)와 정확히 일치한다.
  - **레버암 효과($r_v^{sv} \neq 0$)**: IMU가 회전 중심에서 떨어져 장착되면 각가속도와 각속도의 제곱에 비례하는 가짜 선가속도가 유입되므로 고정밀 VIO/LIO에서는 $r_v^{sv}$ 보정(Calibration)이 필수적이다.
  - **지구 자전 보정**: 고정밀 항공/해양 항법에서는 지표면 고정(Topocentric) 프레임 자체가 지구 자전 각속도 $\omega_i^{ei} \approx 7.292 \times 10^{-5}\,\text{rad/s}$로 회전하므로 코리올리(Coriolis) 항 $2\omega_e^\wedge v$까지 고려해야 한다.

---

## 5. 수식 이해를 위한 고민 포인트 (Think & Verify)

> **고민 1. [수동 $C_{ba}$와 능동 $R_{ab}$의 부호 함정 검증하기]**
> - *생각해볼 점*: Barfoot Eq. 7.12의 로드리게스 공식은 $C_{ba} = \cos\phi\mathbf{1} + (1-\cos\phi)aa^\top - \sin\phi\,a^\times$로 사인 항이 **음수**이고, 푸아송 방정식은 $\dot{C}_{ba} = -\omega_b^{ba\times} C_{ba}$로 **음수**이다. 반면 Lynch & Park Ch. 3에서는 $\exp([\hat{\omega}]\theta)$에 $+\sin\theta[\hat{\omega}]$가, 그리고 바디 각속도 방정식 $\dot{R}_{ab} = R_{ab}[\omega_b]$에 **양수**가 나온다. 두 공식이 물리적으로 완전히 동일한 현상을 기술한다는 것을 수식으로 직접 증명해 보라.
> - *핵심 힌트 및 해설*: $C_{ba}$와 $R_{ab}$는 **전치 관계**($R_{ab} = C_{ab} = C_{ba}^\top$)이다. 수동 로드리게스 공식 양변을 전치하면 $\mathbf{1}^\top = \mathbf{1}$, $(aa^\top)^\top = aa^\top$, 그리고 반대칭 행렬의 성질 $(a^\times)^\top = -a^\times$에 의해 $-\sin\phi\,a^\times$가 정확히 $+\sin\phi\,a^\times$로 바뀐다. 마찬가지로 푸아송 방정식 $\dot{C}_{ba} = -\omega_b^{ba\times} C_{ba}$의 양변을 전치하면 $\dot{C}_{ba}^\top = C_{ba}^\top (-\omega_b^{ba\times})^\top = C_{ab} \omega_b^{ba\times}$, 즉 $\dot{R}_{ab} = R_{ab}[\omega_b]$가 완벽히 복원된다. 구현할 때는 항상 **"이 행렬이 $v_{\text{target}} = M v_{\text{source}}$에서 어느 프레임의 점을 어느 프레임으로 보내는가"**를 먼저 적어두고 부호를 검산해야 한다.

> **고민 2. [단위 쿼터니언의 이중 피복($q \equiv -q$)이 실제 상태추정기/제어기에 미치는 부작용]**
> - *생각해볼 점*: 단위 쿼터니언은 짐벌 락이 없으므로 회전행렬 대신 $q \in \mathbb{R}^4$를 상태 변수로 쓰고, 두 자세의 오차를 단순 뺄셈 $e_q = q_{\text{ref}} - q$로 정의하면 어떤 치명적 현상이 발생할까?
> - *핵심 힌트 및 해설*: $q$와 $-q$는 물리적으로 **완전히 동일한 자세**를 나타낸다(예: $q_{\text{ref}} = [0, 0, 0, 1]^\top$과 현재 자세 $q = [0, 0, 0, -1]^\top$의 물리적 오차 각도는 $0^\circ$). 그런데 유클리드 뺄셈 $e_q = q_{\text{ref}} - q$를 쓰면 오차가 최대치로 계산되어 제어기가 로봇을 쓸데없이 $360^\circ$ 한 바퀴 되돌리는 **언와인딩(Unwinding) 현상**이 발생한다. 또한 필터에서 평균을 구할 때 $q$와 $-q$를 단순 산술 평균하면 영벡터 $0$이 되어 정규화 자체가 붕괴한다. 이를 막으려면 쿼터니언 내적 $q_1^\top q_2 < 0$일 때 부호를 뒤집어 같은 반구(Hemisphere)에 맞추거나, Ch. 8처럼 리 군 $SO(3)$의 접공간 로그 사상 $\ln(\bar{C}^\top C)^\vee$로 오차를 정의해야 한다.

> **고민 3. [덧셈 섭동 $\bar{C} + \delta C$ vs. 곱셈 섭동 $(\mathbf{1} - \delta\phi^\times)\bar{C}$의 자유도와 직교성 오차]**
> - *생각해볼 점*: $3\times 3$ 행렬 $\bar{C} \in SO(3)$에 작은 곱셈 섭동 $C = (\mathbf{1} - \delta\phi^\times)\bar{C}$를 가했을 때, $C^\top C$를 전개하여 오차가 $\delta\phi$의 몇 차(Order)인지 계산하라. 그리고 이 근사를 그대로 반복 업데이트($\bar{C} \leftarrow (\mathbf{1} - \delta\phi^\times)\bar{C}$)하면 왜 여전히 수치 표류(Drift)가 발생하는가?
> - *핵심 힌트 및 해설*: $C^\top C = \bar{C}^\top (\mathbf{1} + \delta\phi^\times)(\mathbf{1} - \delta\phi^\times)\bar{C} = \mathbf{1} - \bar{C}^\top (\delta\phi^\times)^2 \bar{C} = \mathbf{1} + O(\Vert\delta\phi\Vert^2)$이다. 1차 항은 완벽히 상쇄되지만, $-(\delta\phi^\times)^2 = \Vert\delta\phi\Vert^2 \mathbf{1} - \delta\phi\delta\phi^\top$은 양반정치(Positive Semidefinite) 행렬이므로 **업데이트를 반복할 때마다 회전행렬의 특이값(Singular Values)이 매 스텝 $1 + \Vert\delta\phi\Vert^2$씩 단조 증가**하여 행렬이 팽창한다! 따라서 선형화(야코비안 계산)에는 1차 근사 $(\mathbf{1} - \delta\phi^\times)\bar{C}$가 충분하지만, **실제 상태 업데이트(Retraction)**에는 반드시 정확한 지수 사상 $\bar{C} \leftarrow \exp(-\delta\phi^\times)\bar{C}$를 써야 직교성이 기계 정밀도까지 유지된다.

> **고민 4. [단안 카메라와 스테레오 카메라 야코비안의 랭크(Rank)와 깊이 관측성]**
> - *생각해볼 점*: 4.6절에서 유도한 단안 카메라 야코비안 $J_{\text{mono}} \in \mathbb{R}^{2\times 3}$과 스테레오 카메라 야코비안 $J_{\text{stereo}} \in \mathbb{R}^{4\times 3}$의 열 공간(Column Space)과 랭크를 비교하라. 스테레오 카메라에서 베이스라인 $b \to 0$이거나 거리 $z \to \infty$인 극한에서 $J_{\text{stereo}}^\top J_{\text{stereo}}$의 조건수(Condition Number)는 어떻게 변하는가?
> - *핵심 힌트 및 해설*: $J_{\text{mono}}$는 행이 2개뿐이므로 최대 랭크가 2이고, $\rho = [x, y, z]^\top$가 항상 영공간에 속해 1프레임만으로 3D 위치를 복원할 수 없다. 반면 $J_{\text{stereo}}$는 좌·우 $u$ 좌표의 $z$ 편미분 차이 $\frac{\partial (u_\ell - u_r)}{\partial z} = -\frac{f_u b}{z^2} \neq 0$ 덕분에 3개 열이 선형 독립(Rank 3)이 되어 단일 프레임 삼각측량이 가능하다. 그러나 $b/z \to 0$ 극한에서는 1행과 3행이 일치해 3번째 특이값이 $O(b/z^2)$ 속도로 0에 수렴하고, 정보행렬 $J^\top R^{-1} J$의 깊이 방향 고유값이 $O(b^2/z^4)$으로 붕괴하면서 깊이 공분산 $\sigma_z^2 \propto z^4 / (f_u b)^2$이 급격히 팽창한다.

> **고민 5. [IMU 가속도계 비력 방정식에서 자세 오차와 중력 분리의 결합]**
> - *생각해볼 점*: IMU로 위치를 적분하려면 가속도계 출력 $a_s$로부터 $\ddot{r}_i^{vi} = C_{iv} C_{vs}(a_s - b_a - n_a) + g_i$를 계산해야 한다($r_v^{sv}=0$ 가정). 만약 로봇의 롤/피치 자세 추정치에 불과 $1^\circ$($\approx 0.0175\,\text{rad}$)의 작은 오차가 있을 때, 수평 가속도에 유입되는 가짜 가속도 오차와 10초 적분 후 위치 드리프트는 대략 얼마인가?
> - *핵심 힌트 및 해설*: 수평 방향으로 새어 들어오는 중력 성분은 $g \sin(1^\circ) \approx 9.81 \times 0.01745 \approx 0.171\,\text{m/s}^2$이다. 이를 10초 동안 이중 적분하면 $\Delta p = \frac{1}{2} (0.171) (10)^2 \approx 8.56\,\text{m}$에 달하는 막대한 위치 오차가 발생한다! 바로 이 때문에 관성 항법(INS/VIO/LIO)에서는 **중력 정렬(Roll/Pitch 관측성)**과 **자이로/가속도계 바이어스 동시 추정**이 생명이며, Ch. 9.4의 리 군 기반 관성 항법 및 IMU 사전적분(Pre-integration)으로 이어진다.

---

## 6. 논문 및 후속 챕터와의 연결 포인트
- **Ch. 8 행렬 리 군 (`book-state-estimation-ch08`)**: Ch. 7.2.5의 미소 섭동 $(\mathbf{1} - \delta\phi^\times)\bar{C}$와 Ch. 7.3의 $4\times 4$ 자세 기구학 $\dot{T} = \varpi^\wedge T$가 Ch. 8에서 $SO(3), SE(3)$의 지수 사상, BCH 공식, 좌측 야코비안, $SE(3)$ 집중 가우시안 확률론으로 완벽하게 승화된다.
- **Ch. 9~10 자세 추정 · 관성 항법 · Bundle Adjustment · SLAM**: Ch. 7.4의 핀홀/스테레오 카메라 야코비안은 Ch. 10 Bundle Adjustment의 재투영 오차(Reprojection Error) 선형화에 그대로 쓰이고, Ch. 7.4.4의 IMU 비력·레버암 모델은 2판에 신설된 Ch. 9.4(Inertial Navigation & IMU Pre-integration)의 출발점이다.
- **최신 LIO/SLAM 논문 (`paper-2022-xu-fast-lio2`)**: FAST-LIO2의 LiDAR-관성 결합(Tightly-Coupled LIO)은 Ch. 7의 IMU 비력 모델(자이로/가속도계 바이어스·중력 포함)과 3D LiDAR 점군 측정 모델을 오차 상태 매니폴드 칼만 필터(IKFoM)로 결합한 대표적 실전 구현이다.
- ***Modern Robotics* Ch. 3 (`book-modern-robotics-ch03`)**: Lynch & Park는 매니퓰레이터 순기구학(PoE)에 맞춰 능동 변환 $T_{ab}$와 스크류 축 $[\omega, v]^\top$ 순서로 전개하는 반면, Barfoot는 3D 센서 관측과 확률적 섭동에 맞춰 수동/능동 양면의 $T_{vi}, T_{iv}$와 벡트릭스 엄밀성을 강조한다.

## 7. 핵심 정리 체크리스트
- [ ] 벡트릭스 $\underrightarrow{\mathcal{F}}_a$를 이용해 물리 벡터 $\underrightarrow{v}$와 좌표 성분 $v_a$를 구분하고, $C_{ba} = \underrightarrow{\mathcal{F}}_b \cdot \underrightarrow{\mathcal{F}}_a^\top$와 Lynch & Park의 $R_{ab}$의 관계($C_{ba} = R_{ab}^\top$)를 헷갈리지 않고 변환할 수 있다.
- [ ] 오일러 각(짐벌 락 $\det S = \cos\theta_2 = 0$), 축-각(로드리게스 공식), 단위 쿼터니언(이중 피복 $q \equiv -q$) 각각의 유도 과정과 장단점을 설명할 수 있다.
- [ ] 이동 기저 미분으로부터 푸아송 기구학 $\dot{C}_{ba} = -\omega_b^{ba\times} C_{ba}$를 유도하고, 왜 회전 섭동은 덧셈이 아닌 곱셈 $(\mathbf{1} - \delta\phi^\times)\bar{C}_{ba}$이어야 하는지 증명할 수 있다.
- [ ] $T_{vi}$와 $T_{iv}$의 블록 구조 및 자세 기구학 $\dot{T}_{iv} = T_{iv}\varpi^\wedge$를 유도하고, 2D 유니사이클 모델로 특수화할 수 있다.
- [ ] 핀홀 카메라, 스테레오 카메라(중점/시차), RAE LiDAR, IMU(비력·레버암·바이어스)의 관측 방정식과 3D 점에 대한 야코비안을 손으로 유도할 수 있다.
