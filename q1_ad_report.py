
# 讀取完整學號
student_id = input("請輸入完整學號：").strip().upper()

# 取得學號末三碼
tail = student_id[-3:]

# 分別取得末三碼的數字
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])

# 計算末三碼的總和
s = a + b + c

# 建立個人廣告資料
ads = [
    ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
    ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
    ("影音廣告", 0, 0),
]

# 設定個人 CTR 門檻
target = 2.5 + 0.1 * c

# 定義廣告成效函式
def ad_report(impressions, clicks, target=3.0):
    # 處理零曝光的情況
    if impressions == 0:
        return None, False

    # 計算點擊率
    ctr = clicks / impressions * 100

    # 判斷是否達標
    passed = ctr >= target

    # 回傳點擊率及達標結果
    return ctr, passed

# 輸出學號及個人門檻
print(f"學號：{student_id}")
print(f"CTR門檻：{target:.2f}%")

# 初始化達標廣告數
passed_count = 0

# 逐筆計算廣告成效
for name, impressions, clicks in ads:
    ctr, passed = ad_report(impressions, clicks, target=target)

    # 設定 CTR 顯示格式
    if ctr is None:
        ctr_text = "無曝光資料"
    else:
        ctr_text = f"{ctr:.2f}%"

    # 累計達標廣告數
    if passed:
        passed_count += 1

    # 輸出每項廣告結果
    print(f"{name}：曝光={impressions}，點擊={clicks}，CTR={ctr_text}，達標={passed}")

print(f"達標廣告數：{passed_count}")

# 驗證預設門檻及零點擊
print(f"預設門檻測試：{ad_report(1000, 30)}")
print(f"零點擊測試：{ad_report(1000, 0)}")
