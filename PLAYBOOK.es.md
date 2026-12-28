# PLAYBOOK: Entrena a tu humanoide, de la carpeta vacía al plan de entrenamiento

Guía: https://inematds.github.io/treine-seu-humanoide/guia/es/ · Kit listo: https://github.com/inematds/treine-seu-humanoide

## 1. Lo que vas a construir

```text
lo que quiero ─> camino ─> ¿la versión lo permite? ── no ─> BLOQUEADO (salida 1), con el motivo
                                     │ sí
                                     v
                    grabación ─> plano.md ─> simulador ─> liberar ─> robot real
```

## 2. Antes de empezar

Python 3.8 o más nuevo, sin dependencias. Costo cero. Probado en Linux con Python 3.12 el 28/12/2026.

## 3. El árbol final

```text
treine-seu-humanoide/
├── treino.py                        # los seis comandos
├── dados/modelos.csv                # ficha de los robots, con fuente y fecha
├── dados/caminhos.csv               # los cinco niveles de entrenamiento
├── dados/fatos.csv                  # datos con fuente
├── modelos/antes-do-robo-real.es.csv   # lista de verificación
├── modelos/perguntas-ao-vendedor.es.md
├── exemplos/antes-do-robo-real.es.csv
└── testes/test_treino.py
```

## 4. Paso a paso

1. 🧠 Crea la carpeta: `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copia de este repositorio los archivos del árbol de arriba. Para escribirlos desde cero con tu IA, usa los pedidos de la sección 5.
3. ⚙️ Ejecuta `python3 -m unittest discover -s testes`. Está listo cuando aparezca `Ran 31 tests` y `OK`.
4. ⚙️ Ejecuta `python3 treino.py caminho --quero tarefa --modelo g1; echo $?`. Está listo cuando aparezca `BLOQUEADO no Unitree G1` (BLOQUEADO en el Unitree G1) y el código `1`.
5. ⚙️ Ejecuta `python3 treino.py plano --quero tarefa --modelo g1-edu --nome "Guardar canecas"`. Está listo cuando exista el `plano.md`.
6. 🧠 Lee la ficha oficial de tu robot y agrega una línea en `dados/modelos.csv`, con el enlace y la fecha.
7. 🧠 Practica en el simulador con el curso de tu nivel (tabla en el README).
8. ⚙️ Antes del robot real, copia `modelos/antes-do-robo-real.es.csv` a `minha-lista.csv`, complétala con sí o no y ejecuta `python3 treino.py liberar minha-lista.csv`. Hay un ejemplo completado en `exemplos/antes-do-robo-real.es.csv`. Está listo cuando aparece `LISTA COMPLETA: 10 de 10` (lista completa: 10 de 10).

## 5. Pedidos para la IA

**Ficha.** "Abre la página oficial del modelo X. Copia el precio, la línea Secondary Development, las manos, la batería y la garantía. Para cada campo, guarda el fragmento literal, el enlace y la fecha de hoy. Lo que no esté en la página queda como 'no encontrado'. No lo deduzcas de otro modelo."

**Camino.** "Escribe en Python, solo con la biblioteca estándar, una función que reciba un objetivo y un modelo y devuelva lo que lo impide y lo que falta verificar. Un objetivo que necesita programa se bloquea en un modelo cerrado. Un objetivo que necesita manos se bloquea en un modelo sin dedos. Escribe las pruebas antes."

**Lista de verificación.** "Lee un CSV con ítem y hecho. Compáralo con la lista original: un ítem borrado cuenta como no hecho. Libera solo si todos están marcados con sí. Rechaza respuestas distintas de sí o no e ítems repetidos."

## 6. Si algo sale mal

| Lo que aparece | Qué hacer |
|---|---|
| `o modelo '…' não está na tabela` (el modelo '…' no está en la tabla) | Usa uno de los códigos listados o agrega la línea en el CSV |
| `BLOQUEADO` (BLOQUEADO) | Lee el motivo: versión cerrada, sin manos, o programa abierto no encontrado |
| `plano.md já existe` (plano.md ya existe) | Elige otro nombre con `--saida` |
| `escreva sim ou não` (escribe sí o no) | En la columna `feito` (hecho), sí, si, sim o yes significan hecho; no, não o nao significan pendiente. Una celda vacía también cuenta como pendiente |

## 7. Mantener al día

El precio y la versión cambian. Cada tres meses, abre los enlaces de `dados/modelos.csv`, actualiza el campo y la columna `conferido` y ejecuta las pruebas. No hay programación automática: el kit no consulta internet.
