# Train Your Humanoid

[![Train Your Humanoid](guia/assets/banner-en.jpg)](https://inematds.github.io/treine-seu-humanoide/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want a humanoid that does your work, not just the work in the ads. Not every robot lets you teach it something new: the US$13,500 Unitree G1, for example, comes without fingers and does not accept your own programs, according to the manufacturer's table. This free kit compares 10 models, shows what each one brings out of the box, and explains how to teach the rest, from basic to advanced. It is for anyone who is thinking of buying one, has already bought one, or wants to work with them. You don't need to own a robot to use it.

## 📖 User guide

- [Illustrated guide, in 6 parts](https://inematds.github.io/treine-seu-humanoide/guia/en/)
- 🎬 Video (in Portuguese): [This robot doesn't learn from you: find out before you pay](https://www.youtube.com/watch?v=KKVbk0qaYm8)
- 🎬 Short (in Portuguese): [The robot copied boxing and fell in the simulator: copying isn't enough](https://www.youtube.com/watch?v=9ZB4bi3p27o)
- [Playbook: from an empty folder to the kit](PLAYBOOK.en.md)
- Kit: this repository

## Ask your AI

Paste into Claude Code or Codex:

```text
Read the repository https://github.com/inematds/treine-seu-humanoide (README and treino.py).
Explain in plain language what the kit does. Don't change anything yet.
After I say yes:
1. Download the kit and run the tests.
2. Ask which robot I have or want to buy and what I want it to do.
3. Run "caixa" and "caminho" with my answers and tell me whether it is cleared or blocked.
4. Write the training plan and show me what to solve first.
5. Give me the questions for the seller.
Don't command any robot, don't install any training software, and don't use any paid service unless I ask.
```

## How much it costs

The guide, the kit, and the courses are free, and nothing here charges per use. If you ask an AI for help, it uses up your plan's limit. What costs money is the rest: a computer with an NVIDIA graphics card for the heavy training, and the robot, from US$4,900 (R1 AIR) to US$29,900 (H2), not including tax and shipping, prices read on December 28, 2026. Unitree's EDU versions are quoted on request.

## What's in the kit

This kit helps you find out what the robot already does, what still needs to be taught, and which route to take. For that, you get:

**A program that does six things ([treino.py](treino.py))**

- **Box sheet:** compares 10 models: price, your own programs, hands, battery, and warranty.
- **Training path:** says how to teach what you want and whether your version allows it.
- **Recording estimate:** calculates the hours needed to record the demonstrations.
- **Training plan:** writes the plan with what to solve, in what order, and when to stop.
- **Real robot clearance:** reads the ten-item list and only clears you when all of them are met.
- **Sourced facts:** shows 39 facts, with who said it, date, and link.

**And what comes with it**

- **[Questions for the seller](modelos/perguntas-ao-vendedor.en.md):** ten questions to ask before paying.
- **[Checklist](modelos/antes-do-robo-real.en.csv):** the ten items to check before turning on the real robot, with a [filled-in example](exemplos/antes-do-robo-real.en.csv).
- **[Playbook](PLAYBOOK.en.md):** teaches you to build the kit from an empty folder, with requests for the AI.
- **[31 automated tests](testes/test_treino.py):** check the calculations, the blocks, and whether every fact has a source.

---

## Technical installation

Python 3.8 or newer, standard library only. Checked on Linux with Python 3.12 on December 28, 2026. It uses no internet, AI, or API, and sends no commands to any robot.

```sh
git clone https://github.com/inematds/treine-seu-humanoide.git
cd treine-seu-humanoide
python3 -m unittest discover -s testes
```

The output ends with `Ran 31 tests` and `OK`.

| Command | What it is for |
|---|---|
| `python3 treino.py caixa` | The 10 models side by side; `caixa g1` shows just one |
| `python3 treino.py caminho --quero tarefa --modelo g1-edu` | How to teach it and whether the version allows it |
| `python3 treino.py gravacao --certas 100 --segundos 40 --descarte 20` | Recording hours |
| `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"` | Writes `plano.md`; does not overwrite files |
| `python3 treino.py liberar exemplos/antes-do-robo-real.en.csv` | Checks the ten items |
| `python3 treino.py fatos --tema seguranca` | Facts with source and date |

Goals for `--quero`: `pronto`, `rotina`, `tarefa`, `movimento`, `andar`.

Exit codes: `0` success or cleared, `1` blocked, `2` input error.

### The five training levels

| Level | Goal | Method | Practice without a robot |
|---|---|---|---|
| 1 | `pronto` | use what already comes with it | not applicable |
| 2 | `rotina` | ready-made actions in sequence | [Operating](https://inematds.github.io/formacao-fth-operar-v72/) |
| 3 | `tarefa` | teleoperate, record, and fine-tune a model | [Real2Sim](https://github.com/inematds/robotica-real2sim) (arm) |
| 4 | `movimento` | motion capture, adaptation to the body, and tracking | [Whole body](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) |
| 5 | `andar` | reinforcement learning | [Walking](https://inematds.github.io/formacao-fth-locomocao-v72/) |

The transition to the real robot is covered in [From simulator to floor](https://inematds.github.io/formacao-fth-sim2real-v72/). To get to know the G1's body first, see [Anatomy](https://inematds.github.io/formacao-fth-anatomia-v72/).

### Files

- `treino.py`: the program.
- `dados/modelos.csv`: the sheet for the 10 models, with source and date.
- `dados/caminhos.csv`: the five levels and what each one requires.
- `dados/fatos.csv`: 39 facts, with type (manufacturer, manual, documentation, paper, press, or our own measurement).
- `modelos/`, `exemplos/`, `testes/`.

### Limits

- INEMA has no physical humanoid. Its own measurements come from a simulator, on CPU.
- The GPU training described here comes from the official documentation; we have not reproduced it yet.
- `LIBERADO` (CLEARED) means the sheet does not rule it out. Confirm the version in writing with the seller.
- "Not found" refers to the pages read on December 28, 2026.

## The process, from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Read the manufacturers' spec sheets and update the CSVs | edit `dados/*.csv` | 🧠 session with Nei |
| 2 | Test | `python3 -m unittest discover -s testes` | ⚙️ script |
| 3 | Build the guide in the 3 languages | `novo-guia.py treine-seu-humanoide --idiomas` | ⚙️ script + 🤖 translator |
| 4 | Check the guide | `pronto-para-revisar.py .` | ⚙️ script |
| 5 | Review by someone who did not write it | `revisor.sh --autor claude` | 🤖 reviewer |
| 6 | Publish | `git push` (Pages is deployed by GitHub Actions) | ⚙️ Actions |
| 7 | Videos for the INEMA Robot channel | video queue | ⚙️ queue + 🤖 `claude -p` |

## See also

- [Humanoide na Prática](https://inematds.github.io/humanoide-na-pratica/guia/): battery, renting or buying, and how much to charge for a task.
- [Régua do Humanoide](https://inematds.github.io/humanoide-em-casa/guia/): eight questions for every robot video.
- [Humanoides sem Propaganda](https://inematds.github.io/humanoides-sem-propaganda/guia/): what is already on sale, in pilot, or only announced.

## License

MIT. The brands mentioned belong to their manufacturers. Independent project, not affiliated with them.
