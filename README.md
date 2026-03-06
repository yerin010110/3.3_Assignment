# Multi-Armed Bandit 과제

## 개요
- 슬롯머신 5개 중 평균 보상이 가장 높은 머신을 찾는 문제
- 평균 보상은 에이전트에게 알려지지 않음
- Random, Greedy, ε-greedy 전략 비교

## 환경 설정
- 슬롯머신 개수: 5
- 실제 평균 보상: `[0.2, 0.5, 0.1, 0.8, 0.3]`
- 보상 분포: 베르누이(성공이면 1, 실패면 0)
- 확장: 정규분포(평균=각 머신 평균, 표준편차=0.1)

## 실험 조건
- 총 1,000번 선택
- 누적 보상 기록
- 머신별 선택 횟수 기록
- ε 값 비교: 0.1 vs 0.01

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

## 결과 (그래프)
- `results/cumulative_rewards.png`
- `results/selection_ratios.png`
- `results/epsilon_comparison.png`

![Cumulative Rewards](results/cumulative_rewards.png)
![Selection Ratios](results/selection_ratios.png)
![Epsilon Comparison](results/epsilon_comparison.png)

## 보고서 템플릿
- `REPORT.md`

## 질문 답변
- Greedy 전략은 왜 실패할 수 있나?
초기 표본이 작을 때 우연히 높은 보상을 준 머신을 최적이라고 착각할 수 있다. Greedy는 탐색 없이 그 머신만 계속 선택하므로 잘못된 판단을 수정하기 어렵다.

- ε값이 너무 크면 어떤 문제가 발생할 수 있나?
탐색 비율이 지나치게 높아 좋은 머신을 알아낸 후에도 계속 불필요한 탐색을 수행한다. 그 결과 누적 보상이 낮아진다.

- ε값이 너무 작으면 어떤 문제가 발생하나?
탐색이 부족해 초기에 잘못 선택한 머신에 고착될 수 있다. 더 좋은 머신을 발견할 확률이 낮아진다.

- Exploration이 필요한 이유?
진짜 최적 머신을 알 수 없기 때문에 다양한 머신을 일정 비율로 시도해야 한다. 단기 손실이 있을 수 있지만 장기적으로 최적 보상을 찾기 위한 투자다.
