#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerador_senhas.py
Script simples para gerar senhas aleatórias e passphrases.

Uso:
  python3 gerador_senhas.py -n 10 -l 16        # gera 10 senhas de 16 chars com símbolos
  python3 gerador_senhas.py --passphrase 4    # gera 1 passphrase com 4 palavras
  python3 gerador_senhas.py -n 5 --no-symbols # gera 5 senhas sem símbolos
  python3 gerador_senhas.py -n 50 -o saida.txt # salva 50 senhas em saida.txt

O script usa o módulo `secrets` para geração cripto-safe.
"""

import secrets
import string
import argparse
import sys
from datetime import datetime

# Pequena lista de palavras para passphrases (personalize conforme desejar)
WORDLIST = [
    "lua", "sol", "mar", "vento", "flor", "casa", "rio", "montanha",
    "carro", "chave", "estrela", "noite", "dia", "tempo", "amigo",
    "livro", "codigo", "teclado", "musica", "cafe", "doce", "azul",
    "verde", "vermelho", "sorriso", "janela", "porta", "coracao"
]

SYMBOLS = "!@#$%&*()-_=+[]{}?<>:;.,"


def gerar_senha(tamanho=12, usar_simbolos=True):
    chars = string.ascii_letters + string.digits
    if usar_simbolos:
        chars += SYMBOLS
    # Garante ao menos um de cada tipo básico: minúscula, maiúscula, dígito
    while True:
        pwd = ''.join(secrets.choice(chars) for _ in range(tamanho))
        if (any(c.islower() for c in pwd)
                and any(c.isupper() for c in pwd)
                and any(c.isdigit() for c in pwd)):
            return pwd


def gerar_passphrase(num_words=4, separator='-'):
    words = [secrets.choice(WORDLIST) for _ in range(num_words)]
    # Opcional: misturar maiúsculas em uma palavra aleatória
    i = secrets.randbelow(len(words))
    words[i] = words[i].capitalize()
    return separator.join(words)


def main():
    parser = argparse.ArgumentParser(description='Gerador de senhas e passphrases')
    parser.add_argument('-n', '--numero', type=int, default=10,
                        help='quantidade de senhas/passphrases a gerar')
    parser.add_argument('-l', '--tamanho', type=int, default=12,
                        help='tamanho de cada senha (apenas para senhas)')
    parser.add_argument('--no-symbols', action='store_true', dest='no_symbols',
                        help='não usar símbolos nas senhas')
    parser.add_argument('--passphrase', type=int, nargs='?', const=1,
                        help='gera passphrases (opcional: número de palavras por passphrase, padrão 1 se usado sozinho)')
    parser.add_argument('-o', '--output', type=str, default=None,
                        help='arquivo para salvar as senhas (padrão: stdout)')
    args = parser.parse_args()

    out_lines = []

    if args.passphrase is not None:
        # Quando --passphrase é usado, interpretamos --numero como quantas passphrases gerar
        words_per = args.passphrase if args.passphrase > 0 else 4
        for _ in range(args.numero):
            out_lines.append(gerar_passphrase(words_per))
    else:
        for _ in range(args.numero):
            out_lines.append(gerar_senha(args.tamanho, not args.no_symbols))

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write('# Gerado em: ' + datetime.utcnow().isoformat() + 'Z\n')
            for l in out_lines:
                f.write(l + '\n')
        print(f'Geradas {len(out_lines)} entradas e salvas em: {args.output}')
    else:
        for l in out_lines:
            print(l)


if __name__ == '__main__':
    main()
