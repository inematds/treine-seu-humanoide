# PLAYBOOK: Train Your Humanoid, from an empty folder to a training plan

Guide: https://inematds.github.io/treine-seu-humanoide/guia/en/ · Ready-made kit: https://github.com/inematds/treine-seu-humanoide

## 1. What you will build

```text
what I want ─> path ─> does the version allow it? ── no ─> BLOQUEADO (BLOCKED) (exit 1), with the reason
                                   │ yes
                                   v
                   recording ─> plano.md ─> simulator ─> liberar (clear) ─> real robot
```

## 2. Before you start

Python 3.8 or newer, no dependencies. Zero cost. Tested on Linux with Python 3.12 on December 28, 2026.

## 3. The final tree

```text
treine-seu-humanoide/
├── treino.py                        # the six commands
├── dados/modelos.csv                # robot spec sheet, with source and date
├── dados/caminhos.csv               # the five training levels
├── dados/fatos.csv                  # facts with source
├── modelos/antes-do-robo-real.en.csv   # checklist
├── modelos/perguntas-ao-vendedor.en.md
├── exemplos/antes-do-robo-real.en.csv
└── testes/test_treino.py
```

## 4. Step by step

1. 🧠 Create the folder: `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copy the files in the tree above from this repository. To write them from scratch with your AI, use the requests in section 5.
3. ⚙️ Run `python3 -m unittest discover -s testes`. You are done when `Ran 31 tests` and `OK` appear.
4. ⚙️ Run `python3 treino.py caminho --quero tarefa --modelo g1; echo $?`. You are done when `BLOQUEADO no Unitree G1` (BLOCKED on the Unitree G1) and the code `1` appear.
5. ⚙️ Run `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"`. You are done when `plano.md` exists.
6. 🧠 Read your robot's official spec sheet and add a line to `dados/modelos.csv`, with the link and the date.
7. 🧠 Practice in the simulator through the course for your level (table in the README).
8. ⚙️ Before the real robot, copy `modelos/antes-do-robo-real.en.csv` to `minha-lista.csv`, fill it in with yes or no and run `python3 treino.py liberar minha-lista.csv`. See a filled-in example in `exemplos/antes-do-robo-real.en.csv`. You are done when `LISTA COMPLETA: 10 de 10` (list complete: 10 of 10) appears.

## 5. Requests for the AI

**Spec sheet.** "Open the official page for model X. Copy the price, the Secondary Development line, the hands, the battery and the warranty. For each field, keep the literal excerpt, the link and today's date. Whatever is not on the page stays 'não encontrado' (not found). Do not infer from another model."

**Path.** "Write in Python, standard library only, a function that receives a goal and a model and returns what prevents it and what still needs to be checked. A goal that needs a program is blocked on a closed model. A goal that needs hands is blocked on a model without fingers. Write the tests first."

**Checklist.** "Read a CSV with item and feito. Compare it with the original list: a deleted item counts as not done. Only clear it when all are marked sim. Reject any answer other than sim or não, and any repeated item."

## 6. If something goes wrong

| What appears | What to do |
|---|---|
| `o modelo '…' não está na tabela` (the model '…' is not in the table) | Use one of the listed codes or add the line to the CSV |
| `BLOQUEADO` (BLOCKED) | Read the reason: closed version, no hands, or open program not found |
| `plano.md já existe` (plano.md already exists) | Choose another name with `--saida` |
| `escreva sim ou não` (write yes or no) | In the `feito` (done) column, yes, sim, sí or si mean done; no, não or nao mean pending. An empty cell also counts as pending |

## 7. Keeping it up to date

Price and version change. Every three months, open the links in `dados/modelos.csv`, update the field and the `conferido` column and run the tests. There is no scheduling: the kit does not query the internet.
