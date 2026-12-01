
class Circulo:
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        self.area = 3.14 * self.raio**2
        return self.area

    def calcular_perimetro(self):
        return 2 * 3.14 * self.raio

    def exibir(self):
        print(" RAIO DO CIRCULO")
        print(f"Raio: {self.raio}")
        print(f"Área: {self.calcular_area()}")
        print(f"Perímetro: {self.calcular_perimetro()}")
        print("------------------------")


class quadrado:
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado**2

    def calcular_perimetro(self):
        return 4 * self.lado

    def exibir(self):
        print(" LADO DO QUADRADO")
        print(f"Lado: {self.lado}")
        print(f"Área: {self.calcular_area()}")
        print(f"Perímetro: {self.calcular_perimetro()}")
        print("------------------------")


circulo1 = Circulo(10)
quadrado1 = quadrado(4)

quadrado1.exibir()
circulo1.exibir()
