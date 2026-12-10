#!/usr/bin/env python3
"""Auditoria finita do lema de alternância; não substitui a prova no Markdown."""
import argparse

def rank_of_vertex(i: int, M: int) -> int:
    E = M // 2 + 1
    return i // 2 if i % 2 == 0 else E + i // 2

def verify(M: int) -> None:
    r = [rank_of_vertex(i, M) for i in range(M + 1)]
    for i in range(M):
        for j in range(i + 2, M):
            a, b = sorted((r[i], r[i + 1]))
            c, d = sorted((r[j], r[j + 1]))
            if not (a < c < b < d or c < a < d < b):
                raise AssertionError(
                    f"M={M}, arestas {i+1},{j+1}: "
                    f"intervalos {(a,b)} e {(c,d)} não alternam"
                )

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-M", type=int, default=500)
    args = ap.parse_args()
    if args.max_M < 3:
        raise SystemExit("--max-M deve ser >= 3")
    for M in range(3, args.max_M + 1):
        verify(M)
    print(f"LEMA DE ALTERNÂNCIA: verificação finita aprovada para M=3..{args.max_M}")
    print("A prova para todo M está em demonstracao_geral_existencia_M_todo.md")

if __name__ == "__main__":
    main()
