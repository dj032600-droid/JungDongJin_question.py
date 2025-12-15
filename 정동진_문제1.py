n = int(input("계단의 개수를 입력하시오: "))

# dp 배열을 만들기 전에 일단 크기를 정합니다
size = n + 1

# 계단마다 경우의 수를 저장할 리스트
dp = []

# 리스트를 직접 0으로 채움
for i in range(size):
    dp.append(0)

# 계단이 1개일 때
if n >= 1:
    first_step = 1
    dp[1] = first_step

# 계단이 2개일 때
if n >= 2:
    second_step1 = 1   # 1 + 1
    second_step2 = 1   # 2
    dp[2] = second_step1 + second_step2

# 3번째 계단부터 반복문으로 계산
current_step = 3
while current_step <= n:
    one_step_before = dp[current_step - 1]
    two_step_before = dp[current_step - 2]

    total_case = one_step_before + two_step_before
    dp[current_step] = total_case

    current_step = current_step + 1

# 결과
result = dp[n]
print(n, "개의 계단을 오르는 방법의 수는", result, "가지입니다.")
