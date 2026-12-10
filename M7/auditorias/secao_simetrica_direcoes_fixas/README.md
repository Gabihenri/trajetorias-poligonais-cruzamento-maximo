# M=7 — auditoria da seção simétrica de direções fixas

Este diretório registra uma auditoria exata de uma seção específica do espaço de configurações, não uma classificação global de todas as inclinações admissíveis.

## Convenção

- Direções fixas: theta_i=(i-1)pi/8.
- Normalização: c1=c3=0.
- Variáveis: (c2,c4,c5,c6,c7).
- O pacote recuperado contém 63 testemunhas racionais e 961 certificados de Gordan.
- As 1.024 assinaturas correspondem somente a esta seção simétrica.

## Estado dos artefatos no Git

- `verificar_M7.py`: versionado neste diretório.
- `certificados_M7.json`: recuperado e auditado; cópia persistente na Biblioteca em `/Pesquisa_Trajetorias_Poligonais/M7/secao_simetrica_direcoes_fixas/certificados_M7.json` e também dentro do ZIP arquivado na mesma pasta. Ainda não incorporado ao Git. O verificador não pode ser executado em um clone limpo até que esse arquivo seja versionado no mesmo diretório.
- ZIP original: recuperado localmente, 8.372 bytes, SHA-256 `311a11f64c3ea7c708565c66ece8b820badca8f44a9d77266df544e8eb38783d`.

Hashes do pacote recuperado:
- JSON: `39ea55cabe3c3fb3ccb5307c9f531d9da0377f292febff7b4bcad7ccda9b2ef4`.
- Verificador: `8a4cf8e3486d16c4884248972c7c2d0409b72ddea2826344b030ec7e9e455f86`.
- LEIA-ME: `652ff04ac1a04dc4605f337a85392f311a9cf73f7a2bad201a858ca883cdd7f8`.

## Verificação já executada

O ZIP passou no teste de integridade (`ZipFile.testzip()` retornou `None`) e contém exatamente os três arquivos listados acima. O verificador original foi executado no diretório do pacote, com o JSON original ao lado, em 10/12/2026 e retornou:

```text
AUDITORIA EXATA APROVADA
63 testemunhas racionais verificadas
961 certificados de Gordan verificados
1024 assinaturas classificadas sem lacunas
```

Após versionar `certificados_M7.json`, reproduzir com Python e SymPy:

```bash
python verificar_M7.py
```

## Não confundir

Este pacote não é o lote separado de 230 certificados de gaps variáveis. A recuperação e a verificação independente desse lote permanecem pendentes. Também não prova, isoladamente, a classificação global de M=7.
