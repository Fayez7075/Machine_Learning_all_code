class shape():
    def area():
        return 0

class rectangular(shape):
    def __init__(self,w,h):
        self.w=w
        self.h=h
        
    def area(self):
        ans=self.w*self.h
        return ans
  
        
class circle(shape):
    def __init__(self,r):
        self.r=r
    def area(self):
        return 3.1416*self.r*self.r
        

w,h=map(float,input("Rectangle ").split())
#h=float(input("Enter height of Rctangle: " ))

obj1=rectangular(w,h)
print(f"Area: {obj1.area():.2f}")

r=float(input("circle "))
obj2=circle(r)
print(f"Area: {obj2.area():.2f}")