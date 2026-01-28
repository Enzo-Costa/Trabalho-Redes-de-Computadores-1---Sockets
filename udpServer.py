import socket

HOST = ''              # Endereco IP do Servidor
PORT = 5300            # Porta que o Servidor esta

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

udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

orig = (HOST, PORT)

udp.bind(orig)

print(f"Servidor UDP pronto na porta {PORT}...\n")

while True:
    message, clientAddress = udp.recvfrom(2048)
    wordPT = message.decode('utf-8').strip().lower()
    wordEN = dictionary.get(wordPT, "Palavra não encontrada no dicionário.")
    print(f"Recebido '{wordPT}' de {clientAddress}. Enviando: '{wordEN}'")
    modifiedMessage = bytes(wordEN, 'utf-8')
    udp.sendto(modifiedMessage, clientAddress)

udp.close()
