# Temos um dicionário para cada variável, com seus rótulos e posições
# As entradas recebem um variável associada a ela

def formatainstrucao(comando):
    tipo = comando["tipo"]
    var = comando["var"]

    if tipo == "inc":
        texto= f"{var}<-{var}+1"
    elif tipo == "dec":
        texto = f"{var}<-{var}-1"
    else:
        texto = f"IF {var} != 0 GOTO {comando['destino']}"

    if comando["rotulo"] is not None:
        texto =f"{comando['rotulo']}:{texto}"

    return texto


def formatavariaveis(variaveis):
    partes=[]
    for nome, valor in variaveis.items():
        partes.append(f"{nome}={valor}")
    if "Y" not in variaveis:
        partes.append("Y=0")
    return " ".join(partes)

def executar(programa, entradas, verbose=False):
    variaveis = {}

    for i, valor in enumerate(entradas, start=1):
        variaveis[f"X{i}"] = valor

    rotulos = {}
    for indice, comando in enumerate(programa):
        if comando["rotulo"] is not None and comando["rotulo"] not in rotulos:
            rotulos[comando["rotulo"]] = indice

    if verbose:
        print(f"inicio | {formatavariaveis(variaveis)}")


    pc = 0
    passo=0
    while pc < len(programa):
        comando = programa[pc]
        tipo = comando["tipo"]
        var = comando["var"]
        passo+=1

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
                    if verbose:
                        print(f"passo {passo} | linha {comando['linha']} | {formatainstrucao(comando)} | {formatavariaveis(variaveis)} (fim: rotulo {destino} nao existe)")
                    break
                pc = rotulos[destino]
            else:
                pc += 1

        if verbose:
            print(f"passo {passo} | linha {comando['linha']} | {formatainstrucao(comando)} | {formatavariaveis(variaveis)}")

    return variaveis.get("Y", 0)