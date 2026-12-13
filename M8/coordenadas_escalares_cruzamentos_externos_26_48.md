# M8 — coordenadas escalares dos cruzamentos externos 26 e 48

## 1. Base central

Use a base ordenada ((u,v)=(v_3,v_5)), com
[
Delta=[u,v]\ne0.
]
As identidades centrais ja demonstradas dao
[
v_4=-au-bv,qquad
v_6=-Au-Bv,
]
onde
[
A=\frac{ea}{f}>0,qquad B=\frac{1-eb}{f}>0.
]
A segunda identidade central equivale tambem a
[
A=\frac{c-a}{d},qquad B=\frac{1-b}{d}.
]

Escreva os vetores externos na base:
[
v_2=xu+yv,quad v_7=mu+nv,quad v_8=ru+sv.
]
Os escalares (x,y,m,n,r,s) sao reais sem sinal preestabelecido. Nao se pode impor positividade a eles apenas pela direcao-limite, pois os vetores podem ter orientacao assinada.

## 2. Cruzamento (2,6): desigualdades escalares

Defina
[
X=(1-a)u+(1-b)v.
]
Os determinantes relevantes sao
[
[v_2,v_6]=(yA-xB)\Delta,
]
[
[X,v_6]=((1-b)A-(1-a)B)\Delta,
]
[
[X,v_2]=((1-a)y-(1-b)x)\Delta.
]
Portanto os parametros de cruzamento sao
[
s_{26}=1+\frac{(1-b)A-(1-a)B}{yA-xB},
]
[
t_{26}=\frac{(1-a)y-(1-b)x}{yA-xB}.
]
A condicao exata (0<s_{26},t_{26}<1) e equivalente a
[
\boxed{
0<\frac{(1-b)A-(1-a)B}{yA-xB}(-1)<1
}
]
com a forma mais clara
[
\boxed{
-1<
\frac{(1-b)A-(1-a)B}{yA-xB}
<0,
}
]
e
[
\boxed{
0<
\frac{(1-a)y-(1-b)x}{yA-xB}
<1.
}
]
Em particular, (yA-xB\ne0). Estas desigualdades sao invariantes a troca simultanea da orientacao da base, pois os fatores Δ se cancelam.

## 3. Cruzamento (4,8): desigualdades escalares

Temos
[
v_4=(-a,-b),quad
Y=v_5+v_6+v_7=(-A+m, 1-B+n)
]
em coordenadas na base ((u,v)), e (v_8=(r,s)). Assim:
[
[v_4,v_8]=(br-as)\Delta,
]
[
[Y,v_8]=((-A+m)s-(1-B+n)r)\Delta,
]
[
[Y,v_4]=(-b(-A+m)+a(1-B+n))\Delta.
]
Logo:
[
s_{48}=1+
\frac{(-A+m)s-(1-B+n)r}{br-as},
]
[
t_{48}=
\frac{a(1-B+n)-b(m-A)}{br-as}.
]
As condicoes exatas sao:
[
\boxed{
-1<
\frac{(-A+m)s-(1-B+n)r}{br-as}
<0,
}
]
[
\boxed{
0<
\frac{a(1-B+n)-b(m-A)}{br-as}
<1.
}
]

## 4. O que esta reducao permite — e o que nao permite

Agora os dois cruzamentos externos estao escritos em seis coordenadas reais (x,y,m,n,r,s) e nos quatro parametros centrais (a,b,A,B). Isso permite aplicar eliminacao sem perder os sinais dos vetores.

Ainda nao existe contradicao: os escalares externos sao livres, sujeitos tambem aos demais cruzamentos (2,4), (2,5), (2,7), (2,8), (4,7), (4,8), etc. As desigualdades isoladas de (2,6) e (4,8) podem ser satisfeitas por escolhas de coordenadas em principio; nao se deve inferir incompatibilidade sem incluir as restantes.

## 5. Auditoria de sinal

Para (2,6), a primeira desigualdade e exatamente (0<s_{26}<1), pois (s_{26}=1+R) e portanto (-1<R<0). O sinal do denominador (yA-xB) nao foi fixado; as desigualdades fracionarias preservam os dois casos.

Para (4,8), analogamente, (s_{48}=1+R_{48}), exigindo (-1<R_{48}<0), enquanto (0<t_{48}<1). Nenhuma divisao por quantidade cujo sinal foi presumido foi feita.

## 6. Proximo passo

Usar as outras incidencias que compartilham (v_2), (v_7) e (v_8) para restringir as coordenadas externas. Prioridade: (2,4) e (2,5), que ligam (v_2) diretamente ao bloco central, e (4,7), que liga os blocos finais.
