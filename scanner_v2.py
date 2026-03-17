import os
import socket
import threading
import sys
import ipaddress
from datetime import datetime

# Cores
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
RESET = "\033[0m"

PORTAS_COMUNS = [21, 22, 80, 443, 8080, 3306]

def capturar_banner(s):
    try:
        s.send(b"HEAD / HTTP/1.1\r\nHost: localhost\r\n\r\n")
        banner = s.recv(1024).decode(errors='ignore').strip()
        if "Server:" in banner:
            for linha in banner.split('\n'):
                if "Server:" in linha: return linha.replace("Server:", "").strip()
        return banner.split('\n')[0][:50] if banner else "Serviço Ativo"
    except:
        return "Sem banner"

def scan_porta(ip, porta, resultados):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.5)
        if sock.connect_ex((ip, porta)) == 0:
            servico = capturar_banner(sock)
            resultados.append((porta, servico))
        sock.close()
    except:
        pass

def executar_scan(alvo):
    print(f"{AMARELO}--------------------------------------{RESET}")
    print(f"   {CIANO}SCANNER PROFISSIONAL V3{RESET}           ")
    print(f"   Alvo: {alvo} às {datetime.now().strftime('%H:%M:%S')}")
    print(f"{AMARELO}--------------------------------------{RESET}")

    # Converte o input em uma lista de IPs (suporta IP único ou Rede/CIDR)
    try:
        rede = ipaddress.ip_network(alvo, strict=False)
    except ValueError:
        print(f"{VERMELHO}[!] Erro: Endereço ou Rede Inválida.{RESET}")
        return

    for ip in rede.hosts(): # Itera sobre cada IP válido na rede
        ip_str = str(ip)
        print(f"Verificando {ip_str:15}...", end=" ", flush=True)
        
        if os.system(f"ping -c 1 -W 1 {ip_str} > /dev/null 2>&1") == 0:
            print(f"{VERDE}[ ONLINE ]{RESET}")
            
            res = []
            threads = []
            for p in PORTAS_COMUNS:
                t = threading.Thread(target=scan_porta, args=(ip_str, p, res))
                threads.append(t)
                t.start()
            
            for t in threads: t.join()
            
            if res:
                for porta, info in sorted(res):
                    print(f"   {VERDE}[+] Porta {porta:4} | {info}{RESET}")
            else:
                print(f"   {AMARELO}[!] Nenhuma porta aberta.{RESET}")
        else:
            print(f"{VERMELHO}[ OFFLINE ]{RESET}")

if __name__ == "__main__":
    try:
        if len(sys.argv) < 2:
            print(f"{AMARELO}Uso: sudo python3 scanner_v3.py <IP ou REDE/CIDR>{RESET}")
        else:
            executar_scan(sys.argv[1])
    except KeyboardInterrupt:
        print(f"\n{VERMELHO}[!] Scan interrompido pelo usuário.{RESET}")
        sys.exit()
