class Cadd:
    def Fadd(self, a, b):
        self.x = a
        self.y = b
        self.hap = self.x + self.y

    
obj = Cadd()
obj.Fadd(10,20)


print("x:", obj.x)
print("y:", obj.y)
print("합:", obj.hap)