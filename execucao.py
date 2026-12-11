# Temos um dicionário para cada variável, com seus rótulos e posições
# As entradas recebem um variável associada a ela

def executar(programa, entradas, verbose=False):
    variaveis = {}

    for i, valor in enumerate(entradas, start=1):
        variaveis[f"X{i}"] = valor

    rotulos = {}
    for indice, comando in enumerate(programa):
            if comando["rotulo"] is not None and comando["rotulo"] not in rotulos:
                rotulos[comando["rotulo"]] = indice

    pc = 0
    while pc < len(programa):
        comando = programa[pc]
        tipo = comando["tipo"]
        var = comando["var"]

        if tipo == "inc":
            variaveis[var] = variaveis.get(var, 0) + 1
            pc += 1

        elif tipo == "dec":
            variaveis[var] = max(0, variaveis.get(var, 0) - 1)
            pc += 1

        elif tipo == "if":
            if variaveis.get(var, 0) != 0:
                destino = comando["destino"]
                if destino not in rotulos:
                    break
                pc = rotulos[destino]
            else:
                pc += 1

        if verbose:
            print(f"linha {comando['linha']}: {variaveis}")

    return variaveis.get("Y", 0)