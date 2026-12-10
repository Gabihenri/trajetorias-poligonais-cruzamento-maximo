# Sistemas semialgébricos por assinatura externa — M=7

## O que já existia antes desta etapa

A auditoria anterior já havia derivado:
- os seis determinantes externos dependentes de c, seus coeficientes negativos e suas seis raízes;
- os quatro determinantes externos independentes de c;
- os dois limites inferiores e sete superiores provenientes das cadeias;
- o critério necessário e suficiente de intervalo aberto para c, com os outros oito parâmetros fixos.

Portanto, não se deve repetir essas derivações como se fossem inéditas. O que faltava era reuni-las sistematicamente para cada escolha de sinais externos e comparar todos os limites.

## Construção do sistema por assinatura

Uma assinatura externa é um vetor
[
sigma=(sigma_{135},sigma_{136},sigma_{137},sigma_{146},
sigma_{147},sigma_{157},sigma_{246},sigma_{247},
sigma_{257},sigma_{357})in{-1,+1}^{10},
]
com condições (sigma_{ijk}E_{ijk}>0). Há (2^{10}=1024) vetores de sinais a considerar.

Para cada assinatura, o verificador intersecao_intervalos_c.py separa:
- limites inferiores e superiores das 9 desigualdades das cadeias dependentes de c;
- limites inferiores/superiores dos 6 determinantes externos dependentes de c;
- condições independentes de c, incluindo os 16 termos constantes das cadeias e os 4 determinantes externos independentes de c.

A interseção dos intervalos abertos é não vazia se, e somente se, cada limite inferior for estritamente menor que cada limite superior. O novo gerador constrói todas essas diferenças simbolicamente para cada assinatura.

## Novo artefato

M7/verificadores/classificar_sistemas_assinaturas.py:
- percorre os 1024 vetores de sinais;
- chama a rotina de construção dos limites;
- gera as comparações cruzadas L<U para cada sistema;
- preserva as 20 condições independentes de c;
- informa a estrutura de cada sistema, sem alegar viabilidade.

Executar a partir da raiz:
```bash
python M7/verificadores/classificar_sistemas_assinaturas.py
```

## Resultado da enumeração estrutural reproduzida

A enumeração das 1024 assinaturas foi reproduzida com SymPy. Em cada assinatura foram confirmados 20 termos independentes de c e 15 limites dependentes de c. O número de comparações cruzadas inferiores-superiores varia conforme a quantidade de limites inferiores:

| Inferiores | Superiores | Comparações por assinatura | Assinaturas |
|---:|---:|---:|---:|
| 2 | 13 | 26 | 16 |
| 3 | 12 | 36 | 96 |
| 4 | 11 | 44 | 240 |
| 5 | 10 | 50 | 320 |
| 6 | 9 | 54 | 240 |
| 7 | 8 | 56 | 96 |
| 8 | 7 | 56 | 16 |

Total: **49.664 comparações cruzadas** geradas para os 1.024 sistemas.

A distribuição é estrutural: os seis determinantes externos dependentes de c escolhem, independentemente no nível combinatório, se acrescentam um limite inferior ou superior; os quatro sinais externos independentes de c multiplicam cada classe por 16. Não é uma contagem de assinaturas realizáveis.

Foi adicionado M7/testes/test_assinaturas_estrutura.py, que verifica a distribuição, as 20 condições constantes, os 15 limites e os seis coeficientes externos. A lógica do teste foi reproduzida em sessão SymPy e passou. **O pytest do repositório ainda não foi executado.**

## Limite lógico e status

**Importante:** gerar 1024 sistemas não equivale a resolver sua viabilidade. Nesta etapa, não há certificado de existência ou impossibilidade para qualquer assinatura geral. Para isso, ainda é necessário resolver as condições semialgébricas nos parâmetros p,q,r,s,v,h,a,b, ou produzir testemunhas e certificados rigorosos.

Também permanecem fora desta redução as 20 condições de interioridade dos segmentos internos e a prova de equivalência entre os sinais dos determinantes e os cruzamentos próprios nos segmentos finitos.

## Próximos passos

1. Executar os dois verificadores e corrigir qualquer divergência.
2. Reduzir as comparações cruzadas por fatoração e pelas hipóteses de ordem.
3. Usar as 20 condições constantes e as comparações de limites para eliminar assinaturas impossíveis com certificados.
4. Para as candidatas restantes, obter testemunhas racionais ou provas de existência.
5. Incorporar as condições de interioridade e verificar a geometria dos segmentos.


## Resultado da enumeração estrutural — auditoria complementar

A lógica de construção foi executada com SymPy após pré-computar os determinantes, evitando fatorações repetidas. Foram percorridas as 1024 assinaturas e confirmados, em cada uma:
- 20 condições independentes de c;
- 15 limites lineares dependentes de c;
- número de comparações igual ao produto entre a quantidade de limites inferiores e superiores.

Distribuição observada:

| Limites inferiores | Limites superiores | Comparações por assinatura | Assinaturas |
|---:|---:|---:|---:|
| 2 | 13 | 26 | 16 |
| 3 | 12 | 36 | 96 |
| 4 | 11 | 44 | 240 |
| 5 | 10 | 50 | 320 |
| 6 | 9 | 54 | 240 |
| 7 | 8 | 56 | 96 |
| 8 | 7 | 56 | 16 |

Total: **49.664 comparações cruzadas** geradas estruturalmente.

Foram também reproduzidas as autoverificações estruturais do construtor: 25 termos de cadeia, 2 limites inferiores e 7 superiores das cadeias, 10 determinantes externos, 6 coeficientes externos não nulos e duas assinaturas extremas com contagens (2,13,20) e (8,7,20).

**Limite de execução:** a primeira implementação do gerador mostrou custo excessivo por refatorar repetidamente determinantes e diferenças. Ela foi otimizada para pré-computar expressões e não fatorar todas as comparações durante a enumeração. A lógica otimizada foi executada em sessão SymPy e passou nos testes estruturais; a execução do arquivo Python diretamente no ambiente do repositório ainda deve ser repetida. Esses números não são contagens de assinaturas viáveis: são apenas a distribuição combinatória de limites e comparações.


## Otimização do gerador e teste direto

O gerador foi revisado para pré-computar, uma única vez, os 25 termos das cadeias, os dez determinantes externos, seus coeficientes em c e suas partes constantes. A enumeração não executa mais fatorações dentro do laço das 1024 assinaturas. O programa também passou a verificar internamente a distribuição esperada e o total de 49.664 comparações.

O teste de regressão foi ajustado para importar e chamar diretamente `all_signatures()` e `build_system()` do gerador versionado, em vez de duplicar sua lógica. A mesma lógica otimizada foi reproduzida em sessão SymPy e confirmou os números acima. **Ainda falta executar o arquivo versionado e o pytest no ambiente do repositório**; portanto, a validação de execução independente permanece aberta.


## Nova redução algébrica: as 20 condições independentes de c

Antes de comparar limites, cada assinatura precisa satisfazer 20 desigualdades que não dependem de c. Recalculando diretamente os determinantes normalizados, os 16 termos constantes das cinco cadeias são:

| Termo orientado | Expressão que deve ser positiva |
|---|---|
| C1:123 | 1 |
| C1:134 | h |
| C1:145 | hr-aq |
| C1:156 | br-as |
| C2:124 | q-hp |
| C2:234 | q-1+h(1-p) |
| C2:245 | h(r-p)-a(q-p)-(r-q) |
| C2:256 | b(r-p)-a(s-p)+(s-r) |
| C3:125 | r-ap |
| C3:235 | a(1-p)+r-1 |
| C3:345 | h(r-1)-a(q-1) |
| C3:356 | b(r-1)-a(s-1) |
| C4:126 | s-bp |
| C4:236 | b(1-p)+s-1 |
| C4:346 | h(s-1)-b(q-1) |
| C4:456 | a(q-s)+b(r-q)+h(s-r) |

Os quatro determinantes externos independentes de c são:

