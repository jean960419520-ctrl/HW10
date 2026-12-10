
# 第4題：清理素材點擊資料並產生排名

# 讀取完整學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# 建立原始點擊資料
raw_clicks = [
    str(10 + a), "0", "", " " + str(5 + b) + " ",
    "   ", str(15 + c), str(5 + b)
]

# 設定個人點擊門檻
min_clicks = 5 + b

# 定義點擊資料篩選函式
def select_clicks(raw_clicks, min_clicks=10):

    # 去除每筆文字的頭尾空白
    cleaned = map(lambda x: x.strip(), raw_clicks)

    # 移除空字串
    non_empty = filter(None, cleaned)

    # 將文字轉成整數串列
    numbers = list(map(int, non_empty))

    # 篩選大於或等於門檻的資料
    qualified = list(filter(
        lambda x: x >= min_clicks, numbers
    ))

    # 回傳兩個串列
    return numbers, qualified

# 呼叫函式，取得清理及篩選結果
numbers, qualified = select_clicks(raw_clicks, min_clicks)

# 輸出基本資料及篩選結果
print(f"學號：{student_id}")
print(f"點擊門檻：{min_clicks}")
print(f"清理結果：{numbers}")
print(f"合格結果：{qualified}")
print(f"合格筆數：{len(qualified)}")
print(f"合格合計：{sum(qualified)}")

# 將合格點擊數由大到小排序
ranking = sorted(qualified, reverse=True)

# 輸出排名
for rank, clicks in enumerate(ranking, start=1):
    print(f"第{rank}名：{clicks}次")

# 測試門檻100
numbers_100, qualified_100 = select_clicks(raw_clicks, 100)

print(f"門檻100合格結果：{qualified_100}")
print(f"門檻100合格筆數：{len(qualified_100)}")
print(f"門檻100合格合計：{sum(qualified_100)}")

# 判斷是否沒有合格素材
if not qualified_100:
    print("無符合門檻的素材")
