class ContaBancaria:
    def __init__(self, titular, saldo):
        self._titular = titular
        self._saldo = saldo
        self._ativo = True
    
    @property
    def titular(self):
        return self._titular
    
    @property
    def saldo(self):
        return self._saldo
    
    @property
    def ativo(self):
        return self._ativo

    def alterar_status(self):
        if self._ativo:
            self._ativo = False
        else:
            self._ativo = True


class ClienteBanco:
    def __init__(self, nome, idade, endereco, cpf, profissao):
        self.nome = nome
        self.idade = idade
        self.endereco = endereco
        self.cpf = cpf
        self.profissao = profissao

    @classmethod
    def criar_conta(cls, titular, saldo_inicial):
        conta = ContaBancaria(titular, saldo_inicial)
        return conta



conta_do_pedro = ClienteBanco.criar_conta("Pedro", 500)
print(f'Titular: {conta_do_pedro.titular} | Saldo: {conta_do_pedro.saldo} | Status: {conta_do_pedro.ativo}')
conta_do_pedro.alterar_status()
print(f'Titular: {conta_do_pedro.titular} | Saldo: {conta_do_pedro.saldo} | Status: {conta_do_pedro.ativo}')


    