| Determinante | Expressão |
|---|---|
| E135 | -a |
| E136 | -b |
| E146 | hs-bq |
| E246 | h(s-p)-b(q-p)-(s-q) |

Assim, cada assinatura impõe quatro condições externas de sinal além das 16 condições fixas das cadeias. A expressão de E246 foi reescrita por agrupamento, sem alterar seu valor.

### Consequências imediatas e limites desta redução

Como as cadeias exigem positividade de seus termos, obtemos necessariamente:
[
h>0,quad q>hp,quad r>ap,quad s>bp,
]
[
h(r-1)>a(q-1),quad b(r-1)>a(s-1),quad
h(s-1)>b(q-1).
]
Essas desigualdades são condições necessárias, não uma solução completa. Em particular, ainda não eliminam por si só todas as escolhas dos sinais externos, nem substituem as comparações entre os limites de c.

O sinal escolhido para E135 e E136 força, respectivamente, o sinal de -a e -b. Portanto, qualquer uso posterior de hipóteses adicionais sobre a e b deve ser deduzido do próprio sistema, e não presumido.

**Status desta etapa:** expressões constantes derivadas e registradas; ainda não foi feita a eliminação completa das assinaturas nem provada a suficiência dessas condições para a geometria dos segmentos finitos.


## Auditoria do teste: correção de identidade simbólica

Na revisão do teste `M7/testes/test_assinaturas_estrutura.py`, foi identificado que a comparação dos seis coeficientes externos usava objetos `Symbol` recriados sem a hipótese `real=True`. Embora tivessem os mesmos nomes, esses símbolos não eram idênticos aos símbolos usados nas expressões do módulo, o que poderia provocar uma falha espúria no teste.

A comparação foi corrigida para usar os próprios símbolos importados do módulo (`p,q,r`). O arquivo foi recuperado do GitHub após a gravação para confirmar a alteração.

Em sessão SymPy independente, foram reconstruídos os determinantes a partir da definição geométrica e verificados:
- os seis coeficientes externos não nulos, com conjunto `{-1,-q,-r,p-q,p-r,1-r}`;
- os 16 termos constantes das cadeias;
- os quatro determinantes externos independentes de c;
- a enumeração estrutural das 1.024 assinaturas, com 20 condições constantes, 15 limites por assinatura e 49.664 comparações cruzadas.

**Escopo da validação:** esta reprodução executou a lógica simbólica em sessão Python/SymPy; não equivale à execução do arquivo versionado nem do `pytest` no ambiente do repositório. A viabilidade semialgébrica das assinaturas continua sem decisão.


## Eliminação global imediata de sinais para a e b

As condições constantes C3:356 e C1:156 exigem, respectivamente,

\[
b(r-1)-a(s-1)>0,\qquad br-as>0.
\]

Como a ordem da normalização impõe \(1<r<s\), temos \(r-1>0\), \(s-1>0\), \(r>0\), \(s>0\).

Se \(a>0\) e \(b<0\), então
\[
b(r-1)-a(s-1)<0,
\]
contradizendo C3:356. Logo, a combinação \((a>0,b<0)\) é impossível.

Como os determinantes externos E135=-a e E136=-b têm sinal estrito, nem a nem b podem ser zero. Portanto, das quatro combinações de sinais de (a,b), resta eliminar exatamente uma:
\[
(a,b)\in(-,+),\quad(-,-),\quad(+,+).
\]
Em termos dos sinais externos, isso elimina toda assinatura com
\[
(\operatorname{sgn}E_{135},\operatorname{sgn}E_{136})=(-,+).
\]
Consequentemente, o número de assinaturas que sobrevivem a esta condição necessária cai de 1.024 para, no máximo, **768**. Isso não significa que as 768 restantes sejam realizáveis.

Há ainda uma consequência quantitativa no setor \(a>0,b>0\). De C3:356,
\[
b(r-1)>a(s-1)
\quad\Longrightarrow\quad
\frac ba>\frac{s-1}{r-1}>1,
\]
pois \(s>r>1\). Assim, nesse setor necessariamente \(b>a>0\). A condição C1:156 fornece também \(b/a>s/r\), mas é mais fraca, pois
\[
\frac{s-1}{r-1}-\frac sr
=\frac{s-r}{r(r-1)}>0.
\]

**Classificação lógica:** eliminação necessária e rigorosa de 256 assinaturas pelo par de sinais (E135,E136); redução adicional a \(b>a\) no setor positivo. Nenhuma afirmação de suficiência ou viabilidade das demais assinaturas é feita aqui.



## Nova redução combinatória: sinais de E135, E136 e E146

A normalização impõe \(0<p<1<q<r<s<v\) e a condição constante C1:134 exige \(h>0\). Além disso, \(s>0\) e \(q>0\).

Se \(b<0\), então
\[
E_{146}=hs-qb>0,
\]
pois \(hs>0\) e \(-qb>0\). Como \(E_{136}=-b\), a condição \(b<0\) equivale a \(E_{136}>0\). Portanto, toda assinatura viável com \(E_{136}>0\) tem necessariamente \(E_{146}>0\).

O resultado anterior, obtido de C3:356, mostrou que \(a>0,b<0\) é impossível. Como \(E_{135}=-a\), segue que, no mesmo setor \(E_{136}>0\), também é necessário \(E_{135}>0\).

Assim, para qualquer assinatura viável:
- se \(E_{136}>0\), então \(E_{135}>0\) e \(E_{146}>0\);
- se \(E_{136}<0\), então \(b>0\), mas esta etapa não determina os sinais de \(E_{135}\) e \(E_{146}\).

Na enumeração puramente combinatória dos dez sinais, o bloco \(E_{136}>0\) deixa apenas uma combinação dos sinais \(E_{135},E_{146}\), entre quatro possíveis. Isso elimina \(3\cdot 2^7=384\) assinaturas e reduz o teto de 1.024 para **640** assinaturas que ainda poderiam ser viáveis. O bloco \(E_{136}<0\) permanece sem redução nesta etapa.

**Classificação lógica:** as duas implicações são necessárias e rigorosas. As 640 assinaturas restantes não foram declaradas realizáveis; continuam sujeitas às demais condições constantes, às comparações dos limites em \(c\), às condições de interioridade e à admissibilidade geométrica dos segmentos finitos.



## Restrição conjunta entre E146 e E246

A condição constante C2:124 exige
\[
q-hp>0,\qquad\text{isto é, }hp<q.
\]
Os dois determinantes independentes de \(c\) são
\[
E_{146}=hs-qb,\qquad
E_{246}=h(s-p)-b(q-p)-(s-q).
\]

Não podem ocorrer simultaneamente \(E_{146}<0\) e \(E_{246}>0\). De fato, suponha essas duas desigualdades. Da primeira,
\[
b>\frac{hs}{q}.
\]
Como \(q-p>0\), a segunda implica
\[
b<\frac{h(s-p)-(s-q)}{q-p}.
\]
A existência de um tal \(b\) exigiria
\[
\frac{hs}{q}<\frac{h(s-p)-(s-q)}{q-p}.
\]
Multiplicando pelos denominadores positivos e simplificando,
\[
hp(s-q)>q(s-q).
\]
Como \(s-q>0\), concluiríamos \(hp>q\), em contradição com C2:124.

Logo,
\[
\boxed{E_{146}<0\ \Longrightarrow\ E_{246}<0.}
\]
Equivalentemente, o par de sinais \((\operatorname{sgn}E_{146},\operatorname{sgn}E_{246})=(-,+)\) é impossível.

### Testemunhas racionais para as outras três combinações

As condições constantes das cadeias, isoladamente, admitem as outras três combinações. Em todas as linhas abaixo,
\[
(p,q,r,s,v)=\left(\frac12,\frac32,\frac52,\frac72,\frac92\right).
\]

