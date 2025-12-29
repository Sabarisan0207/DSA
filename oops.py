class Gym:
    def __init__(self,weight,height):
        self.weight = weight
        self.height = height
    def bmi(self) -> float:
        h=self.height / 100
        return self.weight // (h ** 2)
    def cut(self) -> int:
        bmi_value= self.bmi()
        return "cut nowwwwww" if bmi_value > 22 else "no need"
    
g1=Gym(80,183)
print(g1.cut()) 
