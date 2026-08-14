# Sistema de Orcamento de Aluguel - Imobiliaria R.M
# Trabalho de Python / OOP - ADS - Kaire

# ---------- CLASSES DOS IMOVEIS ----------

class Imovel:
    def __init__(self, quartos):
        self.quartos = quartos

    def calcular_valor(self):
        # cada tipo de imovel vai sobrescrever esse metodo
        pass


class Apartamento(Imovel):
    def __init__(self, quartos, garagem, tem_criancas):
        super().__init__(quartos)
        self.garagem = garagem
        self.tem_criancas = tem_criancas

    def calcular_valor(self):
        # aqui calculo quanto vai custar o aluguel do apartamento
        preco = 700

        if self.quartos == 2:
            preco = preco + 200

        if self.garagem:
            preco = preco + 300

        if self.tem_criancas == False:
            preco = preco - (preco * 0.05)  # desconto de 5% pra quem nao tem crianca

        return preco


class Casa(Imovel):
    def __init__(self, quartos, garagem):
        super().__init__(quartos)
        self.garagem = garagem

    def calcular_valor(self):
        # calculo do valor da casa
        preco = 900

        if self.quartos == 2:
            preco = preco + 250

        if self.garagem:
            preco = preco + 300

        return preco


class Estudio(Imovel):
    def __init__(self, vagas_garagem):
        self.vagas_garagem = vagas_garagem

    def calcular_valor(self):
        # calculo do valor do estudio
        preco = 1200

        if self.vagas_garagem >= 2:
            preco = preco + 250
            vagas_extras = self.vagas_garagem - 2
            preco = preco + (vagas_extras * 60)

        return preco


# ---------- PROGRAMA PRINCIPAL ----------

print("=== IMOBILIARIA R.M - ORCAMENTO DE ALUGUEL ===")
print("1 - Apartamento")
print("2 - Casa")
print("3 - Estudio")

escolha = int(input("Digite o numero do imovel que deseja: "))

if escolha == 1:
    quartos = int(input("Quantos quartos (1 ou 2)? "))
    resposta_garagem = input("Vai querer vaga de garagem? (s/n) ")
    garagem = resposta_garagem == "s"
    resposta_criancas = input("O cliente tem criancas? (s/n) ")
    tem_criancas = resposta_criancas == "s"

    imovel = Apartamento(quartos, garagem, tem_criancas)

elif escolha == 2:
    quartos = int(input("Quantos quartos (1 ou 2)? "))
    resposta_garagem = input("Vai querer vaga de garagem? (s/n) ")
    garagem = resposta_garagem == "s"

    imovel = Casa(quartos, garagem)

else:
    vagas = int(input("Quantas vagas de garagem quer (0 se nao quiser)? "))
    imovel = Estudio(vagas)

# aqui eu calculo quanto vai custar o aluguel
preco_aluguel = imovel.calcular_valor()

# calculo da taxa de contrato
parcelas_contrato = int(input("Contrato de R$2000 em quantas parcelas (1 a 5)? "))
valor_parcela_contrato = 2000 / parcelas_contrato

print("\n--- RESUMO DO ORCAMENTO ---")
print("Valor do aluguel mensal: R$", round(preco_aluguel, 2))
print("Parcela do contrato: R$", round(valor_parcela_contrato, 2), "durante", parcelas_contrato, "meses")

# monto a lista com as 12 parcelas do ano
parcelas_do_ano = []

for mes in range(1, 13):
    if mes <= parcelas_contrato:
        total_mes = preco_aluguel + valor_parcela_contrato
    else:
        total_mes = preco_aluguel

    parcelas_do_ano.append(total_mes)
    print("Mes", mes, "-> R$", round(total_mes, 2))

# pergunta se quer gerar o csv
gerar = input("\nQuer gerar o arquivo .csv com as 12 parcelas? (s/n) ")

if gerar == "s":
    arquivo = open("orcamento.csv", "w")
    arquivo.write("Mes;Valor\n")

    for mes in range(1, 13):
        arquivo.write(str(mes) + ";" + str(round(parcelas_do_ano[mes-1], 2)) + "\n")

    arquivo.close()
    print("Arquivo orcamento.csv gerado com sucesso!")

print("\nOrcamento finalizado, obrigado!")