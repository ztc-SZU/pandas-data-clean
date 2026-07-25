# 单继承
class phone:
    IMEI=None
    producer="HM"
    def call_4(self):
        print("4g")
class phone2022(phone):
    face_id='1001'
    def call_5(self):
        print("5g")
p=phone2022()
p.call_5()
p.call_4()
# 多继承
class phone:
    IMEI=None
    producer="HM"
    def call_4(self):
        print("4g")
class user:
    name=None
class phone2022(phone,user):
    face_id='1001'
    def call_5(self):
        print("5g")
p=phone2022()
p.call_5()
p.call_4()
p.name="ztc"
print(p.name)