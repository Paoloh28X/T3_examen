def impmat(mat):
    for l in mat:
        print(l)
    print()

def valida(lab, res, f, c, energia):
   
    if f < 0:
        return False
    if c < 0:
        return False
    if f >= len(lab):
        return False
    if c >= len(lab[0]):
        return False

    if lab[f][c] == 99:
        return False

    if res[f][c] == 1:
        return False

    gasto = lab[f][c]
    if gasto > 0:
        if energia - gasto < 0:
            return False

    return True


def labEnergia(lab, res, f, c, energia):
   
    if f == len(lab)-1 and c == 0:  
        res[f][c] = 1
        return True

    if valida(lab, res, f, c, energia):

        res[f][c] = 1
        impmat(res)

        gasto = lab[f][c]
        nuevaEnergia = energia

        if gasto > 0:
            nuevaEnergia = energia - gasto
        elif gasto < 0:
            nuevaEnergia = energia + abs(gasto)
        
 

        # izquierda
        if labEnergia(lab, res, f, c-1, nuevaEnergia):
            return True
        
        # abajo
        if labEnergia(lab, res, f+1, c, nuevaEnergia):
            return True
        
        # arriba
        if labEnergia(lab, res, f-1, c, nuevaEnergia):
            return True
        
        # derecha
        if labEnergia(lab, res, f, c+1, nuevaEnergia):
            return True

       
        res[f][c] = 0
        return False
    else:
        return False



lab = [
    [1,  1,  1,  1, 99,  1,  1,  1, 0], 
    [1, 99, 99,  1, 99,  1, 99,  1,99],
    [1,  1, 99,  1,  1,  1, 99,  1,99],
    [99, 1, 99,  1, 99, 99, 99,  1,99],
    [1,  1, 99, -1,  1,  1,  1,  3,99],
    [-2,99, 99,  1, 99, 99, 99,  1, 1],
    [1, 99,  1, -1,  1,  1,  1,  1,99],
    [1, 99, 99, 99, 99,  2, 99,  1,99],
    [0,  1,  3,  1,  1,  1, 99,  1, 1]
]



lab[0][8] = 0
lab[8][0] = 0

res = [[0 for _ in range(9)] for _ in range(9)]

print("Laberinto Original:\n")
impmat(lab)

energiaInicial = 18

if labEnergia(lab, res, 0, 8, energiaInicial):
    print("Salimos\n")
    impmat(res)
else:
    print("Ayuda, no hay salida\n")
    impmat(res)
