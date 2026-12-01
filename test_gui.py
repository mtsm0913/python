import tkinter

window = tkinter.Tk()
window.title("テスト")
# window.geometry("300x220")

tkinter.Label(window, text="Hello World").pack()
tkinter.Entry(window).pack()
tkinter.Button(window, text="ボタン").pack()

window.mainloop()
