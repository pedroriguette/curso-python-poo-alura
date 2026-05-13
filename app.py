from modelos.restaurantes import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida

restaurante_praca = Restaurante('Praça do Povo', 'Lanchonete')

bebida_coca = Bebida('Coca-cola', 5.00, '500ml')
prato_x_bacon = Prato('X-Bacon', 15.00, 'Pão, carne, queijo, bacon e molho especial')

restaurante_praca.adicionar_no_cardapio(bebida_coca)
restaurante_praca.adicionar_no_cardapio(prato_x_bacon)



restaurante_praca._ativo = True

def main():
    restaurante_praca.exibir_cardapio

if __name__ == '__main__':
    main()