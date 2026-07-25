class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        # __str__魔术方法
    def __str__(self):
        return f"student类对象,name={self.name},age={self.age}"
    # __lt__魔术方法
    def __lt__(self,other):
        return self.age<other.age
    # __le__魔术方法
    def __le__(self,other):
        return self.age<=other.age
    def __eq__(self,other):
        return self.age==other.age
s1=student("ztc",18)
s2=student("a",19)
s3=student("b",18)
print(s1)
print(str(s1))
print(s1<=s2)
print(s1>=s2)
print(s1==s3)