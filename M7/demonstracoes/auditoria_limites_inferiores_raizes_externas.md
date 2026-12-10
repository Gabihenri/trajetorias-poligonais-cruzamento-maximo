# Auditoria dos limites inferiores contra raízes externas — M=7

## Escopo

Normalização: (0<p<1<q<r<s<v), com (h>0), e limites inferiores das cinco cadeias:
[
L_1=-\frac{v-1}{1-p},\qquad
L_2=\frac{a(v-q)+h(r-v)}{r-q}.
]
Raízes dos seis determinantes externos em (c):
[
T_{137}=0,\quad T_{147}=\frac{hv}{q},\quad
T_{157}=\frac{av}{r},
]
[
T_{247}=1+\frac{(v-p)(h-1)}{q-p},\quad
T_{257}=1+\frac{(v-p)(a-1)}{r-p},\quad
T_{357}=\frac{(v-1)a}{r-1}.
]
Os coeficientes de (c) nos seis determinantes são negativos sob a ordem; portanto (E_{ijk}>0) equivale a (c<T_{ijk}).

## Diferenças fatoradas

A álgebra simbólica dá:

[
L_1-T_{137}=\frac{v-1}{p-1}<0.
]
[
L_1-T_{147}= -\frac{hpv-hv-qv+q}{q(p-1)}.
]
[
L_1-T_{157}= -\frac{apv-av-rv+r}{r(p-1)}.
]
[
L_1-T_{247}= -\frac{(p-v)(hp-h-q+1)}{(p-1)(p-q)}.
]
[
L_1-T_{257}= -\frac{(p-v)(ap-a-r+1)}{(p-1)(p-r)}.
]
[
L_1-T_{357}= -\frac{(v-1)(ap-a-r+1)}{(p-1)(r-1)}.
]

[
L_2-T_{137}=\frac{aq-av-hr+hv}{q-r}.
]
[
L_2-T_{147}=\frac{(q-v)(aq-hr)}{q(q-r)}.
]
[
L_2-T_{157}=\frac{(r-v)(aq-hr)}{r(q-r)}.
]
[
L_2-T_{247}=\frac{(q-v)(ap-aq-hp+hr+q-r)}{(p-q)(q-r)}.
]
[
L_2-T_{257}=\frac{(r-v)(ap-aq-hp+hr+q-r)}{(p-r)(q-r)}.
]
[
L_2-T_{357}=\frac{(r-v)(aq-a-hr+h)}{(q-r)(r-1)}.
]

## Conclusões rigorosas desta rodada

1. Como (v>1) e (p<1), (L_1<0=T_{137}). Esta comparação é automática, mas não cria uma implicação nova: o limite inferior (c>L_1) apenas fica abaixo da raiz zero.
2. Como (h>0), (T_{147}=hv/q>0); logo também (L_1<T_{147}), sem produzir sinal obrigatório para (E_{147}).
3. As demais diferenças envolvem combinações de (a,b,h,p,q,r,v). Sem demonstrar que as condições das cadeias e dos determinantes impõem sinal fixo a essas combinações, não é válido inferir uma nova implicação.
4. Em particular, as expressões (aq-hr), (ap-aq-hp+hr+q-r) e (aq-a-hr+h) aparecem como fatores/termos decisivos nas comparações de (L_2). Esta rodada identifica alvos algébricos para a próxima auditoria, mas não prova que possam assumir ambos os sinais em configurações admissíveis.
5. Nenhuma redução do teto combinatório de 138 assinaturas é reivindicada. A análise trata de assinaturas de sinais, não de componentes conexas nem de configurações geometricamente realizáveis.

## Verificação

As doze diferenças foram fatoradas simbolicamente em SymPy, expandindo (L_i-T_{jk}) e verificando que a diferença entre a expressão original e a forma fatorada é identicamente zero. A ordem dos parâmetros foi usada apenas nas conclusões explicitamente indicadas acima. Não houve nesta etapa busca certificada de contraexemplos admissíveis nem prova de satisfatibilidade das desigualdades condicionais.

Próximo passo: testar os sinais dos três polinômios destacados sob o sistema semialgébrico completo, usando testemunhas racionais admissíveis e, quando possível, certificados de inviabilidade.