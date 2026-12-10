# M=7 — demonstração algébrica na normalização por tipos de ordem

## 1. Objetivo e escopo

Este documento reúne a derivação algébrica dos 35 determinantes orientados e a conversão das 15 desigualdades que dependem da variável final \(c\) em limites estritos.

**Não está provado aqui:** que todos os oito parâmetros restantes possam ser escolhidos para cada assinatura; a classificação exaustiva das assinaturas; a interioridade dos cruzamentos nos segmentos finitos; ou a classificação global das componentes geométricas.

## 2. Normalização

Considere
\[
\begin{aligned}
Q_1&=(0,0),& Q_2&=(p,1),& Q_3&=(1,0),\\
Q_4&=(q,h),& Q_5&=(r,a),& Q_6&=(s,b),& Q_7&=(v,c),
\end{aligned}
\]
sob a hipótese
\[
0<p<1<q<r<s<v.
\]
Para \(Q_i=(t_i,z_i)\), defina
\[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
\]
É o determinante orientado dos vetores \(Q_j-Q_i\) e \(Q_k-Q_i\). Logo, \(E_{ijk}=0\) se e somente se \(Q_i,Q_j,Q_k\) são colineares.

## 3. Reconstrução dos determinantes

A substituição das coordenadas na definição produz as 35 expressões registradas em [35_determinantes_normalizacao.md](../determinantes/35_determinantes_normalizacao.md), verificadas por expansão simbólica no script [verificar_determinantes.py](../verificadores/verificar_determinantes.py) e no teste [test_determinantes.py](../testes/test_determinantes.py).

Uma correção importante é
\[
E_{234}=hp-h-q+1,
\qquad -E_{234}=q-1+(1-p)h.
\]
Essa expressão decorre diretamente da definição; a fórmula corrigida deve ser usada em todas as verificações.

## 4. As cinco cadeias orientadas

As cadeias são
\[
\begin{aligned}
C_1:&\ E_{123},-E_{134},E_{145},-E_{156},E_{167};\\
C_2:&\ E_{124},-E_{234},E_{245},-E_{256},E_{267};\\
C_3:&\ E_{125},-E_{235},E_{345},-E_{356},E_{367};\\
C_4:&\ E_{126},-E_{236},E_{346},-E_{456},E_{467};\\
C_5:&\ E_{127},-E_{237},E_{347},-E_{457},E_{567}.
\end{aligned}
\]
No ramo \(E_{123}=1>0\), os 25 termos orientados acima devem ser estritamente positivos.

Dezesseis são independentes de \(c\). Os nove dependentes são
\[
\begin{array}{ll}
E_{167}=bv-sc,&-E_{256}=(p-s)c-bp+bv+s-v,\\
E_{367}=(1-s)c+b(v-1),&
E_{467}=(q-s)c+b(v-q)+h(s-v),\\
E_{127}=v-pc,&-E_{237}=(1-p)c+v-1,\\
E_{347}=(1-q)c+h(v-1),&
-E_{457}=(r-q)c+a(q-v)+h(v-r),\\
E_{567}=(r-s)c+a(s-v)+b(v-r).
\end{array}
\]

### 4.1 Isolamento de c

Os coeficientes de \(c\), na ordem da tabela, são
\[
-s,\quad p-s,\quad 1-s,\quad q-s,\quad -p,\quad
1-p,\quad 1-q,\quad r-q,\quad r-s.
\]
Pela hipótese de ordem, os coeficientes são negativos, exceto \(1-p>0\) e \(r-q>0\). Ao dividir uma desigualdade por coeficiente negativo, o sentido se inverte. Resultam exatamente dois limites inferiores:
\[
c>-\frac{v-1}{1-p},
\qquad
c>\frac{a(v-q)+h(r-v)}{r-q},
\]
e sete limites superiores:
\[
\begin{aligned}
c&<\frac{bv}{s},&
c&<\frac{b(v-p)+s-v}{s-p},&
c&<\frac{b(v-1)}{s-1},\\
c&<\frac{b(v-q)+h(s-v)}{s-q},&
c&<\frac vp,&
c&<\frac{h(v-1)}{q-1},\\
c&<\frac{a(s-v)+b(v-r)}{s-r}.
\end{aligned}
\]
Todos os denominadores são positivos: \(1-p>0\), \(r-q>0\), \(s>0\), \(s-p>0\), \(s-1>0\), \(s-q>0\), \(p>0\), \(q-1>0\) e \(s-r>0\).

