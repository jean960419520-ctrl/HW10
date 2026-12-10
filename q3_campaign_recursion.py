# 第3題：遞迴計算累計廣告費

# 讀取完整學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# 建立每日廣告費用
daily_spend = [
    100 + 10 * a,
    150 + 10 * b,
    0,
    200 + 10 * c,
    50 + 10 * s
]

# 設定指定查詢天數
n = 3 + c % 3

# 定義遞迴累計費用函式
def cumulative_spend(daily_spend, n):

    # 遞迴停止條件
    if n == 0:
        return 0

    # 遞迴計算前 n 天的累計費用
    return cumulative_spend(daily_spend, n - 1) + daily_spend[n - 1]

# 輸出學號與每日費用
print(f"學號：{student_id}")
print(f"每日費用：{daily_spend}")
print(f"指定n：{n}")

# 計算指定天數的累計費用
total = cumulative_spend(daily_spend, n)
print(f"指定前{n}天累計：{total}元")

# 測試前0至5天的累計費用
for day in range(6):
    amount = cumulative_spend(daily_spend, day)
    print(f"前{day}天：{amount}元")

# 測試空資料
print(f"空資料：{cumulative_spend([], 0)}元")