| \((h,a,b)\) | \(E_{146}\) | \(E_{246}\) | Sinais |
|---|---:|---:|---|
| \((1,-2,\frac12)\) | \(11/4\) | \(1/2\) | \((+,+)\) |
| \((\frac12,-2,\frac12)\) | \(1\) | \(-1\) | \((+,-)\) |
| \((\frac12,-2,\frac32)\) | \(-1/2\) | \(-2\) | \((-,-)\) |

A substituição exata nas 16 expressões constantes das cadeias dá valores estritamente positivos para as três testemunhas. Elas demonstram apenas a compatibilidade dessas três combinações com as 16 condições constantes; não certificam os sinais dos outros seis determinantes externos, a existência de \(c\), nem a interioridade dos segmentos.

**Conclusão local:** entre os quatro pares de sinais de \((E_{146},E_{246})\), no máximo três podem ocorrer. A restrição é necessária e a exclusão do quarto par está provada; a viabilidade global permanece em aberto.



## Ordem forçada de raízes: pares (E147,E247) e (E157,E257)

Os seis determinantes externos dependentes de \(c\) têm coeficientes estritamente negativos. Portanto, se \(R_{ijk}\) é a raiz de \(E_{ijk}\), então
\[
E_{ijk}>0\iff c<R_{ijk},\qquad
E_{ijk}<0\iff c>R_{ijk}.
\]

As condições constantes C2:124 e C3:125 são, respectivamente,
\[
q-hp>0\quad\Longrightarrow\quad hp<q,
\]
\[
r-ap>0\quad\Longrightarrow\quad ap<r.
\]

### Primeiro par

Com
\[
R_{147}=\frac{vh}{q},\qquad
R_{247}=1+\frac{(v-p)(h-1)}{q-p},
\]
a diferença simplifica exatamente para
\[
R_{147}-R_{247}
=\frac{(v-q)(q-hp)}{q(q-p)}>0.
\]
Logo \(R_{147}>R_{247}\). Como ambos os determinantes decrescem estritamente com \(c\),
\[
\boxed{E_{147}<0\Longrightarrow E_{247}<0,}
\]
e, equivalentemente,
\[
\boxed{E_{247}>0\Longrightarrow E_{147}>0.}
\]
Assim, o par de sinais \((E_{147},E_{247})=(-,+)\) é impossível.

### Segundo par

Com
\[
R_{157}=\frac{av}{r},\qquad
R_{257}=1+\frac{(v-p)(a-1)}{r-p},
\]
obtemos
\[
R_{157}-R_{257}
=\frac{(v-r)(r-ap)}{r(r-p)}>0.
\]
A positividade decorre de \(v>r\), \(r-ap>0\), \(r>0\) e \(r-p>0\). Portanto,
\[
\boxed{E_{157}<0\Longrightarrow E_{257}<0,}
\]
e, equivalentemente,
\[
\boxed{E_{257}>0\Longrightarrow E_{157}>0.}
\]
O par \((E_{157},E_{257})=(-,+)\) também é impossível.

### Consequência combinatória

Cada implicação exclui uma combinação de dois sinais, mantendo os outros oito sinais livres. Em conjunto, as duas restrições excluem no máximo
\[
2\cdot 2^8=512
\]
assinaturas da enumeração bruta. Isso é uma contagem de vetores de sinais excluídos por essas duas regras, não uma classificação das assinaturas restantes. As restrições anteriores sobre \(E_{135},E_{136},E_{146},E_{246}\) ainda devem ser intersectadas; para contar o total exato de vetores sobreviventes, é necessário considerar sobreposições entre as exclusões.

**Status:** as duas ordens de raízes são provadas por fatoração exata e pelas condições constantes já exigidas. A conclusão refere-se aos sinais dos determinantes; não substitui as condições de interioridade dos segmentos.


### Interseção combinatória exata das quatro regras de sinais

As quatro implicações necessárias registradas até aqui são:
1. \(E_{136}>0\Rightarrow E_{135}>0\) e \(E_{146}>0\);
2. \(E_{146}<0\Rightarrow E_{246}<0\);
3. \(E_{147}<0\Rightarrow E_{247}<0\);
4. \(E_{157}<0\Rightarrow E_{257}<0\).

Enumerando os \(2^{10}=1024\) vetores binários de sinais e aplicando simultaneamente essas regras, sem impor ainda as demais desigualdades semialgébricas, restam exatamente **288 vetores**. A contagem considera as interseções entre as exclusões, evitando somar eliminações sobrepostas.

A enumeração é puramente combinatória e pode ser reproduzida com o seguinte código Python:

