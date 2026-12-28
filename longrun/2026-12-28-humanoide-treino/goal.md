# Goal — humanoide-treino

- **Início:** 2026-12-28 · **Agente:** Claude (terminal) · **Tetos:** memória 8 G, sem GPU, sem modelo local novo, sem API de modelo

## Resultado
Projeto `treine-seu-humanoide` publicado (guia PT/EN/ES + kit + playbook), com card no portal, tópico no INEMA.ROBOT e dois vídeos (16:9 e Short) no lives6.

## Critérios de pronto
**Função**
- [ ] `python3 -m unittest discover -s testes` → `OK`, com 20 testes ou mais
- [ ] `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/treine-seu-humanoide` → `PRONTO`
- [ ] `curl -s -o /dev/null -w '%{http_code}'` em /guia/, /guia/en/, /guia/es/ → 200 nas três
- [ ] tópico no INEMA.ROBOT e card no portal → links gravados em `~/projetos/output/ev-treine-seu-humanoide/LINKS.md`
- [ ] os dois vídeos entraram na fila do x3 para o lives6 → `ESTADO` = FEITO
**Independente**
- [ ] revisor que não escreveu o guia aprova PT, EN e ES
**Limite**
- [ ] todo fato de `dados/*.csv` tem fonte, tipo e data (teste automático)
- [ ] `~/projetos/robot` sem arquivo alterado por esta tarefa
