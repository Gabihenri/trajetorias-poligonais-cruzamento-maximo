# M8 — cruzamento (1,6) no ramo p>0: formulas e desigualdades

## 1. Parametros

No ramo sobrevivente:
[
p>0,quad h=X-1+a>0,quad q=-\lambda\rho X,quad \lambda>1.
]
Para o sexto vetor central:
[
v_6=(-A,-B),quad A=\frac{ea}{f}>0,quad B=\frac{1-eb}{f}>0.
]
O deslocamento entre os inicios de S1 e S6 e
[
R_{16}=v_1+v_2+v_3+v_4+v_5
=(p-X+1-a, q+\rho X-b+1).
]
Como (p-X+1-a=p-h), a primeira coordenada e (p-h>0).

## 2. Denominador

[
D_{16}=[v_1,v_6]=qA-pB
=-\lambda\rho XA-pB<0.
]
Logo o sinal do denominador esta determinado no ramo positivo.

## 3. Numeradores

Escreva
[
U=[R_{16},v_6]
=-B(p-h)+A(1-b-(\lambda-1)\rho X),
]
[
V=[R_{16},v_1]
=\rho X(\lambda h-p)-p(1-b).
]
Os parametros sao
[
s_{16}=U/D_{16},qquad t_{16}=V/D_{16}.
]
Como (D_{16}<0), a condicao (0<s_{16},t_{16}<1) equivale exatamente a
[
oxed{D_{16}<U<0,qquad D_{16}<V<0.}
]
Ou, em desigualdades separadas:
[
U<0,quad U-D_{16}>0,quad
V<0,quad V-D_{16}>0.
]

## 4. Consequencia da condicao V<0

[
V=\rho X(\lambda h-p)-p(1-b).
]
Se (p\ge\lambda h), entao (V<0) automaticamente.
Se (h<p<\lambda h), a condicao equivale a
[
oxed{
\rho<\frac{p(1-b)}{X(\lambda h-p)}.
}
]
Portanto (V<0) fornece apenas uma cota superior para ρ neste subramo.

A outra condicao (V-D_{16}>0) e
[
\rho X(\lambda h-p)-p(1-b)
+\lambda\rho XA+pB>0,
]
isto e,
[
oxed{
\rho X(\lambda h-p+\lambda A)>p(1-b-B).
}
]
Nao se deve atribuir sinal a (1-b-B) sem uma condicao adicional: (B=(1-eb)/f) nao garante universalmente (B\lessgtr1-b).

## 5. Consequencia da condicao U<0

[
U=-B(p-h)+A(1-b-(\lambda-1)\rho X).
]
Como (A,B>0) e (p-h>0), (U<0) equivale a
[
oxed{
A(1-b-(\lambda-1)\rho X)<B(p-h).
}
]
Se o termo entre parenteses for nao positivo, a condicao e automatica. Se positivo, ela impõe uma cota inferior para (p-h), ou uma cota superior para A/B; nao fornece isoladamente uma cota inferior para ρ.

A condicao (U-D_{16}>0) equivale a
[
-B(p-h)+A(1-b-(\lambda-1)\rho X)
+\lambda\rho XA+pB>0.
]
Agrupando:
[
oxed{
B(h-b)+A(1-b)+\rho XA(\lambda-(\lambda-1))>0
}
]
e portanto
[
oxed{
B(h-b)+A(1-b)+\rho XA>0.
}
]
Esta simplificacao e exata.

## 6. Conclusao

No ramo (p>0), o denominador de (1,6) e estritamente negativo. A incidencia propria se reduz as quatro desigualdades acima. Uma delas, (V<0), pode impor uma cota superior adicional para ρ quando (p<\lambda h). A condicao (U-D_{16}>0) simplifica para
[
B(h-b)+A(1-b)+\rho XA>0.
]
Ainda nao surge contradicao geral; o sinal de (1-b-B) e a relacao entre (A,B) e os parametros centrais precisam ser incorporados.

## 7. Proximo passo

Substituir (A=ea/f), (B=(1-eb)/f) nas condicoes de (1,6), usando tambem as identidades centrais exatas, e testar se (U-D_{16}>0) ou (V-D_{16}>0) fornece a obstrucao que falta.
