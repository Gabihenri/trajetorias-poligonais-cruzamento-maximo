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
