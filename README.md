# linguagem-l

Interpretador da Linguagem L, feito para a atividade de Teoria da Computação (Prof. Alexandre Arruda).

Equipe: Évila Vasconcelos, Lafuente Paulino e Maykon Wendel.

A Linguagem L só tem três comandos: somar 1 numa variável, tirar 1 de uma variável e desviar se uma variável for diferente de zero. Mesmo assim, dá pra montar soma, multiplicação e outras funções com eles, e é isso que os exemplos da pasta `exemplos/` mostram.

## Como rodar

Precisa só do Python 3, sem instalar nada.

```bash
python l.py [-v] <arquivo do programa> [X1 X2 X3 ...]
```

- O primeiro argumento é o arquivo `.txt` com o programa em L.
- Depois vêm os valores das entradas, na ordem: o primeiro vira X1, o segundo X2, e assim por diante.
- O `-v` é opcional e, se usado, vem antes do arquivo.

Por exemplo, para somar 2 e 3:

```bash
python l.py exemplos/soma.txt 2 3
```

```
Y=5
```

### Modo passo a passo (-v)

Com o `-v`, o programa mostra o estado inicial e, depois de cada comando, o número do passo, a linha do arquivo, a instrução executada e o valor de todas as variáveis. No fim aparece o Y.

```bash
python l.py -v exemplos/soma.txt 1 0
```

```
inicio | X1=1 X2=0 Y=0
passo 1 | linha 2 | Z1<-Z1+1 | X1=1 X2=0 Z1=1 Y=0
passo 2 | linha 4 | A:IF X1 != 0 GOTO B | X1=1 X2=0 Z1=1 Y=0
passo 3 | linha 6 | B:X1<-X1-1 | X1=0 X2=0 Z1=1 Y=0
passo 4 | linha 7 | Y<-Y+1 | X1=0 X2=0 Z1=1 Y=1
...
passo 9 | linha 11 | IF Z1 != 0 GOTO E | X1=0 X2=0 Z1=1 Y=1 (fim: rotulo E nao existe)
Y=1
```

### Erros

Se faltar o arquivo, se um valor não for número, se for negativo ou se o arquivo não existir, o programa avisa e para:

```
python l.py
para conseguir rodar digite python l.py [-v] <nome do arquivo> [X1 X2 ...]

python l.py exemplos/soma.txt 2 abc
Erro: valor invalido
```

Uma linha do programa fora do formato também dá erro, dizendo o número da linha.

## Como escrever um programa em L

Uma instrução por linha. Como ← e ≠ não estão no teclado, usamos `<-` e `!=`:

| Na aula | No arquivo |
| --- | --- |
| V ← V + 1 | `V <- V + 1` |
| V ← V - 1 | `V <- V - 1` |
| IF V ≠ 0 GOTO L | `IF V != 0 GOTO L` |
| [A] X ← X - 1 | `A: X1 <- X1 - 1` |

Regras:

- O rótulo vem antes do comando, seguido de dois pontos.
- Tudo em maiúsculo.
- As variáveis são `Y` (saída), `X1, X2, ...` (entradas) e `Z1, Z2, ...` (locais). `X` e `Z` sem número valem como `X1` e `Z1`.
- Toda variável começa em 0, menos as entradas.
- `V <- V - 1` com V valendo 0 deixa V em 0.
- Linhas vazias e linhas começando com `#` são ignoradas, então dá pra comentar o programa.

O programa para quando passa da última linha ou quando um GOTO vai para um rótulo que não existe. Por costume, usamos `E` para isso. O resultado é o valor de Y nesse momento.

Como a linguagem não tem GOTO sem condição, os exemplos usam uma variável Z que recebe 1 no começo e nunca mais muda. Assim, `IF Z1 != 0 GOTO A` sempre desvia.

## Exemplos

| Arquivo | O que calcula | Comando | Resultado |
| --- | --- | --- | --- |
| `exemplos/soma.txt` | X1 + X2 | `python l.py exemplos/soma.txt 2 3` | `Y=5` |
| `exemplos/multiplicacao.txt` | X1 × X2 | `python l.py exemplos/multiplicacao.txt 2 3` | `Y=6` |
| `exemplos/multiplicacao.txt` | X1 × X2 | `python l.py exemplos/multiplicacao.txt 5 0` | `Y=0` |
| `exemplos/teste_rotulo_repetido.txt` | testa o GOTO com dois rótulos iguais | `python l.py exemplos/teste_rotulo_repetido.txt 2` | `Y=2` |
| `exemplos/monus.txt` | X1 ∸ X2 (dá 0 se X2 > X1) | `python l.py exemplos/monus.txt 3 5` | `Y=0` |
| `exemplos/fatorial.txt` | X1! | `python l.py exemplos/fatorial.txt 4` | `Y=24` |

A soma passa X1 para Y, uma unidade por vez, e depois faz o mesmo com X2.

A multiplicação soma X2 em Y, X1 vezes. Como a soma vai zerando X2, o Z1 guarda quanto foi tirado para devolver antes da próxima volta.

O teste de rótulo repetido confere que o GOTO vai para a primeira instrução com aquele rótulo, como manda a definição da linguagem.

## Arquivos

| Arquivo | O que faz |
| --- | --- |
| `l.py` | Arquivo principal: lê os argumentos, chama o leitor e a execução e mostra o Y |
| `leitor.py` | Lê o `.txt` e transforma cada linha numa instrução, conferindo se está no formato certo |
| `execucao.py` | Executa as instruções uma por uma e cuida do `-v` |
| `teste_execucao.py` | Teste rápido da execução, sem passar pelo leitor |
| `exemplos/` | Programas em L para rodar |
