class ContaBancaria:
    def __init__(self,titular,saldo_inicial):
        self.__titular=titular
        self.__saldo =0.0
        self.set_saldo(saldo_inicial)

    def get_saldo(self):
        return self.__saldo

    def get_titular(self):
        return self.__titular

    def set_saldo(self,valor):
     if valor>=0:
        self.__saldo=valor
     else:
            print(" O SALDO NICIAL NÃO PODE ESTA NEGATIVO ! " )


conta=ContaBancaria("RAUL",1000.0)

conta.set_saldo (-100)
print(conta.get_saldo())