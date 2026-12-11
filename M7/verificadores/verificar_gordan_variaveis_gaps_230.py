#!/usr/bin/env python3
"""Verificador independente do lote de 230 certificados Gordan (M=7).

Formato esperado do CSV:
  signature,bits,support_rows,mu_rational_json

mu_rational_json deve ser um array JSON de 50 strings racionais (ex.: "1/4", "0"),
na mesma ordem das 50 desigualdades reconstruídas neste módulo.
Este verificador NÃO gera certificados; apenas audita dados fornecidos.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "dados" / "certificados_gordan_variaveis_gaps_230.csv"
OLD_DATA = ROOT / "certificados_gordan_universais_gaps_72.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
D = sp.symbols("d1:7")
T = [sp.Integer(0)]
for gap in D:
    T.append(T[-1] + gap)


def rows_and_positive_scales(signature: str, bits: str):
    """Reconstrói A(d), B(d)=diag(q_i(d))A(d), com q_i estritamente positivos."""
    rows = []

    def xrow(i, j):
        den = T[i] - T[j]
        row = [sp.Integer(0)] * 7
        row[i], row[j] = 1 / den, -1 / den
        return row

    for i, bit in zip(range(1, 6), bits):
        lo, hi = ((i - 1, i + 1) if bit == "0" else (i + 1, i - 1))
        for j in range(7):
            if j in (i - 1, i, i + 1):
                continue
            for left, right in ((xrow(i, j), xrow(i, lo)),
                                (xrow(i, hi), xrow(i, j))):
                rows.append([sp.cancel(left[k] - right[k]) for k in range(7)])

    for code, sign in zip(KEYS, signature):
        i, j, k = (int(c) - 1 for c in str(code))
        row = [sp.Integer(0)] * 7
        row[i] = sign * (T[j] - T[k])
        row[j] = sign * (T[k] - T[i])
        row[k] = sign * (T[i] - T[j])
        rows.append(row)

    scaled, scales = [], []
    for row in rows:
        denoms = [sp.denom(x) for x in row if x != 0]
        q = sp.lcm(denoms) if denoms else sp.Integer(1)
        prow = [sp.expand(sp.cancel(q * x)) for x in row]
        if q.subs({gap: 1 for gap in D}) < 0:
            q, prow = -q, [-x for x in prow]
        qp = sp.Poly(sp.expand(q), *D)
        if qp.is_zero or not all(c >= 0 for c in qp.coeffs()):
            raise ValueError("escala de linha não é polinômio não nulo não-negativo")
        scaled.append(prow)
        scales.append(q)
    if len(scaled) != 50:
        raise AssertionError(f"esperadas 50 linhas, obtidas {len(scaled)}")
    return scaled, scales


def parse_record(row):
    sig, bits = row["signature"], row["bits"]
    if len(sig) != 10 or set(sig) - {"+", "-"}:
        raise ValueError(f"assinatura inválida: {sig!r}")
    if len(bits) != 5 or set(bits) - {"0", "1"}:
        raise ValueError(f"orientação inválida: {bits!r}")
    raw = json.loads(row["mu_rational_json"])
    if not isinstance(raw, list) or len(raw) != 50:
        raise ValueError(f"{sig}/{bits}: mu deve conter 50 entradas")
    mu = [sp.Rational(str(x)) for x in raw]
    if any(x < 0 for x in mu) or sum(mu) != 1:
        raise ValueError(f"{sig}/{bits}: mu não é não-negativo normalizado")
    support = [i + 1 for i, x in enumerate(mu) if x != 0]
    stated = [int(x) for x in row["support_rows"].split()]
    if support != stated:
        raise ValueError(f"{sig}/{bits}: suporte declarado não coincide com mu")
    return sig, bits, mu, support


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"signature", "bits", "support_rows", "mu_rational_json"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: colunas obrigatórias: {sorted(required)}")
        return [parse_record(r) for r in reader]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    args = parser.parse_args()
    if not args.data.exists():
        raise SystemExit(
            f"LOTE AUSENTE: {args.data}\n"
            "Nenhum certificado foi reconstruído. Recupere o CSV original."
        )

    records = read_csv(args.data)
    keys = [(sig, bits) for sig, bits, _, _ in records]
    if len(records) != 230 or len(set(keys)) != 230:
        raise AssertionError("o lote deve conter exatamente 230 chaves únicas")

    support_counts = Counter(len(support) for _, _, _, support in records)
    if support_counts != Counter({4: 213, 6: 17}):
        raise AssertionError(f"distribuição de suportes divergente: {support_counts}")

    for sig, bits, mu, support in records:
        signature = tuple(1 if c == "+" else -1 for c in sig)
        B, scales = rows_and_positive_scales(signature, bits)
        for j in range(7):
            value = sp.expand(sum(mu[i] * B[i][j] for i in range(50)))
            if value != 0:
                raise AssertionError(f"identidade falhou em {sig}/{bits}, coluna {j+1}")
        if not any(mu[i] > 0 and scales[i] != 0 for i in range(50)):
            raise AssertionError(f"vetor dual nulo em {sig}/{bits}")

    with OLD_DATA.open(newline="", encoding="utf-8") as f:
        old_rows = list(csv.DictReader(f))
    if len(old_rows) != 72:
        raise AssertionError("o CSV histórico deve conter exatamente 72 registros")
    old_keys = {(r["signature"], r["bits"]) for r in old_rows}
    new_keys = set(keys)
    missing_old = old_keys - new_keys
    additional = new_keys - old_keys

    print("certificados com identidade polinomial exata:", len(records))
    print("suportes:", dict(sorted(support_counts.items())))
    print("chaves do lote antigo de 72 contidas no novo:", len(old_keys & new_keys), "/ 72")
    print("chaves antigas ausentes:", len(missing_old))
    print("chaves adicionais:", len(additional))
    if missing_old:
        print("ATENÇÃO: inclusão dos 72 no lote de 230 NÃO confirmada.")
    else:
        print("INCLUSÃO CONFIRMADA: 158 chaves adicionais.")
    print("CONCLUSÃO: inviabilidade universal somente para os sistemas certificados.")


if __name__ == "__main__":
    main()
