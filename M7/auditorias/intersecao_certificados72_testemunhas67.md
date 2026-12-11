# Ação da simetria nos certificados universais e nas testemunhas — M=7

Data: 11/12/2026

## Involução correta

A reversão da ordem dos sete índices envia
`E_ijk` para `E_(8-k,8-j,8-i)`, sem troca de sinal na convenção usada no projeto.

Para as cinco escolhas internas:
[
(b_2,b_3,b_4,b_5,b_6)\longmapsto
(1-b_6,1-b_5,1-b_4,1-b_3,1-b_2).
]
A transformação combinada ((s,b)\mapsto(T(s),1-\operatorname{reverse}(b))) é uma involução.

## Contagem corrigida das classes combinadas

Os 72 registros do CSV representam 36 assinaturas e 18 órbitas de assinaturas. A contagem anterior de 16 classes de orientação por órbita de assinatura estava errada: a involução troca simultaneamente a assinatura e os bits. Uma órbita de assinatura contém duas assinaturas; sobre essas duas assinaturas há (2\cdot32=64) pares brutos (cinco bits em cada assinatura), que se agrupam em 32 órbitas combinadas sob a involução.

Portanto, o espaço analisado por este recorte contém:
- 18 órbitas de assinatura;
- 32 classes combinadas assinatura–orientação por órbita de assinatura;
- 576 classes combinadas no total;
- 36 classes cobertas pelos 72 registros certificados (duas por órbita de assinatura);
- 540 classes ainda não cobertas.

O verificador `M7/verificadores/mapear_orientacoes_certificadas72.py` enumera os 576 representantes e gera `M7/dados/mapa_orientacoes_certificadas72.csv`. Ele confirma a contabilidade combinatória; não demonstra inviabilidade das 540 classes restantes.

## Escopo lógico

Os 72 certificados universais provam inviabilidade apenas para os 36 pares assinatura–orientação que representam as classes certificadas, para todo conjunto de gaps positivos. A simetria não permite reduzir o número de classes restantes a 252: são 540.

As 18 órbitas de assinatura estão entre as 65 órbitas do fecho simétrico F138 sem testemunha racional no CSV das 67 testemunhas. Isso é uma correspondência de assinaturas, não uma prova de inviabilidade de toda a órbita. Ausência de certificado não prova viabilidade; ausência de testemunha não prova inviabilidade.

A interseção literal entre as 72 chaves certificadas e as 67 testemunhas continua sendo zero. As testemunhas existentes ocupam outras assinaturas/orientações.

## Reprodutibilidade

O verificador `M7/verificadores/auditar_simetria_certificados72.py` confere o fechamento dos certificados sob a involução e as 18 órbitas de assinaturas. O mapeador corrigido enumera as 576 classes combinadas. Ambos estão incluídos no workflow `.github/workflows/publicacoes-quarto.yml`.

## Próxima questão

Investigar as 30 orientações não certificadas por assinatura-orbita ainda não cobertas em cada uma das 18 órbitas (total de 540 classes combinadas), procurando testemunhas racionais ou certificados universais adicionais. As buscas numéricas anteriores não devem ser repetidas sem nova parametrização ou argumento.
