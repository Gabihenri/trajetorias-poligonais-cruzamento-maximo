# Auditoria simbólica dos 35 determinantes — M=7

## Convenção

Pontos:
\[
Q_1=(0,0),\ Q_2=(p,1),\ Q_3=(1,0),\
Q_4=(q,h),\ Q_5=(r,a),\ Q_6=(s,b),\ Q_7=(v,c),
\]
com \(0<p<1<q<r<s<v\).

Determinante orientado adotado:
\[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
\]

As 35 expressões abaixo foram reconstruídas diretamente dessa definição por expansão simbólica exata em SymPy. O script reprodutível está em [verificar_determinantes.py](../verificadores/verificar_determinantes.py).

## Lista completa dos 35 determinantes

| Índices | Expressão |
|---|---|
| 123 | \(1\) |
| 124 | \(q-ph\) |
| 125 | \(r-pa\) |
| 126 | \(s-pb\) |
| 127 | \(v-pc\) |
| 134 | \(-h\) |
| 135 | \(-a\) |
| 136 | \(-b\) |
| 137 | \(-c\) |
| 145 | \(rh-qa\) |
| 146 | \(sh-qb\) |
| 147 | \(vh-qc\) |
| 156 | \(as-br\) |
| 157 | \(av-cr\) |
| 167 | \(bv-cs\) |
| 234 | \(hp-h-q+1\) |
| 235 | \(ap-a-r+1\) |
| 236 | \(bp-b-s+1\) |
| 237 | \(cp-c-v+1\) |
| 245 | \(ap-aq-hp+hr+q-r\) |
| 246 | \(bp-bq-hp+hs+q-s\) |
| 247 | \(cp-cq-hp+hv+q-v\) |
| 256 | \(-ap+as+bp-br+r-s\) |
| 257 | \(-ap+av+cp-cr+r-v\) |
| 267 | \(-bp+bv+cp-cs+s-v\) |
| 345 | \(-aq+a+hr-h\) |
| 346 | \(-bq+b+hs-h\) |
| 347 | \(-cq+c+hv-h\) |
| 356 | \(as-a-br+b\) |
| 357 | \(av-a-cr+c\) |
| 367 | \(bv-b-cs+c\) |
| 456 | \(-aq+as+bq-br+hr-hs\) |
| 457 | \(-aq+av+cq-cr+hr-hv\) |
| 467 | \(-bq+bv+cq-cs+hs-hv\) |
| 567 | \(as-av-br+bv+cr-cs\) |

## As cinco cadeias orientadas

Cada entrada é o determinante com o sinal indicado na cadeia.

\[
\begin{aligned}
C_1:\;&1,\ h,\ hr-qa,\ br-as,\ bv-cs;\\
C_2:\;&q-ph,\ q-1+(1-p)h,\\
&ap-aq-hp+hr+q-r,\\
&ap-as-bp+br-r+s,\\
&-bp+bv+cp-cs+s-v;\\
C_3:\;&r-pa,\ ap-a-r+1,\\
&-aq+a+hr-h,\ -as+a+br-b,\ bv-b-cs+c;\\
C_4:\;&s-pb,\ bp-b-s+1,\\
&-bq+b+hs-h,\\
&aq-as-bq+br-hr+hs,\\
&-bq+bv+cq-cs+hs-hv;\\
C_5:\;&v-pc,\ cp-c-v+1,\\
&-cq+c+hv-h,\\
&aq-av-cq+cr-hr+hv,\\
&as-av-br+bv+cr-cs.
\end{aligned}
\]

**Conclusão desta etapa:** as 25 expressões das cinco cadeias, com os sinais registrados, coincidem com a expansão direta da definição. Em particular, a correção anteriormente destacada
\[
E_{234}=hp-h-q+1
\]
é confirmada; o termo da cadeia é
\[
-E_{234}=q-1+(1-p)h.
\]

## Dez determinantes fora das cadeias

Os índices são:
\[
135,136,137,146,147,157,246,247,257,357.
\]
Suas expressões são obtidas da tabela completa acima. Em forma simplificada:
\[
\begin{aligned}
E_{135}&=-a,& E_{136}&=-b,& E_{137}&=-c,\\
E_{146}&=sh-qb,& E_{147}&=vh-qc,\\
E_{157}&=av-cr,\\
E_{246}&=(s-p)(h-1)-(q-p)(b-1),\\
E_{247}&=(v-p)(h-1)-(q-p)(c-1),\\
E_{257}&=(v-p)(a-1)-(r-p)(c-1),\\
E_{357}&=(v-1)a-(r-1)c.
\end{aligned}
\]

## O que esta auditoria prova — e o que não prova

**Confirmado:** as 35 fórmulas algébricas e a seleção dos 25 termos das cadeias e dos dez termos restantes, sob a definição e a normalização declaradas.

**Ainda não demonstrado:** os sinais admissíveis sob todas as desigualdades geométricas, a redução das condições a intervalos para \(c\), a validade das comparações entre limites e a classificação global de componentes.

Próxima etapa: auditar, com denominadores e sinais explícitos, a resolução de cada condição em \(c\). Nenhuma contagem global será inferida apenas desta identidade algébrica.
