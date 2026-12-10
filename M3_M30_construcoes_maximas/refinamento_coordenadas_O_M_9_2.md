# Refinamento da escala das coordenadas: crescimento O(M^(9/2))

**Data:** 10/12/2026. **Status:** corolário demonstrado da prova universal.

## Estimativa mais precisa de D2

Na expressão
D2=(q2-q1)(p3 s3-p1 s1)-(q3-q1)(p2 s2-p1 s1),
temos, para u,v em {0,...,M},
q=(u+v)^2-uv=u^2+uv+v^2, logo 0<=q<=3M^2.
Também 0<=p s=uv(u+v)<=2M^3.
Consequentemente, |qj-qi|<=3M^2 e |pjsj-pisi|<=2M^3. Cada produto em D2 tem módulo <=6M^5 e, portanto,
|D2|<=12M^5.
Esta estimativa substitui a constante 16 pela constante 12, sem hipótese adicional sobre as cordas.

## Parâmetro melhorado

No caso D0=0, a identidade por gaps já demonstrada dá D2>0 para qualquer lambda>0. No caso D0 diferente de zero, |D0(1+lambda S)|>=1. Escolha
n=ceil(4 M^(5/2)), lambda=1/n.
Então
|lambda^2 D2|<=12M^5/n^2<=12/16=3/4<1.
Logo o termo quadrático não cancela o termo principal. A prova de não concorrência tripla permanece válida para todo M>=3.

## Coordenadas inteiras

A curva é C_k=(k,k^2+k^3/n). Após homotetia por n:
X_k=nk,   Y_k=nk^2+k^3.
A convexidade estrita permanece, pois f''(t)=2+6t/n>0 para t>=0. A ordem par/ímpar e a contagem Q(M)=(M-1)(M-2)/2 não mudam.

Como n=O(M^(5/2)), X_M=O(M^(7/2)) e Y_M=nM^2+M^3=O(M^(9/2)). O expoente continua 9/2, mas a constante de escala melhora: 4 em vez de 5 no parâmetro n.

## Classificação e próximo problema

- Demonstrado: |D2|<=12M^5.
- Demonstrado: n=ceil(4M^(5/2)) é suficiente.
- Demonstrado: coordenadas inteiras com crescimento máximo O(M^(9/2)).
- Em aberto: obter uma estimativa condicional que compare |D2| diretamente com |D0| e permita reduzir o expoente.
- Em aberto: optimalidade do expoente 9/2.

Resultado exclusivamente combinatório; não altera o funcional angular A_M.
