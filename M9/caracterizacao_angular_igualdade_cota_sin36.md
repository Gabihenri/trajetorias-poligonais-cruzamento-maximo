# M9 — caracterização angular necessária para atingir sin(36 graus)

## Contexto

A cota superior universal fornece A9 <= sin(pi/5). Este documento caracteriza todas as configurações angulares compatíveis com a igualdade a(P)=sin(pi/5), sem afirmar que exista uma realização geométrica admissível dessas direções.

## Direções ímpares

Os cinco segmentos S1,S3,S5,S7,S9 são dois a dois não consecutivos. Suas cinco direções módulo pi são distintas. Se a(P)=sin(pi/5), a distância angular projetiva entre quaisquer duas direções de segmentos não consecutivos deve ser pelo menos pi/5. Ordenando as cinco direções ímpares no círculo projetivo de comprimento pi, os cinco gaps somam pi e cada gap deve ser pelo menos pi/5. Logo todos os gaps são exatamente pi/5. Após rotação e escolha da ordem cíclica:

(theta1,theta3,theta5,theta7,theta9)=(0,36,72,108,144) graus.

## Restrições para as direções pares

Escreva as direções na faixa [0,180) graus. Cada segmento par é consecutivo a dois segmentos ímpares, ficando dispensado apenas desses dois pares na definição do funcional. Sua distância projetiva a cada um dos outros três segmentos ímpares deve ser pelo menos 36 graus.

Para S2, os segmentos ímpares não adjacentes são S5,S7,S9, com direções 72,108,144 graus. A interseção dos conjuntos de pontos do círculo projetivo cuja distância a cada um desses três ângulos é pelo menos 36 graus é [0,36]. Portanto 0<=theta2<=36.

Analogamente, para S4 os ímpares não adjacentes têm direções 0,108,144, resultando em 36<=theta4<=72. Para S6, as direções relevantes são 0,36,144, resultando em 72<=theta6<=108. Para S8, são 0,36,72, resultando em 108<=theta8<=144.

As condições entre pares de segmentos pares não consecutivos incluem:

theta4-theta2 >=36, theta6-theta4 >=36, theta8-theta6 >=36.

Definindo delta1=theta2, delta2=theta4-36, delta3=theta6-72, delta4=theta8-108, as condições equivalem a:

0<=delta1<=delta2<=delta3<=delta4<=36 graus.

As demais condições entre pares pares não consecutivos decorrem dessas desigualdades por soma. Assim, o conjunto angular necessário para igualdade é exatamente esse simplex de dimensão quatro.

## Limite lógico

O simplex angular é não vazio; por exemplo, delta1=delta2=delta3=delta4=18 graus. Portanto, a análise angular não demonstra impossibilidade de atingir a cota. Ainda é necessário impor as condições de cruzamento interior, distinção dos 28 pontos de cruzamento e ausência de concorrência tripla. Este documento é uma caracterização necessária das direções, não uma construção nem uma prova de atingibilidade.

## Próxima etapa

Fixar um ponto interior do simplex angular e estudar se existem offsets das nove retas suporte que satisfaçam simultaneamente as desigualdades de interioridade e os determinantes de não concorrência. Deve-se usar uma formulação homogênea de retas para evitar singularidades quando alguma direção é vertical.
