from veiculo import Veiculo


class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas
    
    def __str__(self):
        return f'{super().__str__()} | Cilindradas: {self.cilindradas}'