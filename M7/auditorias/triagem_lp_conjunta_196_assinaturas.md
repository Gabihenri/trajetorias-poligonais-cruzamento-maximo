# Triagem LP conjunta das assinaturas de M=7 com inclinações fixas

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Escopo

Considera-se exclusivamente a subfamília com inclinações duais fixadas em
\[
t=(0,1,2,3,4,5,6).
\]
O universo analisado é o fecho por simetria dos 138 padrões permitidos pelo
filtro combinatório F138, totalizando 196 assinaturas. Para cada assinatura
foram testadas as duas orientações internas já identificadas como viáveis
na ordem crescente:
\[
(0,1,0,1,0),\qquad (1,0,1,0,1).
\]

## Formulação da triagem

Para cada par assinatura–orientação, foram reunidas em um único sistema
linear as 40 desigualdades estritas de interioridade e as dez condições
de sinal dos determinantes externos. Como todas são homogêneas, a existência
de uma solução estritamente positiva para as 50 formas lineares equivale,
em aritmética exata, à existência de uma solução após reescala com margem
comum pelo menos 1. A triagem numérica resolve, portanto, sistemas
\[
A z\geq \mathbf 1
\]
com sete variáveis livres.

O script `M7/verificadores/triagem_lp_conjunta_196_assinaturas.py`
reproduz a enumeração e usa SciPy/HiGHS. Ele também compara o conjunto
numérico de assinaturas viáveis com as 67 assinaturas da tabela racional.

## Resultado da execução nesta sessão

- 138 padrões em F138;
- 196 padrões no fecho simétrico;
- 392 problemas lineares resolvidos (196 × 2);
- 69 pares padrão–orientação numericamente viáveis;
- 67 assinaturas externas distintas numericamente viáveis;
- exatamente duas assinaturas aparecem viáveis nas duas orientações:
  `++++++++++` e `----------`;
- o conjunto das 67 assinaturas numericamente viáveis coincide com
  `M7/67_testemunhas_t_crescente.csv`.

A contagem 69 não representa 69 assinaturas: duas assinaturas têm duas
orientações internas viáveis, daí 69 pares e 67 assinaturas distintas.

## Interpretação e limites

A coincidência entre a triagem LP e a tabela racional é uma verificação
cruzada computacional útil para a subfamília de inclinações fixas. As 67
assinaturas da tabela possuem testemunhas racionais e são verificáveis
exatamente pelo script `verificar_67_testemunhas_t_crescente.py`.

**Não** se conclui que as outras 129 assinaturas sejam impossíveis, nem
mesmo para as inclinações fixas: a ausência de solução reportada pelo
solver é um resultado numérico, não um certificado formal de inviabilidade.
Tampouco se conclui impossibilidade para inclinações crescentes arbitrárias.
Para elevar as exclusões a provas, será necessário produzir certificados
racionais de Gordan (ou outro certificado exato verificável) para cada
sistema inviável e documentar separadamente a validade desses certificados.

## Reprodutibilidade

O script é uma triagem independente e não substitui o verificador racional
das 67 testemunhas. A execução registrada nesta auditoria ocorreu nesta
sessão com SciPy/HiGHS; o script foi publicado para reprodução, mas não
foi executado em GitHub Actions nesta etapa.
