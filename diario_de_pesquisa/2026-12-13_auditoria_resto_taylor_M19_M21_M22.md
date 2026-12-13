# Auditoria dos limitadores trigonométricos — M19, M21 e M22

Data: 13/12/2026
Branch: integracao/quarto-publicacoes

## Falha metodológica identificada

Os verificadores M19, M21 e M22 empregavam uma soma de Taylor alternada direta para cos(x), reduzindo x ao intervalo [0, pi/2]. Nesse intervalo, os módulos dos termos iniciais da série do cosseno não são necessariamente decrescentes: por exemplo, em x próximo de pi/2, x^2/2 pode exceder 1. Portanto, não se pode invocar diretamente o critério do resto de séries alternadas desde o primeiro termo para justificar os limites inferiores/superiores implementados.

Isso não prova que os candidatos geométricos estejam incorretos nem que os resultados numéricos falhem. Significa que os certificados anteriores não estavam justificados pelo argumento declarado.

## Correção aplicada

Nos três verificadores, o cosseno foi substituído pela identidade
cos(x)=sin(pi/2-x), com propagação intervalar racional dos limites de pi e uso da série alternada do seno em [0, pi/2], onde os termos decrescem.

Arquivos corrigidos:
- M19/verificadores/verificar_M19_intervalos_racionais.py
- M21/verificadores/verificar_M21_intervalos_racionais.py
- M22/verificadores/verificar_M22_candidato_intervalar.py

## Estado após a correção

A alteração do código, por si só, não é um novo certificado. É necessário executar cada arquivo corrigido e registrar a saída integral, versão do Python, hash SHA-256 do arquivo executado e margens recalculadas.

Até essa execução:
- M19: construção e resultado anteriormente reportados; certificado intervalar sob revalidação.
- M21: construção e resultado anteriormente reportados; certificado intervalar sob revalidação.
- M22: cota superior e prova de não atingibilidade permanecem independentes do verificador; a testemunha com valor sin(99*pi/1100) permanece candidata até a reexecução corrigida.

Não usar as antigas margens como se fossem margens já revalidadas.

## Próxima etapa

1. Executar M19, M21 e M22 em ambiente limpo.
2. Se algum teste falhar, localizar a desigualdade e corrigir a construção, não relaxar o teste.
3. Se todos passarem, publicar novos logs de execução e atualizar o índice mestre.
4. Depois, investigar a família perturbativa de M22. A continuidade para epsilon tendendo a zero é um problema distinto da certificação de uma única testemunha.


## Segunda revisão: ângulos de fronteira

Na correção inicial, também foi necessário isolar os argumentos exatamente iguais a 0 e pi/2. Nesses casos, os valores trigonométricos são agora inseridos exatamente:
- sin(0)=0, cos(0)=1;
- sin(pi/2)=1, cos(pi/2)=0.

Isso evita depender de monotonicidade em um intervalo de argumento cuja extremidade racional aproximada pode ultrapassar ligeiramente pi/2.

## Integração contínua

Foi criado o workflow `.github/workflows/verify-angle-certificates.yml`, que executa em Python 3.13 os verificadores M19, M21 e M22 em sequência.

Execução mais recente observada:
- workflow run: https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064014196
- estado na última consulta: em andamento, etapa M19 ainda executando; M21 e M22 aguardando.

Não há ainda conclusão de aprovação ou falha. Os resultados permanecem sob revalidação até a conclusão do workflow e inspeção das saídas.


## Primeira reexecução automatizada concluída

A execução GitHub Actions run 49063980527, no commit c301084310c5ea779645792592f071c9150ad5cc, terminou com conclusão `success`.

Saídas:
- M19: PASS; 969/969 determinantes; 272/272 ordenações; extremos t=-10 e t=10 certificados. Margem determinantal inferior 0.0108017143598.
- M21: PASS; 1330/1330 determinantes; 684/684 ordenações; 76/76 condições extremas. Margens inferiores 0.0142497992057608, 15.3062173840899 e 0.308965837074767.
- M22: PASS; 1540/1540 determinantes; 760/760 ordenações; 80/80 condições extremas. Margens inferiores 0.0138914012668082, 10.6340707737586 e 0.214234626776742.

Link da execução: https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49063980527

Essa execução já continha a substituição da série direta do cosseno por cos(x)=sin(pi/2-x). Ela antecede os commits que passaram a tratar explicitamente os argumentos extremos 0 e pi/2. Três execuções adicionais, disparadas por esses commits posteriores, ainda estavam em andamento na última consulta. Portanto, o primeiro conjunto corrigido passou; a versão mais recente com casos extremos exatos aguarda confirmação própria.


## Reexecução da versão mais recente — concluída

A execução correspondente ao commit `a7942b67e70e89773d995ba9c213826eba0d6f3a`, que inclui também os casos exatos dos ângulos 0 e pi/2, terminou com sucesso:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064019662

Resultados da versão mais recente:
- M19: PASS; 969/969 determinantes, 272/272 ordenações; margem determinantal inferior 0.0108017143598.
- M21: PASS; 1330/1330 determinantes, 684/684 ordenações, 76/76 condições extremas; margem determinantal inferior 0.00675866217664444.
- M22: PASS; 1540/1540 determinantes, 760/760 ordenações, 80/80 condições extremas; margem determinantal inferior 0.0138914012668082.

A margem mínima de determinantes de M21 mudou em relação à execução anterior (0.0142497992 para 0.00675866218) após o tratamento exato dos extremos. Continua estritamente positiva e o verificador passou. Devemos usar o valor da execução mais recente, não o histórico anterior.

Conclusão operacional: os três verificadores corrigidos, incluindo o tratamento exato das fronteiras, passaram em CI. Isso revalida as realizações M19 e M21 e a admissibilidade da testemunha M22. O valor exato do supremo M22, porém, continua em aberto.
