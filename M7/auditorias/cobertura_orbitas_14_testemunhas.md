# Cobertura das órbitas de ordens com testemunhas racionais — M=7

Data: 2026-12-10  
Base combinatória: `M7/demonstracoes/simetria_reversao_ordens_globais.md`  
Fonte das testemunhas: `M7/auditorias/triagem_linear_ordens_inclinacoes_14_testemunhas.md`

## Objetivo

Aplicar a involução global (T) às 14 ordens de inclinação para as quais há testemunhas racionais registradas, sem repetir a triagem LP das 2.520 ordens.

## Regra de redução

Para uma ordem canônica (pi=(pi_1,ldots,pi_7)), com (operatorname{pos}_pi(1)<operatorname{pos}_pi(3)), define-se
(q=(8-pi_1,ldots,8-pi_7)). Se (q) não satisfaz a convenção canônica, reverte-se a lista. Assim,
(T(pi)=q) ou (q^{rev}), conforme a convenção, e (T^2=mathrm{id}).

O representante de cada órbita é (min(pi,T(pi))) na ordem lexicográfica.

## Resultado da aplicação às 14 testemunhas

As 14 ordens listadas na fonte distribuem-se em **8 órbitas distintas**: duas órbitas unitárias e seis órbitas de tamanho dois.

| Representante canônico | Outra ordem na órbita | Tamanho |
|---|---|---:|
| (1,2,3,4,5,6,7) | — | 1 |
| (1,6,5,4,3,2,7) | — | 1 |
| (1,7,2,3,4,5,6) | (7,1,6,5,4,3,2) | 2 |
| (1,7,6,5,4,3,2) | (7,1,2,3,4,5,6) | 2 |
| (2,1,7,6,5,4,3) | (6,7,1,2,3,4,5) | 2 |
| (2,7,1,6,5,4,3) | (6,1,7,2,3,4,5) | 2 |
| (4,5,6,1,7,2,3) | (5,6,1,7,2,3,4) | 2 |
| (4,5,6,7,1,2,3) | (5,6,7,1,2,3,4) | 2 |

Conferência da contagem: (2+6cdot2=14) ordens originais.

## Interpretação e limites

1. A redução é válida porque (T) representa as simetrias geométricas já demonstradas no documento de simetria global.
2. As 14 ordens têm testemunhas racionais registradas na fonte. A fonte declara verificação exata das 40 desigualdades de interioridade e dos 35 determinantes por testemunha.
3. A tabela acima é uma classificação por órbitas dessas testemunhas, não uma classificação de todas as ordens realizáveis.
4. Das 1.272 órbitas globais, 8 têm testemunha documentada por esta fonte; **1.264 órbitas permanecem sem testemunha ou certificado de impossibilidade identificado nesta etapa**.
5. A triagem anterior que não encontrou solução numérica para 2.506 ordens não é convertida aqui em prova de impossibilidade.
6. Não foram refeitos os 2.520 problemas LP nem recalculados os certificados anteriores.

## Verificação combinatória reproduzível

O cálculo da ação (T) sobre as 14 permutações é puramente combinatório. Para reproduzir:

```python
perms = [
    (1,2,3,4,5,6,7),
    (1,6,5,4,3,2,7),
    (1,7,2,3,4,5,6),
    (1,7,6,5,4,3,2),
    (2,1,7,6,5,4,3),
    (2,7,1,6,5,4,3),
    (4,5,6,1,7,2,3),
    (4,5,6,7,1,2,3),
    (5,6,1,7,2,3,4),
    (5,6,7,1,2,3,4),
    (6,1,7,2,3,4,5),
    (6,7,1,2,3,4,5),
    (7,1,2,3,4,5,6),
    (7,1,6,5,4,3,2),
]

def T(p):
    q = tuple(8-i for i in p)
    return q if q.index(1) < q.index(3) else q[::-1]

assert all(T(T(p)) == p for p in perms)
orbits = {min(p, T(p)) for p in perms}
assert len(orbits) == 8
```

## Próxima etapa

Gerar os 1.272 representantes canônicos por enumeração determinística e construir uma tabela de cobertura que associe cada representante às evidências existentes (testemunha racional, certificado dual exato, apenas triagem numérica ou sem evidência localizada). Antes de qualquer nova otimização, procurar nos arquivos e commits existentes certificados e resultados históricos para essas classes.
