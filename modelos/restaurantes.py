from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio

class Cliente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
    
    def __str__(self):
        return f'{self.nome} | {self.email}'


class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        self._cardapio = []
        self._avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self._categoria} | {self.media_avaliacao}'

    @classmethod
    def listar_restaurantes(cls):
        for restaurante in cls.restaurantes:
            print(
                f'{restaurante.nome} | {restaurante._categoria} | {restaurante.ativo} | {restaurante.media_avaliacao}')

    def alter_name(self, new_name):
        self.nome = new_name

    def avaliar(self, cliente, nota):
        if nota > 5 or nota < 0:
            print("É obrigatorio passa uma nota menor ou igual a 5 ou maior que 0")
        else:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)
    
    def adicionar_no_cardapio(self,item):
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)

    @property
    def exibir_cardapio(self):
        print(f'Cardápio do restaurante {self.nome}:')
        for i, item in enumerate(self._cardapio, start=1):
            if hasattr(item, 'descricao'):
                print(f' [{i}] {item._nome} - R${item._preco:.2f} - Descricao: {item.descricao}')
            elif hasattr(item, 'tamanho'):
                print(f' [{i}] {item._nome} - R${item._preco:.2f} - Tamanho: {item.tamanho}')

    @property
    def media_avaliacao(self):
        if not self._avaliacao:
            return ' -'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        quantidade_de_notas = len(self._avaliacao)
        media = round(soma_das_notas / quantidade_de_notas, 1)
        return media

    @property
    def ativo(self):
        return 'verdadeiro' if self._ativo else 'falso'
        