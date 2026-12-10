#!/usr/bin/env python3
"""Reproduz implicações necessárias documentadas para os sinais externos M=7.

A rotina enumera apenas vetores de sinais compatíveis com as implicações
algébricas explicitamente codificadas. Não decide viabilidade semialgébrica.
"""
from itertools import product

ORDER = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
EXPECTED_CUMULATIVE = (640, 512, 384, 288, 240, 215, 185, 157, 137, 125, 97, 80, 69, 68, 63)


def implications(s):
    """Retorna quinze implicações necessárias válidas; a antiga comparação falsa via U4 foi substituída pela cadeia correta de raízes e limites."""
    return (
        not (s[136] > 0 and (s[135] < 0 or s[146] < 0)),
        not (s[146] < 0 and s[246] > 0),
        not (s[147] < 0 and s[247] > 0),
        not (s[157] < 0 and s[257] > 0),
        not (s[137] > 0 and s[147] < 0),
        not (s[135] > 0 and s[357] > 0 and s[157] < 0),
        not (s[135] < 0 and s[157] > 0 and s[357] < 0),
        not (s[147] < 0 and s[146] > 0),
        not (s[137] < 0 and s[136] > 0),
        not (s[137] > 0 and s[135] < 0 and (s[157] < 0 or s[357] < 0)),
        not (s[137] < 0 and s[135] > 0 and (s[157] > 0 or s[357] > 0)),
        not (s[247] < 0 and s[246] > 0),
        not (s[247] < 0 and s[257] > 0),
        not (s[147] < 0 and s[157] > 0),
        not (s[257] > 0 and s[357] < 0),
    )


def enumerate_signatures():
    rows = []
    for values in product((-1, 1), repeat=len(ORDER)):
        rows.append(dict(zip(ORDER, values)))
    return rows


def main():
    rows = enumerate_signatures()
    assert len(rows) == 1024
    cumulative = []
    for k in range(1, 16):
        count = sum(all(implications(s)[:k]) for s in rows)
        cumulative.append(count)
    assert tuple(cumulative) == EXPECTED_CUMULATIVE
    print("Ordem dos sinais:", ORDER)
    print("Assinaturas iniciais:", len(rows))
    print("Sobreviventes cumulativos:", tuple(cumulative))
    print("Após as quinze regras válidas:", cumulative[-1])
    print("Status: filtro necessário de sinais; não é teste de viabilidade.")

if __name__ == "__main__":
    main()
