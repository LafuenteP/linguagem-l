import sys


def nome_valido(nome):
    if nome == "Y":
        return True
    if len(nome) >= 1 and nome[0] in ("X", "Z"):
        resto = nome[1:]
        return resto == "" or resto.isdigit()
    return False


def normalizar(nome):
    if nome == "X" or nome == "Z":
        return nome + "1"
    return nome


def lerPrograma(caminho):
    instrucoes = []

    with open(caminho, "r", encoding="utf-8") as arq:
        for num_linha, linha in enumerate(arq, 1):
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue

            if ":" in linha:
                rotulo, cmd = linha.split(":", 1)
                rotulo = rotulo.strip()
                cmd = cmd.strip()
                if not rotulo:
                    raise ValueError(f"Linha {num_linha}: rótulo vazio")
            else:
                rotulo = None
                cmd = linha

            tokens = cmd.split()

            if tokens and tokens[0] == "IF":
                if len(tokens) != 6 or tokens[2] != "!=" or tokens[3] != "0" or tokens[4] != "GOTO":
                    raise ValueError(f"Linha {num_linha}: IF inválido ({cmd})")
                tipo = "if"
                var = tokens[1]
                destino = tokens[5]

            elif "<-" in cmd:
                esq, dir = cmd.split("<-", 1)
                esq = esq.strip()
                dir = dir.replace(" ", "")

                if dir.endswith("+1"):
                    tipo = "inc"
                elif dir.endswith("-1"):
                    tipo = "dec"
                else:
                    raise ValueError(f"Linha {num_linha}: operação inválida ({cmd})")

                var_dir = dir[:-2]
                if not nome_valido(var_dir) or normalizar(var_dir) != normalizar(esq):
                    raise ValueError(f"Linha {num_linha}: variáveis diferentes ({cmd})")

                var = esq
                destino = None

            else:
                raise ValueError(f"Linha {num_linha}: comando inválido ({cmd})")

            if not nome_valido(var):
                raise ValueError(f"Linha {num_linha}: variável inválida ({var})")

            instrucoes.append({
                "linha": num_linha,
                "rotulo": rotulo,
                "tipo": tipo,
                "var": normalizar(var),
                "destino": destino
            })

    return instrucoes


if __name__ == "__main__":
    prog = lerPrograma(sys.argv[1])
    for inst in prog:
        print(inst)