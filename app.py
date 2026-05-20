# perceptron_and.py

# 学習データ
# ([入力1, 入力2], 正解)
training_data = [
    ([0, 0], 1),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1),
]

# 重み w
w1 = 0.0
w2 = 0.0

# バイアス b
b = 0.0

# 学習率
learning_rate = 0.1


def predict(x1, x2):
    global w1, w2, b

    # 入力 × 重み + バイアス
    total = x1 * w1 + x2 * w2 + b

    # しきい値判定
    if total > 0:
        return 1
    else:
        return 0


# 学習
for epoch in range(20):
    print(f"--- {epoch + 1}回目の学習 ---")

    for inputs, answer in training_data:
        x1, x2 = inputs

        prediction = predict(x1, x2)

        # 間違いの量
        error = answer - prediction

        # 重みを修正
        w1 = w1 + learning_rate * error * x1
        w2 = w2 + learning_rate * error * x2
        b = b + learning_rate * error

        print(
            f"入力: {inputs}, 正解: {answer}, 予測: {prediction}, "
            f"w1: {w1:.2f}, w2: {w2:.2f}, b: {b:.2f}"
        )


print("\n学習後のテスト")

for inputs, answer in training_data:
    x1, x2 = inputs
    prediction = predict(x1, x2)
    print(f"{inputs} -> 予測: {prediction}, 正解: {answer}")