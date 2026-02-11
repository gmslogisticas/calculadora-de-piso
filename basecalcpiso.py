class retangulo:
    def __init__(self,lado_a,lado_b):
        self.lado_a = lado_a
        self.lado_b = lado_b

    def muda_valor(self,nova_a,nova_b):
        self.a = nova_a
        self.b = nova_b

    def retorna_lado(self):
        print(f'O retangulo possui dimensões {self.a}m X {self.b}m')

    def area(self):
        return self.lado_a * self.lado_b


