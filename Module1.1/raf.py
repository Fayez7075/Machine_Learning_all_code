
T = int(input())
for s in range(1,T+1):
    s = input() 
    if "010" in s or "101" in s:
        print("Good")
    else:
        print("Bad")
