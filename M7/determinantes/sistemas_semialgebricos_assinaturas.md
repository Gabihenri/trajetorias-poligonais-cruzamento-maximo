# Sistemas semialgébricos por assinatura externa — M=7

## O que já existia antes desta etapa

A auditoria anterior já havia derivado:
- os seis determinantes externos dependentes de c, seus coeficientes negativos e suas seis raízes;
- os quatro determinantes externos independentes de c;
- os dois limites inferiores e sete superiores provenientes das cadeias;
- o critério necessário e suficiente de intervalo aberto para c, com os outros oito parâmetros fixos.

Portanto, não se deve repetir essas derivações como se fossem inéditas. O que faltava era reuni-las sistematicamente para cada escolha de sinais externos e comparar todos os limites.

## Construção do sistema por assinatura

Uma assinatura externa é um vetor
[
sigma=(sigma_{135},sigma_{136},sigma_{137},sigma_{146},
sigma_{147},sigma_{157},sigma_{246},sigma_{247},
sigma_{257},sigma_{357})in{-1,+1}^{10},
]
com condições (sigma_{ijk}E_{ijk}>0). Há (2^{10}=1024) vetores de sinais a considerar.

Para cada assinatura, o verificador intersecao_intervalos_c.py separa:
- limites inferiores e superiores das 9 desigualdades das cadeias dependentes de c;
- limites inferiores/superiores dos 6 determinantes externos dependentes de c;
- condições independentes de c, incluindo os 16 termos constantes das cadeias e os 4 determinantes externos independentes de c.

A interseção dos intervalos abertos é não vazia se, e somente se, cada limite inferior for estritamente menor que cada limite superior. O novo gerador constrói todas essas diferenças simbolicamente para cada assinatura.

## Novo artefato

M7/verificadores/classificar_sistemas_assinaturas.py:
- percorre os 1024 vetores de sinais;
- chama a rotina de construção dos limites;
- gera as comparações cruzadas L<U para cada sistema;
- preserva as 20 condições independentes de c;
- informa a estrutura de cada sistema, sem alegar viabilidade.

Executar a partir da raiz:
```bash
python M7/verificadores/classificar_sistemas_assinaturas.py
```

## Limite lógico e status

**Importante:** gerar 1024 sistemas não equivale a resolver sua viabilidade. Nesta etapa, não há certificado de existência ou impossibilidade para qualquer assinatura geral. Para isso, ainda é necessário resolver as condições semialgébricas nos parâmetros p,q,r,s,v,h,a,b, ou produzir testemunhas e certificados rigorosos.

Também permanecem fora desta redução as 20 condições de interioridade dos segmentos internos e a prova de equivalência entre os sinais dos determinantes e os cruzamentos próprios nos segmentos finitos.

## Próximos passos

1. Executar os dois verificadores e corrigir qualquer divergência.
2. Reduzir as comparações cruzadas por fatoração e pelas hipóteses de ordem.
3. Usar as 20 condições constantes e as comparações de limites para eliminar assinaturas impossíveis com certificados.
4. Para as candidatas restantes, obter testemunhas racionais ou provas de existência.
5. Incorporar as condições de interioridade e verificar a geometria dos segmentos.
