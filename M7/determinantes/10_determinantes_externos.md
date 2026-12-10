# Dez determinantes fora das cadeias — M=7

## Contexto e convenções

Na normalização
\[
Q_1=(0,0),\ Q_2=(p,1),\ Q_3=(1,0),\ Q_4=(q,h),\
Q_5=(r,a),\ Q_6=(s,b),\ Q_7=(v,c),
\qquad 0<p<1<q<r<s<v,
\]
o determinante orientado é
\[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
\]

Os 25 termos das cinco cadeias já foram separados. Restam exatamente dez determinantes.

## Fórmulas e dependência em c

| Determinante | Expressão | Dependência em c |
|---|---|---|
| \(E_{135}\) | \(-a\) | independente |
| \(E_{136}\) | \(-b\) | independente |
| \(E_{137}\) | \(-c\) | depende |
| \(E_{146}\) | \(sh-qb\) | independente |
| \(E_{147}\) | \(vh-qc\) | depende |
| \(E_{157}\) | \(av-cr\) | depende |
| \(E_{246}\) | \((s-p)(h-1)-(q-p)(b-1)\) | independente |
| \(E_{247}\) | \((v-p)(h-1)-(q-p)(c-1)\) | depende |
| \(E_{257}\) | \((v-p)(a-1)-(r-p)(c-1)\) | depende |
| \(E_{357}\) | \((v-1)a-(r-1)c\) | depende |

Há, portanto, **quatro determinantes independentes de c e seis dependentes de c**.

## Raízes e condições para cada sinal

Escrevendo cada expressão dependente como \(A c+B\), seu coeficiente é estritamente negativo sob a hipótese de ordem. As raízes são:

| Determinante | Coeficiente de c | Raiz \(c_*= -B/A\) |
|---|---:|---|
| \(E_{137}\) | \(-1\) | \(0\) |
| \(E_{147}\) | \(-q\) | \(vh/q\) |
| \(E_{157}\) | \(-r\) | \(av/r\) |
| \(E_{247}\) | \(-(q-p)\) | \(1+\dfrac{(v-p)(h-1)}{q-p}\) |
| \(E_{257}\) | \(-(r-p)\) | \(1+\dfrac{(v-p)(a-1)}{r-p}\) |
| \(E_{357}\) | \(-(r-1)\) | \(\dfrac{(v-1)a}{r-1}\) |

Assim, para qualquer um desses seis determinantes:
- sinal positivo equivale a \(c<c_*\);
- sinal negativo equivale a \(c>c_*\);
- igualdade é proibida, pois produziria determinante nulo e alinhamento/concorrência degenerada na configuração correspondente.

Os quatro determinantes independentes de \(c\) não geram limites para \(c\), mas seus sinais precisam ser não nulos e compatíveis com a assinatura que se queira estudar.

## Interseção com as cinco cadeias

As cadeias impõem dois limites inferiores e sete superiores para \(c\). Para uma assinatura de sinais fixada nos dez determinantes externos:
1. os sinais de \(E_{135},E_{136},E_{146},E_{246}\) são condições algébricas sobre \((p,q,r,s,v,h,a,b)\);
2. os seis determinantes dependentes de \(c\) acrescentam seis desigualdades, cada uma escolhendo um lado de sua raiz;
3. a existência de \(c\) exige que o maior limite inferior seja estritamente menor que o menor limite superior, considerando conjuntamente os nove limites das cadeias e os seis limites externos.

Esta condição de intervalo é necessária e suficiente **para a existência de c que satisfaça essas desigualdades lineares, com os outros parâmetros fixados**. Ainda não é uma prova de que existam parâmetros restantes que satisfaçam todas as condições, nem de interioridade geométrica.

## Verificador

O script [derivar_limites_determinantes_externos.py](../verificadores/derivar_limites_determinantes_externos.py) reconstrói as dez expressões pela definição e confere simbolicamente fórmulas, coeficientes e raízes.

Executar:
```bash
python M7/verificadores/derivar_limites_determinantes_externos.py
```

**Status:** fórmulas e raízes derivadas simbolicamente nesta etapa; o script foi salvo no repositório, mas ainda não foi executado como programa independente. A classificação de assinaturas e a admissibilidade geométrica permanecem em aberto.
