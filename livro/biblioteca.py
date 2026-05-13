from livro import Livro


def main():
    livro1 = Livro("Forja", "josemariaescrivar", 1899)
    livro2 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1899)
    livro3 = Livro("Dom Casmurro", "Machado de Assis", 1899)

    # livro1.titulo = "Forja - Edição Especial"
    livro1.emprestar()
    Livro.verificar_disponibilidade(1899)
    Livro.listar_livros()


if __name__ == '__main__':
    main()