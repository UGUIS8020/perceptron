# app03.py - 学習と推論を分離してパラメータを保存・読み込み

import json
import os

training_data = [
    ([0, 0], 0),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1),
]

PARAMS_FILE = "params.json"


def predict(x1, x2, w1, w2, b):
    total = x1 * w1 + x2 * w2 + b
    return 1 if total > 0 else 0


def train():
    w1, w2, b = 0.0, 0.0, 0.0
    learning_rate = 0.1

    print("--- 学習開始 ---")
    for epoch in range(20):
        for inputs, answer in training_data:
            x1, x2 = inputs
            prediction = predict(x1, x2, w1, w2, b)
            error = answer - prediction
            w1 += learning_rate * error * x1
            w2 += learning_rate * error * x2
            b  += learning_rate * error

    print(f"学習完了: w1={w1:.2f}, w2={w2:.2f}, b={b:.2f}")

    with open(PARAMS_FILE, "w") as f:
        json.dump({"w1": w1, "w2": w2, "b": b}, f)

    print(f"パラメータを {PARAMS_FILE} に保存しました")


def inference():
    if not os.path.exists(PARAMS_FILE):
        print("パラメータファイルが見つかりません。先に学習を実行してください。")
        return

    with open(PARAMS_FILE, "r") as f:
        params = json.load(f)

    w1, w2, b = params["w1"], params["w2"], params["b"]
    print(f"パラメータを読み込みました: w1={w1:.2f}, w2={w2:.2f}, b={b:.2f}")

    print("\n--- 推論 ---")
    for inputs, answer in training_data:
        x1, x2 = inputs
        prediction = predict(x1, x2, w1, w2, b)
        print(f"{inputs} → 予測:{prediction}, 正解:{answer}")


# 学習してパラメータを保存
train()

print()

# 保存したパラメータを読み込んで推論
inference()
