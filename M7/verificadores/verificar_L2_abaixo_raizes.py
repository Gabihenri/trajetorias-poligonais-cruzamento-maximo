"""Verificação simbólica das cinco comparações L2 < raízes externas."""
import sympy as sp

p, q, r, v, h, a = sp.symbols("p q r v h a", real=True)
L2 = (a*(v-q) + h*(r-v))/(r-q)
T = {
    "147": h*v/q,
    "157": a*v/r,
    "247": 1 + (v-p)*(h-1)/(q-p),
    "257": 1 + (v-p)*(a-1)/(r-p),
    "357": (v-1)*a/(r-1),
}
X = a*q - h*r
Y = a*p - a*q - h*p + h*r + q - r
Z = a*q - a - h*r + h
factored = {
    "147": (q-v)*X/(q*(q-r)),
    "157": (r-v)*X/(r*(q-r)),
    "247": (q-v)*Y/((p-q)*(q-r)),
    "257": (r-v)*Y/((p-r)*(q-r)),
    "357": (r-v)*Z/((q-r)*(r-1)),
}
for key in T:
    delta = sp.factor(L2 - T[key])
    assert sp.cancel(delta - factored[key]) == 0, (key, delta, factored[key])

C1145 = h*r - a*q
C2245 = h*(r-p) - a*(q-p) - (r-q)
C3345 = h*(r-1) - a*(q-1)
assert sp.expand(X + C1145) == 0
assert sp.expand(Y - C2245) == 0
assert sp.expand(Z + C3345) == 0

print("OK: 5/5 identidades L2 - T verificadas.")
print("OK: X<0, Y>0, Z<0 seguem de C1:145, C2:245, C3:345.")
print("Conclusão: L2 < T147,T157,T247,T257,T357.")
print("Nenhuma redução de assinaturas é reivindicada.")
