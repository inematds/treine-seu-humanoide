import contextlib
import csv
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import treino as t  # noqa: E402


def roda(*args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        c = t.main(list(args))
    return c, o.getvalue(), e.getvalue()


class Caixa(unittest.TestCase):
    def test_lista_todos(self):
        c, o, _ = roda("caixa")
        self.assertEqual(c, 0)
        for m in t.modelos().values():
            self.assertIn(m["nome"], o)

    def test_g1_basico_nao_aceita_programa(self):
        c, o, _ = roda("caixa", "G1")
        self.assertEqual(c, 0)
        self.assertIn("Aceita programa seu: não", o)

    def test_modelo_desconhecido(self):
        c, _, e = roda("caixa", "xyz")
        self.assertEqual(c, 2)
        self.assertIn("g1-edu", e)


class Caminho(unittest.TestCase):
    def test_sem_objetivo_mostra_os_cinco_niveis(self):
        _, o, _ = roda("caminho")
        self.assertEqual(re.findall(r"nível (\d)", o), list("12345"))

    def test_pronto_serve_em_todos(self):
        for m in t.modelos():
            self.assertEqual(roda("caminho", "--quero", "pronto", "--modelo", m)[0], 0, m)

    def test_basicos_bloqueiam_tarefa(self):
        for m in ("r1", "g1", "h2", "x2"):
            c, o, _ = roda("caminho", "--quero", "tarefa", "--modelo", m)
            self.assertEqual(c, 1, m)
            self.assertIn("não aceita programa seu", o)

    def test_edu_libera_tarefa_e_avisa_das_maos(self):
        c, o, _ = roda("caminho", "--quero", "tarefa", "--modelo", "g1-edu")
        self.assertEqual(c, 0)
        self.assertIn("mão com dedos é opcional", o)

    def test_edu_libera_andar_sem_falar_de_maos(self):
        c, o, _ = roda("caminho", "--quero", "andar", "--modelo", "g1-edu")
        self.assertEqual(c, 0)
        self.assertNotIn("mão com dedos", o)

    def test_neo_sem_programa_aberto(self):
        c, o, _ = roda("caminho", "--quero", "movimento", "--modelo", "neo")
        self.assertEqual(c, 1)
        self.assertIn("não achamos programa aberto", o)

    def test_k1_programa_mas_nao_pega(self):
        self.assertEqual(roda("caminho", "--quero", "andar", "--modelo", "k1")[0], 0)
        self.assertEqual(roda("caminho", "--quero", "tarefa", "--modelo", "k1")[0], 1)

    def test_bumi_so_rotina(self):
        self.assertEqual(roda("caminho", "--quero", "rotina", "--modelo", "bumi")[0], 0)
        self.assertEqual(roda("caminho", "--quero", "andar", "--modelo", "bumi")[0], 1)

    def test_objetivo_desconhecido(self):
        self.assertEqual(roda("caminho", "--quero", "voar")[0], 2)


class Gravacao(unittest.TestCase):
    def test_conta(self):
        # 100 certas com 20% de descarte = 125; 125 x 100 s = 208,33 min
        total, minutos = t.gravacao(100, 40, 60, 20)
        self.assertEqual(total, 125)
        self.assertAlmostEqual(minutos, 12500 / 60)

    def test_sem_descarte(self):
        self.assertEqual(t.gravacao(50, 30, 0, 0), (50, 25.0))

    def test_faixas(self):
        self.assertIn("abaixo", t.faixa(49))
        self.assertIn("ponto de partida", t.faixa(50))
        self.assertIn("mínimo da NVIDIA", t.faixa(100))
        self.assertIn("maçã", t.faixa(200))

    def test_recusa_valor_ruim(self):
        for a in (("--certas", "0"), ("--segundos", "0"), ("--descarte", "100"), ("--preparo", "-1"), ("--segundos", "nan")):
            self.assertEqual(roda("gravacao", *a)[0], 2, a)


class Plano(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.p = Path(self.d.name) / "plano.md"

    def test_escreve_com_gravacao(self):
        c, _, _ = roda("plano", "--quero", "tarefa", "--modelo", "g1-edu", "--nome", "Canecas", "--saida", str(self.p))
        x = self.p.read_text(encoding="utf-8")
        self.assertEqual(c, 0)
        self.assertIn("Canecas", x)
        self.assertIn("## Gravação", x)
        self.assertNotIn("Resolva antes de tudo", x)

    def test_bloqueado_avisa_no_plano(self):
        c, _, _ = roda("plano", "--quero", "andar", "--modelo", "g1", "--saida", str(self.p))
        x = self.p.read_text(encoding="utf-8")
        self.assertEqual(c, 1)
        self.assertIn("Resolva antes de tudo", x)
        self.assertNotIn("## Gravação", x)

    def test_comando_do_plano_vem_completo(self):
        roda("plano", "--quero", "tarefa", "--modelo", "g1-edu", "--saida", str(self.p))
        x = self.p.read_text(encoding="utf-8")
        self.assertIn("treino.py liberar minha-lista.csv", x)
        self.assertIn("## Treino", x)

    def test_nao_sobrescreve(self):
        self.p.write_text("meu")
        self.assertEqual(roda("plano", "--quero", "pronto", "--modelo", "g1", "--saida", str(self.p))[0], 2)
        self.assertEqual(self.p.read_text(), "meu")


class Liberar(unittest.TestCase):
    def grava(self, texto):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        p = Path(d.name) / "l.csv"
        p.write_text(texto, encoding="utf-8")
        return str(p)

    def modelo(self):
        return (RAIZ / "modelos" / "antes-do-robo-real.csv").read_text(encoding="utf-8")

    def test_modelo_vazio_bloqueia(self):
        c, o, _ = roda("liberar", str(RAIZ / "modelos" / "antes-do-robo-real.csv"))
        self.assertEqual(c, 1)
        self.assertIn("faltam 10 de 10", o)

    def test_exemplo_falta_um(self):
        c, o, _ = roda("liberar", str(RAIZ / "exemplos" / "antes-do-robo-real.csv"))
        self.assertEqual(c, 1)
        self.assertIn("falta 1 de 10", o)

    def test_completa_libera(self):
        self.assertEqual(roda("liberar", self.grava(self.modelo().replace(",não", ",sim")))[0], 0)

    def test_aceita_ingles_e_espanhol(self):
        for sim in ("yes", "sí", "SI"):
            self.assertEqual(roda("liberar", self.grava(self.modelo().replace(",não", "," + sim)))[0], 0, sim)
        self.assertEqual(roda("liberar", self.grava(self.modelo().replace(",não", ",no")))[0], 1)

    def test_lista_em_cada_idioma(self):
        for lang, item in ((".en", "The battery is charged"), (".es", "La batería está cargada")):
            texto = (RAIZ / "modelos" / f"antes-do-robo-real{lang}.csv").read_text(encoding="utf-8")
            self.assertEqual(roda("liberar", self.grava(texto.replace(",no", ",yes")))[0], 0)
            c, o, _ = roda("liberar", self.grava(texto.replace(",no", ",yes").replace(item + ",yes", item + ",no")))
            self.assertEqual(c, 1)
            self.assertIn("falta 1 de 10", o)
            self.assertIn(item, o)

    def test_apagar_item_nao_libera(self):
        linhas = self.modelo().replace(",não", ",sim").splitlines()
        c, o, _ = roda("liberar", self.grava("\n".join(linhas[:-2])))
        self.assertEqual(c, 1)
        self.assertIn("bateria", o)

    def test_resposta_invalida_e_repetida(self):
        s = self.modelo().replace(",não", ",sim")
        self.assertEqual(roda("liberar", self.grava(s.replace(",sim", ",talvez", 1)))[0], 2)
        self.assertEqual(roda("liberar", self.grava(s + s.splitlines()[-1] + "\n"))[0], 2)

    def test_arquivo_que_nao_existe(self):
        self.assertEqual(roda("liberar", "/nao/existe.csv")[0], 2)


class Dados(unittest.TestCase):
    def linhas(self, nome):
        with open(RAIZ / "dados" / nome, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def test_todo_fato_tem_fonte_tipo_e_data(self):
        ids = set()
        for f in self.linhas("fatos.csv"):
            self.assertNotIn(f["id"], ids)
            ids.add(f["id"])
            self.assertTrue(f["url"].startswith("https://"), f["id"])
            self.assertRegex(f["conferido"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIn(f["tipo"], {"fabricante", "manual", "documentação", "artigo", "imprensa", "medição nossa"})
            self.assertTrue(f["quem_diz"] and f["fato"])

    def test_todo_modelo_tem_fonte_e_campos(self):
        for m in self.linhas("modelos.csv"):
            self.assertTrue(all(m.values()), m["id"])
            self.assertIn(m["programar"], {"sim", "não", "em parte", "não encontrado"})
            self.assertTrue(m["url"].startswith("https://"))

    def test_filtro_por_tema(self):
        c, o, _ = roda("fatos", "--tema", "seguranca")
        self.assertEqual(c, 0)
        self.assertIn("garantia", o)
        self.assertEqual(roda("fatos", "--tema", "nada")[0], 2)


if __name__ == "__main__":
    unittest.main()
