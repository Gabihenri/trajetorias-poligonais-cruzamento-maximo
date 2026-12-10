# M=7 — auditoria da seção simétrica de direções fixas

Este diretório registra uma auditoria exata de uma seção específica do espaço de configurações, não uma classificação global de todas as inclinações admissíveis.

## Convenção

- Direções fixas: theta_i=(i-1)pi/8.
- Normalização: c1=c3=0.
- Variáveis: (c2,c4,c5,c6,c7).
- O JSON contém 63 testemunhas racionais e 961 certificados de Gordan.
- As 1.024 assinaturas correspondem a esta seção simétrica.

## Reprodução

Dependência: Python e SymPy.

```bash
python verificar_M7.py
```

Saída registrada em 10/12/2026:

```text
AUDITORIA EXATA APROVADA
63 testemunhas racionais verificadas
961 certificados de Gordan verificados
1024 assinaturas classificadas sem lacunas
```

## Integridade do pacote original

ZIP recuperado: 8.372 bytes  
SHA-256: `311a11f64c3ea7c708565c66ece8b820badca8f44a9d77266df544e8eb38783d`

Arquivos internos:
- `certificados_M7.json` — 232.449 bytes; SHA-256 `39ea55cabe3c3fb3ccb5307c9f531d9da0377f292febff7b4bcad7ccda9b2ef4`.
- `verificar_M7.py` — 2.096 bytes; SHA-256 `8a4cf8e3486d16c4884248972c7c2d0409b72ddea2826344b030ec7e9e455f86`.
- `LEIA-ME.txt` — 652 bytes; SHA-256 `652ff04ac1a04dc4605f337a85392f311a9cf73f7a2bad201a858ca883cdd7f8`.

## Não confundir

Este pacote não é o lote separado de 230 certificados de gaps variáveis. A recuperação e a verificação independente desse lote permanecem pendentes. Também não prova, isoladamente, a classificação global de M=7.
