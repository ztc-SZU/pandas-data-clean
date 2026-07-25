# 定义一个代有成员方法的类
class student:
    name=None

    def say(self,msg):
        print(f"我的名字是{self.name},{msg}")

s1=student()
s1.name="ztc"
s1.say("早上好啊")