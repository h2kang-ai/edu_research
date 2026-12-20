# 집필 및 정리 스타일 가이드 (STYLE_GUIDE.md)

이 워크스페이스의 모든 책 챕터 정리, 논문 정리, 주제별 동향 문서는 아래 규칙을 일관되게 따릅니다.
단순 요약(Abstract 재서술)에 그치지 않고, **독자가 수식을 따라 유도하고 물리적·기하학적 의미를 스스로 고민하며 검증할 수 있는 심화 학습 노트**를 지향합니다.

## 1. 언어 및 용어 표현 규칙
- **한국어 중심 + 영어 원어 병기**: 설명은 자연스러운 한국어로 쓰되, 핵심 전문 용어와 약어는 로보틱스·제어·AI 분야에서 실제로 널리 쓰는 영어 표현을 함께 표기합니다.
  - 좋은 예: `상태공간(State-Space) 모델`, `피드백 루프(Feedback Loop)`, `모델 예측 제어(MPC)`, `강인성(Robustness)`, `수렴성(Convergence)`, `정책(Policy)`, `보상(Reward)`
  - 피할 예: 현장에서 쓰지 않는 어색한 직역이나 과도한 신조어
- **약어 등록 의무**: 본문에 새로운 약어(예: `ADMM`, `DDP`, `iLQR`, `GNN`, `CBF`, `BCH`, `IEKF`, `GVI`, `DDPM` 등)를 쓰면 반드시 `config/glossary.yaml`에 등록합니다. HTML 빌드 시 마우스 호버/클릭으로 Full Name과 1줄 정의가 자동 표시됩니다.

## 2. 대표 블록다이어그램 및 도해 원칙 (필수)
모든 **논문 정리 노트**와 **책 챕터 정리 노트** 상단에는 해당 내용을 한눈에 이해할 수 있는 **대표 블록다이어그램(인라인 SVG)**을 반드시 포함합니다.
- **제어 / 로보틱스 논문·챕터**: Reference → Controller → Plant → Sensor / State Estimator → Feedback Loop 흐름, 제약조건(`Constraints`)이나 외란(`Disturbance`)의 개입 지점을 명확히 표현합니다.
- **상태추정 / SLAM 논문·챕터**: Prediction(Motion/IMU Model) → Measurement(Sensor/LiDAR/Camera) → Innovation/Residual → Optimization/Filter Update(Manifold/Batch MAP) 흐름을 표현합니다.
- **AI / 학습 논문·챕터**: Observation / State → Encoder → Policy / Value / Diffusion Network → Action → Environment / Simulator → Reward / Loss 업데이트 흐름을 표현합니다.
- **멀티에이전트 논문**: 개별 에이전트 블록과 에이전트 간 통신 그래프(Consensus / Neighbor Info / CTDE 구조)를 구분해 그립니다.
- **인라인 SVG 권장**: 외부 인터넷 연결 없이도 로컬 HTML에서 선명하게 깨지지 않도록 깔끔한 벡터 `<svg>`(반응형 `viewBox`)로 작성합니다.

## 3. 교재(책) 정리 원칙 — 챕터별 심화 학습형
- **1챕터 = 1파일 원칙**: 여러 챕터를 한 파일로 묶지 않고, 책의 각 챕터(`Ch. 1`, `Ch. 2`, …)를 독립 노트로 작성합니다.
- **수식 중심의 단계별 전개**: 최종 공식만 나열하지 않고, **출발 가정 → 중간 변형(대수·미적분·기하학적 근거) → 최종 수식 → 기호·차원·물리적 의미 → 특수 경우/극한 확인** 순으로 서술합니다.
- **고민 포인트(Think & Verify) 필수 포함**: 독자가 수식을 보며 스스로 생각하고 검증할 수 있도록 챕터당 3~5개의 사고 확장 질문과 핵심 힌트/해설을 포함합니다(예: "이 가정이 깨지면 어떤 항이 살아나는가?", "왜 이 좌표계/매니폴드 표현을 택했는가?", "극한 조건에서 고전 공식으로 환원되는가?").

## 4. 논문 정리 원칙 — 수식 유도 및 검증 심화형
- **기호 및 문제 정식화 명확화**: 논문의 상태·입력·관측·제약 기호와 차원을 표 또는 목록으로 정리합니다.
- **주요 수식 단계별 유도 (Derivation)**: 논문에서 핵심이 되는 방정식, 최적화 문제, 업데이트 법칙, 손실 함수 등이 **어떤 출발점에서 어떤 단계(치환, 선형화, 리 미분, 라그랑지안, 슈어 보완, 베이즈 정리, 스코어 매칭 등)를 거쳐 유도되는지** 빠뜨리지 않고 전개합니다.
- **이론적 검증 및 증명 구조 분석 (Verification & Proof Structure)**: 논문이 주장하는 안정성(Stability), 안전성(Forward Invariance), 강인성(Robustness), 수렴성(Convergence), 일관성(Consistency), 계산 복잡도(Complexity) 등을 **어떤 정리/보조정리/부등식/귀납 논리로 증명하고 검증하는지** 핵심 논증 흐름을 정리합니다.
- **실험 검증 및 Ablation 분석**: 시뮬레이션/실물 플랫폼, 정량 수치, 베이스라인 비교, 핵심 구성요소 제거 실험(Ablation)과 실무 적용 시 주의점을 구체적으로 기록합니다.

## 5. 마크다운 / 수식 작성 주의사항 (`build_site.py` 호환)
- 디스플레이 수식 `$$...$$`는 반드시 **앞뒤에 빈 줄을 둔 독립 블록**으로 작성합니다(리스트 항목 내부에 인라인으로 넣지 않습니다).
- 인라인 수식 `$...$`는 한 줄 안에 닫히도록 작성하며, 마크다운 표(`|...|`) 안의 수식에서는 `|` 대신 `\mid`, `||` 대신 `\Vert`를 사용합니다.

## 6. 4축 다차원 분류 태깅 (`config/taxonomy.yaml`)
모든 노트의 YAML Frontmatter에 아래 4개 축을 빠짐없이 기입합니다.
- `method`: 이론·방법론 (복수 가능)
- `platform`: 로봇 플랫폼 (`general`, `uav`, `mobile`, `manipulator`, `quadruped`, `humanoid`)
- `system_scale`: 시스템 구성 (`single-agent`, `multi-homogeneous`, `multi-heterogeneous`)
- `task`: 태스크 (`locomotion`, `manipulation`, `navigation`, `coordination`, `safety`, `foundation`)
