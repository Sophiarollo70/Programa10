from os import system

def relatorio_ordem_crescente():
    arq = open("contatos.txt", "r")
    arq_rel = open("relatorio_ordem_crescente.txt", "w")

    contatos = []

    for linha in arq:
        lista = linha.rstrip("\n").split(",")
        contatos.append ({"nome": lista[0], "cidade": lista[1], "estado": lista[2], "pais": lista[3], "celular": lista[4]})

    contatos = sorted(contatos, key=lambda v: v["nome"], reverse=False)

    arq_rel.write("Relatorio de contatos em ordem alfabetica crescente\n")
    arq_rel.write("=====================================================\n")

    for dic in contatos:
        arq_rel.write(dic["nome"] + ", " + dic["cidade"] + ", " + dic["estado"] + ", " + dic["pais"] + ", " + dic["celular"] + "\n")

    arq_rel.close()
    arq.close()

def relatorio_ordem_decrescente():
    arq = open("contatos.txt", "r")
    arq_rel = open("relatorio_ordem_decrescente", "w")

    contatos = []

    for linha in arq:
        lista = linha.rstrip("\n").split(",")
        contatos.append({"nome": lista[0], "cidade": lista[1], "estado": lista[2], "pais": lista[3], "celular": lista[4]})

    contatos = sorted(contatos, key=lambda v : v["nome"], reverse=True)

    arq_rel.write("Relatorio de contatos em ordem alfabetica decrescente\n")
    arq_rel.write("=======================================================\n")

    for dic in contatos:
        arq_rel.write(dic["nome"] + ", " + dic["cidade"] + ", " + dic["estado"] + ", " + dic["pais"] + ", " + dic["celular"] + "\n")

    arq_rel.close()
    arq.close()

def relatorio_por_cidade(cidade):
    arq = open("contatos.txt", "r")
    arq_rel = open("relatorio_por_cidade.txt", "w")

    contatos = []

    for linha in arq:
        lista = linha.rstrip("\n").split(",")
        contatos.append({"nome": lista[0], "cidade": lista[1], "estado": lista[2], "pais": lista[3], "celular": lista[4]})

    contatos = sorted(contatos, key=lambda v: v["nome"], reverse=False)

    arq_rel.write("Relatorio de contatos em ordem alfabetica crescente\n")
    arq_rel.write("=======================================================\n")

    for dic in contatos:
        if dic["cidade"] == cidade:
            arq_rel.write(dic["nome"] + ", " + dic["cidade"] + ", " + dic["estado"] + ", " + dic["pais"] + ", " + dic["celular"] + "\n")

    arq_rel.close()
    arq.close()

def relatorio_por_pais(pais):
    arq = open("contatos.txt", "r")
    arq_rel = open("relatorio_por_pais", "w")

    contatos = []

    for linha in arq:
        lista = linha.rstrip("\n").split(",")
        contatos.append({"nome": lista[0], "cidade": lista[1], "estado": lista[2], "pais": lista[3], "celular": lista[4]})

    contatos = sorted(contatos, key=lambda v : v["nome"], reverse=False)

    arq_rel.write("Relatorio de contatos em ordem alfabetica crescente\n")
    arq_rel.write("=======================================================\n")

    for dic in contatos:
        if dic["pais"] == pais:
            arq_rel.write(dic["nome"] + ", " + dic["cidade"] + ", " + dic["estado"] + ", " + dic["pais"] + ", " + dic["celular"] + "\n")
                
    arq_rel.close()
    arq.close()

def main():
    opcao = 0
    while opcao != 5:
        system("cls")
        print("1 - Relatorio de contatos em ordem crescente")
        print("2 - Relatorio de contatos em ordem decrescente")
        print("3 - Relatorio de contatos de uma determinada cidade")
        print("4 - Relatorio de conatos de um determinado pais")
        print("5 - Sair")
        opcao = int(input("Escolha uma opcao: "))

        if opcao == 1:
            relatorio_ordem_crescente()
        elif opcao == 2:
            relatorio_ordem_decrescente()
        elif opcao == 3:
            cidade = input("Filtrar pela cidade: ")
            relatorio_por_cidade(cidade)
        elif opcao == 4: 
            pais = input("Filtrar pelo pais: ")
            relatorio_por_pais(pais)
        elif opcao == 5:
            print("Finalizando...")
        else:
            ("Opcao invalida")
            system("pause")

main()


