from functools import reduce 
n = int(input())

numbers = list(map(float,input().split()))

summation  = reduce(lambda x,y :x+y,numbers )

avarage = float(summation/n)

print(f"{avarage:.6f}")






# ei khane reduce function ta python er build in na so, amar eti ke call korbo

# from functools import reduce 

# lst = [1,2,3,10,4,5,20,6]

# summation = reduce(lambda x,y : x+y,lst)

# print(summation)

# max_value = reduce(lambda x,y : x if x>y else y,lst)

# print(max_value)

