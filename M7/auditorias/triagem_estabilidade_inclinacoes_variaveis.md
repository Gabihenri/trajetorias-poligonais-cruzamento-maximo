# Triagem de estabilidade para inclinações variáveis — M=7

Data: 10/12/2026  
Branch: `integracao/quarto-publicacoes`

## Pergunta

Os 323 sistemas excluídos por certificados de Gordan quando (t=(0,1,2,3,4,5,6)) continuam inviáveis quando as inclinações variam, mantendo apenas (t_1<\cdots<t_7)?

## Experimento

Foi feita uma triagem primal com HiGHS. Para cada um dos 323 pares assinatura–orientação inviáveis na configuração fixa, foram geradas 30 sequências crescentes independentes na forma
[
t_1=0,\qquad t_{i+1}=t_i+d_i,
\]
com gaps (d_i) uniformes em ([0.2,5.0]), usando gerador NumPy e semente `20261210`.

Para cada sequência, foi resolvido o sistema das 50 desigualdades estritas na forma normalizada (A(t)z\geq\mathbf 1). A normalização é válida para um sistema homogêneo estrito: uma solução com todas as componentes positivas pode ser escalada para margem pelo menos 1.

## Resultado observado

- Padrões no fecho simétrico de F138: **196**.
- Pares assinatura–orientação excluídos na configuração fixa: **323**.
- Sequências crescentes testadas por par: **30**.
- LPs variáveis executados: **9.690**.
- Contraexemplos encontrados: **0**.

Não apareceu, nesta amostra, um sistema excluído para (t=(0,1,2,3,4,5,6)) que se tornasse viável em outra sequência crescente testada.

## Limites

Este é um resultado de amostragem numérica, não uma prova de estabilidade. A ausência de contraexemplo em 9.690 LPs não demonstra que os 323 sistemas sejam inviáveis para todo (t_1<\cdots<t_7). Também não substitui certificados racionais de Gordan dependentes de (t), nem uma demonstração simbólica no ortante dos gaps positivos.

## Reprodução

Script: `M7/verificadores/triagem_estabilidade_inclinacoes_variaveis.py`.

Comando:
```bash
python M7/verificadores/triagem_estabilidade_inclinacoes_variaveis.py --trials 30 --seed 20261210
```

A lógica e os parâmetros do script correspondem ao experimento reproduzido nesta sessão. O script foi publicado no branch, mas não foi executado em GitHub Actions. Nenhuma conclusão universal é reivindicada.
