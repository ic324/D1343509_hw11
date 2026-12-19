student_id = "D1343509"
S = int(student_id[-3:])

# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]
print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)

print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0
sent_list = []

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]

    i += 1
    checked += 1

    if cid in sent_ids:
        status = "重複"
    elif person.get("unsubscribed"):
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        remaining -= cost
        sent_ids.append(cid)
        sent_list.append(cid)
        status = "已發送"

    print(f"{cid} | {status} | 剩餘預算={remaining} | 已發送={len(sent_ids)}")

print("學號:", student_id, "測試一完成")
print("成功名單:", sent_list)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining)
print("已檢查:", checked, "未檢查:", len(candidates) - checked)

MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
sent_list = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]

    i += 1
    checked += 1

    if cid in sent_ids:
        status = "重複"
    elif person.get("unsubscribed"):
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        remaining -= cost
        sent_ids.append(cid)
        sent_list.append(cid)
        status = "已發送"

    print(f"{cid} | {status} | 剩餘預算={remaining} | 已發送={len(sent_ids)}")

print("學號:", student_id, "測試二完成")
print("成功名單:", sent_list)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining)
print("已檢查:", checked, "未檢查:", len(candidates) - checked)