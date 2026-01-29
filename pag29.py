def pesquisa_binaria(lista, valor):
    baixo = 0
    alto = len(lista) - 1
    while baixo <= alto:
        meio = (baixo + alto) // 2
        chute = lista[meio]
        if chute == valor:
            return meio
        if chute > valor:
            alto = meio - 1
        else:
            baixo = meio + 1 
    return None

lista = [1,3,5,7,9,11,13,15,27,19,21]

print (pesquisa_binaria(lista,7))