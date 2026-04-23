conjuntoA = {1,2,3,4, "Ola"}
conjuntoB = {3,4,5,6}

uniao = conjuntoA | conjuntoB
print(uniao)

inter = conjuntoA & conjuntoB
print(inter)

dif = conjuntoA - conjuntoB
print(dif)

dif = conjuntoB ^ conjuntoA
print(dif)