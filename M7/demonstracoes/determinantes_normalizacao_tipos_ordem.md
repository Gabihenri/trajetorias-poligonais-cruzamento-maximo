# M=7 — Demonstração algébrica dos determinantes na normalização por tipos de ordem

## 1. Objetivo e escopo

Este documento preserva a derivação algébrica dos 35 determinantes orientados na normalização de sete pontos e a análise dos 15 determinantes relevantes para a variável vertical final (c): nove termos das cinco cadeias e seis determinantes externos.

**Escopo:** identidades algébricas e conversão das desigualdades lineares em limites para (c).

**Fora do escopo desta prova:** existência de parâmetros (p,q,r,s,v,h,a,b) para cada assinatura; classificação exaustiva das assinaturas; condições de interioridade dos cruzamentos nos segmentos finitos; classificação global de componentes geométricas.

## 2. Normalização e hipóteses

Considere
[
Q_1=(0,0),quad Q_2=(p,1),quad Q_3=(1,0),quad
Q_4=(q,h),quad Q_5=(r,a),quad Q_6=(s,b),quad Q_7=(v,c),
]
com
[
0<p<1<q<r<s<v.
]
Para (Q_i=(t_i,z_i)), defina
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
]
Esta é a área orientada dupla associada aos vetores (Q_j-Q_i) e (Q_k-Q_i); em particular, (E_{ijk}=0) se, e somente se, os três pontos são colineares.

## 3. Cálculo dos determinantes

A substituição direta das coordenadas na definição produz as 35 expressões documentadas em [35_determinantes_normalizacao.md](../determinantes/35_determinantes_normalizacao.md). A lista é conferida por um verificador que reconstrói cada determinante a partir das coordenadas, em [verificar_determinantes.py](../verificadores/verificar_determinantes.py), e por um teste de regressão em [test_determinantes.py](../testes/test_determinantes.py).

Uma correção que deve permanecer explícita é
[
E_{234}=hp-h-q+1,
qquad -E_{234}=q-1+(1-p)h.
]
Logo, a expressão anterior (-p?\) não deve ser usada; a fórmula correta decorre diretamente da definição acima.

## 4. As cinco cadeias

As cinco cadeias orientadas são
[
egin{aligned}
C_1:& E_{123},-E_{134},E_{145},-E_{156},E_{167};\
C_2:& E_{124},-E_{234},E_{245},-E_{256},E_{267};\
C_3:& E_{125},-E_{235},E_{345},-E_{356},E_{367};\
C_4:& E_{126},-E_{236},E_{346},-E_{456},E_{467};\
C_5:& E_{127},-E_{237},E_{347},-E_{457},E_{567}.
end{aligned}
]
No ramo em que (E_{123}=1>0), a condição de cadeia exige que os 25 termos escritos acima sejam positivos.

Dezesseis desses termos não dependem de (c). Os nove dependentes de (c), já com o sinal orientado da cadeia, são:
[
egin{array}{ll}
E_{167}=bv-sc,&-E_{256}=(p-s)c-bp+bv+s-v,\
E_{367}=(1-s)c+b(v-1),&
E_{467}=(q-s)c+b(v-q)+h(s-v),\
E_{127}=v-pc,&-E_{237}=(1-p)c+v-1,\
E_{347}=(1-q)c+h(v-1),&
-E_{457}=(r-q)c+a(q-v)+h(v-r),\
E_{567}=(r-s)c+a(s-v)+b(v-r).
end{array}
]
Como (0<p<1<q<r<s<v), os coeficientes de (c) têm sinais determinados. Isolando (c), obtemos dois limites inferiores:
[
c>-rac{v-1}{1-p},qquad
c>rac{a(v-q)+h(r-v)}{r-q},
]
e sete limites superiores:
[
egin{aligned}
c&<rac{bv}{s},&
c&<rac{b(v-p)+s-v}{s-p},&
c&<rac{b(v-1)}{s-1},\
c&<rac{b(v-q)+h(s-v)}{s-q},&
c&<rac vp,&
c&<rac{h(v-1)}{q-1},\
c&<&rac{a(s-v)+b(v-r)}{s-r}.
end{aligned}
]
A última desigualdade deve ser lida como (c<(a(s-v)+b(v-r))/(s-r)). Assim, as cadeias, isoladamente, impõem dois limites inferiores e sete superiores.

## 5. Os dez determinantes externos

Os determinantes não incluídos nas cadeias são
[
E_{135},E_{136},E_{137},E_{146},E_{147},E_{157},
E_{246},E_{247},E_{257},E_{357}.
]
Suas expressões são:
[
egin{aligned}
E_{135}&=-a,&E_{136}&=-b,&E_{137}&=-c,\
E_{146}&=sh-qb,&E_{147}&=vh-qc,&E_{157}&=av-cr,\
E_{246}&=(s-p)(h-1)-(q-p)(b-1),\
E_{247}&=(v-p)(h-1)-(q-p)(c-1),\
E_{257}&=(v-p)(a-1)-(r-p)(c-1),\
E_{357}&=(v-1)a-(r-1)c.
end{aligned}
]
Quatro não dependem de (c); seis dependem. As raízes dos seis termos dependentes são, respectivamente,
[
egin{aligned}
E_{137}=0&iff c=0,\
E_{147}=0&iff c=vh/q,\
E_{157}=0&iff c=av/r,\
E_{247}=0&iff c=1+(v-p)(h-1)/(q-p),\
E_{257}=0&iff c=1+(v-p)(a-1)/(r-p),\
E_{357}=0&iff c=(v-1)a/(r-1).
end{aligned}
]
Os coeficientes de (c) são, na mesma ordem,
[
-1, -q, -r, -(q-p), -(r-p), -(r-1),
]
todos estritamente negativos pela hipótese de ordem. Portanto, para cada um dos seis determinantes, sinal positivo equivale a (c) menor que a raiz; sinal negativo equivale a (c) maior que a raiz. O sinal nulo é excluído.

## 6. Critério de intervalo para c

Fixados os parâmetros (p,q,r,s,v,h,a,b) e uma assinatura desejada para os dez determinantes externos, cada desigualdade dependente de (c) é um limite estrito inferior ou superior. Reunindo:
- dois limites inferiores e sete superiores das cadeias;
- os seis limites adicionais dos determinantes externos, com o lado escolhido pela assinatura;

a existência de (c) que satisfaça todas essas desigualdades é equivalente a
[
max(	ext{limites inferiores})<
min(	ext{limites superiores}),
]
além das quatro condições de sinal dos determinantes externos independentes de (c).

A equivalência é exata para o subproblema unidimensional em (c), com os demais parâmetros fixos. Não resolve, por si só, a existência dos demais parâmetros nem as condições de interioridade geométrica.

## 7. Verificação e estado

Arquivos associados:
- [35 determinantes](../determinantes/35_determinantes_normalizacao.md)
- [limites das cadeias](../determinantes/limites_c_cadeias.md)
- [dez determinantes externos](../determinantes/10_determinantes_externos.md)
- [verificador das cadeias](../verificadores/derivar_limites_c_cadeias.py)
- [verificador dos externos](../verificadores/derivar_limites_determinantes_externos.py)
- [teste de regressão](../testes/test_determinantes.py)

**Estado:** expressões e raízes derivadas/conferidas simbolicamente na sessão; scripts armazenados no GitHub. A execução independente dos dois verificadores e do teste pytest ainda precisa ser registrada. A prova geométrica completa de admissibilidade e a classificação das assinaturas permanecem pendentes.
