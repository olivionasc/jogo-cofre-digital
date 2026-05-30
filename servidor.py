import socket
import threading
import pickle
import random

from mensagens import Pedido, Resposta

HOST = "0.0.0.0"
PORT = 5000

fundo = 0
lock = threading.Lock()


def atender_cliente(conn, addr):
    global fundo

    try:
        dados = conn.recv(4096)

        pedido = pickle.loads(dados)

        nome = pedido.nome
        aposta = pedido.aposta

        codigo = random.randint(0, 999)

        with lock:

            fundo += 2

            if aposta == codigo:

                premio = fundo * 0.60

                resposta = Resposta(
                    f"Cofre aberto, {nome}! Ganhou R$ {premio:.2f}"
                )

                fundo = 0

            else:

                resposta = Resposta(
                    f"Código errado, {nome}. "
                    f"O cofre tem R$ {fundo:.2f} acumulados."
                )

        conn.send(pickle.dumps(resposta))

        print(
            f"[{addr}] Nome={nome} "
            f"Aposta={aposta} "
            f"Código={codigo}"
        )

    except Exception as e:
        print("Erro:", e)

    finally:
        conn.close()


def main():

    servidor = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor ouvindo na porta {PORT}")

    while True:

        conn, addr = servidor.accept()

        thread = threading.Thread(
            target=atender_cliente,
            args=(conn, addr)
        )

        thread.start()


if __name__ == "__main__":
    main()