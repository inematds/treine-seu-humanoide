# Treine seu Humanoide

[![Treine seu Humanoide](guia/assets/banner.jpg)](https://inematds.github.io/treine-seu-humanoide/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer um humanoide que faça o seu trabalho, e não só o da propaganda. Nem todo robô deixa você ensinar algo novo: o Unitree G1 de US$ 13.500, por exemplo, vem sem dedos e não aceita programa seu, segundo a tabela do fabricante. Este kit gratuito compara 10 modelos, mostra o que cada um traz da caixa e diz como ensinar o resto, do básico ao avançado. Serve para quem pensa em comprar, já comprou ou quer trabalhar com isso. Você não precisa ter um robô para usar.

## 📖 Guia de uso

- [Guia ilustrado, em 6 partes](https://inematds.github.io/treine-seu-humanoide/guia/)
- 🎬 Vídeo: [Este robô não aprende com você: descubra antes de pagar](https://www.youtube.com/watch?v=KKVbk0qaYm8)
- 🎬 Short: [O robô copiou o boxe e caiu no simulador: copiar não basta](https://www.youtube.com/watch?v=9ZB4bi3p27o)
- [Playbook: da pasta vazia ao kit](PLAYBOOK.md)
- Kit: este repositório

## Peça para a sua IA

Cole no Claude Code ou no Codex:

```text
Leia o repositório https://github.com/inematds/treine-seu-humanoide (README e treino.py).
Explique em linguagem simples o que o kit faz. Não mude nada ainda.
Depois do meu sim:
1. Baixe o kit e rode os testes.
2. Pergunte qual robô eu tenho ou quero comprar e o que eu quero que ele faça.
3. Rode "caixa" e "caminho" com as minhas respostas e me diga se está liberado ou bloqueado.
4. Escreva o plano de treino e me mostre o que resolver primeiro.
5. Me entregue as perguntas para o vendedor.
Não comande nenhum robô, não instale programa de treino e não use serviço pago sem eu pedir.
```

## Quanto custa

O guia, o kit e os cursos são grátis, e nada aqui cobra por uso. Se você pedir ajuda a uma IA, ela gasta o limite do seu plano. O que custa é o resto: um computador com placa NVIDIA para o treino pesado e o robô, de US$ 4.900 (R1 AIR) a US$ 29.900 (H2), sem imposto e frete, preços lidos em 28/12/2026. As versões EDU da Unitree são sob consulta.

## O que vem no kit

Este kit serve para você saber o que o robô já faz, o que falta ensinar e por qual caminho. Para isso, você recebe:

**Um programa que faz seis coisas ([treino.py](treino.py))**

- **Ficha da caixa:** compara 10 modelos: preço, programa seu, mãos, bateria e garantia.
- **Caminho do treino:** diz como se ensina o que você quer e se a sua versão deixa.
- **Conta da gravação:** calcula as horas para gravar as demonstrações.
- **Plano de treino:** escreve o plano com o que resolver, a ordem e quando parar.
- **Liberação do robô real:** lê a lista de dez itens e só libera com todos.
- **Fatos com fonte:** mostra 39 fatos, com quem disse, data e link.

**E o que vem junto**

- **[Perguntas ao vendedor](modelos/perguntas-ao-vendedor.md):** dez perguntas para fazer antes de pagar.
- **[Lista de conferência](modelos/antes-do-robo-real.csv):** os dez itens antes de ligar o robô real, com um [exemplo preenchido](exemplos/antes-do-robo-real.csv).
- **[Playbook](PLAYBOOK.md):** ensina a montar o kit da pasta vazia, com pedidos para a IA.
- **[31 testes automáticos](testes/test_treino.py):** conferem as contas, os bloqueios e se todo fato tem fonte.

---

## Instalação técnica

Python 3.8 ou mais novo, só biblioteca padrão. Conferido em Linux com Python 3.12 em 28/12/2026. Não usa internet, IA nem API, e não envia comando a robô.

```sh
git clone https://github.com/inematds/treine-seu-humanoide.git
cd treine-seu-humanoide
python3 -m unittest discover -s testes
```

A saída termina em `Ran 31 tests` e `OK`.

| Comando | Para que serve |
|---|---|
| `python3 treino.py caixa` | Os 10 modelos lado a lado; `caixa g1` mostra um só |
| `python3 treino.py caminho --quero tarefa --modelo g1-edu` | Como se ensina e se a versão deixa |
| `python3 treino.py gravacao --certas 100 --segundos 40 --descarte 20` | Horas de gravação |
| `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"` | Escreve `plano.md`; não sobrescreve arquivo |
| `python3 treino.py liberar exemplos/antes-do-robo-real.csv` | Confere os dez itens |
| `python3 treino.py fatos --tema seguranca` | Fatos com fonte e data |

Objetivos do `--quero`: `pronto`, `rotina`, `tarefa`, `movimento`, `andar`.

Saídas: `0` certo ou liberado, `1` bloqueado, `2` erro de entrada.

### Os cinco níveis de treino

| Nível | Objetivo | Jeito | Prática sem robô |
|---|---|---|---|
| 1 | `pronto` | usar o que já vem | não se aplica |
| 2 | `rotina` | ações prontas em sequência | [Operar](https://inematds.github.io/formacao-fth-operar-v72/) |
| 3 | `tarefa` | teleoperar, gravar e ajustar um modelo | [Real2Sim](https://github.com/inematds/robotica-real2sim) (braço) |
| 4 | `movimento` | captura, adaptação ao corpo e rastreio | [Corpo inteiro](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) |
| 5 | `andar` | aprendizado por reforço | [Andar](https://inematds.github.io/formacao-fth-locomocao-v72/) |

A passagem para o robô real está em [Do simulador ao chão](https://inematds.github.io/formacao-fth-sim2real-v72/). Para conhecer o corpo do G1 antes, veja [Anatomia](https://inematds.github.io/formacao-fth-anatomia-v72/).

### Arquivos

- `treino.py`: o programa.
- `dados/modelos.csv`: a ficha dos 10 modelos, com fonte e data.
- `dados/caminhos.csv`: os cinco níveis e o que cada um pede.
- `dados/fatos.csv`: 39 fatos, com tipo (fabricante, manual, documentação, artigo, imprensa ou medição nossa).
- `modelos/` e `exemplos/` (lista de conferência e perguntas em português, inglês e espanhol) e `testes/`.

### Limites

- O INEMA não tem humanoide físico. As medições próprias são de simulador, em CPU.
- O treino em placa de vídeo descrito aqui vem da documentação oficial; nós ainda não o repetimos.
- `LIBERADO` significa que a ficha não impede. Confirme a versão por escrito com o vendedor.
- "Não encontrado" descreve as páginas lidas em 28/12/2026.

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Ler as fichas dos fabricantes e atualizar os CSV | editar `dados/*.csv` | 🧠 sessão com o Nei |
| 2 | Testar | `python3 -m unittest discover -s testes` | ⚙️ script |
| 3 | Montar o guia nos 3 idiomas | `novo-guia.py treine-seu-humanoide --idiomas` | ⚙️ script + 🤖 tradutor |
| 4 | Conferir o guia | `pronto-para-revisar.py .` | ⚙️ script |
| 5 | Revisar com quem não escreveu | `revisor.sh --autor claude` | 🤖 revisor |
| 6 | Publicar | `git push` (o Pages sai pelo GitHub Actions) | ⚙️ Actions |
| 7 | Vídeos do canal INEMA Robot | fila de vídeos | ⚙️ fila + 🤖 `claude -p` |

## Veja também

- [Humanoide na Prática](https://inematds.github.io/humanoide-na-pratica/guia/): bateria, alugar ou comprar e quanto cobrar por uma tarefa.
- [Régua do Humanoide](https://inematds.github.io/humanoide-em-casa/guia/): oito perguntas para cada vídeo de robô.
- [Humanoides sem Propaganda](https://inematds.github.io/humanoides-sem-propaganda/guia/): o que já está à venda, em piloto ou só anunciado.

## Licença

MIT. As marcas citadas pertencem aos fabricantes. Projeto independente, sem ligação com eles.
