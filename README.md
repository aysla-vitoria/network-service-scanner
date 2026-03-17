# 🛡️ Network Service Scanner V2

Um scanner de rede robusto desenvolvido em **Python** para fins de auditoria de segurança e estudo de redes. A ferramenta realiza a descoberta de hosts ativos (Ping Sweep) e identifica serviços rodando em portas específicas através de **Banner Grabbing** e **Multithreading**.

## 🚀 Funcionalidades

- **Ping Sweep:** Verifica se os hosts estão online na rede local.
- **Port Scanning:** Varredura rápida das portas mais comuns (21, 22, 80, 443, etc.).
- **Banner Grabbing:** Identifica versões de serviços (ex: Apache, Nginx, ZTE Server) para análise de vulnerabilidades.
- **Multithreading:** Execução paralela para garantir alta performance.
- **Suporte a CIDR:** Aceita IPs únicos ou ranges de rede inteiros (ex: `192.168.1.0/24`).

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Socket:** Para conexões TCP e coleta de banners.
- **Threading:** Para processamento paralelo.
- **Ipaddress:** Para manipulação inteligente de redes.
- **OS:** Para integração com comandos ICMP do Linux.

## 📋 Como Usar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/aysla-vitoria/scanner-python.git
   cd scanner-python
   sudo python3 scanner_v2.py <ALVO>


2. Exemplos de uso:
   
Escanear um host específico:
sudo python3 scanner_v2.py 192.168.1.1

Escanear uma rede inteira:
sudo python3 scanner_v2.py 192.168.1.0/24

## 📸 Demonstração

<img width="931" height="607" alt="scanner" src="https://github.com/user-attachments/assets/5fdfbc16-3ddf-4d12-9212-0d241eff035a" />

## ⚠️ Aviso Legal
Esta ferramenta foi desenvolvida estritamente para fins educacionais e testes de penetração autorizados. O uso deste software contra alvos sem permissão prévia é ilegal.

