# Para este teste esperamos como resposta 3
# O programa copia X1 para Y, subtraindo de X1 até zerar

from execucao import executar

programa = [
    {"linha": 1, "rotulo": "A",  "tipo": "dec", "var": "X1", "destino": None},
    {"linha": 2, "rotulo": None, "tipo": "inc", "var": "Y",  "destino": None},
    {"linha": 3, "rotulo": None, "tipo": "if",  "var": "X1", "destino": "A"},
]

print(executar(programa, [3], verbose=True))