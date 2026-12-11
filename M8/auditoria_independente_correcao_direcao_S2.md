# Auditoria independente da família-limite de M8 — correção e fechamento

**Status:** família corrigida; certificado simbólico aprovado.

## 1. Erro identificado e corrigido

Na versão anterior, a diferença vertical dos vetores de perturbação era
[
U_{2,y}-U_{1,y}=0.614555-0.606672=0.007883.
]
Como (S_2) colapsa na configuração-base, sua direção-limite é determinada por (U_2-U_1), não pelo segmento-base degenerado. A inclinação residual impedia que a família anterior alcançasse (sqrt2/2).

## 2. Correção exata

Foi alterado o segundo componente de (U_2), impondo
[
U_{2,y}=U_{1,y}=rac{37917}{62500}.
]
Assim,
[
U_2-U_1=left(rac{3985648}{10^6},0ight),
qquad
S_2(arepsilon)=left(rac{3985648}{10^6}arepsilon,0ight).
]
Logo (S_2) é exatamente horizontal para todo (arepsilon>0).

## 3. Auditoria simbólica exata da família corrigida

O verificador atualizado usa aritmética racional/SymPy. Execução independente concluída com sucesso:

- 21 pares não consecutivos;
- 42/42 produtos de separação lateral têm primeiro coeficiente não nulo negativo;
- 210/210 comparações certificam que os 21 pontos de cruzamento são dois a dois distintos;
- 126/126 determinantes excluem que uma terceira reta-suporte passe por qualquer cruzamento;
- 7/7 determinantes excluem colinearidade de segmentos consecutivos;
- os oito segmentos são não degenerados para todo (arepsilon>0) suficientemente pequeno;
- a identidade exata de (S_2) foi verificada.

Como há apenas um número finito de polinômios envolvidos, os sinais e não anulamentos valem simultaneamente em algum intervalo (0<arepsilon<arepsilon_0).

## 4. Consequência angular

As oito direções-limite, módulo (pi), são exatamente
[
(0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4).
]
Cada classe aparece somente em um par consecutivo. Todo par não consecutivo tem separação angular-limite (pi/4) ou (pi/2). Portanto
[
lim_{arepsilon	o0^+}a(P(arepsilon))
=min{sin(pi/4),sin(pi/2)}
=rac{sqrt2}{2}.
]
Isso prova (A_8gesqrt2/2). Com a cota superior angular anteriormente registrada (A_8lesqrt2/2), segue (A_8=sqrt2/2).

A não atingibilidade decorre do argumento em `M8/nao_atingibilidade_limite_sqrt2_2.md), sob a convenção que proíbe sobreposição colinear de segmentos consecutivos.

## 5. Classificação e ressalvas

- Família admissível: **provada por certificado polinomial exato**.
- Limite inferior angular: **provado**.
- Igualdade (A_8=sqrt2/2): **segue da cota superior anterior**.
- Não atingibilidade: **segue do argumento geométrico anterior**, cuja hipótese sobre segmentos consecutivos deve ser mantida explicitamente.
- Esta auditoria não substitui uma revisão independente da prova da cota superior angular; essa demonstração permanece como próxima verificação lógica antes de submissão científica.

## 6. Arquivos atualizados

- `M8/verificadores/verificar_familia_limite_A8.py`
- `M8/construcao_limite_A8_raiz2_sobre_2_nao_atingido.md`

A versão anterior com inclinação residual em (S_2) foi substituída. A correção é essencial e não altera os outros vetores de perturbação.
