# 设计一个闹钟类
class clock:
    id=None
    price=None

    def ring(self):
        import winsound
        winsound.Beep(2000,3000)

c1=clock()
c1.id="520550"
c1.price=52.21
print(f"id:{c1.id},price:{c1.price}")
c1.ring()