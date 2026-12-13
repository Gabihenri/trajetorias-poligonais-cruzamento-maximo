# M8 — eliminação dos vértices e alternância dos parâmetros

## 1. Coordenadas dos cruzamentos com S1 e S2

No ramo de retorno em P1, tome:
u=(U,0), v=(-V cosδ,V sinδ), U,V>0, δ≠0 pequeno.

Para j=4,...,8:
Xj=(-aj U,0)=(-sj,0),
Yj=(-bj V cosδ,bj V sinδ)=(-qj cosδ,qj sinδ),
onde sj=aj U, qj=bj V, rj=sj/qj.

A reta suporte de Sj pode ser parametrizada por:
Lj(t)=Xj+t(Yj-Xj).

Defina H=y/sinδ. Então t=H/qj e a coordenada x do ponto é:
x=-sj+H(rj-cosδ).

## 2. Eliminação dos vértices compartilhados

O vértice Pj pertence aos suportes de Sj e S_{j+1}. Igualando as coordenadas x e usando a mesma coordenada H_j=y(Pj)/sinδ:
-sj+H_j(rj-cosδ)=-s_{j+1}+H_j(r_{j+1}-cosδ).

Cancelando cosδ:
H_j(rj-r_{j+1})=sj-s_{j+1}.

Se rj≠r_{j+1}, segue:
H_j=(sj-s_{j+1})/(rj-r_{j+1}), j=4,5,6,7.

Se rj=r_{j+1}, os suportes têm a mesma direção. A compatibilidade deve ser tratada separadamente; não se pode dividir por zero. Se também sj=s_{j+1}, as retas coincidem; caso contrário são paralelas distintas e não podem compartilhar Pj.

## 3. Condição de interior dos pontos Xj,Yj

Os pontos Xj,Yj são interiores ao segmento completo Sj. O parâmetro do ponto de coordenada vertical H é t=H/qj. Assim, os parâmetros dos dois extremos P_{j-1},P_j precisam ficar em lados opostos do intervalo [0,1].

Para j=5,...,8:
min(H_{j-1},H_j)<0,
max(H_{j-1},H_j)>qj.

Em particular, H_{j-1} e H_j têm sinais opostos. Aplicando sucessivamente:
H4,H6,H8 têm o mesmo sinal;
H5,H7 têm o sinal oposto.

O extremo positivo de cada par também precisa exceder qj.

## 4. Significado e alcance

A cadeia de vértices compartilhados força uma alternância de sinais nas coordenadas escaladas dos vértices P4,...,P8. Essa é uma condição necessária para que cada segmento S5,...,S8 contenha internamente os dois pontos de cruzamento com S1 e S2.

A alternância ainda não é uma contradição. Deve ser combinada com:
- H_j=(s_j-s_{j+1})/(r_j-r_{j+1});
- a ordenação dos r_j induzida pelas direções;
- os cruzamentos não consecutivos entre S4,...,S8;
- as condições de distinção e ausência de concorrências triplas.

## 5. Próxima etapa

Substituir as expressões de H_j nas desigualdades de alternância e usar r4>r5,r6>r7,r8 quando δ>0 e os grupos angulares estão ordenados. Examinar se as diferenças sucessivas s_j-s_{j+1} podem ter os sinais exigidos e, em seguida, incorporar as condições de cruzamento dos pares finais.
