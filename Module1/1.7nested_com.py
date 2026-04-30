nested_squares=[[x**2 for x in range(i, i+5) if x % 2 == 0]for i in range(1,10,3)]  
print(nested_squares)                   