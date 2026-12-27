import socket
from datetime import datetime

# Alvo autorizado (use apenas seu localhost ou máquinas do seu VirtualBox)
alvo = input("Digite o IP do alvo (ex: 127.0.0.1): ")

# Lista de portas comuns para verificação inicial
portas_comuns = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3306, 3389, 8080]

print("-" * 50)
print(f"Iniciando varredura no alvo: {alvo}")
print(f"Horário de início: {datetime.now().strftime('%H:%M:%S')}")
print("-" * 50)

try:
    for porta in portas_comuns:
        # Cria um socket TCP (IPv4)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)  # Tempo limite de meio segundo por porta

        # Tenta conectar (retorna 0 se a porta estiver aberta)
        resultado = s.connect_ex((alvo, porta))
        if resultado == 0:
            print(f"[+] Porta {porta} ABERTA")
        s.close()

except KeyboardInterrupt:
    print("\n[!] Varredura interrompida pelo usuário.")
except socket.gaierror:
    print("\n[!] Erro: Não foi possível resolver o endereço do host.")
except socket.error:
    print("\n[!] Erro: Não foi possível conectar ao servidor.")

print("-" * 50)
print("Varredura concluída.")
