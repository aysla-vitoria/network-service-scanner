import os # Importando a biblioteca os para usar o comando ping
from datetime import datetime # Importando a biblioteca datetime para mostrar a data e hora do scan 

VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
RESET = "\033[0m"



print(f"{AMARELO}--------------------------------------{RESET}")
print("     SCANNER DE REDE REAL (PING)      ")
print(f"{AMARELO}--------------------------------------{RESET}")

with open("relatorio_scan.txt", "w") as arquivo:
    arquivo.write(f"Relatório de Scan - {datetime.now()}\n")
    arquivo.write("-" * 40 + "\n")
    for i in range(1, 6):
        ip = f"192.168.1.{i}"
        print(f"Verificando o host: {ip:15}...", end=" ", flush=True)
            
        # Executando o comando ping para verificar se o host está ativo (No Linux)
        resposta = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
   
        if resposta == 0:
            print(f"{VERDE}[ ONLINE ]{RESET}")
        else:
            print(f"{VERMELHO}[ OFFLINE ]{RESET}")

print(f"{AMARELO}--------------------------------------{RESET}")
print("\n[!] Scan concluído. Verifique o arquivo 'relatorio_scan.txt'.")        
