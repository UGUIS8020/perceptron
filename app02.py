# app02.py - 直接ルールとパーセプトロンの比較

training_data = [
    ([0, 0], 0),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1),
]

# 学習後の重みを使ったパーセプトロン
w1 = 0.20
w2 = 0.10
b = -0.20


def and_direct(x1, x2):
    if x1 == 1 and x2 == 1:
        return 1
    else:
        return 0


def and_perceptron(x1, x2):
    total = x1 * w1 + x2 * w2 + b
    if total > 0:
        return 1
    else:
        return 0


print("入力    直接  パーセプトロン  一致")
print("-" * 40)

for inputs, answer in training_data:
    x1, x2 = inputs
    direct = and_direct(x1, x2)
    perceptron = and_perceptron(x1, x2)
    match = "OK" if direct == perceptron else "NG"
    print(f"{inputs}  →  直接:{direct}  パーセプトロン:{perceptron}  {match}")
