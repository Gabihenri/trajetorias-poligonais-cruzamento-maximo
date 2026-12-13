# M8 — Caso A3b: exclusão por cone positivo dos cruzamentos com S1 e S2

## Hipóteses do ramo

Considera-se o Caso A3b:
- S1* e S2* são não degenerados e têm a mesma direção orientada;
- S7* é não degenerado;
- o padrão angular-limite rígido exige que S7* tenha direção 3π/4, transversal à direção 0 de S1*,S2*;
- em cada trajetória finita, S7 cruza propriamente S1 e S2.

## Identidade dos pontos de cruzamento

Defina:
[
u_1=P_1-P_0,qquad u_2=P_2-P_1.
]
Como os cruzamentos são próprios, existem parâmetros alpha,etain(0,1) tais que:
[
X_{17}=P_1-alpha u_1,qquad
X_{27}=P_1+eta u_2.
]
Subtraindo:
[
oxed{X_{27}-X_{17}=alpha u_1+eta u_2.}
]
Como X17 e X27 são pontos distintos de S7, o vetor à direita é não nulo e paralelo ao suporte de S7.

## Lema do cone positivo

Se u1^(n) e u2^(n) convergem para vetores não nulos na mesma direção orientada d, então, para quaisquer coeficientes positivos alpha_n,beta_n:
[
alpha_nu_1^{(n)}+eta_nu_2^{(n)}
]
tem direção que converge para d, desde que o vetor soma seja não nulo.

Justificativa: escolha um funcional linear ell com ell(d)>0. Para n grande, ell(u1^(n)) e ell(u2^(n)) são positivos e as componentes transversais relativas a ell tendem uniformemente a zero. A razão entre componente transversal e componente longitudinal da combinação positiva é limitada pelo máximo das razões correspondentes dos dois vetores. Logo, tende a zero, independentemente das taxas alpha_n,beta_n.

## Contradição

Aplicando o lema à identidade dos cruzamentos, a direção do suporte de S7 deve convergir para a mesma direção orientada de u1*,u2*.

Mas o padrão angular-limite rígido estabelece:
[
	heta_1^*=	heta_2^*=0pmod{2pi},
qquad
	heta_7^*=3pi/4pmodpi.
]
Essas direções não são paralelas. Contradição.

## Conclusão

O ramo A3b, no qual S7* é não degenerado e S1*,S2* têm a mesma orientação vetorial, é impossível.

A conclusão depende crucialmente de "mesma orientação" significar mesma orientação vetorial dos segmentos dirigidos P0→P1 e P1→P2, não apenas paralelismo como retas não orientadas. Se a classificação anterior de Caso A usou "mesma orientação" apenas no sentido não orientado, esta prova não se aplica sem separar os dois sinais possíveis.

## Próxima verificação obrigatória

Auditar a definição formal de Caso A nos documentos-base: confirmar se u1* e u2* são paralelos com o mesmo sentido ou se apenas suas direções módulo π coincidem. A exclusão é rigorosa sob a primeira interpretação; não deve ser promovida a exclusão geral antes dessa verificação.
