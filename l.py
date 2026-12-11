import sys
from leitor import lerPrograma
from execucao import executar

parametros=sys.argv[1:]
verbose = False

if parametros and parametros[0]== "-v":
    verbose= True
    parametros = parametros[1:]

if not parametros:
    print("para conseguir rodar digite python l.py [-v] <nome do arquivo> [X1 X2 ...]")
    sys.exit(1)


caminho = parametros[0] 
entradas = []

for item in parametros[1:]:
    try:
        numero =int(item)
        
    except ValueError:
        print ("Erro: valor invalido")
        sys.exit(1)

    if numero< 0:
        print("Erro: valor negativo")
        sys.exit(1)

    entradas.append(numero)

try: 
    programa=lerPrograma(caminho)
    y=executar(programa, entradas, verbose)
    print(f"Y={y}")
except FileNotFoundError:
    print("Erro:arquivo nao encontrado")
    sys.exit(1)
except ValueError as erro:
    print(f"Erro:{erro}")
    sys.exit(1)