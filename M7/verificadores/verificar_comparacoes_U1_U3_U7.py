#!/usr/bin/env python3
"""Audita comparações U1/T147, U3/T357 e U7/T157 no caso M=7."""
import sympy as sp

q,r,s,v,h,a,b=sp.symbols("q r s v h a b", real=True)
U1=b*v/s
U3=b*(v-1)/(s-1)
U7=(a*(s-v)+b*(v-r))/(s-r)
T147=v*h/q
T157=a*v/r
T357=(v-1)*a/(r-1)
E146=s*h-q*b
E156=a*s-b*r
E356=a*s-a-b*r+b

assert sp.factor(U1-T147 + v*E146/(q*s)) == 0
assert sp.factor(U3-T357 + (v-1)*E356/((r-1)*(s-1))) == 0
assert sp.factor(U7-T157 - (r-v)*(-E156)/(r*(r-s))) == 0

print("OK: U1-T147 = -v*E146/(q*s); implicação já conhecida.")
print("OK: U3-T357 = -(v-1)*E356/((r-1)*(s-1)); C3 dá U3>T357.")
print("OK: U7-T157 = (r-v)*(-E156)/(r*(r-s)); C1 dá U7>T157.")
print("Nenhuma nova redução de assinaturas reivindicada.")
