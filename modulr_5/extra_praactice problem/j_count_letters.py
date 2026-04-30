s =input().strip()


count = {}  

for i in s:
    count[i] = count.get(i,0)+1
   

# for k,v in count.items():
#     print(f"{k} : {v}")

for k in sorted(count.keys()):
    print(f"{k} : {count[k]}")
