print("Input: ")
numbers = list(map(int,input().split()))

even_int = list(filter(lambda x: x%2==0,numbers))

print(f"Output: {even_int}")