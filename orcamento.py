class Imovel:
    def __init__(self, tipo, area, localizacao):
        self.tipo = tipo
        self.area = area
        self.localizacao = localizacao
        self.valor_base = 1000.0

    def calcular_valor(self):
        return self.valor_base


class Apartamento(Imovel):
    def __init__(self, area, localizacao, quartos, garagem):
        super().__init__("Apartamento", area, localizacao)
        self.quartos = quartos
        self.garagem = garagem

   
    def calcular_valor(self):
        valor = self.valor_base + (self.quartos * 100)
        if self.garagem.lower() == 's':
            valor += 150
        return valor


print("--- IMOBILIÁRIA R.M - ORÇAMENTO DE ALUGUEL ---")
print("1 - Apartamento\n2 - Casa\n3 - Estúdio")
opcao = input("Digite o número do imóvel que deseja: ")


quartos = int(input("Quantos quartos (1, 2 ou 3)? "))
garagem = input("Vai querer vaga de garagem? (s/n) ")
criancas = input("Possui crianças? (s/n) ")

ap = Apartamento(area=60, localizacao="Centro", quartos=quartos, garagem=garagem)
valor_total = ap.calcular_valor()


if criancas.lower() == 's':
    valor_total *= 0.95

parcelas = int(input("Em quantas parcelas deseja dividir o contrato? "))
valor_parcela = valor_total / parcelas

print("\n--- RESUMO DO ORÇAMENTO ---")
for i in range(1, parcelas + 1):
    print(f"Mês {i}: R$ {valor_parcela:.2f}")

gerar = input("\nQuer gerar o arquivo .csv (s/n)? ")

if gerar.lower() == 's':
    arquivo = open("orcamento.csv", "w")
    arquivo.write("Mes;Valor\n")
    
  
    for Mes in range(1, parcelas + 1):
        arquivo.write(f"{Mes};{valor_parcela:.2f}\n")
        
    arquivo.close()
    print("Arquivo orcamento.csv gerado com sucesso!")

print("Orcamento finalizado, obrigado!")