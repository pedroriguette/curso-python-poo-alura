class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self._ligado = False

    def __str__(self):
        return f'{self.marca} {self.modelo} ({self._ligado})'