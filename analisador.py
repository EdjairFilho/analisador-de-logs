"""Analisador de logs - versão 1

Lê um log de autenticação do SSH (formato do auth.log) e conta
quantas vezes cada endereço IP falhou ao tentar fazer login.

Uso:
    python analisador.py logs/auth_exemplo.log
"""
import re
import sys
from collections import Counter

# Exemplo de linha de falha:
# Nov 27 10:15:01 servidor sshd[1234]: Failed password for root from 203.0.113.45 port 51234 ssh2
# Exemplo com usuário inexistente:
# Nov 27 10:15:03 servidor sshd[1235]: Failed password for invalid user admin from 203.0.113.45 port 51235 ssh2
PADRAO_FALHA = re.compile(
    r"Failed password for (?:invalid user )?(?P<usuario>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)


def ler_falhas(caminho):
    """Lê o arquivo e devolve uma lista com (usuario, ip) de cada falha de login."""
    falhas = []
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            resultado = PADRAO_FALHA.search(linha)
            if resultado:
                falhas.append((resultado.group("usuario"), resultado.group("ip")))
    return falhas


def contar_por_ip(falhas):
    """Conta quantas falhas cada IP teve."""
    return Counter(ip for _, ip in falhas)


def main():
    if len(sys.argv) != 2:
        print("Uso: python analisador.py <arquivo_de_log>")
        sys.exit(1)

    caminho = sys.argv[1]
    try:
        falhas = ler_falhas(caminho)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {caminho}")
        sys.exit(1)

    contagem = contar_por_ip(falhas)

    print(f"Total de falhas de login: {len(falhas)}")
    print("Falhas por IP (do maior para o menor):")
    for ip, total in contagem.most_common():
        print(f"  {ip:<16} {total}")


if __name__ == "__main__":
    main()
