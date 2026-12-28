# Entrena tu Humanoide

[![Entrena tu Humanoide](guia/assets/banner-es.jpg)](https://inematds.github.io/treine-seu-humanoide/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres un humanoide que haga tu trabajo, y no solo el de la publicidad. No todos los robots te dejan enseñarles algo nuevo: el Unitree G1 de US$ 13.500, por ejemplo, viene sin dedos y no acepta programas tuyos, según la tabla del fabricante. Este kit gratuito compara 10 modelos, muestra lo que cada uno trae de fábrica y explica cómo enseñarle el resto, desde lo básico hasta lo avanzado. Sirve para quien piensa comprar, ya compró o quiere trabajar con esto. No necesitas tener un robot para usarlo.

## 📖 Guía de uso

- [Guía ilustrada, en 6 partes](https://inematds.github.io/treine-seu-humanoide/guia/es/)
- 🎬 Video (en portugués): [Este robot no aprende contigo: descúbrelo antes de pagar](https://www.youtube.com/watch?v=KKVbk0qaYm8)
- 🎬 Short (en portugués): [El robot copió el boxeo y se cayó en el simulador: copiar no basta](https://www.youtube.com/watch?v=9ZB4bi3p27o)
- [Playbook: de la carpeta vacía al kit](PLAYBOOK.es.md)
- Kit: este repositorio

## Pídeselo a tu IA

Pega esto en Claude Code o en Codex:

```text
Lee el repositorio https://github.com/inematds/treine-seu-humanoide (README y treino.py).
Explica en lenguaje sencillo qué hace el kit. No cambies nada todavía.
Después de mi sí:
1. Descarga el kit y ejecuta las pruebas.
2. Pregúntame qué robot tengo o quiero comprar y qué quiero que haga.
3. Ejecuta "caixa" y "caminho" con mis respuestas y dime si está aprobado o bloqueado.
4. Escribe el plan de entrenamiento y muéstrame qué resolver primero.
5. Entrégame las preguntas para el vendedor.
No des órdenes a ningún robot, no instales programas de entrenamiento y no uses servicios pagos sin que yo lo pida.
```

## Cuánto cuesta

La guía, el kit y los cursos son gratis, y nada de esto cobra por uso. Si le pides ayuda a una IA, esta consume el límite de tu plan. Lo que cuesta es lo demás: una computadora con tarjeta NVIDIA para el entrenamiento pesado y el robot, de US$ 4.900 (R1 AIR) a US$ 29.900 (H2), sin impuestos ni envío, precios consultados el 28/12/2026. Las versiones EDU de Unitree se cotizan a pedido.

## Qué incluye el kit

Este kit sirve para que sepas qué hace ya el robot, qué falta enseñarle y por qué camino. Para eso, recibes:

**Un programa que hace seis cosas ([treino.py](treino.py))**

- **Ficha de fábrica:** compara 10 modelos: precio, programas propios, manos, batería y garantía.
- **Camino del entrenamiento:** indica cómo se enseña lo que quieres y si tu versión lo permite.
- **Cálculo de la grabación:** calcula las horas para grabar las demostraciones.
- **Plan de entrenamiento:** escribe el plan con lo que hay que resolver, el orden y cuándo parar.
- **Aprobación del robot real:** lee la lista de diez puntos y solo aprueba si están todos.
- **Datos con fuente:** muestra 39 datos, con quién lo dijo, fecha y enlace.

**Y lo que viene incluido**

- **[Preguntas al vendedor](modelos/perguntas-ao-vendedor.es.md):** diez preguntas para hacer antes de pagar.
- **[Lista de verificación](modelos/antes-do-robo-real.es.csv):** los diez puntos antes de encender el robot real, con un [ejemplo completado](exemplos/antes-do-robo-real.es.csv).
- **[Playbook](PLAYBOOK.es.md):** enseña a armar el kit desde la carpeta vacía, con pedidos para la IA.
- **[31 pruebas automáticas](testes/test_treino.py):** verifican los cálculos, los bloqueos y que todo dato tenga fuente.

---

## Instalación técnica

Python 3.8 o más nuevo, solo biblioteca estándar. Verificado en Linux con Python 3.12 el 28/12/2026. No usa internet, IA ni API, y no envía órdenes a ningún robot.

```sh
git clone https://github.com/inematds/treine-seu-humanoide.git
cd treine-seu-humanoide
python3 -m unittest discover -s testes
```

La salida termina en `Ran 31 tests` y `OK`.

| Comando | Para qué sirve |
|---|---|
| `python3 treino.py caixa` | Los 10 modelos lado a lado; `caixa g1` muestra uno solo |
| `python3 treino.py caminho --quero tarefa --modelo g1-edu` | Cómo se enseña y si la versión lo permite |
| `python3 treino.py gravacao --certas 100 --segundos 40 --descarte 20` | Horas de grabación |
| `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"` | Escribe `plano.md`; no sobrescribe archivos |
| `python3 treino.py liberar exemplos/antes-do-robo-real.es.csv` | Verifica los diez puntos |
| `python3 treino.py fatos --tema seguranca` | Datos con fuente y fecha |

Objetivos de `--quero`: `pronto`, `rotina`, `tarefa`, `movimento`, `andar`.

Códigos de salida: `0` correcto o aprobado, `1` bloqueado, `2` error de entrada.

### Los cinco niveles de entrenamiento

| Nivel | Objetivo | Forma | Práctica sin robot |
|---|---|---|---|
| 1 | `pronto` | usar lo que ya viene | no se aplica |
| 2 | `rotina` | acciones predefinidas en secuencia | [Operar](https://inematds.github.io/formacao-fth-operar-v72/) |
| 3 | `tarefa` | teleoperar, grabar y ajustar un modelo | [Real2Sim](https://github.com/inematds/robotica-real2sim) (brazo) |
| 4 | `movimento` | captura, adaptación al cuerpo y seguimiento | [Corpo inteiro](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) |
| 5 | `andar` | aprendizaje por refuerzo | [Andar](https://inematds.github.io/formacao-fth-locomocao-v72/) |

El paso al robot real está en [Do simulador ao chão](https://inematds.github.io/formacao-fth-sim2real-v72/). Para conocer antes el cuerpo del G1, consulta [Anatomia](https://inematds.github.io/formacao-fth-anatomia-v72/).

### Archivos

- `treino.py`: el programa.
- `dados/modelos.csv`: la ficha de los 10 modelos, con fuente y fecha.
- `dados/caminhos.csv`: los cinco niveles y lo que pide cada uno.
- `dados/fatos.csv`: 39 datos, con tipo (fabricante, manual, documentación, artículo, prensa o medición nuestra).
- `modelos/`, `exemplos/`, `testes/`.

### Límites

- INEMA no tiene un humanoide físico. Las mediciones propias son de simulador, en CPU.
- El entrenamiento en tarjeta gráfica descrito aquí proviene de la documentación oficial; nosotros todavía no lo hemos reproducido.
- `LIBERADO` (APROBADO) significa que la ficha no lo impide. Confirma la versión por escrito con el vendedor.
- `Não encontrado` (No encontrado) se refiere a las páginas consultadas el 28/12/2026.

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Leer las fichas de los fabricantes y actualizar los CSV | editar `dados/*.csv` | 🧠 sesión con Nei |
| 2 | Probar | `python3 -m unittest discover -s testes` | ⚙️ script |
| 3 | Armar la guía en los 3 idiomas | `novo-guia.py treine-seu-humanoide --idiomas` | ⚙️ script + 🤖 traductor |
| 4 | Verificar la guía | `pronto-para-revisar.py .` | ⚙️ script |
| 5 | Revisar con alguien que no la escribió | `revisor.sh --autor claude` | 🤖 revisor |
| 6 | Publicar | `git push` (Pages se publica mediante GitHub Actions) | ⚙️ Actions |
| 7 | Videos del canal INEMA Robot | cola de videos | ⚙️ cola + 🤖 `claude -p` |

## Mira también

- [Humanoide na Prática](https://inematds.github.io/humanoide-na-pratica/guia/): batería, alquilar o comprar y cuánto cobrar por una tarea.
- [Régua do Humanoide](https://inematds.github.io/humanoide-em-casa/guia/): ocho preguntas para cada video de robot.
- [Humanoides sem Propaganda](https://inematds.github.io/humanoides-sem-propaganda/guia/): lo que ya está a la venta, en piloto o solo anunciado.

## Licencia

MIT. Las marcas mencionadas pertenecen a sus fabricantes. Proyecto independiente, sin vínculo con ellos.
