#!/usr/bin/env python3
"""Treine seu Humanoide: o que vem na caixa, o que falta ensinar e por qual caminho.

  treino.py caixa             os modelos lado a lado (caixa g1 mostra um só)
  treino.py caminho           o jeito certo de ensinar o que você quer (--quero tarefa --modelo g1-edu)
  treino.py gravacao          quantas horas de gravação a tarefa pede
  treino.py plano             escreve o plano de treino para preencher (--saida plano.md)
  treino.py liberar           lê a lista de conferência e diz se pode ir para o robô real
  treino.py fatos             os fatos com fonte e data (--tema seguranca)

Só biblioteca padrão do Python 3.8 ou mais novo. Nada sai do seu computador e nenhum robô é comandado.
Saída 0 = certo ou liberado · 1 = bloqueado · 2 = erro de entrada.
"""
import argparse
import csv
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SIM = ("sim", "sí", "si", "yes")
NAO = ("não", "nao", "no", "")


class Erro(Exception):
    pass


def ler(caminho):
    try:
        with open(caminho, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        raise Erro(f"não achei o arquivo {caminho}")
    except (UnicodeDecodeError, csv.Error, IsADirectoryError, PermissionError) as e:
        raise Erro(f"não consegui ler {caminho}: {e}")


def modelos():
    return {m["id"]: m for m in ler(AQUI / "dados" / "modelos.csv")}


def caminhos():
    return {c["id"]: c for c in ler(AQUI / "dados" / "caminhos.csv")}


def escolhe(tabela, chave, nome):
    k = chave.strip().lower()
    if k not in tabela:
        raise Erro(f"{nome} '{chave}' não está na tabela. Use: {', '.join(tabela)}")
    return tabela[k]


def hm(minutos):
    m = int(math.ceil(minutos - 1e-9))
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


# ---------------------------------------------------------------- caminho
def bloqueios(caminho, modelo):
    """Devolve (o que impede, o que falta conferir ou comprar) deste modelo para este caminho."""
    impede, falta = [], []
    if caminho["precisa_programar"] == "sim":
        p = modelo["programar"]
        if p == "não":
            impede.append(f"o {modelo['nome']} não aceita programa seu, pela tabela do fabricante")
        elif p == "não encontrado":
            impede.append(f"não achamos programa aberto para o dono do {modelo['nome']}")
        elif p == "em parte":
            if caminho["id"] == "rotina":
                falta.append("só os comandos prontos são abertos nesta versão")
            else:
                impede.append(f"o {modelo['nome']} só abre os comandos prontos; os motores, só na versão EDU")
    if caminho["precisa_maos"] == "sim":
        mao = modelo["maos"]
        if mao == "sem dedos":
            impede.append("ele vem sem mão com dedos")
        elif mao == "não listadas":
            impede.append("a ficha não lista mão com dedos")
        elif "opcional" in mao:
            falta.append("mão com dedos é opcional: confirme se está no orçamento")
    return impede, falta


# ---------------------------------------------------------------- gravação
def gravacao(certas, segundos, preparo, descarte):
    """Minutos de gravação para juntar `certas` tentativas boas, descartando `descarte` % delas."""
    for nome, v in (("gravações", certas), ("segundos", segundos), ("preparo", preparo), ("descarte", descarte)):
        if not math.isfinite(v) or v < 0:
            raise Erro(f"{nome} precisa ser um número maior ou igual a zero")
    if certas < 1 or segundos <= 0:
        raise Erro("gravações e segundos precisam ser maiores que zero")
    if descarte >= 100:
        raise Erro("descarte precisa ficar abaixo de 100")
    total = math.ceil(certas / (1 - descarte / 100) - 1e-9)
    return total, total * (segundos + preparo) / 60


def faixa(certas):
    if certas < 50:
        return "abaixo do ponto de partida: o LeRobot recomenda cerca de 50, e com 25 o resultado deles foi ruim"
    if certas < 100:
        return "ponto de partida do LeRobot (cerca de 50); a NVIDIA pede pelo menos 100 no robô real"
    if certas < 200:
        return "no mínimo da NVIDIA para robô real (100); o tutorial da maçã com o G1 usa 200"
    return "no nível do tutorial da NVIDIA em que o G1 põe a maçã no prato (200)"


# ---------------------------------------------------------------- liberar
def conferir(caminho):
    linhas = ler(caminho)
    if not linhas:
        raise Erro("a lista está vazia")
    for col in ("item", "feito"):
        if col not in linhas[0]:
            raise Erro(f"falta a coluna '{col}'")
    resposta = {}
    for n, l in enumerate(linhas, 2):
        item, v = (l["item"] or "").strip(), (l["feito"] or "").strip().lower()
        if v not in SIM + NAO:
            raise Erro(f"linha {n}: escreva sim ou não (também vale yes, no, sí)")
        if item in resposta:
            raise Erro(f"linha {n}: item repetido: {item}")
        resposta[item] = v in SIM
    # a lista existe em três idiomas: vale a que tem mais itens em comum com o arquivo
    listas = [[l["item"].strip() for l in ler(p)] for p in sorted((AQUI / "modelos").glob("antes-do-robo-real*.csv"))]
    esperados = max(listas, key=lambda itens: sum(i in resposta for i in itens))
    return [i for i in esperados if not resposta.get(i, False)], len(esperados)


# ---------------------------------------------------------------- comandos
def c_caixa(a):
    ms = modelos()
    if a.modelo:
        m = escolhe(ms, a.modelo, "o modelo")
        print(f"{m['nome']} (conferido em {m['conferido']})\n")
        for rot, k in (("Preço", "preco"), ("Já vem com", "ja_vem"), ("Aceita programa seu", "programar"),
                       ("Detalhe", "programar_detalhe"), ("Mãos", "maos"), ("Levanta sozinho", "levanta_sozinho"),
                       ("Bateria", "bateria"), ("Garantia", "garantia"), ("Para ir além", "falta"), ("Fonte", "url")):
            print(f"  {rot}: {m[k]}")
        return 0
    print(f"{'código':<10}{'modelo':<24}{'programa seu':<17}{'mãos':<24}bateria")
    for m in ms.values():
        print(f"{m['id']:<10}{m['nome']:<24}{m['programar']:<17}{m['maos']:<24}{m['bateria']}")
    print("\nVeja um só: python3 treino.py caixa g1")
    return 0


def c_caminho(a):
    cs = caminhos()
    if not a.quero:
        for c in cs.values():
            print(f"nível {c['nivel']} · {c['id']:<10} {c['quero']}\n{'':<21}{c['jeito']}")
        print("\nEscolha um: python3 treino.py caminho --quero tarefa --modelo g1-edu")
        return 0
    c = escolhe(cs, a.quero, "o objetivo")
    print(f"Você quer: {c['quero']}\nCaminho: nível {c['nivel']}, {c['jeito'].lower()}\nPrecisa de: {c['precisa']}")
    print(f"Dá para começar sem robô: {c['comeca_sem_robo']}\nFerramenta: {c['ferramenta']} · {c['url']}")
    if not a.modelo:
        return 0
    m = escolhe(modelos(), a.modelo, "o modelo")
    impede, falta = bloqueios(c, m)
    for x in falta:
        print(f"Confira: {x}")
    if impede:
        print(f"\nBLOQUEADO no {m['nome']}: " + "; ".join(impede) + ".")
        return 1
    print(f"\nLIBERADO no {m['nome']}, pela ficha lida em {m['conferido']}. Confirme por escrito com o vendedor.")
    return 0


def c_gravacao(a):
    total, minutos = gravacao(a.certas, a.segundos, a.preparo, a.descarte)
    print(f"Gravações certas: {a.certas} · contando as descartadas: {total}")
    print(f"Tempo com o robô: {hm(minutos)}, com duas pessoas")
    print(f"Referência: {faixa(a.certas)}")
    return 0


def c_plano(a):
    c = escolhe(caminhos(), a.quero, "o objetivo")
    m = escolhe(modelos(), a.modelo, "o modelo")
    impede, falta = bloqueios(c, m)
    destino = Path(a.saida)
    if destino.exists():
        raise Erro(f"{destino} já existe; escolha outro nome")
    L = [f"# Plano de treino: {a.nome}", "", f"- Robô: {m['nome']} (ficha lida em {m['conferido']}: {m['url']})",
         f"- Caminho: nível {c['nivel']}, {c['jeito'].lower()}", f"- Precisa de: {c['precisa']}",
         f"- Ferramenta: {c['ferramenta']} ({c['url']})", ""]
    if impede:
        L += ["## Resolva antes de tudo", ""] + [f"- [ ] {x}" for x in impede] + [""]
    if falta:
        L += ["## Confira antes de pagar", ""] + [f"- [ ] {x}" for x in falta] + [""]
    L += ["## O que conta como certo", "", "- [ ] Escreva em uma frase o que o robô faz e onde ele para.",
          "- [ ] Combine quantas tentativas valem como prova e quantas precisam dar certo sem ajuda.", ""]
    if c["id"] == "tarefa":
        total, minutos = gravacao(a.certas, a.segundos, a.preparo, a.descarte)
        L += ["## Gravação", "", f"- {a.certas} gravações certas, {total} contando as descartadas",
              f"- {hm(minutos)} com o robô e duas pessoas", f"- Referência: {faixa(a.certas)}",
              "- [ ] Mude a posição do objeto entre uma gravação e outra. Mantenha a mesa, a luz e a câmera.", ""]
        L += ["## Treino", "", "- [ ] Passe as gravações para o formato do LeRobot e treine num computador com placa de vídeo ou na nuvem.",
              "- [ ] Leve o arquivo treinado para o computador ligado ao robô.", ""]
    L += ["## Ordem", ""]
    if c["id"] == "pronto":
        L += ["1. [ ] Leia o manual e treine a parada de emergência.", "2. [ ] Use só em área plana e livre."]
    else:
        L += ["1. [ ] Faça primeiro no simulador.", "2. [ ] Teste num segundo simulador ou num segundo cenário.",
              "3. [ ] Copie `modelos/antes-do-robo-real.csv` para `minha-lista.csv`, preencha e rode `python3 treino.py liberar minha-lista.csv`.",
              "4. [ ] Só então ligue o robô real, pelo roteiro da ferramenta."]
    L += ["", "## Quando parar", "", "- [ ] Três rodadas sem melhorar: volte para as gravações ou para a regra de pontos.", ""]
    destino.write_text("\n".join(L), encoding="utf-8")
    print(f"Plano gravado em {destino}" + (" · há bloqueio para resolver antes" if impede else ""))
    return 1 if impede else 0


def c_liberar(a):
    faltam, total = conferir(a.arquivo)
    if faltam:
        print(f"NÃO LIGUE AINDA: {'falta' if len(faltam) == 1 else 'faltam'} {len(faltam)} de {total}")
        for i in faltam:
            print(f"  - {i}")
        return 1
    print(f"LISTA COMPLETA: {total} de {total}. Siga o roteiro da ferramenta, com uma pessoa só na parada de emergência.")
    return 0


def c_fatos(a):
    fs = ler(AQUI / "dados" / "fatos.csv")
    temas = list(dict.fromkeys(f["tema"] for f in fs))
    if a.tema:
        if a.tema not in temas:
            raise Erro(f"o tema '{a.tema}' não existe. Use: {', '.join(temas)}")
        fs = [f for f in fs if f["tema"] == a.tema]
    for f in fs:
        print(f"[{f['tema']}] {f['fato']}\n    {f['quem_diz']} · {f['tipo']} · conferido em {f['conferido']} · {f['url']}")
    print(f"\n{len(fs)} fatos")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="treino.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True, metavar="comando")
    x = s.add_parser("caixa", help="o que cada modelo traz"); x.add_argument("modelo", nargs="?"); x.set_defaults(f=c_caixa)
    x = s.add_parser("caminho", help="o jeito de ensinar"); x.add_argument("--quero"); x.add_argument("--modelo"); x.set_defaults(f=c_caminho)

    def grava(x):
        x.add_argument("--certas", type=int, default=100, help="gravações certas (padrão 100)")
        x.add_argument("--segundos", type=float, default=40, help="duração de cada uma")
        x.add_argument("--preparo", type=float, default=60, help="segundos para arrumar a cena entre uma e outra")
        x.add_argument("--descarte", type=float, default=20, help="porcentagem que vai para o lixo")
    x = s.add_parser("gravacao", help="horas de gravação"); grava(x); x.set_defaults(f=c_gravacao)
    x = s.add_parser("plano", help="escreve o plano"); grava(x)
    x.add_argument("--quero", required=True); x.add_argument("--modelo", required=True)
    x.add_argument("--nome", default="minha tarefa"); x.add_argument("--saida", default="plano.md"); x.set_defaults(f=c_plano)
    x = s.add_parser("liberar", help="confere antes do robô real"); x.add_argument("arquivo"); x.set_defaults(f=c_liberar)
    x = s.add_parser("fatos", help="fatos com fonte"); x.add_argument("--tema"); x.set_defaults(f=c_fatos)
    a = p.parse_args(argv)
    try:
        return a.f(a)
    except Erro as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
