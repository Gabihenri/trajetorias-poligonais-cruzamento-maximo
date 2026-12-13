# M8 — substituicao central na faixa de rho: cota explicita e compatibilidade

## 1. Desigualdade a analisar

Da incidencia (2,6), com (X=-x>0), ρ=y/X>0:
[
(1-a-A)\rho < B+b-1.
]
Usamos as identidades centrais exatas
[
A=\frac{ea}{f},\qquad B=\frac{1-eb}{f},
qquad d(1-eb)=f(1-b).
]

## 2. Simplificacao exata do lado direito

Da segunda identidade central,
[
\frac{1-eb}{f}=\frac{1-b}{d}.
]
Logo:
[
B+b-1=\frac{1-b}{d}+b-1
=\frac{(1-b)(1-d)}{d}.
]
Portanto:
[
oxed{
B+b-1=\frac{(1-b)(1-d)}{d}>0.
}
]
A positividade nao e uma hipotese adicional: decorre de (0<b,d<1).

## 3. Cota explicita para rho

Perto do limite, (1-a-A>0), pois (a,A\to0). Assim:
[
\boxed{
0<\rho<
\frac{(1-b)(1-d)}
{d\left(1-a-\frac{ea}{f}\right)}.
} 	ag{U26}
]
Com a cota de (2,4)/(2,5):
[
\boxed{
0<\rho<
\min\left\{
\frac{b}{1-a},
\frac{(1-b)(1-d)}
{d\left(1-a-\frac{ea}{f}\right)}
\right\}.
}
]
Essa faixa e nao vazia para todo conjunto de parametros centrais suficientemente proximo do limite, porque ambos os limites superiores sao positivos.

## 4. Relacao entre as escalas b e 1-d

Da identidade (d(1-eb)=f(1-b)):
[
1-d=\frac{1-eb-f(1-b)}{1-eb}
=\frac{(1-f)+b(f-e)}{1-eb}.
]
Assim:
[
\boxed{
1-d=\frac{(1-f)+b(f-e)}{1-eb}.
}
]
Como (d<1), o numerador e positivo. A cota (U26) depende da escala combinada de (1-f) e (b(f-e)), nao apenas de b.

## 5. Conclusao logica

A substituicao nao gera contradicao. Ao contrario, demonstra que a desigualdade de (2,6) e compativel com as duas incidencias anteriores no nivel dessas tres condicoes: basta escolher ρ positivo suficientemente pequeno, respeitando as cotas acima. Isso nao prova que o conjunto completo de 21 cruzamentos seja realizavel; apenas mostra que as incidencias (2,4), (2,5), (2,6) isoladas nao eliminam o estrato.

Nao se deve usar a ausencia de contradicao local como prova de existencia global.

## 6. Proximo passo

A informacao util agora e a escala superior de ρ. Combinar a cota U26 com as incidencias (1,4), (1,5), (1,6) ou com as condicoes do bloco final para obter uma cota inferior independente para ρ. Uma cota inferior maior que U26 produziria uma obstrucao genuina.
