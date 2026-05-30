import socket
import pickle

from mensagens import Pedido

HOST = "127.0.0.1"
PORT = 5000


def main():

    nome = input("Digite seu nome: ")

    aposta = int(
        input("Digite um número de 0 a 999: ")
    )

    pedido = Pedido(nome, aposta)

    cliente = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    cliente.connect((HOST, PORT))

    cliente.send(
        pickle.dumps(pedido)
    )

    resposta = pickle.loads(
        cliente.recv(4096)
    )

    print("\nResposta do servidor:")
    print(resposta.mensagem)

    cliente.close()


if __name__ == "__main__":
    main()