def mostrar_menu():
print("\n================================")
print(" ACHADOS E PERDIDOS DA ESCOLA")
print("================================")
print("1 - Cadastrar objeto")
print("2 - Listar objetos")
print("3 - Excluir objeto")
print("4 - Sair")
mostrar_menu()


# Código base do projeto

# Função responsável por mostrar o menu
def mostrar_menu():
    print("\n================================")
    print(" ACHADOS E PERDIDOS DA ESCOLA")
    print("================================")
    print("1 - Cadastrar objeto")
    print("2 - Listar objetos")
    print("3 - Excluir objeto")
    print("4 - Sair")


# Função principal do programa
def main():

    # Cria uma lista vazia.
    # Ela será utilizada nas próximas aulas.
    itens = []

    # Mantém o menu funcionando continuamente.
    while True:

        # Mostra o menu.
        mostrar_menu()

        # Pede para o usuário escolher uma opção.
        opcao = input("\nEscolha uma opção: ")

        # Se o usuário escolher 1.
        if opcao == "1":
            print("\nAbrindo cadastro de objeto...")

        # Se o usuário escolher 2.
        elif opcao == "2":
            print("\nMostrando objetos cadastrados...")

        # Se o usuário escolher 3.
        elif opcao == "3":
            print("\nAbrindo exclusão de objeto...")

        # Se o usuário escolher 4.
        elif opcao == "4":
            print("\nPrograma encerrado.")

            # Encerra a repetição.
            break

        # Se o usuário digitar outra coisa.
        else:
            print("\nOpção inválida. Digite 1, 2, 3 ou 4.")


# Inicia o programa
main()

# ==================================================
# FUNÇÃO PARA CADASTRAR UM OBJETO
# ==================================================

def cadastrar_item(itens):

    # Mostra o título da tela de cadastro.
    print("\n--- CADASTRO DE OBJETO ---")

    # Solicita o nome do objeto.
    nome = input("Nome do objeto: ")

    # Solicita uma descrição do objeto.
    descricao = input("Descrição do objeto: ")

    # Solicita o local onde o objeto foi encontrado.
    local = input("Local onde foi encontrado: ")

    # Solicita a data em que o objeto foi registrado.
    data = input("Data do registro (dd/mm/aaaa): ")

    # Verifica se o nome ficou vazio.
    if nome.strip() == "":
        print("O nome do objeto não pode ficar vazio.")
        return

    # Verifica se a descrição ficou vazia.
    if descricao.strip() == "":
        print("A descrição não pode ficar vazia.")
        return

    # Verifica se o local ficou vazio.
    if local.strip() == "":
        print("O local não pode ficar vazio.")
        return

    # Verifica se a data ficou vazia.
    if data.strip() == "":
        print("A data não pode ficar vazia.")
        return

    # Cria um dicionário com os dados do objeto.
    item = {
        "nome": nome,
        "descricao": descricao,
        "local": local,
        "data": data
    }

    # Adiciona o dicionário à lista de objetos.
    itens.append(item)

    # Informa que o cadastro foi realizado.
    print("\nObjeto cadastrado com sucesso!")


# ==================================================
# FUNÇÃO PARA MOSTRAR O MENU
# ==================================================

def mostrar_menu():

    # Mostra o título e as opções do sistema.
    print("\n================================")
    print("ACHADOS E PERDIDOS DA ESCOLA")
    print("================================")
    print("1 - Cadastrar objeto")
    print("2 - Listar objetos")
    print("3 - Excluir objeto")
    print("4 - Sair")


# ==================================================
# FUNÇÃO PRINCIPAL
# ==================================================

def main():

    # Cria uma lista vazia para armazenar os objetos.
    itens = []

    # Mantém o sistema funcionando continuamente.
    while True:

        # Mostra o menu.
        mostrar_menu()

        # Recebe a opção digitada.
        opcao = input("\nEscolha uma opção: ")

        # Abre o cadastro.
        if opcao == "1":

            # Envia a lista de itens para a função de cadastro.
            cadastrar_item(itens)

        # Mostra temporariamente a lista.
        elif opcao == "2":

            # Esta operação ainda será melhorada.
            print(itens)

        # A função de exclusão ainda será desenvolvida.
        elif opcao == "3":
            print("\nA função será criada em outra aula.")

        # Encerra o programa.
        elif opcao == "4":
            print("\nPrograma encerrado.")
            break

        # Trata uma opção inexistente.
        else:
            print("\nOpção inválida. Digite 1, 2, 3 ou 4.")


# ==================================================
# INÍCIO DO PROGRAMA
# ==================================================

main()
