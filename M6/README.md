# Caso M=6

O valor ótimo (A_6) permanece em aberto.

## Experimento de 1.000 trajetórias inteiras — 06/12/2026

Os artefatos originais foram recuperados. O código e o relatório JSON estão versionados em [experimentos](experimentos/README.md); a cópia bruta CSV foi localizada na Biblioteca e auditada integralmente (1.000 registros), mas sua incorporação ao Git permanece pendente por limitação da leitura textual intermediária. O hash e o tamanho do original estão registrados no README de experimentos.

Parâmetros recuperados: 6 segmentos, 1.000 tentativas, semente `20261206`, coordenadas inteiras em ([-1000,1000]). A tentativa 912 realiza os dez cruzamentos próprios possíveis. A reprodução da tabela confirmou uma única trajetória com dez cruzamentos e média de 2,37 cruzamentos por trajetória.

A trajetória da tentativa 912 tem separação angular mínima aproximada (0,6421138102830419), no par ((S_4,S_6)). Portanto, o experimento maximiza quantidade de cruzamentos, não o funcional angular.

## Candidato reportado com (a(P)=0,86598) — 09/12/2026

Ver [auditoria do candidato](auditoria_candidato_086598.md). Foram recuperados apenas vértices arredondados a três casas e direções reportadas. Ao usar esses arredondamentos como coordenadas exatas, alguns parâmetros de interseção ficam fora de ((0,1)). Isso não invalida a construção original, mas mostra que os dados arredondados não a certificam. Coordenadas originais com precisão integral e verificador permanecem pendentes.

**Não confundir os dois estudos.** Nenhum deles demonstra o valor ótimo (A_6).
