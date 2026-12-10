# Caso M=4

Resultado registrado:
\[
A_4=1,
\]
com supremo não atingido.

Família:
\[
P_0=(2,-2d),\ P_1=(0,0),\ P_2=(1,d),\
P_3=(1,-3d),\ P_4=(1-d^2,3d),\quad 0<d<1/3.
\]

Pendente: documentar a verificação completa dos cruzamentos próprios e a prova de não atingimento em arquivo dedicado.

## Demonstração detalhada

Foi adicionada [demonstração completa da família, dos cruzamentos próprios, dos pontos distintos, do cálculo angular e do não atingimento](demonstracao_A4_familia_e_supremo.md).

O arquivo demonstra:
- os três cruzamentos não consecutivos com parâmetros estritamente entre 0 e 1;
- a distinção dos três pontos de cruzamento;
- as três expressões exatas dos senos angulares;
- que a família tem funcional tendendo a 1;
- o limite superior universal 1;
- que a igualdade a(P)=1 forçaria S1 e S2 paralelos e, por consequência, faria S1 e S3 se encontrarem somente no extremo P2 de S3, contrariando o cruzamento próprio.

Classificação atual: A4=1, supremo não atingido, com prova autocontida no arquivo vinculado.


Verificador simbólico: `verificadores/verificar_A4.py`. As identidades algébricas foram executadas nesta sessão com SymPy e passaram. A execução a partir de checkout limpo ainda não foi registrada.
