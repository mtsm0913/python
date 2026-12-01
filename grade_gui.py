import tkinter

# 成績計算
def get_grade(score):
  if score >= 90:
    return "A"
  elif score >= 80:
    return "B"
  elif score >= 70:
    return "C"
  elif score >= 60:
    return "D"
  else:
    return "F"

def handle_submit():
    name = name_entry.get()
    score_text = score_entry.get()

    # ここからが例外の処理
    try:
        score = int(score_text)
    except ValueError:
        result_label.config(text="点数には数字を入力してください")
        return

    # ここからが入力検証
    if score < 0 or score > 100:
        result_label.config(text="点数は0〜100で入力してください")
        return

    grade = get_grade(score)
    result_label.config(text=name + " の成績: " + grade)

# ウィンドウ作成
window = tkinter.Tk()       # アプリの一番外側の窓
window.title("成績判定")      # タイトルバーの文字
window.geometry("300x220")  # 幅と高さ

# 部品を配置する
tkinter.Label(window, text="名前").pack() # 文字を表示する部品
name_entry = tkinter.Entry(window)       # 1行の入力欄
name_entry.pack()

tkinter.Label(window, text="点数").pack()
score_entry = tkinter.Entry(window)
score_entry.pack()

# 結果を表示する場所。最初は空にしておく
result_label = tkinter.Label(window, text="")
result_label.pack()

# ボタンとイベントハンドラを結び付ける
submit_button = tkinter.Button(
    window,
    text="判定する",
    command=handle_submit
)
submit_button.pack()

# イベントを待ち続ける
# ウィンドウを画面に出したままにしておくための命令
window.mainloop()
