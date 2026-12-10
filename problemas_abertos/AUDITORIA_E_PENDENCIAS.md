# Auditoria e pendências

## Prioridade imediata — M=7 geral

As expressões da normalização por tipos de ordem ainda não são confiáveis. Recalcular a partir da definição:
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i)
]
para
[
Q_1=(0,0),Q_2=(p,1),Q_3=(1,0),Q_4=(q,h),
Q_5=(r,a),Q_6=(s,b),Q_7=(v,c).
]

Checklist obrigatório:
- [ ] Construir os 35 determinantes com SymPy.
- [ ] Validar os 25 termos das cinco cadeias.
- [ ] Validar os dez determinantes fora das cadeias.
- [ ] Resolver cada desigualdade em (c) sem perder o sentido ao dividir.
- [ ] Verificar que os denominadores são positivos sob (0<p<1<q<r<s<v).
- [ ] Fatorar cada diferença entre limites e confirmar o sinal.
- [ ] Só depois simplificar a condição de existência de (c).

Há suspeitas explícitas de erro em C2/C4/C5 e em sinais de algumas comparações (L_i-U_j). Fórmulas anteriores não devem ser reutilizadas sem teste.

## M=7 simétrico

- [ ] Recuperar `auditoria_M7_M7.zip` e conferir os três artefatos.
- [ ] Reexecutar as 1024 assinaturas com código versionado.
- [ ] Validar as 63 testemunhas racionais de cada orientação global.
- [ ] Validar os 961 certificados de inviabilidade.
- [ ] Confirmar que as condições de interioridade correspondem exatamente à geometria dos segmentos.
- [ ] Distinguir o número de assinaturas da contagem de componentes conexas.
- [ ] Não declarar que 126 é o total global.

## Outros resultados

- [ ] Consolidar a construção completa de M=5 com todas as coordenadas.
- [ ] Arquivar a família de M=4 e a verificação direta de admissibilidade.
- [ ] Escrever provas completas do resultado geral em arquivo dedicado.
- [ ] Criar testes automatizados independentes para determinantes, cruzamentos próprios e ausência de concorrência tripla.

## Regra

Qualquer correção deve preservar o histórico: registrar a fórmula anterior, a fórmula corrigida, a causa do erro e o teste que detectou a divergência.