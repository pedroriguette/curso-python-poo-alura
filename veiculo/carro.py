from veiculo import Veiculo


class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, portas):
        super().__init__(marca, modelo, ano)
        self.portas = portas
    
    def __str__(self):
        return f'{super().__str__()} | Portas: {self.portas}'