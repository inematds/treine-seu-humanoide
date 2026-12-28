# PLAYBOOK: Treine seu Humanoide, da pasta vazia ao plano de treino

Guia: https://inematds.github.io/treine-seu-humanoide/guia/ · Kit pronto: https://github.com/inematds/treine-seu-humanoide

## 1. O que você vai construir

```text
o que eu quero ─> caminho ─> a versão deixa? ── não ─> BLOQUEADO (saída 1), com o motivo
                                   │ sim
                                   v
                   gravacao ─> plano.md ─> simulador ─> liberar ─> robô real
```

## 2. Antes de começar

Python 3.8 ou mais novo, sem dependências. Custo zero. Testado em Linux com Python 3.12 em 28/12/2026.

## 3. A árvore final

```text
treine-seu-humanoide/
├── treino.py                        # os seis comandos
├── dados/modelos.csv                # ficha dos robôs, com fonte e data
├── dados/caminhos.csv               # os cinco níveis de treino
├── dados/fatos.csv                  # fatos com fonte
├── modelos/antes-do-robo-real.csv   # lista de conferência
├── modelos/perguntas-ao-vendedor.md
├── exemplos/antes-do-robo-real.csv
└── testes/test_treino.py
```

## 4. Passo a passo

1. 🧠 Crie a pasta: `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copie deste repositório os arquivos da árvore acima. Para escrever do zero com a sua IA, use os pedidos da seção 5.
3. ⚙️ Rode `python3 -m unittest discover -s testes`. Pronto quando sair `Ran 31 tests` e `OK`.
4. ⚙️ Rode `python3 treino.py caminho --quero tarefa --modelo g1; echo $?`. Pronto quando sair `BLOQUEADO no Unitree G1` e o código `1`.
5. ⚙️ Rode `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"`. Pronto quando existir o `plano.md`.
6. 🧠 Leia a ficha oficial do seu robô e acrescente uma linha em `dados/modelos.csv`, com o link e a data.
7. 🧠 Pratique no simulador pelo curso do seu nível (tabela no README).
8. ⚙️ Antes do robô real, preencha a lista e rode `python3 treino.py liberar minha-lista.csv` (copie antes a lista de `modelos/`). Pronto quando sair `LISTA COMPLETA: 10 de 10`.

## 5. Pedidos para a IA

**Ficha.** "Abra a página oficial do modelo X. Copie o preço, a linha Secondary Development, as mãos, a bateria e a garantia. Para cada campo, guarde o trecho literal, o link e a data de hoje. O que não estiver na página fica 'não encontrado'. Não deduza de outro modelo."

**Caminho.** "Escreva em Python, só biblioteca padrão, uma função que receba um objetivo e um modelo e devolva o que impede e o que falta conferir. Objetivo que precisa de programa bloqueia em modelo fechado. Objetivo que precisa de mãos bloqueia em modelo sem dedos. Escreva os testes antes."

**Lista de conferência.** "Leia um CSV com item e feito. Compare com a lista original: item apagado conta como não feito. Só libere com todos marcados sim. Recuse resposta diferente de sim ou não e item repetido."

## 6. Se algo der errado

| O que aparece | O que fazer |
|---|---|
| `o modelo '…' não está na tabela` | Use um dos códigos listados ou acrescente a linha no CSV |
| `BLOQUEADO` | Leia o motivo: versão fechada, sem mãos, ou programa aberto não encontrado |
| `plano.md já existe` | Escolha outro nome com `--saida` |
| `escreva sim ou não` | A coluna `feito` aceita sim, sí, si ou yes para feito, e não, nao ou no para pendente. Vazia também conta como pendente |

## 7. Manter em dia

Preço e versão mudam. A cada três meses, abra os links de `dados/modelos.csv`, atualize o campo e a coluna `conferido` e rode os testes. Não há agendamento: o kit não consulta a internet.
