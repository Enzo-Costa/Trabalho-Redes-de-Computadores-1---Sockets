import socket
import sys
import threading as thread

HOST = ''              # Endereco IP do Servidor
PORT = 5300            # Porta que o Servidor ouvirá
orig = (HOST, PORT)

dictionary = {
    "cachorro": "dog",
    "gato": "cat",
    "pássaro": "bird",
    "peixe": "fish",
    "cavalo": "horse",
    "vaca": "cow",
    "ovelha": "sheep",
    "porco": "pig",
    "leão": "lion",
    "tigre": "tiger"    
}

def conectado(con, cliente):
    print('Conectado por', cliente)

    while True:
        msg = con.recv(1024)
        if not msg: break
        wordPT = str(msg, encoding='utf-8').strip().lower()
        wordEN = dictionary.get(wordPT, "Palavra não encontrada no dicionário.")
        print(f"Recebido '{wordPT}' de {cliente}. Enviando: '{wordEN}'")
        con.send(wordEN.encode('utf-8'))

    print('Finalizando conexao do cliente', cliente)
    con.close()
    sys.exit()

tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp.bind(orig)
tcp.listen(1) # até 1 conexão pendente

while True:
    con, cliente = tcp.accept()
    clienteThread = thread.Thread(target=conectado, args=(con, cliente))
    clienteThread.start()

tcp.close()
