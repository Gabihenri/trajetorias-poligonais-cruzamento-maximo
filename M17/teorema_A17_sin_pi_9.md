# M17 — construção angular candidata certificada

Data: 12/12/2026  
Branch: `integracao/quarto-publicacoes`

## Teorema

Para a classe de trajetórias poligonais de 17 segmentos em que todo par de segmentos não consecutivos deve cruzar propriamente, existe uma trajetória admissível (P_0,ldots,P_{17}) cujo funcional angular é

[
a(P)=\sin(\pi/9).
]

Como a cota superior geral é (A_{17}\leq\sin(\pi/9)), conclui-se

[
\boxed{A_{17}=\sin(\pi/9)}
]

e o supremo é atingido.

## Construção

Considere 17 retas-suporte

[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=\frac{(i-1)\pi}{18}.
]

Os offsets são os racionais exatos

[
(c_1,\ldots,c_{17})=
(0,-2,-\tfrac{3124}{6250},-\tfrac{151844}{125000},2,
\tfrac{772553}{10^6},2,\tfrac{6248}{12500},2,-2,
-\tfrac{3124}{6250},-2,-\tfrac{1051188}{10^6},-2,
-\tfrac{3124}{6250},-2,2).
]

(Os valores decimais originais usados na computação são exatamente
(0,-2,-0.499840,-1.214752,2,0.772553,2,0.499840,2,-2,
-0.499840,-2,-1.051188,-2,-0.499840,-2,2).)

Defina (n_i=(-\sin\theta_i,\cos\theta_i)), (d_i=(\cos\theta_i,\sin\theta_i)) e
(X_i(t)=c_i n_i+t d_i). O parâmetro da interseção (L_i\cap L_j) na reta (L_i) é

[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}
{\sin(\theta_j-\theta_i)}.
]

Tome os vértices internos (P_i=L_i\cap L_{i+1}), (i=1,\ldots,16), e os extremos livres (P_0=X_1(-10)), (P_{17}=X_{17}(10)).

## Certificação geométrica

A verificação algébrica exata foi feita com os offsets interpretados como racionais e as funções trigonométricas em (\mathbb Q(\sin(\pi/18),\cos(\pi/18))).

1. **Ordenação nos suportes interiores:** foram verificadas 210 desigualdades estritas. Para cada (i=2,\ldots,16), todo cruzamento (L_i\cap L_j), (|i-j|\geq2), tem parâmetro estritamente entre os parâmetros de (L_i\cap L_{i-1}) e (L_i\cap L_{i+1}). Todas as 210 comparações tiveram sinal algébrico positivo.
2. **Ausência de concorrência tripla:** foram examinados os 680 determinantes das matrizes cujas linhas são ((-sin\theta_i,\cos\theta_i,-c_i)), para todas as triplas de suportes. Nenhum determinante é zero. O menor módulo numérico observado foi aproximadamente (0.0181781006342813); esse decimal é diagnóstico, não é o certificado.
3. **Suportes extremos:** no primeiro suporte, os 15 cruzamentos requeridos ficam estritamente entre (t=-10) e o vértice (L_1\cap L_2). No último suporte, os 15 cruzamentos requeridos ficam estritamente entre o vértice (L_{16}\cap L_{17}) e (t=10). As comparações foram verificadas como sinais algébricos exatos.

Consequentemente, todos os pares de segmentos não consecutivos cruzam propriamente. Como não há concorrência tripla, os pontos de cruzamento são distintos. As direções dos suportes são distintas módulo (\pi), excluindo paralelismo entre suportes não adjacentes e sobreposições colineares.

## Valor do funcional e otimalidade

As direções são (	heta_i=(i-1)\pi/18). Para pares não consecutivos, a menor distância angular projetiva é (2\pi/18=\pi/9). Logo

[
a(P)=\min_{|i-j|\geq2}|\sin(\theta_i-\theta_j)|
=\sin(\pi/9).
]

A cota superior geral, obtida aplicando o princípio do menor gap às nove direções dos segmentos de índice ímpar, fornece (A_{17}\leq\sin(\pi/9)). A construção admissível acima atinge a cota, provando a igualdade.

## Reprodução

Verificador: `M17/verificadores/verificar_M17_exato.py` (requer SymPy).

Comando:
```bash
python M17/verificadores/verificar_M17_exato.py
```

**Nota de auditoria:** as comparações algébricas foram executadas independentemente durante a elaboração deste documento. O arquivo verificador foi versionado nesta atualização; a execução direta do arquivo recém-versionado ainda deve ser registrada separadamente. A auditoria bibliográfica sobre a novidade do funcional angular continua pendente.
