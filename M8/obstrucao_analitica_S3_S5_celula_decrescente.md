# M8 — obstrução analítica de S3∩S5 na célula decrescente

## Teorema

No ramo parametrizado com
[
H_3<0,quad r_4>r_5>0,quad q_4>0,quad V>q_4,
]
se (D_5<0), então a interseção dos suportes de (S_3) e (S_5) satisfaz
[
H_{35}>H_4.
]
Consequentemente, ela não pertence ao interior de (S_5), cujo extremo superior vertical é (H_4). Logo, (S_3) e (S_5) não podem cruzar propriamente.

## Demonstração

Use
[
s_j=q_jr_j,quad h=H_3,quad
D_5=h(r_4-r_5)+Vr_5-s_4,
]
[
N_5=hVr_4-hs_5-Vs_4+Vs_5,quad H_{35}=N_5/D_5,
]
e
[
H_4=\frac{s_4-s_5}{r_4-r_5}.
]
Por expansão e fatoração exatas,
[
H_{35}-H_4
=\frac{r_4(V-q_4)(H_4-h)}{-D_5}.
]
Verificação da fatoração: antes de simplificar, o numerador é
[
r_4(V-q_4)igl(s_4-s_5-h(r_4-r_5)igr),
]
e (s_4-s_5=(r_4-r_5)H_4).

Como (r_4>0), (V>q_4), (H_4>0>h) e (D_5<0), todos os fatores do quociente são estritamente positivos. Assim (H_{35}-H_4>0).

Para que (S_3\cap S_5) seja próprio, é necessário (D_5<0), pois
[
H_{35}-V=\frac{(V-h)r_5(V-q_5)}{D_5}
]
e (V>h), (r_5>0), (V>q_5). Portanto, se (D_5\ge0), a interseção não fica abaixo de (V); se (D_5<0), a identidade acima a coloca acima de (H_4). Em ambos os casos não há cruzamento próprio de (S_3,S_5) dentro dos segmentos.

## Alcance lógico

A obstrução vale para toda a célula de ordem estritamente decrescente (r_4>r_5), sob as hipóteses do ramo (H_3<0), (H_4>0), (V>q_4,q_5). Não depende da testemunha racional específica nem das demais desigualdades dos seis cruzamentos finais.

Ainda não elimina:
- outras ordens totais dos (r_j);
- paredes (r_4=r_5) ou outras igualdades de direções;
- outros ramos de degeneração-limite;
- o problema M8 global.

Próxima tarefa: estender a comparação (H_{35}-H_4) às 20 células de ordem angular, verificando em quais delas a obstrução tem sinal fixo e tratando separadamente as paredes.
