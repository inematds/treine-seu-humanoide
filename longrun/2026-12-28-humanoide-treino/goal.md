# Goal — humanoide-treino

- **Início:** 2026-12-28 · **Agente:** Claude (terminal) · **Tetos:** memória 8 G, sem GPU, sem modelo local novo, sem API de modelo

## Resultado
Projeto `treine-seu-humanoide` publicado (guia PT/EN/ES + kit + playbook), com card no portal, tópico no INEMA.ROBOT e dois vídeos (16:9 e Short) no lives6.

## Critérios de pronto
**Função**
- [x] `python3 -m unittest discover -s testes` → `OK`, com 20 testes ou mais
- [x] `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/treine-seu-humanoide` → `PRONTO`
- [x] `curl -s -o /dev/null -w '%{http_code}'` em /guia/, /guia/en/, /guia/es/ → 200 nas três
- [x] tópico no INEMA.ROBOT e card no portal → links gravados em `~/projetos/output/ev-treine-seu-humanoide/LINKS.md`
- [ ] os dois vídeos entraram na fila do x3 para o lives6 → `ESTADO` = FEITO
**Independente**
- [x] revisor que não escreveu o guia aprova PT, EN e ES
**Limite**
- [x] todo fato de `dados/*.csv` tem fonte, tipo e data (teste automático)
- [ ] `~/projetos/robot` sem arquivo alterado por esta tarefa — não cumprido: uma linha de aviso em dois `canal.md` de lá, a pedido do hook, sem commit
