numbers = int(input())

number = list(map(int,input().split()))

min_num = min(number)

max_num = max(number)

min_index = number.index(min_num)

max_index = number.index(max_num)

number[min_index],number[max_index] = number[max_index],number[min_index]

print(*number)