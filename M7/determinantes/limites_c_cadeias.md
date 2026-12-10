# Limites em c impostos pelas cinco cadeias — M=7

## Hipóteses de ordem

\[
0<p<1<q<r<s<v.
\]

As cinco cadeias orientadas têm 25 termos positivos. Dezesseis deles não dependem de \(c\); nove dependem de \(c\). A resolução foi feita diretamente a partir dos termos já conferidos simbolicamente, usando o sinal dos coeficientes sob as hipóteses de ordem.

## Nove condições que envolvem c

| Termo positivo | Coeficiente de c | Condição equivalente |
|---|---:|---|
| \(bv-sc\) | \(-s<0\) | \(c<\dfrac{bv}{s}\) |
| \((p-s)c-bp+bv+s-v\) | \(p-s<0\) | \(c<\dfrac{b(v-p)+s-v}{s-p}\) |
| \((1-s)c+b(v-1)\) | \(1-s<0\) | \(c<\dfrac{b(v-1)}{s-1}\) |
| \((q-s)c+b(v-q)+h(s-v)\) | \(q-s<0\) | \(c<\dfrac{b(v-q)+h(s-v)}{s-q}\) |
| \(v-pc\) | \(-p<0\) | \(c<\dfrac vp\) |
| \((1-p)c+v-1\) | \(1-p>0\) | \(c>-\dfrac{v-1}{1-p}\) |
| \((1-q)c+h(v-1)\) | \(1-q<0\) | \(c<\dfrac{h(v-1)}{q-1}\) |
| \((r-q)c+a(q-v)+h(v-r)\) | \(r-q>0\) | \(c>\dfrac{a(v-q)+h(r-v)}{r-q}\) |
| \((r-s)c+a(s-v)+b(v-r)\) | \(r-s<0\) | \(c<\dfrac{a(s-v)+b(v-r)}{s-r}\) |

Portanto, **somente a partir das cinco cadeias**, as condições dependentes de \(c\) são equivalentes a **dois limites inferiores e sete superiores**, conforme a tabela.

## Verificação computacional

O script [derivar_limites_c_cadeias.py](../verificadores/derivar_limites_c_cadeias.py):
- reconstrói as expressões a partir da definição dos determinantes;
- percorre os 25 termos das cadeias;
- identifica os nove termos com dependência em \(c\);
- compara cada raiz algébrica com a expressão de limite apresentada;
- verifica por identidade simbólica os coeficientes e raízes.

Execução esperada:
```bash
python M7/verificadores/derivar_limites_c_cadeias.py
```

## Limite lógico desta etapa

Estes nove limites são apenas os impostos pelas cinco cadeias. Ainda faltam as condições de sinal dos dez determinantes fora das cadeias, além da verificação das condições geométricas de interioridade. Não se pode concluir ainda que a interseção desses limites seja condição suficiente para admissibilidade.