\`\`\`python
from itertools import product

names = ("135", "136", "137", "146", "147",
         "157", "246", "247", "257", "357")
valid = []
for signs in product((-1, 1), repeat=10):
    e = dict(zip(names, signs))
    if e["136"] == 1 and (e["135"] != 1 or e["146"] != 1):
        continue
    if e["146"] == -1 and e["246"] != -1:
        continue
    if e["147"] == -1 and e["247"] != -1:
        continue
    if e["157"] == -1 and e["257"] != -1:
        continue
    valid.append(e)

assert len(valid) == 288
\`\`\`

**Novo teto combinatório:** no máximo 288 das 1.024 assinaturas podem satisfazer essas quatro consequências necessárias. Não se afirma que qualquer uma das 288 seja realizável: ainda faltam as demais condições constantes, a interseção completa dos limites em \(c\), a interioridade dos segmentos e a validação geométrica.



## Novas ordens de raízes envolvendo E137 e E357

As raízes externas relevantes são
\[
R_{137}=0,\quad R_{147}=\frac{vh}{q},\quad
R_{157}=\frac{av}{r},\quad
R_{357}=\frac{(v-1)a}{r-1}.
\]
Como \(h,v,q>0\), temos \(R_{147}>R_{137}=0\). Logo, se \(E_{137}>0\), então \(c<0<R_{147}\), o que força
\[
\boxed{E_{137}>0\Longrightarrow E_{147}>0.}
\]

Além disso,
\[
R_{157}-R_{357}
=\frac{a(r-v)}{r(r-1)}.
\]
Como \(r-v<0\), a ordem entre essas duas raízes depende do sinal de \(a\), que é determinado por \(E_{135}=-a\).

- Se \(E_{135}>0\), então \(a<0\), de modo que \(R_{157}>R_{357}\). Portanto,
  \[
  \boxed{E_{357}>0\Longrightarrow E_{157}>0.}
  \]
- Se \(E_{135}<0\), então \(a>0\), de modo que \(R_{157}<R_{357}\). Portanto,
  \[
  \boxed{E_{157}>0\Longrightarrow E_{357}>0.}
  \]

As implicações usam o fato de todos os seis determinantes externos dependentes de \(c\) serem funções estritamente decrescentes de \(c\).

### Nova contagem combinatória

Aplicando simultaneamente as quatro regras anteriores e estas três consequências (a última dividida nos dois setores de sinal de \(a\)), a enumeração dos 1.024 vetores binários deixa **185 vetores**. É uma contagem combinatória exata das assinaturas que não contradizem essas implicações necessárias; não é uma prova de que as 185 sejam semialgebricamente viáveis.

O código reprodutível deve aplicar:
- \(E_{137}>0\Rightarrow E_{147}>0\);
- se \(E_{135}>0\), \(E_{357}>0\Rightarrow E_{157}>0\);
- se \(E_{135}<0\), \(E_{157}>0\Rightarrow E_{357}>0\);
além das quatro regras anteriores.

**Status:** as ordens de raízes e as implicações estão demonstradas; o número 185 é apenas o novo teto combinatório. A próxima redução deve usar as comparações estritas entre todos os limites inferiores e superiores em \(c\).



## Eliminação adicional pela comparação de uma raiz externa com um limite da cadeia

A condição da cadeia C1 que fornece o limite superior
\[
c<U_1=\frac{bv}{s}
\]
deve ser satisfeita simultaneamente com a condição externa E147. A raiz correspondente é
\[
R_{147}=\frac{vh}{q},
\qquad E_{147}>0\iff c<R_{147},
\quad E_{147}<0\iff c>R_{147}.
\]

A diferença entre a raiz e o limite superior é
\[
R_{147}-U_1
=\frac{vh}{q}-\frac{bv}{s}
=\frac{v}{qs}(hs-bq)
=\frac{v}{qs}E_{146}.
\]
Como \(v,q,s>0\), o sinal dessa diferença é exatamente o sinal de \(E_{146}\).

Se \(E_{147}<0\), então \(c>R_{147}\). Mas a cadeia exige \(c<U_1\), logo necessariamente \(R_{147}<U_1\), o que força \(E_{146}<0\). Portanto,
\[
\boxed{E_{147}<0\Longrightarrow E_{146}<0.}
\]
Com a implicação já demonstrada \(E_{146}<0\Rightarrow E_{246}<0\), obtemos também
\[
E_{147}<0\Longrightarrow E_{246}<0.
\]

### Contagem combinatória atualizada

Aplicando esta nova implicação às regras necessárias acumuladas anteriormente, a enumeração exata dos \(2^{10}=1024\) vetores de sinais deixa **80 assinaturas**. A contagem foi reproduzida por enumeração exaustiva local dos vetores binários.

Este resultado ainda é apenas um filtro combinatório: não prova que alguma das 80 assinaturas seja realizável, nem que todas as demais sejam geometricamente impossíveis sem as hipóteses usadas nas implicações já demonstradas. O próximo passo é comparar sistematicamente as demais raízes externas com os limites \(L_1,L_2,U_1,\ldots,U_7\) e registrar cada eliminação com suas hipóteses explícitas.



## Auditoria cruzada de R147 com os limites U1, U3, U4 e U6

A raiz de \(E_{147}\) é \(R_{147}=vh/q\). As diferenças com três limites superiores das cadeias simplificam para

\[
R_{147}-U_1=\frac{v}{qs}E_{146},
\]
\[
R_{147}-U_3=\frac{v-1}{q(s-1)}E_{146},
\]
\[
R_{147}-U_4=\frac{v-q}{q(s-q)}E_{146}.
\]

Sob \(1<q<r<s<v\), todos os fatores que multiplicam \(E_{146}\) são estritamente positivos. Portanto, as três diferenças têm o mesmo sinal:
\[
\operatorname{sgn}(R_{147}-U_1)
=\operatorname{sgn}(R_{147}-U_3)
=\operatorname{sgn}(R_{147}-U_4)
=\operatorname{sgn}(E_{146}).
\]

Consequência: a exigência simultânea \(c>R_{147}\) (isto é, \(E_{147}<0\)) e \(c<U_j\), para qualquer \(j\in\{1,3,4\}\), força \(E_{146}<0\). As três comparações não são três eliminações independentes; são a mesma restrição repetida em três limites da cadeia.

Há ainda
\[
R_{147}-U_6
=\frac{h(q-v)}{q(q-1)}<0,
\]
pois \(h>0\) e \(v>q>1\). Assim \(R_{147}<U_6\) sempre. Quando \(E_{147}>0\), temos \(c<R_{147}<U_6\), de modo que a condição \(c<U_6\) fica automaticamente satisfeita. Quando \(E_{147}<0\), essa comparação não elimina a assinatura por si só.

**Resultado desta auditoria:** confirmação algébrica independente das comparações com \(U_1,U_3,U_4,U_6\); nenhuma nova redução no número de assinaturas além da implicação já registrada \(E_{147}<0\Rightarrow E_{146}<0\). A contagem combinatória permanece em 80 sob o conjunto de regras acumuladas.



## Auditoria de R157 e R357 contra U1 e U7

As condições constantes das cadeias já impõem
\[
C_{1:156}=br-as>0,\qquad
C_{3:356}=b(r-1)-a(s-1)>0.
\]
Comparando as raízes externas com os limites superiores, obtemos as identidades exatas
\[
R_{157}-U_1
=-\frac{v}{rs}(br-as)<0,
\]
\[
R_{157}-U_7
=-\frac{v-r}{r(s-r)}(br-as)<0,
\]
\[
R_{357}-U_7
=-\frac{v-r}{(r-1)(s-r)}
\bigl[b(r-1)-a(s-1)\bigr]<0.
\]
Todos os denominadores e fatores \(v-r\), \(r\), \(r-1\), \(s-r\), \(r\), \(s\) são positivos pela ordem \(1<r<s<v\).

Portanto,
\[
\boxed{R_{157}<U_1,\quad R_{157}<U_7,\quad R_{357}<U_7.}
\]

Essas ordens não eliminam novas assinaturas por si só. Elas identificam limites superiores que ficam automaticamente satisfeitos quando a condição externa correspondente exige \(c<R_{157}\) ou \(c<R_{357}\). Se a condição externa exige \(c\) acima da raiz, os limites continuam ativos e precisam ser comparados com os demais limites inferiores.

**Resultado:** três comparações algébricas verificadas e registradas; nenhuma nova implicação entre sinais externos e nenhuma redução adicional da contagem combinatória de 80. A próxima comparação deve considerar \(R_{157}\) e \(R_{357}\) contra \(L_1,L_2,U_2,U_3,U_4,U_5,U_6\), sem presumir sinais não derivados.



## Comparações de R157 e R357 com L2, U5 e U6

As duas desigualdades constantes
\[
C_{1:145}=hr-aq>0,\qquad C_{3:345}=h(r-1)-a(q-1)>0
\]
fornecem comparações estritas das raízes com o limite inferior \(L_2\):
\[
R_{157}-L_2
=-\frac{(r-v)(aq-hr)}{r(q-r)}>0,
\]
\[
R_{357}-L_2
=-\frac{(r-v)\,[a(q-1)-h(r-1)]}{(q-r)(r-1)}>0.
\]
Os sinais seguem de \(r-v<0\), \(q-r<0\), \(r>1\), juntamente com as duas condições constantes indicadas. Logo,
\[
\boxed{L_2<R_{157},\qquad L_2<R_{357}.}
\]

Há também duas comparações com limites superiores:
\[
R_{157}-U_5=\frac{v(ap-r)}{pr}<0,
\]
pois \(C_{3:125}=r-ap>0\) e \(p,r,v>0\); e
\[
R_{357}-U_6
=\frac{(v-1)[a(q-1)-h(r-1)]}{(q-1)(r-1)}<0,
\]
pela condição \(C_{3:345}>0\) e \(v>1,q>1,r>1\). Portanto,
\[
\boxed{R_{157}<U_5,\qquad R_{357}<U_6.}
\]

### Consequências unilaterais para a interseção em c

- Se \(E_{157}>0\), então \(c<R_{157}<U_5\); a condição \(c<U_5\) fica automaticamente satisfeita.
- Se \(E_{357}>0\), então \(c<R_{357}<U_6\); a condição \(c<U_6\) fica automaticamente satisfeita.
- Se \(E_{157}<0\), então \(c>R_{157}>L_2\); a condição \(c>L_2\) fica automaticamente satisfeita.
- Se \(E_{357}<0\), então \(c>R_{357}>L_2\); a condição \(c>L_2\) fica automaticamente satisfeita.

As quatro conclusões identificam redundâncias condicionais de limites, mas não impõem novas relações entre sinais externos. Portanto, a contagem combinatória permanece em 80; o ganho é simplificar a lista de comparações efetivamente necessárias em cada assinatura.



## Comparações adicionais de R157 e R357 com L1, U2, U3 e U4

A comparação com \(U_3\) para a raiz \(R_{357}\) é determinada por uma condição constante já necessária:
\[
R_{357}-U_3
=-\frac{v-1}{(r-1)(s-1)}
\big[b(r-1)-a(s-1)\big]<0.
\]
Logo,
\[
\boxed{R_{357}<U_3.}
\]
Assim, \(E_{357}>0\), que exige \(c<R_{357}\), implica simultaneamente \(c<U_3\) e \(c<U_6\).

Para \(L_1\), as diferenças exatas são
\[
R_{157}-L_1=
\frac{av(1-p)+r(v-1)}{r(1-p)},
\]
\[
R_{357}-L_1=
\frac{a(1-p)+(r-1)}{(1-p)(r-1)}(v-1).
\]
Como \(a\) não tem sinal fixado pelas condições já demonstradas, essas expressões não têm sinal universal conhecido. Não se pode declarar \(L_1<R_{157}\) ou \(L_1<R_{357}\) sem uma hipótese adicional.

As diferenças \(R_{157}-U_2\), \(R_{357}-U_2\), \(R_{157}-U_4\) e \(R_{357}-U_4\) também não foram reduzidas, até aqui, a múltiplos de uma condição constante de sinal conhecido. Permanecem comparações abertas; não serão classificadas como positivas ou negativas sem prova.

### Efeito sobre a análise

A nova relação \(R_{357}<U_3\) simplifica a interseção em \(c\), mas não produz nova implicação entre sinais externos. A contagem combinatória permanece em 80 candidatas segundo as regras necessárias já enumeradas. A viabilidade semialgébrica dessas candidatas continua em aberto.



## Comparações de R247 e R257 com limites: relações provadas

Usando as condições constantes \(C_{2:234}=q-1+h(1-p)>0\),
\(C_{3:235}=a(1-p)+r-1>0\) e \(C_{2:256}=b(r-p)-a(s-p)+(s-r)>0\), além de \(hp<q\) e \(r-ap>0\), obtemos:

\[
R_{247}-L_1
=\frac{(p-v)[hp-h-q+1]}{(p-1)(p-q)}>0,
\]
pois \(hp-h-q+1=-C_{2:234}<0\), \(p-v<0\) e \((p-1)(p-q)>0\). Portanto \(L_1<R_{247}\).

\[
R_{257}-L_1
=\frac{(p-v)[ap-a-r+1]}{(p-1)(p-r)}>0,
\]
pois \(ap-a-r+1=-C_{3:235}<0\). Portanto \(L_1<R_{257}\).

Duas comparações com limites superiores:
\[
R_{247}-U_5=\frac{(p-v)(hp-q)}{p(p-q)}<0,
\qquad
R_{247}-U_6=
\frac{(q-v)[hp-h-q+1]}{(p-q)(q-1)}<0.
\]
Logo \(R_{247}<U_5\) e \(R_{247}<U_6\).

Para \(R_{257}\), escrevendo
\[
H=ap-as-bp+br-r+s=C_{2:256}>0,
\]
temos
\[
R_{257}-U_2=\frac{(p-v)H}{(p-r)(p-s)}<0,
\]
\[
R_{257}-U_7=\frac{(r-v)H}{(p-r)(r-s)}<0.
\]
Assim, \(R_{257}<U_2\) e \(R_{257}<U_7\). Além disso,
\[
R_{257}-U_5=\frac{(p-v)(ap-r)}{p(p-r)}<0
\]
por \(r-ap>0\). Portanto \(R_{257}<U_5\).

### Consequências condicionais

- \(E_{247}>0\Rightarrow c<R_{247}<U_5,U_6\); esses dois limites superiores são automáticos.
- \(E_{247}<0\Rightarrow c>R_{247}>L_1\); o limite inferior \(L_1\) é automático.
- \(E_{257}>0\Rightarrow c<R_{257}<U_2,U_5,U_7\); esses três limites superiores são automáticos.
- \(E_{257}<0\Rightarrow c>R_{257}>L_1\); o limite inferior \(L_1\) é automático.

As comparações \(R_{247}-L_2\), \(R_{247}-U_2\), \(R_{247}-U_4\), \(R_{257}-L_2\), \(R_{257}-U_3\), \(R_{257}-U_4\) e \(R_{257}-U_6\) não recebem sinal universal a partir das condições usadas nesta seção. Não se conclui nova eliminação de assinaturas. A contagem de 80 continua sendo apenas a contagem combinatória após as implicações necessárias já registradas, não uma contagem de sistemas semialgebricamente viáveis.



## Continuação: R247 e R257 contra L2 e U4

Duas comparações restantes com o limite inferior \(L_2\) têm sinal determinado pelas próprias cadeias:

\[
R_{247}-L_2
=-\frac{(q-v)(aq-hr)}{q(q-r)}>0,
\]
pois \(q-v<0\), \(aq-hr<0\) pela condição \(C_{1:145}=hr-aq>0\), e \(q(q-r)<0\). Portanto,
\[
\boxed{L_2<R_{247}.}
\]

Também,
\[
R_{257}-L_2
=-\frac{(r-v)C_{2:245}}{(p-r)(q-r)}>0,
\]
onde
\[
C_{2:245}=h(r-p)-a(q-p)-(r-q)>0.
\]
Aqui \(r-v<0\), enquanto \(p-r<0\) e \(q-r<0\), de modo que o denominador é positivo e o numerador também. Logo,
\[
\boxed{L_2<R_{257}.}
\]

Para \(R_{247}\) e \(U_4\), a diferença não tem sinal fixo, mas sua dependência é exatamente controlada por \(E_{146}\):
\[
R_{247}-U_4
=\frac{q-v}{q(q-s)}E_{146}.
\]
Como \((q-v)/(q(q-s))>0\), concluímos
\[
\operatorname{sgn}(R_{247}-U_4)=\operatorname{sgn}(E_{146}).
\]
Isso não elimina uma assinatura isoladamente, mas informa a ordem entre a raiz \(R_{247}\) e o limite \(U_4\) sem introduzir uma nova variável ou hipótese.

### Estado das comparações

Foram estabelecidas \(L_2<R_{247}\), \(L_2<R_{257}\) e a identidade de sinal entre \(R_{247}-U_4\) e \(E_{146}\). As comparações restantes de \(R_{247}\) com \(U_2,U_3\) e de \(R_{257}\) com \(U_3,U_4,U_6\) continuam sem sinal universal demonstrado. A contagem combinatória de 80 não muda; ainda não é uma contagem de sistemas semialgebricamente viáveis.



## Auditoria algébrica das cinco comparações restantes

Substituindo as definições das raízes e dos limites, as diferenças ficam:

\[
R_{247}-U_2=
\frac{bpq-bqv-hpv+hsv-qs+qv}{q(s-p)}.
\]

\[
R_{247}-U_3=
\frac{hv(s-1)-bq(v-1)}{q(s-1)}.
\]

\[
R_{257}-U_3=
\frac{N_{573}}{(p-r)(s-1)},
\]
com
\[
N_{573}=aps-ap-asv+av-bpv+bp+brv-br-rs+r+sv-v.
\]

\[
R_{257}-U_4=
\frac{N_{574}}{(p-r)(q-s)},
\]
com
\[
\begin{aligned}
N_{574}={}&apq-aps-aqv+asv-bpq+bpv+bqr-brv\\
&+hps-hpv-hrs+hrv-qr+qv+rs-sv.
\end{aligned}
\]

\[
R_{257}-U_6=
\frac{N_{576}}{(p-r)(q-1)},
\]
com
\[
N_{576}=apq-ap-aqv+av-hpv+hp+hrv-hr-qr+qv+r-v.
\]

Sob a ordem \(0<p<1<q<r<s<v\), os sinais dos denominadores são conhecidos. Entretanto, não foi demonstrado que os numeradores tenham sinal fixo a partir das 16 condições constantes e das demais desigualdades já estabelecidas. Portanto, estas expressões permanecem comparações abertas: não são usadas para eliminar assinaturas nem para afirmar uma ordem universal.

A comparação \(R_{247}-U_4\) já está resolvida pela identidade proporcional a \(E_{146}\) registrada acima. Esta seção documenta somente as cinco comparações ainda pendentes e suas expressões exatas, evitando substituir uma prova de sinal por inspeção numérica.

**Estado:** nenhuma nova regra de implicação entre sinais foi acrescentada; a contagem combinatória permanece em 80 candidatas, sem conclusão sobre a viabilidade semialgébrica global.



## Novas reduções condicionais para R247 e R257

As comparações restantes podem ser parcialmente controladas por condições já conhecidas, sem supor sinal adicional para \(a\) ou \(b\).

### 1. \(R_{257}\) contra \(U_6\): desigualdade universal

A diferença pode ser reescrita como
\[
R_{257}-U_6
=\frac{-v\,[h(r-1)-a(q-1)]+h(r-v)}
{r(q-1)}.
\]
A cadeia \(C_{3:345}\) exige \(h(r-1)-a(q-1)>0\), e \(C_{1:134}\) exige \(h>0\). Além disso, \(r-v<0\), \(r>0\) e \(q-1>0\). Os dois termos do numerador são estritamente negativos. Portanto,
\[
\boxed{R_{257}<U_6.}
\]
Consequentemente, \(E_{257}>0\Rightarrow c<R_{257}<U_6\), e o limite superior \(U_6\) é redundante nesse setor.

### 2. \(R_{247}\) contra \(U_3\): controle pelo sinal de \(E_{146}\)

Temos a identidade
\[
R_{247}-U_3
=\frac{(v-1)E_{146}+h(s-v)}{q(s-1)}.
\]
Como \(h>0\), \(s-v<0\), e o denominador é positivo, segue que
\[
E_{146}\le0\quad\Longrightarrow\quad R_{247}<U_3.
\]
Assim, no setor \(E_{146}<0\), a condição \(E_{247}>0\) torna \(c<U_3\) automaticamente satisfeita. Para \(E_{146}>0\), esta identidade não determina o sinal da diferença.

### 3. \(R_{257}\) contra \(U_3\): controle parcial pelo sinal de \(b\)

A identidade
\[
R_{257}-U_3
=\frac{-v\,[b(r-1)-a(s-1)]+b(r-v)}
{r(s-1)}
\]
usa a condição \(C_{3:356}=b(r-1)-a(s-1)>0\). Se \(b\ge0\), ambos os termos do numerador são não positivos e o primeiro é estritamente negativo. Logo,
\[
b\ge0\quad\Longrightarrow\quad R_{257}<U_3.
\]
Em particular, isso vale no setor \(E_{136}<0\), pois \(E_{136}=-b\). Para \(b<0\), a identidade não fixa o sinal.

### Efeito sobre a enumeração

A primeira relação é universal; as outras duas são condicionais a sinais já presentes na enumeração. Elas removem comparações de limites em setores específicos, mas não acrescentam, por si só, uma nova implicação entre sinais externos. A contagem combinatória permanece em 80 candidatas; ainda não foi feita a decisão de viabilidade semialgébrica de cada sistema.



## Refinamento algébrico e correção de decomposições

A comparação \(R_{247}-U_2\) admite a forma mais informativa
\[
R_{247}-U_2
=\frac{E_{146}(v-p)+(q-hp)(v-s)}{q(s-p)}.
\]
Como \(q-hp>0\), \(v-s>0\), e \(q(s-p)>0\), o segundo termo do numerador é positivo. Portanto, o sinal não é determinado apenas pelo sinal de \(E_{146}\). Em particular, \(E_{146}\ge0\) implica \(R_{247}>U_2\), mas \(E_{146}<0\) exige uma comparação quantitativa:
\[
R_{247}<U_2
\iff
E_{146}<-\frac{(q-hp)(v-s)}{v-p}.
\]
Isso é mais forte do que a condição \(E_{146}<0\).

**Correção de rigor sobre as comparações de \(R_{257}\).** As expressões simplificadas registradas anteriormente para \(R_{257}-U_3\) e \(R_{257}-U_6\), quando escritas apenas com \(C_{3:356}\) ou \(C_{3:345}\), omitiam um termo adicional. As identidades exatas são:
\[
R_{257}-U_3
=\frac{-vC_{3:356}+b(r-v)}{r(s-1)}
+\frac{(r-v)(ap-r)}{r(p-r)},
\]
\[
R_{257}-U_6
=\frac{-vC_{3:345}+h(r-v)}{r(q-1)}
+\frac{(r-v)(ap-r)}{r(p-r)}.
\]
Pelas condições \(C_{3:356}>0\), \(C_{3:345}>0\), \(r-v<0\), \(ap-r<0\) e \(p-r<0\), o termo adicional é estritamente negativo. Assim, as conclusões anteriores permanecem válidas:
\[
b\ge0\Rightarrow R_{257}<U_3,
\qquad
R_{257}<U_6\quad\text{sempre}.
\]
A justificativa agora fica completa, sem omitir o termo que surge da definição de \(R_{257}\).

Nenhuma dessas relações acrescenta, por si só, uma nova implicação entre sinais externos além das já contabilizadas. A enumeração de 80 continua sendo combinatória, não uma classificação de viabilidade.



## Correção: identidade de R247-U2 e contraexemplo exato

**Retificação necessária:** a identidade registrada na seção anterior para \(R_{247}-U_2\),
\[
\frac{E_{146}(v-p)+(q-hp)(v-s)}{q(s-p)},
\]
não é correta. A simplificação direta das definições
\[
R_{247}=1+\frac{(v-p)(h-1)}{q-p},\qquad
U_2=\frac{b(v-p)+s-v}{s-p}
\]
fornece a identidade correta:
\[
\boxed{
R_{247}-U_2
=\frac{p-v}{s-p}
\left(b-\frac{h(s-p)+q-s}{q-p}\right).
}
\]
Consequentemente, a conclusão anterior \(E_{146}\ge0\Rightarrow R_{247}>U_2\) não está demonstrada e, de fato, é falsa sob as 16 condições constantes das cadeias.

Contraexemplo racional exato:
\[
(p,q,r,s,v,h,a,b)=
\left(\frac13,\frac74,\frac52,3,\frac{15}{4},\frac32,-1,2\right).
\]
Os 16 termos constantes das cadeias, na ordem já fixada neste documento, assumem os valores
\[
\left(
1,\frac32,\frac{11}{2},8,\frac54,\frac74,\frac{47}{12},
\frac{15}{2},\frac{17}{6},\frac56,3,5,\frac73,\frac{10}{3},
\frac32,\frac72
\right),
\]
todos estritamente positivos. Além disso,
\[
E_{146}=hs-qb=1>0,
\]
mas
\[
R_{247}-U_2=-\frac{41}{544}<0,
\quad
R_{247}=\frac{75}{34},\quad U_2=\frac{73}{32}.
\]
Portanto, a implicação anteriormente afirmada é refutada mesmo sob todas as 16 condições constantes e \(E_{146}>0\). O exemplo não é apresentado como testemunha de viabilidade global: os demais determinantes externos e a interseção completa dos intervalos em \(c\) não foram verificados aqui.

A condição correta para \(R_{247}<U_2\), dada a ordem \(0<p<1<q<s<v\), é
\[
b>\frac{h(s-p)+q-s}{q-p},
\]
e para \(R_{247}>U_2\) a desigualdade é invertida. Essa condição envolve \(b,h,p,q,s\), não sendo determinada pelo sinal isolado de \(E_{146}=hs-qb\).

**Impacto:** retirar a suposta implicação baseada em \(E_{146}\) da lista de regras válidas. A contagem de 80 assinaturas deve ser revalidada caso essa regra tenha sido incluída no código de enumeração; não se afirma aqui uma nova contagem.



## Escopo da contagem: 1.024 versus 80

A rotina `classificar_sistemas_assinaturas.py` enumera estruturalmente os 1.024 vetores de sinais e constrói seus limites; ela não aplica as implicações algébricas manuais para produzir a contagem 80. Portanto, a execução/teste estrutural desse arquivo não valida, por si só, o número 80.

A correção de \(R_{247}-U_2\) acima não deve ser usada como regra de redução. A contagem 80 permanece registrada como resultado de uma enumeração manual anterior das implicações necessárias, mas precisa ser reconstruída em um verificador explícito, com cada regra identificada e testada, antes de ser tratada como resultado auditado. Até essa reconstrução, o status rigoroso é:
- 1.024 assinaturas estruturais geradas pelo código;
- 80 candidatas reportadas pela enumeração manual anterior, ainda pendentes de reprodução independente após a auditoria das regras;
- nenhuma dessas contagens é uma classificação de viabilidade semialgébrica.



## Reconstrução explícita das implicações necessárias entre sinais

Foi criado M7/verificadores/reconstruir_regras_sinais_externos.py para codificar, em ordem fixa, as oito implicações necessárias que já tinham demonstrações algébricas registradas. A enumeração percorre os 1.024 vetores de sinais na ordem
\[
(E_{135},E_{136},E_{137},E_{146},E_{147},
E_{157},E_{246},E_{247},E_{257},E_{357}).
\]

As regras codificadas são:

1. \(E_{136}>0\Rightarrow E_{135}>0\) e \(E_{146}>0\).
2. \(E_{146}<0\Rightarrow E_{246}<0\).
3. \(E_{147}<0\Rightarrow E_{247}<0\).
4. \(E_{157}<0\Rightarrow E_{257}<0\).
5. \(E_{137}>0\Rightarrow E_{147}>0\).
6. \(E_{135}>0\) e \(E_{357}>0\Rightarrow E_{157}>0\).
7. \(E_{135}<0\) e \(E_{157}>0\Rightarrow E_{357}>0\).
8. \(E_{147}<0\Rightarrow E_{146}<0\).

A enumeração cumulativa independente dessas oito regras produz:

| Regras aplicadas | Assinaturas sobreviventes |
|---:|---:|
| 1 | 640 |
| 1–2 | 512 |
| 1–3 | 384 |
| 1–4 | 288 |
| 1–5 | 240 |
| 1–6 | 215 |
| 1–7 | 185 |
| 1–8 | **157** |

O resultado reproduzível deste conjunto explícito de regras é, portanto, **157**, não 80. A contagem 80 mencionada em registros anteriores não foi reconstruída por este conjunto de oito implicações e fica suspensa até que sejam identificadas e demonstradas as regras adicionais que supostamente a produziam. Não se deve usar 80 como resultado auditado.

O script verifica os totais cumulativos por asserções. A enumeração foi reproduzida independentemente em Python nesta etapa; o arquivo versionado foi criado e relido no GitHub, mas não foi executado em um checkout local do repositório. A validação direta de execução/pytest permanece pendente.

**Limite lógico:** 157 é apenas o número de vetores que não contradizem essas oito implicações necessárias. Não é o número de assinaturas geometricamente realizáveis nem a solução da viabilidade semialgébrica.


## Nova implicação necessária: E247 negativo força E146 negativo

A raiz do determinante externo \(E_{247}\) e o limite superior \(U_4\) satisfazem a identidade exata
\[
R_{247}-U_4
=\frac{q-v}{q(q-s)}E_{146}.
\]
Pela ordem \(1<q<s<v\), temos \(q-v<0\), \(q-s<0\) e \(q>0\); portanto, o fator é estritamente positivo. Assim,
\[
\operatorname{sgn}(R_{247}-U_4)=\operatorname{sgn}(E_{146}).
\]

Se \(E_{247}<0\), como seu coeficiente em \(c\) é negativo, necessariamente \(c>R_{247}\). Entretanto, a cadeia correspondente exige \(c<U_4\). A existência de qualquer \(c\) que satisfaça ambas as condições requer
\[
R_{247}<U_4.
\]
Pela identidade anterior, isso implica \(E_{146}<0\). Portanto,
\[
\boxed{E_{247}<0\Longrightarrow E_{146}<0.}
\]

Esta é uma implicação necessária adicional, obtida da interseção dos limites, e não apenas da comparação dos sinais dos determinantes isoladamente.

### Atualização da enumeração combinatória

A nona regra foi acrescentada ao verificador \`M7/verificadores/reconstruir_regras_sinais_externos.py\`. A enumeração dos 1.024 vetores, aplicando cumulativamente as nove regras, resulta em:

| Regras aplicadas | Assinaturas sobreviventes |
|---:|---:|
| 1–8 | 157 |
| 1–9 | **101** |

A contagem 101 é um teto combinatório após nove condições necessárias. Não é uma contagem de sistemas semialgebricamente viáveis, pois as demais comparações de limites, as condições constantes completas e a interioridade geométrica ainda precisam ser satisfeitas.


## Décima implicação necessária: E137 negativo força E136 negativo

O determinante externo é
\[
E_{137}=-c.
\]
Logo, \(E_{137}<0\) equivale a \(c>0\).

A primeira cadeia fornece o limite superior
\[
c<U_1,\qquad U_1=\frac{bv}{s}.
\]
Se \(c>0\) e \(c<U_1\), necessariamente \(U_1>0\). Como \(v>s>0\), isso implica \(b>0\). Mas \(E_{136}=-b\), portanto
\[
\boxed{E_{137}<0\Longrightarrow E_{136}<0.}
\]

Esta implicação decorre da interseção entre o sinal de \(E_{137}\) e um limite obrigatório da cadeia; não depende de estimativa numérica.

### Atualização da enumeração

A décima regra foi acrescentada ao verificador \`M7/verificadores/reconstruir_regras_sinais_externos.py\`. A enumeração exata dos 1.024 vetores, aplicando cumulativamente as dez regras, fornece:

| Regras aplicadas | Assinaturas sobreviventes |
|---:|---:|
| 1–8 | 157 |
| 1–9 | 101 |
| 1–10 | **91** |

O número 91 é somente um limite superior combinatório para as assinaturas ainda não contraditas pelas dez implicações necessárias. Não é uma classificação de viabilidade semialgébrica nem uma prova de que qualquer uma dessas assinaturas seja realizável.


## Décima primeira e décima segunda implicações: sinais de E157 e E357 determinados por E135 e E137 em dois setores

Temos
\[
E_{135}=-a,\qquad E_{137}=-c,
\]
e
\[
E_{157}=av-cr,\qquad E_{357}=(v-1)a-(r-1)c.
\]
A normalização impõe \(r>1\) e \(v>r\), portanto todos os coeficientes \(v,r,v-1,r-1\) são positivos.

**Setor A:** se \(E_{135}<0\) e \(E_{137}>0\), então \(a>0\) e \(c<0\). Consequentemente,
\[
E_{157}=av-cr>0,\qquad E_{357}=(v-1)a-(r-1)c>0.
\]
Logo,
\[
\boxed{E_{135}<0,\ E_{137}>0
\Longrightarrow E_{157}>0,\ E_{357}>0.}
\]

**Setor B:** se \(E_{135}>0\) e \(E_{137}<0\), então \(a<0\) e \(c>0\). Portanto,
\[
E_{157}=av-cr<0,\qquad E_{357}=(v-1)a-(r-1)c<0.
\]
Logo,
\[
\boxed{E_{135}>0,\ E_{137}<0
\Longrightarrow E_{157}<0,\ E_{357}<0.}
\]

As duas implicações são diretas, estritas e não dependem das demais condições das cadeias. Foram acrescentadas como regras 11 e 12 ao verificador.

### Enumeração após doze regras necessárias

A enumeração exata dos 1.024 vetores, com aplicação cumulativa das doze regras, fornece:

| Regras aplicadas | Assinaturas sobreviventes |
|---:|---:|
| 1–10 | 91 |
| 1–11 | 83 |
| 1–12 | **63** |

O total 63 é apenas o número de vetores de sinais que não contradizem as doze implicações necessárias. Ainda não é uma classificação de viabilidade: as condições independentes de \(c\), as comparações restantes entre limites e a interioridade dos segmentos continuam pendentes.


## ERRATA — retirada da implicação E247<0 => E146<0 e contagem corrigida

A implicação registrada anteriormente
\[
E_{247}<0\Longrightarrow E_{146}<0
\]
é **falsa** e foi retirada do verificador. O erro está na identidade usada para comparar a raiz \(R_{247}\) com o limite \(U_4\). A expansão correta é
\[
R_{247}-U_4
=
-\frac{(q-v)\,[\,b(p-q)-hp+hs+q-s\,]}
{(p-q)(q-s)}.
\]
O fator exterior é positivo sob \(0<p<1<q<s<v\), mas o sinal do termo entre colchetes não é determinado pelo sinal isolado de
\[
E_{146}=hs-qb.
\]
Logo, não se pode deduzir \(E_{146}<0\) a partir de \(E_{247}<0\).

**Contraexemplo racional exato:** a testemunha de assinatura
\[
(E_{135},E_{136},E_{137},E_{146},E_{147},E_{157},E_{246},E_{247},E_{257},E_{357})
=(+,-,-,+,+,-,-,-,-,-)
\]
tem os 25 termos orientados das cadeias estritamente positivos e os sinais externos indicados. Nela \(E_{247}<0\), \(E_{146}>0\) e \(R_{247}<c<U_4\), portanto a configuração satisfaz simultaneamente o sinal externo e o limite da cadeia. Isso refuta a implicação sem depender de arredondamentos.

### Recontagem após a correção

O verificador agora contém onze regras necessárias válidas: as oito regras iniciais, a antiga regra 10, e as antigas regras 11 e 12. A antiga regra 9 foi removida. A enumeração cumulativa dos 1.024 vetores passa a ser:

| Regras válidas aplicadas | Assinaturas restantes |
|---:|---:|
| 1 | 640 |
| 1–2 | 512 |
| 1–3 | 384 |
| 1–4 | 288 |
| 1–5 | 240 |
| 1–6 | 215 |
| 1–7 | 185 |
| 1–8 | 157 |
| 1–9 | 137 |
| 1–10 | 125 |
| 1–11 | **97** |

A enumeração exata encontrou testemunhas racionais para 63 dessas 97 assinaturas; as 34 restantes não foram eliminadas nem certificadas como realizáveis nesta etapa. As 63 testemunhas satisfazem exatamente as 25 desigualdades orientadas das cadeias e os dez sinais externos, por substituição racional na definição dos determinantes.

**Status corrigido:** 97 assinaturas passam pelo filtro de onze implicações necessárias; 63 delas já têm testemunhas racionais exatas. Nenhuma dessas contagens, isoladamente, classifica componentes globais ou substitui a auditoria completa da admissibilidade geométrica.


### Coordenadas exatas do contraexemplo da errata

Na normalização geral, tome
\[
\begin{aligned}
(p,q,r,s,v,h,a,b,c)=\bigg(&
\frac{350025383}{992501842},
\frac{2310896086}{963469589},
\frac{2254507193}{692045625},
\frac{2238238623}{504510616},
\frac{4766537263}{923529714},\\
&\frac{667548524}{458931331},
-\frac{960824403}{925482650},
\frac{1569905559}{640795778},
\frac{1756479519}{664220072}
\bigg).
\end{aligned}
\]
A substituição racional exata fornece a assinatura
\[
(+,-,-,+,+,-,-,-,-,-).
\]
Em particular, \(E_{146}>0\) e \(E_{247}<0\). Além disso, as diferenças exatas são
\[
c-R_{247}
=
\frac{158615396025498907002175838970638012301237877}
{275373822603950318586011007528798407400007800}>0,
\]
e
\[
U_4-c
=
\frac{1017909822904815381285695980841327900570545686358655}
{6382222342426117350982392769937406478653949922683608}>0.
\]
Portanto, \(R_{247}<c<U_4\) é estrito, como exigido. Este é o contraexemplo racional explícito que invalida a antiga regra 9.


## Recuperação da redução para 80: implicação correta via U2

A errata anterior retirou corretamente a afirmação falsa \(E_{247}<0\Rightarrow E_{146}<0\), que havia sido associada por engano à comparação com \(U_4\). Entretanto, a comparação de \(R_{247}\) com **\(U_2\)** produz uma implicação diferente e válida:
\[
R_{247}-U_2
=\frac{v-p}{(q-p)(s-p)}E_{246}.
\]
Sob \(0<p<1<q<r<s<v\), o fator é estritamente positivo.

Se \(E_{247}<0\), então \(c>R_{247}\). A cadeia impõe \(c<U_2\). Logo \(R_{247}<U_2\), o que implica \(E_{246}<0\). Portanto,
\[
\boxed{E_{247}<0\Longrightarrow E_{246}<0.}
\]

Esta é a décima segunda regra do verificador corrigido. Ela não recupera a regra falsa envolvendo \(E_{146}\); usa o determinante \(E_{246}\) e o limite \(U_2\).

### Contagem corrigida do filtro

Com as onze regras válidas anteriores e esta nova implicação, a enumeração exata dos 1.024 vetores resulta em:

| Regras aplicadas | Assinaturas restantes |
|---:|---:|
| 1–8 | 157 |
| 1–9 | 137 |
| 1–10 | 125 |
| 1–11 | 97 |
| 1–12 | **80** |

As 63 testemunhas racionais exatas encontradas anteriormente pertencem a esse conjunto de 80. Restam 17 assinaturas sem testemunha nesta busca; isso não é certificado de inviabilidade. O filtro de 80 é combinatório e necessário, não uma classificação semialgébrica completa.


## Décima terceira à décima quinta implicações: ordenação adicional das seis raízes

As três relações abaixo usam condições constantes estritamente positivas das cadeias. Como os seis determinantes externos dependentes de \(c\) têm coeficiente negativo, \(E_{ijk}>0\iff c<R_{ijk}\) e \(E_{ijk}<0\iff c>R_{ijk}\).

### Regra 13 — \(E_{247}<0\Rightarrow E_{257}<0\)

A comparação exata é
\[
R_{247}-R_{257}
=\frac{v-p}{(q-p)(r-p)}\,C_{2:245},
\]
onde
\[
C_{2:245}=h(r-p)-a(q-p)-(r-q)>0.
\]
Todos os fatores do quociente são positivos, logo \(R_{247}>R_{257}\). Se \(E_{247}<0\), então \(c>R_{247}>R_{257}\), portanto \(E_{257}<0\).

### Regra 14 — \(E_{147}<0\Rightarrow E_{157}<0\)

Temos
\[
R_{147}-R_{157}
=\frac{v}{qr}(hr-aq)
=\frac{v}{qr}C_{1:145}>0,
\]
pois \(C_{1:145}=hr-aq>0\). Assim, \(E_{147}<0\) implica \(c>R_{147}>R_{157}\), logo \(E_{157}<0\).

### Regra 15 — \(E_{257}>0\Rightarrow E_{357}>0\)

A identidade é
\[
R_{257}-R_{357}
=\frac{r-v}{(r-p)(r-1)}\,C_{3:235},
\]
com
\[
C_{3:235}=a(1-p)+r-1>0.
\]
Como \(r-v<0\) e os denominadores são positivos, \(R_{257}<R_{357}\). Se \(E_{257}>0\), então \(c<R_{257}<R_{357}\), portanto \(E_{357}>0\).

### Enumeração após quinze implicações

A enumeração exata dos 1.024 vetores, aplicando as quinze regras em ordem, resulta em:

| Regras aplicadas | Assinaturas restantes |
|---:|---:|
| 1–8 | 157 |
| 1–9 | 137 |
| 1–10 | 125 |
| 1–11 | 97 |
| 1–12 | 80 |
| 1–13 | 69 |
| 1–14 | 68 |
| 1–15 | **63** |

A busca racional independente encontrou testemunhas para exatamente essas 63 assinaturas: cada testemunha foi convertida em frações e verificada por substituição exata nos 25 termos orientados das cadeias e nos dez determinantes externos. Assim, no problema algébrico de sinais desta normalização, as 63 assinaturas sobreviventes têm testemunhas racionais; as outras 961 são excluídas pelas quinze implicações necessárias.

**Escopo:** este resultado classifica os padrões de sinais dos 35 determinantes sob a normalização e as cadeias fixadas. A conclusão não substitui a prova separada de que essa normalização cobre todos os tipos de ordem geométricos relevantes, nem a auditoria de interioridade dos cruzamentos nos segmentos finitos da trajetória.
