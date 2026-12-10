# Duas novas testemunhas racionais para M=7

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Resultado

Uma busca linear com inclinações fixadas em
[
(t_1,ldots,t_7)=(0,1,2,3,4,5,6)
]
localizou dois padrões externos que não constavam das 63 testemunhas anteriores. Os candidatos numéricos foram convertidos em coordenadas racionais e depois verificados exatamente.

As duas testemunhas usam a orientação interna
[
(0,1,0,1,0),
]
na convenção já definida no verificador `verificar_32_orientacoes_ordem_crescente.py).

### Testemunha A

Assinatura externa, na ordem
((135,136,137,146,147,157,246,247,257,357)):
[
oxed{-----+--++}
]

Coordenadas duais:
[
egin{aligned}
t&=(0,1,2,3,4,5,6),\
z&=left(0,-rac{17}{6},-rac56,-rac{11}{4},
rac16,-rac{19}{12},0ight).
end{aligned}
]

Sua imagem pela simetria global é `+++-------`.

### Testemunha B

Assinatura externa:
[
oxed{-+++++++++}
]

Coordenadas duais:
[
egin{aligned}
t&=(0,1,2,3,4,5,6),\
z&=left(0,-rac{39}{16},-rac58,-rac{199}{48},
0,-rac{131}{16},-rac{69}{8}ight).
end{aligned}
]

Sua imagem pela simetria global é `+++++++++-`.

## Verificação exata

O verificador `M7/verificadores/verificar_duas_novas_testemunhas.py` reconstrói, com `fractions.Fraction`:

1. as 40 desigualdades estritas de interioridade dos cruzamentos nos cinco segmentos internos;
2. os 35 determinantes (E_{ijk}), exigindo que todos sejam não nulos;
3. os dez sinais externos, comparando-os com as assinaturas declaradas.

Para ambas as testemunhas, a margem mínima das 40 desigualdades de interioridade é exatamente
[
oxed{1}.
]
Os 35 determinantes são não nulos e os dez sinais externos coincidem com a assinatura indicada. Não há arredondamento no verificador.

Pela dualidade ponto-reta e pelo critério de interioridade já documentado, cada testemunha produz uma trajetória admissível com sete segmentos e todos os 15 pares não consecutivos cruzando propriamente.

## Impacto na cobertura combinatória

As duas assinaturas pertencem a duas órbitas distintas da involução global. Assim, a cobertura documentada passa de:
- 63 para **65 assinaturas externas distintas**;
- 36 para **38 órbitas com testemunha**;
- 67 para **65 órbitas do fecho simétrico de F138 ainda sem testemunha no conjunto documentado**.

O universo de 103 órbitas do fecho simétrico permanece o mesmo. As duas novas órbitas são cobertas por testemunhas exatas; nenhuma outra órbita foi classificada nesta etapa.

## Método e limites

A descoberta usou um problema de viabilidade linear numérico com (t_i=i-1), para as duas orientações internas já provadas viáveis. O solucionador numérico foi usado somente para localizar pontos. As coordenadas racionais acima foram então verificadas independentemente por aritmética exata.

Esta busca não é exaustiva sobre as 65 órbitas restantes, não fornece certificados de inviabilidade para as que não foram encontradas e não repete a triagem global das 2520 ordens. O resultado prova existência para as duas assinaturas exibidas, e nada além disso.

## Reprodução

Execute:
```bash
python M7/verificadores/verificar_duas_novas_testemunhas.py
```

O script não depende de SciPy nem de otimização; apenas da biblioteca padrão do Python.