## 5. Os dez determinantes externos

Os dez índices que não pertencem às cadeias são
\[
135,136,137,146,147,157,246,247,257,357.
\]
As expressões são
\[
\begin{aligned}
E_{135}&=-a,&E_{136}&=-b,&E_{137}&=-c,\\
E_{146}&=sh-qb,&E_{147}&=vh-qc,&E_{157}&=av-cr,\\
E_{246}&=(s-p)(h-1)-(q-p)(b-1),\\
E_{247}&=(v-p)(h-1)-(q-p)(c-1),\\
E_{257}&=(v-p)(a-1)-(r-p)(c-1),\\
E_{357}&=(v-1)a-(r-1)c.
\end{aligned}
\]
Quatro são independentes de \(c\), e seis dependem de \(c\). As seis raízes são
\[
\begin{aligned}
E_{137}=0&\iff c=0,\\
E_{147}=0&\iff c=\frac{vh}{q},\\
E_{157}=0&\iff c=\frac{av}{r},\\
E_{247}=0&\iff c=1+\frac{(v-p)(h-1)}{q-p},\\
E_{257}=0&\iff c=1+\frac{(v-p)(a-1)}{r-p},\\
E_{357}=0&\iff c=\frac{(v-1)a}{r-1}.
\end{aligned}
\]
Os coeficientes de \(c\) correspondentes são
\[
-1,\quad -q,\quad -r,\quad -(q-p),\quad -(r-p),\quad -(r-1),
\]
todos estritamente negativos. Portanto, para cada um dos seis determinantes, sinal positivo equivale a \(c\) menor que a raiz, e sinal negativo equivale a \(c\) maior que a raiz. A igualdade é excluída.

Os quatro determinantes externos independentes de \(c\) impõem condições de sinal sobre os outros parâmetros; não fornecem limites para \(c\).

## 6. Critério conjunto de intervalo

Fixados \(p,q,r,s,v,h,a,b\) e uma assinatura \(\sigma_{ijk}\in\{-1,+1\}\) para os dez determinantes externos, cada desigualdade dependente de \(c\) tem a forma \(Ac+B>0\). Se \(A>0\), resulta \(c>-B/A\); se \(A<0\), resulta \(c<-B/A\); se \(A=0\), resta a condição \(B>0\).

Reunindo os limites inferiores em \(\mathcal L\) e os superiores em \(\mathcal U\), existe \(c\) satisfazendo todas as desigualdades se e somente se
\[
\max\mathcal L<\min\mathcal U,
\]
e se todas as condições independentes de \(c\) forem satisfeitas.

Este critério é necessário e suficiente para o subproblema unidimensional em \(c\), com os outros parâmetros fixos. Não resolve a existência desses outros parâmetros, não classifica as assinaturas e não substitui as condições geométricas de interioridade.

## 7. Verificadores e estado

Arquivos associados:
- [35 determinantes](../determinantes/35_determinantes_normalizacao.md)
- [limites das cadeias](../determinantes/limites_c_cadeias.md)
- [dez determinantes externos](../determinantes/10_determinantes_externos.md)
- [sistema conjunto de intervalos](../determinantes/sistema_conjunto_intervalos_c.md)
- [verificador dos determinantes](../verificadores/verificar_determinantes.py)
- [verificador das cadeias](../verificadores/derivar_limites_c_cadeias.py)
- [verificador dos externos](../verificadores/derivar_limites_determinantes_externos.py)
- [construtor de intervalos](../verificadores/intersecao_intervalos_c.py)
- [teste de regressão](../testes/test_determinantes.py)

**Estado:** as expressões e raízes foram conferidas simbolicamente na sessão e os verificadores estão versionados. A execução independente dos scripts e do pytest ainda precisa ser registrada. A classificação das assinaturas e a admissibilidade geométrica completa permanecem em aberto.
