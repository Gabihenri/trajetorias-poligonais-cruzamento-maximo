# Registro de testes — M=7 — 2026-12-09

## Testes algébricos realizados

1. Reconstrução simbólica dos determinantes orientados a partir de
   \(E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i)\).
2. Enumeração das combinações de três índices entre sete pontos: 35 triplas.
3. Conferência das expressões das cinco cadeias orientadas: 25 termos.
4. Identificação dos dez determinantes que não pertencem às cadeias.
5. Conferência específica da correção de \(E_{234}\).

## Resultado observado na execução SymPy registrada

- 35 determinantes calculados.
- 25 expressões de cadeia coincidentes com a expansão direta.
- 10 índices restantes coincidentes com a lista esperada.
- Fórmula corrigida: \(E_{234}=hp-h-q+1\), portanto
  \(-E_{234}=q-1+(1-p)h\).

## Reprodutibilidade

Foi adicionado um teste de regressão independente em
[`test_determinantes.py`](test_determinantes.py), com as 35 expressões
esperadas escritas explicitamente e comparadas simbolicamente com a
definição geométrica. Executar com:

```bash
python -m pytest -q M7/testes/test_determinantes.py
```

O script de auditoria que imprime as expressões está em
[`../verificadores/verificar_determinantes.py`](../verificadores/verificar_determinantes.py).

## Limite da conclusão

Estes testes validam a álgebra dos determinantes na normalização declarada.
Não validam, por si só, a admissibilidade geométrica, a resolução das
desigualdades em \(c\), a enumeração de sinais ou a classificação global
das componentes conexas. Essas etapas permanecem pendentes.
