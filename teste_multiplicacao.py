# Não existe multiplicação, salto incondicional, nem cópia de variável, então, para multiplicar somamos X várias vezes Y.

from execucao import executar

def cmd(linha, rotulo, tipo, var, destino=None):
    return {"linha": linha, "rotulo": rotulo, "tipo": tipo,
            "var": var, "destino": destino}

multiplicacao = [
    cmd(1,  None, "inc", "W"),
    cmd(2,  "A",  "if",  "X1", "B"),
    cmd(3,  None, "if",  "W",  "E"),
    cmd(4,  "B",  "dec", "X1"),
    cmd(5,  "C",  "if",  "X2", "D"),
    cmd(6,  None, "if",  "W",  "F"),
    cmd(7,  "D",  "dec", "X2"),
    cmd(8,  None, "inc", "Y"),
    cmd(9,  None, "inc", "Z"),
    cmd(10, None, "if",  "W",  "C"),
    cmd(11, "F",  "if",  "Z",  "G"),
    cmd(12, None, "if",  "W",  "A"),
    cmd(13, "G",  "dec", "Z"),
    cmd(14, None, "inc", "X2"),
    cmd(15, None, "if",  "W",  "F"),
]

print(executar(multiplicacao, [3, 4]))
print(executar(multiplicacao, [0, 5]))
print(executar(multiplicacao, [5, 0]))
print(executar(multiplicacao, [1, 7]))

# As saídas que esperamos são 12, 0, 0 e 7, respectivamente.