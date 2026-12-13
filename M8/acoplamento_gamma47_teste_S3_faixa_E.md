# M8 — acoplamento exato entre gamma47 e o teste de S3

## Notacao

Nos dois ramos sobreviventes:
[
E=kA+B-m|t-k|,
]
com:
- ramo (\varepsilon=+1): (t<k);
- ramo (\varepsilon=-1): (t>k).

O teste de S3, depois dos testes S4-S6, exige:
[
H:=E+ak+b-1>0.
]
A condicao inferior de (0<\gamma_{47}<1), proveniente de S7, e:
[
G:=t(a+A)+b+B-1>0.
]
A condicao superior de gamma47 e (B+tA<1).

## Identidade exata

Substituindo E:
[
H-G=(k-t)(a+A)-m|t-k|.
]
Logo:
[
\boxed{
H=G+(k-t)(a+A)-m|t-k|.
}
]

### Ramo positivo: (t<k)

[
H=G+(k-t)(a+A-m).
]
Portanto:
- se (m\le a+A), (H\ge G>0), e a condicao inferior de S3 decorre da condicao inferior de gamma47;
- se (m>a+A), o teste de S3 exige a condicao mais forte
  [
  G>(k-t)(m-a-A).
  ]
A condicao S5 ja exige (m>A), mas nao decide se (m\le a+A).

### Ramo negativo: (t>k)

[
H=G-(t-k)(a+A+m).
]
Assim, H>0 exige:
[
\boxed{G>(t-k)(a+A+m).}
]
Este e um reforco estrito da condicao inferior de gamma47.

## Compatibilidade com a condicao superior de gamma47

A outra condicao de gamma47 e:
[
B+tA<1.
]
Ela nao fixa sozinha G, pois
[
G=t a+b+B+tA-1.
]
Em particular, G>0 equivale a:
[
ta+b>1-(B+tA)>0.
]
Nao ha contradicao automatica com (B+tA<1); o termo (ta+b) pode compensar a margem.

## Conclusao

A combinacao de S3 com gamma47:
- no ramo (t<k), e redundante se (m\le a+A), e reforca gamma47 se (m>a+A);
- no ramo (t>k), sempre reforca gamma47 pela margem ((t-k)(a+A+m)).

Nenhum dos dois ramos e eliminado apenas por essas condicoes. A proxima etapa deve combinar o reforco com as condicoes (0<\beta_{47}<1), (0<\gamma_{48}<1), e com a condicao de sinal de D3.
