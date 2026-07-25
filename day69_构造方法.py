class student:
    def __init__(self,name,age,tel):
        self.name=name
        self.age=age
        self.tel=tel
        print("student创建一个类对象")
s1=student("ztc",18,518846)
print(s1.name,s1.age,s1.tel)