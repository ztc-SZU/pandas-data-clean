# 定义一个类,含有私有成员变量,私有成员函数
class phone:
    __current=1
    def __kepp(self):
        print("让cpu单核运行")
    def call(self):
        if(self.__current>=1):
            print("5g已开启")
        else:
            self.__keep
p=phone()
p.call()