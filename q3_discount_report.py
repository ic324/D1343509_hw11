student_id = "D1343509"
S = int(student_id[-3:])

# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)

print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
rows = []

for rec in records:
    code = rec.get("id") or rec.get("code") or ""
    visits = rec.get("visits", 0)
    raw_orders = rec.get("raw_orders", None)

    if raw_orders is None:
        status = "缺漏"
        rate = None
        counts["缺漏"] += 1
    else:
        try:
            orders = int(raw_orders)
        except (ValueError, TypeError):
            status = "格式錯誤"
            rate = None
            counts["格式錯誤"] += 1
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                rate = None
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                rate = (orders / visits) if visits > 0 else None
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders

    rows.append((code, visits, raw_orders, status, rate))

overall_rate = (total_orders / total_visits) if total_visits > 0 else None

print(f"學號: {student_id} | 第三題測試一")
for code, visits, raw_orders, status, rate in rows:
    rate_str = "None" if rate is None else f"{rate:.4f}"
    print(f"- {code}: visits={visits}, raw_orders={raw_orders!r}, 狀態={status}, 轉換率={rate_str}")

print(
    f"有效={counts['有效']}, 缺漏={counts['缺漏']}, "
    f"格式錯誤={counts['格式錯誤']}, 範圍錯誤={counts['範圍錯誤']}"
)
print(
    f"有效總visits={total_visits}, 有效總orders={total_orders}, "
    f"整體轉換率={'None' if overall_rate is None else f'{overall_rate:.4f}'}"
)

records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
rows = []

for rec in records:
    code = rec.get("id") or rec.get("code") or ""
    visits = rec.get("visits", 0)
    raw_orders = rec.get("raw_orders", None)

    if raw_orders is None:
        status = "缺漏"
        rate = None
        counts["缺漏"] += 1
    else:
        try:
            orders = int(raw_orders)
        except (ValueError, TypeError):
            status = "格式錯誤"
            rate = None
            counts["格式錯誤"] += 1
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                rate = None
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                rate = (orders / visits) if visits > 0 else None
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders

    rows.append((code, visits, raw_orders, status, rate))

overall_rate = (total_orders / total_visits) if total_visits > 0 else None

print(f"學號: {student_id} | 第三題測試二")
for code, visits, raw_orders, status, rate in rows:
    rate_str = "None" if rate is None else f"{rate:.4f}"
    print(f"- {code}: visits={visits}, raw_orders={raw_orders!r}, 狀態={status}, 轉換率={rate_str}")

print(
    f"有效={counts['有效']}, 缺漏={counts['缺漏']}, "
    f"格式錯誤={counts['格式錯誤']}, 範圍錯誤={counts['範圍錯誤']}"
)
print(
    f"有效總visits={total_visits}, 有效總orders={total_orders}, "
    f"整體轉換率={'None' if overall_rate is None else f'{overall_rate:.4f}'}"
)