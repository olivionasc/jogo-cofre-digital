# Cofre Digital Cliente/Servidor

## Descrição

Este projeto implementa uma aplicação distribuída cliente/servidor utilizando **Sockets TCP** e **Threads** em Python. O sistema simula um cofre digital protegido por um código secreto, onde os clientes tentam adivinhar o código para ganhar parte do valor acumulado no cofre.

O servidor é responsável por receber as apostas dos clientes, gerar códigos aleatórios, controlar o valor acumulado do cofre e enviar o resultado de cada tentativa.

---

## Funcionalidades

* Comunicação entre cliente e servidor via TCP.
* Servidor multithreaded (uma thread por cliente).
* Fundo acumulado compartilhado entre todos os jogadores.
* Controle de concorrência utilizando `threading.Lock`.
* Troca de objetos utilizando serialização com `pickle`.
* Possibilidade de múltiplas tentativas pelo mesmo jogador.

---

## Regras do Jogo

1. O cliente informa seu nome e um número inteiro entre 0 e 999.
2. O servidor gera um número aleatório entre 0 e 999.
3. A cada tentativa, o fundo acumulado aumenta em R$ 2,00.
4. Se o número informado pelo cliente for igual ao número gerado pelo servidor:

   * O jogador recebe 60% do valor acumulado no fundo.
   * O fundo é zerado.
5. Caso contrário:

   * O jogador recebe uma mensagem informando que errou.
   * O valor acumulado atual é exibido.

---

## Estrutura do Projeto

```text
cofre_digital/
│
├── cliente.py
├── servidor.py
├── mensagens.py
├── .gitignore
└── README.md
```

### Arquivos

* **cliente.py**: realiza a conexão com o servidor, envia a aposta e exibe o resultado.
* **servidor.py**: recebe conexões, cria uma thread para cada cliente e gerencia o cofre.
* **mensagens.py**: define os objetos utilizados na comunicação entre cliente e servidor.

---

## Tecnologias Utilizadas

* Python 3
* Socket TCP
* Threading
* Pickle

---

## Como Executar

### 1. Iniciar o Servidor

Abra um terminal na pasta do projeto e execute:

```bash
python servidor.py
```

Saída esperada:

```text
Servidor ouvindo na porta 5000
```

---

### 2. Executar o Cliente

Abra outro terminal e execute:

```bash
python cliente.py
```

Exemplo:

```text
Digite seu nome: Pedro
Digite um número de 0 a 999: 123
```

Resposta:

```text
Código errado, Pedro. O cofre tem R$ 2.00 acumulados.
```

---

## Exemplo de Funcionamento

### Tentativa sem sucesso

```text
Digite seu nome: Maria
Digite um número de 0 a 999: 500

Código errado, Maria. O cofre tem R$ 4.00 acumulados.
```

### Tentativa com sucesso

```text
Digite seu nome: Pedro
Digite um número de 0 a 999: 742

Cofre aberto, Pedro! Ganhou R$ 3.60
```

---

## Conceitos Aplicados

* Programação Cliente/Servidor
* Comunicação por Sockets TCP
* Programação Concorrente com Threads
* Sincronização de Recursos Compartilhados
* Serialização de Objetos
* Sistemas Distribuídos

---

## Autores

* Gabriel Calaça Machado
* João Olívio do Nascimento Filho

