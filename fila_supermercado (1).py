# Sistema de Fila de Supermercado
# Estrutura de dados utilizada: FILA (FIFO - First In, First Out)


class FilaSupermercado:
    def __init__(self):
        # A fila começa como uma lista vazia
        self.fila = []

    def adicionar_cliente(self, nome):
        # append() coloca o cliente no FINAL da fila
        self.fila.append(nome)
        print(f"{nome} entrou na fila.")

    def atender_cliente(self):
        # Só é possível atender se houver alguém na fila
        if len(self.fila) == 0:
            print("A fila está vazia. Não há clientes para atender.")
        else:
            # pop(0) remove e devolve o PRIMEIRO cliente da fila
            cliente = self.fila.pop(0)
            print(f"Cliente atendido: {cliente}")

    def mostrar_clientes(self):
        if len(self.fila) == 0:
            print("A fila está vazia.")
        else:
            print("Clientes aguardando:")
            posicao = 1
            # Percorre a lista do primeiro ao último cliente
            for cliente in self.fila:
                print(f"{posicao}. {cliente}")
                posicao = posicao + 1


# Cria o objeto que representa a fila do supermercado
supermercado = FilaSupermercado()

# O menu se repete até o usuário escolher a opção de sair
while True:
    print("\n=== FILA DO SUPERMERCADO ===")
    print("1 - Adicionar cliente")
    print("2 - Atender próximo cliente")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do cliente: ")
        supermercado.adicionar_cliente(nome)
    elif opcao == "2":
        supermercado.atender_cliente()
    elif opcao == "3":
        supermercado.mostrar_clientes()
    elif opcao == "4":
        print("Programa encerrado.")
        break  # Interrompe o while
    else:
        print("Opção inválida. Digite 1, 2, 3 ou 4.")
