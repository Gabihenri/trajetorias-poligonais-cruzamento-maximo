# M8 — forma quadratica exata da condicao N3 no ramo epsilon=-1

## 1. Substituicao

No ramo negativo, ponha
[
r=t-k>0,quad S=a+A,quad q=S+m-1>0,quad C=B+b-1>0.
]
As identidades sao
[
H=kS+C-mr,qquad X=h+1-a.
]
A condicao N3' obtida anteriormente e
[
F:=q(kX+mt-C)-HX-\ell q(h+A+m)>0.
]

Como (m=q-S+1), uma expansao exata fornece
[
oxed{
F(q)=(t-\ell)q^2+\beta q-X\,[t(A+a-1)+C+k],
}
]
onde
[
oxed{
\beta=t(X-A-a+1)-C+\ell(a-h-1).
}
]
Equivalentemente, usando (X=h+1-a),
[
\beta=t(h+2-2a-A)-C-\ell(h+1-a).
]
A forma com X e preferivel para evitar erros de substituicao.

## 2. Verificacao dos coeficientes

- Coeficiente quadratico: (t-\ell>0) eventualmente no regime quase otimo, pois (t\to1) e (\ell\to0).
- Coeficiente linear: (\beta) nao tem sinal determinado pelas hipoteses registradas.
- Termo constante: (-X[t(A+a-1)+C+k]). Seu sinal tambem nao esta determinado apenas por (C>0), pois (A+a-1) pode ser negativo.

Portanto nao se pode afirmar, sem uma hipotese adicional, que F tem uma unica raiz positiva ou que F>0 equivale a uma cota inferior simples para q. Se o termo constante for negativo, ha exatamente uma raiz positiva e F>0 acima dela; se for positivo, o sinal depende tambem do discriminante e de beta.

## 3. Compatibilidade com N1 e N2

As duas primeiras condicoes dao
[
m>(C+k)/t,qquad m<[k(h+A)+C]/(t-k).
]
Em q:
[
oxed{
q>S-1+(C+k)/t
}
]
e
[
oxed{
q<S-1+[k(h+A)+C]/(t-k).
}
]
A condicao N3 e agora a desigualdade quadratica F(q)>0 dentro desse intervalo. Isso reduz a questao a um teste unidimensional exato para cada conjunto de parametros centrais.

## 4. Consequencia metodologica

O teste correto nao e procurar apenas uma cota inferior para q. Deve-se:
1. verificar se o intervalo de q definido por N1/N2 e nao vazio (condicao N12);
2. intersecta-lo com o conjunto ({q>0:F(q)>0});
3. depois impor as demais condicoes de cruzamento e nao concorrencia.

Como (F) e uma quadratica convexa quando (t>\ell), o conjunto (F(q)>0) pode ser uma ou duas componentes, conforme o discriminante e o termo constante. Nao substituir isso por uma afirmacao de monotonicidade sem provar o sinal de F'.

## 5. Estado

Resultado algébrico exato, sem eliminacao global. O proximo passo e estudar o discriminante
[
\Delta=\beta^2+4(t-\ell)X[t(A+a-1)+C+k]
]
e o sinal do termo constante sob N12, N1, N2 e as condicoes centrais ja conhecidas. A discriminante escrita aqui e a do polinomio F, com a convencao (F=uq^2+\beta q+c), portanto (\Delta=\beta^2-4u c).
