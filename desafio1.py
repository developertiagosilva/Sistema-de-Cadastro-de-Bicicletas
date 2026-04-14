class Bicicleta:
    def __init__(self, cor, modelo, ano, valor):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.em_movimento = False

    def buzinar(self):
        print(f"{self.modelo} faz: Bippppp!")

    def correr(self):
        if not self.em_movimento:
            self.em_movimento = True
            print(f"{self.modelo} começou a pedalar!")
        else:
            print(f"{self.modelo} já está em movimento!")

    def parar(self):
        if self.em_movimento:
            self.em_movimento = False
            print(f"{self.modelo} parou.")
        else:
            print(f"{self.modelo} já está parada!")

    def exibir_info(self):
        print(f"Modelo: {self.modelo} | Cor: {self.cor} | Ano: {self.ano} | Valor: R${self.valor:.2f}")


# Coletando dados via input
print("=== Cadastro de Venda ===")
cor    = input("Cor da bicicleta: ")
modelo = input("Modelo: ")
ano    = int(input("Ano: "))
valor  = float(input("Valor (R$): "))

# Criando o objeto com os dados informados
bike = Bicicleta(cor, modelo, ano, valor)

print("\n=== Bicicleta Cadastrada ===")
bike.exibir_info()

# Menu de ações
print("\n=== Ações ===")
print("1 - Buzinar")
print("2 - Correr")
print("3 - Parar")

acao = input("\nEscolha uma ação (1/2/3): ")

if acao == "1":
    bike.buzinar()
elif acao == "2":
    bike.correr()
elif acao == "3":
    bike.parar()
else:
    print("Ação inválida!")