# 여행 짐 꾸리기 프로그램
# 0/1 배낭 문제 - 동적 계획법 (Bottom-up)

# 물건 기본 정보

items = ["노트북", "카메라", "책", "옷", "휴대용 충전기"]
weights = [3, 1, 2, 2, 1]
values = []

item_count = len(items)

# 만족도 입력 

print("각 물건의 만족도를 입력하세요.")

for i in range(item_count):
    msg = items[i] + "의 만족도 입력: "
    value = int(input(msg))
    values.append(value)

# 배낭 용량 입력

W = int(input("배낭 용량을 입력하세요 : "))

# DP 테이블 생성
# A[i][w] = i번째 물건까지 고려했을 때
#           배낭 용량 w에서의 최대 만족도

A = []

for i in range(item_count + 1):
    row = []
    for w in range(W + 1):
        row.append(0)
    A.append(row)


# Bottom-up 방식 DP 계산

for i in range(1, item_count + 1):
    for w in range(1, W + 1):

        current_weight = weights[i - 1]
        current_value = values[i - 1]

        if current_weight > w:
            A[i][w] = A[i - 1][w]
        else:
            value_without = A[i - 1][w]
            value_with = A[i - 1][w - current_weight] + current_value

            if value_with > value_without:
                A[i][w] = value_with
            else:
                A[i][w] = value_without


# 최대 만족도 출력

max_satisfaction = A[item_count][W]
print("최대 만족도:", max_satisfaction)


# 선택된 물건 역추적

selected_items = []

i = item_count
w = W

while i > 0 and w > 0:
    if A[i][w] != A[i - 1][w]:
        selected_items.append(items[i - 1])
        w = w - weights[i - 1]
        i = i - 1
    else:
        i = i - 1

selected_items.reverse()

print("선택된 물건:", selected_items)
