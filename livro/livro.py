class Livro:
    livros = []

    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self._disponivel = True
        Livro.livros.append(self)

    def __str__(self):
        return f'Titulo: {self.titulo} | Autor: {self.autor} | Ano da Publicacao: {self.ano_publicacao}'


    def emprestar(self):
        if self._disponivel:
            print(f'Livro emprestado: {self.titulo}')
            self._disponivel = False
        else:
            print(f'Não é possivel emprestar o Livro {self.titulo}')
    
    def devolver(self):
        if not self._disponivel:
            print(f'Livro devolvido: {self.titulo}')
            self._disponivel = True
        else:
            print(f'O Livro {self.titulo} já está disponível para empréstimo')

    @classmethod
    def listar_livros(cls):
        for livros in Livro.livros:
            print(livros)

    @staticmethod
    def verificar_disponibilidade(ano):
        for livros in Livro.livros:
            if livros._disponivel and livros.ano_publicacao == ano:
                print(f'{livros} | - Disponível')

