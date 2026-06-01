# Funcionalidade: Gerenciamento de Vulnerabilidades
# Funcionalidade: Dicionários para otimização de buscas

from enum import Enum

class TipoAtivo(Enum):
    NOTEBOOK = 1
    SERVIDOR = 2
    ROTEADOR = 3
    SOFTWARE = 4
    APLICACAO_WEB = 5
    BANCO_DE_DADOS = 6

def carregar_ativos():
    ativos = {}
    try:
        with open("ativos.txt", "r") as arquivo:
            for linha in arquivo:
                dados = linha.strip().split("|")
                if len(dados) == 5:
                    ativos[dados[0]] = {
                        "id": dados[0],
                        "nome": dados[1],
                        "responsavel": dados[2],
                        "setor": dados[3],
                        "tipo": dados[4]
                    }
    except:
        pass
    return ativos

while True:
    print("\n=== Sistema de Gestão de Ativos de TI ===")
    print("1. Cadastrar ativo")
    print("2. Buscar ativo")
    print("3. Atualizar ativo")
    print("4. Deletar ativo")
    print("5. Gerenciar vulnerabilidades")
    print("6. Sair")

    opcao = input("Digite uma opção: ")

    if opcao == "1":
        print("\n=== Cadastrar Ativo ===")
        print("Tipos disponíveis:")
        for tipo in TipoAtivo:
            print(f"{tipo.value} - {tipo.name}")

        id_ativo = input("Digite o ID do ativo: ").strip()
        nome = input("Digite o nome/hostname: ").strip()
        responsavel = input("Digite o responsável: ").strip()
        setor = input("Digite o setor/localização: ").strip()
        tipo_escolhido = input("Digite o número do tipo: ").strip()

        if not id_ativo or not nome or not responsavel or not setor or not tipo_escolhido:
            print("Erro! Todos os campos são obrigatórios.")
        else:
            ativos_dict = carregar_ativos()
            if id_ativo in ativos_dict:
                print(f"Erro! Já existe um ativo com o ID {id_ativo}.")
            else:
                try:
                    tipo_real = TipoAtivo(int(tipo_escolhido))

                    with open("ativos.txt", "a") as arquivo:
                        arquivo.write(f"{id_ativo}|{nome}|{responsavel}|{setor}|{tipo_real.name}\n")

                    print(f"\nAtivo cadastrado com sucesso!")
                    print(f"ID: {id_ativo}")
                    print(f"Nome: {nome}")
                    print(f"Responsável: {responsavel}")
                    print(f"Setor: {setor}")
                    print(f"Tipo: {tipo_real.name}")
                except:
                    print("Tipo inválido! Ativo não cadastrado.")

    elif opcao == "2":
        print("\n=== Buscar Ativo ===")
        busca = input("Digite o ID ou nome do ativo: ").strip()

        if not busca:
            print("Erro! Digite um ID ou nome para buscar.")
        else:
            ativos_dict = carregar_ativos()
            encontrado = False
            ativo = None

            if busca in ativos_dict:
                ativo = ativos_dict[busca]
                encontrado = True
            else:
                for a in ativos_dict.values():
                    if busca.lower() == a["nome"].lower():
                        ativo = a
                        encontrado = True
                        break

            if encontrado:
                print(f"\nAtivo encontrado!")
                print(f"ID: {ativo['id']}")
                print(f"Nome: {ativo['nome']}")
                print(f"Responsável: {ativo['responsavel']}")
                print(f"Setor: {ativo['setor']}")
                print(f"Tipo: {ativo['tipo']}")
            else:
                print("Ativo não encontrado!")

    elif opcao == "3":
        print("\n=== Atualizar Ativo ===")
        busca = input("Digite o ID do ativo a atualizar: ").strip()

        if not busca:
            print("Erro! Digite um ID para atualizar.")
        else:
            try:
                with open("ativos.txt", "r") as arquivo:
                    linhas = arquivo.readlines()

                encontrado = False
                novas_linhas = []

                for linha in linhas:
                    dados = linha.strip().split("|")
                    if dados[0] == busca:
                        encontrado = True
                        print(f"\nAtivo encontrado: {dados[1]}")
                        print("Digite os novos dados (Enter para manter o atual):")

                        novo_nome = input(f"Nome [{dados[1]}]: ") or dados[1]
                        novo_responsavel = input(f"Responsável [{dados[2]}]: ") or dados[2]
                        novo_setor = input(f"Setor [{dados[3]}]: ") or dados[3]

                        print("Tipos disponíveis:")
                        for tipo in TipoAtivo:
                            print(f"{tipo.value} - {tipo.name}")
                        novo_tipo = input(f"Tipo [{dados[4]}]: ")

                        if novo_tipo:
                            try:
                                novo_tipo = TipoAtivo(int(novo_tipo)).name
                            except:
                                print("Tipo inválido! Mantendo o atual.")
                                novo_tipo = dados[4]
                        else:
                            novo_tipo = dados[4]

                        novas_linhas.append(f"{dados[0]}|{novo_nome}|{novo_responsavel}|{novo_setor}|{novo_tipo}\n")
                        print("\nAtivo atualizado com sucesso!")
                    else:
                        novas_linhas.append(linha)

                if encontrado:
                    with open("ativos.txt", "w") as arquivo:
                        arquivo.writelines(novas_linhas)
                else:
                    print("Ativo não encontrado!")

            except Exception as e:
                print(f"Erro: {e}")

    elif opcao == "4":
        print("\n=== Deletar Ativo ===")
        busca = input("Digite o ID do ativo a deletar: ").strip()

        if not busca:
            print("Erro! Digite um ID para deletar.")
        else:
            try:
                with open("ativos.txt", "r") as arquivo:
                    linhas = arquivo.readlines()

                encontrado = False
                novas_linhas = []

                for linha in linhas:
                    dados = linha.strip().split("|")
                    if dados[0] == busca:
                        encontrado = True
                        print(f"\nAtivo encontrado: {dados[1]}")
                        confirmacao = input("Tem certeza que deseja deletar? (s/n): ")
                        if confirmacao.lower() == "s":
                            try:
                                with open("vulnerabilidades.txt", "r") as arq_vuln:
                                    vulns = arq_vuln.readlines()
                                novas_vulns = [v for v in vulns if v.strip().split("|")[0] != busca]
                                with open("vulnerabilidades.txt", "w") as arq_vuln:
                                    arq_vuln.writelines(novas_vulns)
                            except:
                                pass
                            print("Ativo e vulnerabilidades associadas deletados com sucesso!")
                        else:
                            novas_linhas.append(linha)
                            print("Operação cancelada!")
                    else:
                        novas_linhas.append(linha)

                if encontrado:
                    with open("ativos.txt", "w") as arquivo:
                        arquivo.writelines(novas_linhas)
                else:
                    print("Ativo não encontrado!")

            except Exception as e:
                print(f"Erro: {e}")

    elif opcao == "5":
        print("\n=== Gerenciar Vulnerabilidades ===")
        print("1. Cadastrar vulnerabilidade")
        print("2. Visualizar vulnerabilidades de um ativo")
        sub_opcao = input("Digite uma opção: ").strip()

        if sub_opcao == "1":
            print("\n=== Cadastrar Vulnerabilidade ===")
            id_ativo = input("Digite o ID do ativo: ").strip()

            if not id_ativo:
                print("Erro! O ID do ativo é obrigatório.")
            else:
                ativos_dict = carregar_ativos()
                if id_ativo not in ativos_dict:
                    print("Ativo não encontrado!")
                else:
                    descricao = input("Digite a descrição: ").strip()
                    categoria = input("Digite a categoria: ").strip()

                    print("Severidades: 1-Baixa  2-Média  3-Alta  4-Crítica")
                    severidade = input("Digite a severidade: ").strip()
                    severidades = {"1": "Baixa", "2": "Média", "3": "Alta", "4": "Crítica"}

                    print("Status: 1-Aberta  2-Em tratamento  3-Corrigida  4-Aceita como risco")
                    status = input("Digite o status: ").strip()
                    statuses = {"1": "Aberta", "2": "Em tratamento", "3": "Corrigida", "4": "Aceita como risco"}

                    if not descricao or not categoria or severidade not in severidades or status not in statuses:
                        print("Erro! Dados inválidos ou campos vazios.")
                    else:
                        with open("vulnerabilidades.txt", "a") as arquivo:
                            arquivo.write(f"{id_ativo}|{descricao}|{categoria}|{severidades[severidade]}|{statuses[status]}\n")
                        print("Vulnerabilidade cadastrada com sucesso!")

        elif sub_opcao == "2":
            print("\n=== Visualizar Vulnerabilidades ===")
            id_ativo = input("Digite o ID do ativo: ").strip()

            try:
                encontrado = False
                with open("vulnerabilidades.txt", "r") as arquivo:
                    for linha in arquivo:
                        dados = linha.strip().split("|")
                        if dados[0] == id_ativo:
                            if not encontrado:
                                print(f"\nVulnerabilidades do ativo {id_ativo}:")
                            encontrado = True
                            print(f"\nDescrição: {dados[1]}")
                            print(f"Categoria: {dados[2]}")
                            print(f"Severidade: {dados[3]}")
                            print(f"Status: {dados[4]}")

                if not encontrado:
                    print("Nenhuma vulnerabilidade encontrada para este ativo!")

            except:
                print("Nenhuma vulnerabilidade cadastrada ainda!")

        else:
            print("Opção inválida!")

    elif opcao == "6":
        print("Saindo...")
        break
    else:
        print("Opção inválida! Tente novamente.")