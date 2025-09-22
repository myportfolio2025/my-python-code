import tkinter as tk
import random

# プレイヤー名リスト
players = [
    "満期通帳", "ボーナス", "金プラチナ", "不動産", "馬主",
    "ランボルギーニ", "別荘", "バンクシー", "ポルシェ", "タワマン",
    "北雪", "特許権", "スイスフラン", "VIP"
]

# GUIの設定
root = tk.Tk()
root.title("あみだくじアプリ")
root.geometry("400x700")

# ラベル
label = tk.Label(root, text="当たり本数を入力してスタート！", font=("Arial", 14))
label.pack(pady=10)

# 入力欄
entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

# 結果表示用ラベル
result_label = tk.Label(root, text="", font=("Arial", 14), fg="green")
result_label.pack(pady=10)

# ボタン表示エリア
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# 当たりリスト（初期は空）
winning_spots = []

# ボタン生成関数
def generate_buttons():
    # 入力値取得
    try:
        num_wins = int(entry.get())
        if num_wins < 1 or num_wins > len(players):
            raise ValueError
    except ValueError:
        result_label.config(text="⚠️ 正しい数字を入力してください")
        return

    # 当たりをランダムに選ぶ
    global winning_spots
    winning_spots = random.sample(players, num_wins)

    # 既存ボタン削除
    for widget in button_frame.winfo_children():
        widget.destroy()

    # ボタン生成
    for name in players:
        btn = tk.Button(button_frame, text=name, font=("Arial", 12), width=20,
                        command=lambda n=name: check_result(n))
        btn.pack(pady=3)

    result_label.config(text="ボタンをクリックして結果を見よう！")

# 結果判定
def check_result(name):
    if name in winning_spots:
        result_label.config(text=f"{name} → 🎉 あたり！")
    else:
        result_label.config(text=f"{name} → はずれ…")

# スタートボタン
start_btn = tk.Button(root, text="スタート", font=("Arial", 12), command=generate_buttons)
start_btn.pack(pady=10)

# 実行
root.mainloop()
