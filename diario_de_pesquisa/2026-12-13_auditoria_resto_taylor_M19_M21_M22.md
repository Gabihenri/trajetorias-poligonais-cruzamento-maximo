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
