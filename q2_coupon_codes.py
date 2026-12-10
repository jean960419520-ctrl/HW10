
# 第2題：電子報活動優惠碼整理

# 讀取完整學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# 建立原始優惠碼資料
saved = ["BASE"]

raw_a = [" welcome" + tail + " ", "vip" + tail, "",
         "WELCOME" + tail, "   "]

raw_b = [" new" + tail + " ", " welcome" + tail + " "]

# 定義優惠碼整理函式
def collect_codes(raw_codes, saved=None):

    # 建立新的串列
    if saved is None:
        result = []
    else:
        result = saved.copy()

    # 逐筆整理優惠碼
    for code in raw_codes:
        clean_code = code.strip().upper()

        # 略過空字串及重複優惠碼
        if clean_code != "" and clean_code not in result:
            result.append(clean_code)

    # 回傳整理後的串列
    return result

# 整理活動 A 的優惠碼，保留原有 saved
activity_a = collect_codes(raw_a, saved=saved)

# 整理活動 B 的優惠碼，從空串列開始
activity_b = collect_codes(raw_b)

# 輸出整理結果
print(f"學號：{student_id}")
print(f"活動A：{activity_a}")
print(f"活動B：{activity_b}")

# 確認原始資料沒有被修改
print(f"原始saved：{saved}")
print(f"原始raw_a：{raw_a}")

# 測試空資料
print(f"空資料：{collect_codes([])}")
