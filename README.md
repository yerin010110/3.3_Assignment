# Multi-Armed Bandit 과제

## 개요
이 프로젝트는 Multi-Armed Bandit(다중 슬롯머신) 문제의 기본 실험을 구현한다.
목표는 평균 보상이 가장 높은 머신을 찾는 것이며, 각 머신의 평균은 에이전트에게 알려지지 않는다.
따라서 에이전트는 직접 선택하며 보상을 관측하고, 그 결과로 각 머신의 기대 보상을 추정한다.

비교 전략:
- Random: 매 스텝 무작위 선택
- Greedy: 현재 추정 평균이 가장 높은 머신만 선택
- ε-greedy: 대부분은 Greedy, 일정 비율(ε)로 무작위 탐색

핵심 관찰 포인트는 탐색(Exploration)과 활용(Exploitation)의 균형이 성능에 어떤 영향을 주는가이다.

## 환경 설정
- 슬롯머신 개수: 5
- 실제 평균 보상: `[0.2, 0.5, 0.1, 0.8, 0.3]`
- 보상 분포: 베르누이(성공이면 1, 실패면 0)
- 확장: 정규분포(평균=각 머신 평균, 표준편차=0.1)

베르누이 보상은 해석이 직관적이며, 확률이 높은 머신일수록 1이 더 자주 나온다.
정규분포 보상은 연속형 보상 환경을 간단히 흉내내기 위한 옵션이다.

## 실험 조건
- 총 1,000번 선택
- 누적 보상 기록
- 머신별 선택 횟수 기록
- ε 값 비교: 0.1 vs 0.01

누적 보상은 시간에 따라 성능이 어떻게 쌓이는지 보여주며,
머신별 선택 횟수는 전략이 어느 머신을 선호했는지 보여준다.
ε 값 비교는 탐색 비율 변화가 성능에 미치는 영향을 확인하기 위함이다.

## 실행 방법
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

CLI 옵션으로 보상 분포를 선택할 수 있다.
```bash
python main.py --reward bernoulli
python main.py --reward gaussian
```

추가 옵션:
```bash
python main.py --steps 1000 --seed 42
```

## 결과 (그래프)
- `results/cumulative_rewards.png`
- `results/selection_ratios.png`
- `results/epsilon_comparison.png`

![Cumulative Rewards](results/cumulative_rewards.png)
![Selection Ratios](results/selection_ratios.png)
![Epsilon Comparison](results/epsilon_comparison.png)

가우시안 보상 실행 결과:
- `results/cumulative_rewards_gaussian.png`
- `results/selection_ratios_gaussian.png`
- `results/epsilon_comparison_gaussian.png`

![Cumulative Rewards Gaussian](results/cumulative_rewards_gaussian.png)
![Selection Ratios Gaussian](results/selection_ratios_gaussian.png)
![Epsilon Comparison Gaussian](results/epsilon_comparison_gaussian.png)

## 보고서 템플릿
- `REPORT.md`

## 질문 답변
- Greedy 전략은 왜 실패할 수 있나?
초기 표본이 작을 때 우연히 높은 보상을 준 머신을 최적이라고 착각할 수 있다. Greedy는 탐색 없이 그 머신만 계속 선택하므로 잘못된 판단을 수정하기 어렵다. 특히 분산이 큰 환경에서는 초반 운에 따라 성능이 크게 흔들릴 수 있다.

- ε값이 너무 크면 어떤 문제가 발생할 수 있나?
탐색 비율이 지나치게 높아 좋은 머신을 알아낸 후에도 계속 불필요한 탐색을 수행한다. 그 결과 장기 누적 보상이 낮아지고, 실제 최적 머신을 충분히 활용하지 못한다.

- ε값이 너무 작으면 어떤 문제가 발생하나?
탐색이 부족해 초기에 잘못 선택한 머신에 고착될 수 있다. 더 좋은 머신을 발견할 확률이 낮아지고, 결과적으로 지역 최적에 머무를 위험이 커진다.

- Exploration이 필요한 이유?
환경의 평균 보상은 사전에 알 수 없으므로 다양한 머신을 시도해야 진짜 최적 머신을 찾을 수 있다. 탐색은 단기 손해가 있을 수 있지만, 장기적으로 최적 보상을 얻기 위한 필수 과정이다.
