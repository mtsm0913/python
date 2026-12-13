# `with` 文の書き方
def calc_total():
    total = 0
    for i in range(1, 101):
        total = total + i
    return total

result = calc_total()

with open("result.txt", "w", encoding="utf-8") as f:
    f.write(str(result))



# `open()` と `close()` を記述する通常の書き方
# def calc_total():
#     total = 0
#     for i in range(1, 101):
#         total = total + i
#     return total

# result = calc_total()

# f = open("result.txt", "w", encoding="utf-8")
# # print(f.fileno())
# f.write(str(result))
# f.close()
