class phone:
    IMEI=None
    producer="HM"
    def call_4(self):
        print("4g")
class phone2022(phone):
    face_id='1001'
    # 复写
    producer="aa"
    def call_4(self):
        print("5g")
        # 调用
        print(phone.producer)
        print(phone.call_4(self))
        print(super().producer)
        print(super().call_4())
p=phone2022()
p.call_4()