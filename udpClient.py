import socket

HOST = '127.0.0.1'  # Endereco IP do Servidor
PORT = 5300            # Porta que o Servidor esta

udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

destination = (HOST, PORT)

msg = bytes(input('Digite uma mensagem (Enter para sair): '), 'utf-8')

while msg != b'': # interrompe com Enter
    udp.sendto(msg, destination)
    message, serverAddress = udp.recvfrom(2048)
    translation = message.decode('utf-8')
    print(f"Tradução: {translation}")
    msg = bytes(input('Digite uma mensagem (Enter para sair): '), 'utf-8')


udp.close()
