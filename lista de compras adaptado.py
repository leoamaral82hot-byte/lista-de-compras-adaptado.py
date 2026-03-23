# desafios/lista de compra.py
compras = []
# Menu de opções
print("==== Lista de Compras ====")
print("Menu de opções:")
print("[1]. Adicionar item")
print("[2]. Remover item")
print("[3]. Listar itens")
print("[4]. Sair")
# Loop principal
while True:
    opcao = int(input("Digite a opcao desejada: "))
    if opcao == 1:
        item = input("Digite o item para adicionar: ")
        compras.append(item)
        print("\nItem adicionado com sucesso!\n")
    elif opcao == 2:
        item = input("Digite o item para remover: ")
        compras.remove(item)
        print("\nItem removido com sucesso!\n")
    elif opcao == 3:
        if not compras:
            print("\nA lista de compras esta vazia.")
        print("\nItens da lista:")
        for i, item in enumerate(compras, start=1):
            print(f"{i}. {item}")
    elif opcao == 4:
        print("\nPrograma encerrado.\n")
        break
    else:
        print("\nOpção inválida. Tente novamente.")

    print("==== Lista de Compras ====")
    print("Menu de opções:")
    print("[1]. Adicionar item")
    print("[2]. Remover item")
    print("[3]. Listar itens")
    print("[4]. Sair")
