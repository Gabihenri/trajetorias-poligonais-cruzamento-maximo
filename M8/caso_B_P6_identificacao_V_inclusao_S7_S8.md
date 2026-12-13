# M8 — Caso B: o ponto V coincide com P6* e força inclusão S7* ⊂ S8*

## Resultado

Mantenha as retas-limite:
[
\ell_{56}:x=b,\qquad \ell_{78}:y=c-x.
]
A incidência cruzada obrigatória S6×S8 tem ponto-limite na interseção dessas retas:
[
V=(b,c-b).
]
Por outro lado, P6* é o vértice comum de S6* e S7*. Como S6* está contido em \ell_{56} e S7* está contido em \ell_{78}, temos:
[
P_6^*\in\ell_{56}\cap\ell_{78}.
]
A interseção é única, portanto:
[
\boxed{P_6^*=V.}
]
Esta conclusão também vale quando um segmento-limite degenera: sua imagem é um ponto pertencente à reta-limite correspondente.

Como V é também o limite do cruzamento obrigatório S6×S8, segue:
[
\boxed{P_6^*\in S_8^*.}
]

O vértice P7* pertence a S7* e S8* por serem consecutivos. Ambos têm a mesma direção-limite 3π/4 e estão na reta \ell_{78}. Se P6*≠P7*, então S7* é exatamente o segmento fechado entre P6* e P7*, enquanto S8* contém ambos os pontos P6* e P7*. Consequentemente:
[
\boxed{P_6^*\ne P_7^*\implies S_7^*\subseteq S_8^*.}
]
Em particular, há sobreposição positiva no limite.

Se P6*=P7*, S7* degenera e essa inclusão não fornece sobreposição positiva.

## Papel do ponto W

As incidências S4×S7 e S4×S8 forçam W∈S7*∩S8*. Como P6*=V também pertence a ambos, W e P6* são dois pontos da mesma reta diagonal contidos nos dois segmentos. Se W≠P6*, os dois segmentos contêm o intervalo [W,P6*]. Isso é compatível com a inclusão acima, mas não acrescenta contradição finita.

## Limite lógico

A admissibilidade vale para cada trajetória finita. Ela não impede que segmentos sem sobreposição em cada n convirjam para segmentos com sobreposição positiva. Logo, o resultado não exclui o Caso B.

A nova redução é geométrica: ou P6*=P7* e S7* degenera, ou S7* é um subsegmento de S8*. O ramo degenerado P6*=P7* e a possibilidade de aproximação admissível no ramo não degenerado permanecem em aberto.
