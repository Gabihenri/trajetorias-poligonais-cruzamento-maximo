# Refinamento da escala das coordenadas: crescimento O(M^(9/2))

**Data:** 10/12/2026. **Status:** corolário demonstrado da prova universal.

## Parâmetro
A prova do caso D0=0 fornece D2>0 para qualquer lambda positivo. No caso D0 diferente de zero, já temos |D0(1+lambda S)| >= 1, pois D0 é inteiro não nulo e S>=0, além de |D2| <= 16 M^5. Escolha n=ceil(5 M^(5/2)) e lambda=1/n. Então |lambda^2 D2| <= 16 M^5/n^2 <= 16/25 < 1. O termo quadrático não pode cancelar o termo principal. Portanto a prova de não concorrência tripla continua válida para todo M>=3.

## Coordenadas inteiras
A curva é C_k=(k,k^2+k^3/n). Após homotetia por n:

X_k=n k,   Y_k=n k^2+k^3.

A convexidade estrita permanece, pois f''(t)=2+6t/n>0 para t>=0. A ordem par/ímpar e a contagem Q(M)=(M-1)(M-2)/2 não mudam.

Como n=O(M^(5/2)), X_M=O(M^(7/2)) e Y_M=nM^2+M^3=O(M^(9/2)). Assim, o tamanho máximo das coordenadas cai de O(M^5) para O(M^(9/2)).

## Classificação
- Demonstrado: a construção preserva todos os cruzamentos próprios e distintos para todo M>=3.
- Demonstrado: coordenadas inteiras com crescimento máximo O(M^(9/2)).
- Em aberto: optimalidade desse expoente ou redução adicional.

Resultado exclusivamente combinatório; não altera o funcional angular A_M.
