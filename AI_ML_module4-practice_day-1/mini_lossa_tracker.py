N = int(input())

target = float(input())

loss1 = float(input())
loss2 = float(input()) if N>=2 else 0
loss3 = float(input()) if N>=3 else 0
loss4 = float(input()) if N>=4 else 0
loss5 = float(input()) if N>=5 else 0
loss6 = float(input()) if N>=6 else 0


total_loss = loss1 + loss2 + loss3 + loss4 + loss5 + loss6

average_loss = total_loss / N

if average_loss <= target:
    print("PASS")
else:
    print("RETRY")    


