> **SUPERADO — não usar as conclusões de sinais/ordenação deste documento.** A relação correta é sgn(q_i)=sgn(h_{i-1}), e no regime v<0 resulta m4<m2<m3<m0<m1. Ver `M6/correcao_critica_sinal_determinante_parametrizacao_radial.md` e `M6/certificado_racional_admissibilidade_dez_cruzamentos.md`.

# Redução de sinais do sistema interno via Plücker — padrão {1,3,5}, M6

**Data:** 11/12/2026  
**Classificação:** consequências algébricas necessárias e exatas; ainda não há contradição.

## 1. Normalização dos sinais

Por reflexão, podemos supor h0>0. Das alternâncias já demonstradas:
[
(h_0,h_1,h_2,h_3)=(a_0,-a_1,a_2,-a_3),qquad a_j>0,
]
[
(q_1,q_2,q_3)=(-p_1,p_2,-p_3),qquad p_i>0.
]
As cotas de magnitude provenientes de Si∩S5 tornam-se
[
p_1<a_0+a_1,quad p_2<a_1+a_2,quad p_3<a_2+a_3.
]

Escrevemos u=r02, v=r03, w=r13.

## 2. Cruzamentos S1∩S4 e S2∩S4

As condições para S1∩S4 são
[
(q_1+w-v)(q_1+h_1-h_0)<0,
]
[
(h_3-h_0+v)(h_3-h_1+w)<0.
]
A segunda parcela do primeiro produto é
[
-p_1-a_1-a_0<0,
]
logo
[
oxed{w-v>p_1.}	ag{I}
]

As condições para S2∩S4 são
[
(q_2+q_3-w)(q_2+h_2-h_1)<0,
]
[
(h_3-h_1+w)(h_3-h_2+q_3)<0.
]
A segunda parcela do primeiro produto é p2+a2+a1>0, portanto
[
oxed{w>p_2-p_3.}	ag{II}
]
A segunda parcela do segundo produto é
[
-a_3-a_2-p_3<0,
]
portanto
[
oxed{w>a_3-a_1.}	ag{III}
]
Em particular, (III) implica w+a1−a3>0. Voltando à segunda condição de S1∩S4, segue
[
oxed{v<a_0+a_3.}	ag{IV}
]

## 3. Cruzamento S1∩S3

As condições são
[
(q_1+q_2-u)(q_1+w-v)<0,
]
[
(q_3-v+u)(q_3-w+q_2)<0.
]
Pela (I), o segundo fator da primeira desigualdade é
[
-p_1+w-v>0.
]
Logo o primeiro fator é negativo:
[
oxed{u>p_2-p_1.}	ag{V}
]

Pela (II), o segundo fator da segunda desigualdade é
[
-p_3-w+p_2<0.
]
Logo o primeiro fator é positivo:
[
oxed{u>v+p_3.}	ag{VI}
]

Assim, as seis condições dos cruzamentos internos implicam (I)–(VI). Observe que não se conclui que w ou v sejam positivos; as cotas são inferiores/superiores relativas, não sinais absolutos.

## 4. Identidade de Plücker

A identidade
[
q_1q_3-uw+vq_2=0
]
assume a forma
[
oxed{uw=p_1p_3+p_2v.}	ag{P}
]
Com (VI), temos u>v+p3, enquanto (I) dá w>v+p1. Portanto:
[
u-v>p_3>0,qquad w-v>p_1>0.
]
Isso não implica, isoladamente, u,w positivos: v pode ser negativo. Também não autoriza multiplicar desigualdades sem controlar os sinais dos fatores.

Uma forma útil de reorganizar (P), sem dividir por variáveis de sinal desconhecido, é
[
oxed{(u-v)(w-v)=p_1p_3+(p_1+p_2+p_3)v+v^2.}
]
A identidade segue expandindo o lado esquerdo e usando uw=p1p3+p2v? **Correção:** essa expansão não é equivalente em geral; a forma segura e exata permanece (P). Não usar a expressão expandida acima como consequência de (P).

## 5. Estado e próxima redução

Temos agora o sistema necessário:
[
egin{aligned}
&w>v+p_1,quad w>p_2-p_3,quad w>a_3-a_1,\
&v<a_0+a_3,quad u>p_2-p_1,quad u>v+p_3,\
&uw=p_1p_3+p_2v,
end{aligned}
]
junto às cotas p_i<a_{i-1}+a_i e às condições de cruzamento restantes (incluindo não concorrência e cruzamentos com S6).

As desigualdades obtidas não produzem ainda contradição: v pode ser negativo, e não há sinal fixado para uw. A próxima etapa deve separar os regimes v≥0 e v<0, sem dividir por u ou w antes de provar seus sinais.

**Conclusão:** redução de sinais registrada; nenhuma conclusão sobre A6 foi alterada.


## 6. Regime v≥0: consequência adicional

Se v≥0, então (VI) dá u>v+p3>0. Pela identidade (P), uw=p1p3+p2v>0, logo w>0. Podemos então multiplicar as cotas positivas (I) e (VI):
[
uw>(v+p_3)(v+p_1).
]
Substituindo (P):
[
p_1p_3+p_2v>(v+p_3)(v+p_1),
]
isto é,
[
vigl(p_2-v-p_1-p_3igr)>0.
]
Consequentemente:
- v=0 é impossível;
- se v>0, necessariamente
[
oxed{p_2>v+p_1+p_3.}
]
Em particular, nesse regime p2>p1+p3.

Para v<0, escrevendo t=−v>0, as relações ficam
[
uw=p_1p_3-p_2t,quad u>p_3-t,quad w>p_1-t.
]
Os sinais de u,w não são determinados por essas cotas quando t pode exceder p1 ou p3. O regime v<0 permanece aberto e exige análise separada.

Essa separação é rigorosa e não usa divisão por variáveis de sinal desconhecido.
