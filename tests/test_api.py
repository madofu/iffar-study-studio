"""Testes automatizados da API multiusuário, autenticação, marca-texto, banco e regras oficiais do edital."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

_PG_KEYS = ("IFFAR_STUDY_DATABASE_URL", "IFFAR_STUDY_POSTGRES_URL", "DATABASE_URL", "POSTGRES_URL")
_SAVED_PG_ENVS = {k: os.environ.pop(k, None) for k in _PG_KEYS}

from fastapi.testclient import TestClient  # noqa: E402

import database as db  # noqa: E402
from app import app  # noqa: E402
from data.content import ALL_MODULES, ALL_QUESTIONS, MODULES_BY_ID  # noqa: E402


class TestIFFarStudyOS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._saved_envs = {k: os.environ.pop(k, _SAVED_PG_ENVS.get(k)) for k in _PG_KEYS}
        cls._tmp = tempfile.TemporaryDirectory(prefix="iffar_test_db_")
        cls._orig_db = db.DB_PATH
        db.DB_PATH = Path(cls._tmp.name) / "test_study.db"
        db._INITIALIZED_TARGETS.clear()
        db.init_db(db.DB_PATH)
        cls.client = TestClient(app)
        login_res = cls.client.post("/api/auth/login", json={"username": "matheus", "password": "Iffar@2026"})
        assert login_res.status_code == 200, login_res.text

    @classmethod
    def tearDownClass(cls):
        db.DB_PATH = cls._orig_db
        for k, v in cls._saved_envs.items():
            if v:
                os.environ[k] = v
        cls._tmp.cleanup()

    def test_auth_protection_and_multiuser_isolation(self):
        anon = TestClient(app)
        self.assertEqual(anon.get("/api/bootstrap").status_code, 401)
        self.assertEqual(anon.get("/api/auth/me").json()["authenticated"], False)

        # Admin cria um segundo usuário convidado
        created = self.client.post(
            "/api/admin/users",
            json={
                "username": "convidado",
                "display_name": "Convidado Teste",
                "password": "SenhaUser123",
                "role": "student",
            },
        )
        self.assertEqual(created.status_code, 200)
        uid2 = created.json()["user"]["id"]

        # Novo usuário faz login e não pode acessar rotas admin (403)
        guest = TestClient(app)
        g_login = guest.post("/api/auth/login", json={"username": "convidado", "password": "SenhaUser123"})
        self.assertEqual(g_login.status_code, 200)
        self.assertEqual(guest.get("/api/admin/users").status_code, 403)

        # Dados são isolados por usuário
        guest.post(
            "/api/sessions",
            json={"discipline": "portugues", "module_id": "pt-01", "duration_seconds": 1800, "mode": "livre"},
        )
        g_boot = guest.get("/api/bootstrap").json()
        a_boot = self.client.get("/api/bootstrap").json()
        self.assertGreaterEqual(g_boot["analytics"]["today_minutes"], 30.0)
        self.assertEqual(a_boot["analytics"]["today_minutes"], 0.0)

        # Admin limpa usuário de teste
        del_u = self.client.delete(f"/api/admin/users/{uid2}")
        self.assertEqual(del_u.status_code, 200)

    def test_content_integrity_18_modules_and_150_questions(self):
        self.assertEqual(len(ALL_MODULES), 18)
        self.assertEqual(len(ALL_QUESTIONS), 150)

        ti_q = [q for q in ALL_QUESTIONS if q["discipline"] == "ti"]
        leg_q = [q for q in ALL_QUESTIONS if q["discipline"] == "legislacao"]
        pt_q = [q for q in ALL_QUESTIONS if q["discipline"] == "portugues"]
        self.assertEqual(len(ti_q), 75)
        self.assertEqual(len(leg_q), 45)
        self.assertEqual(len(pt_q), 30)

        seen_q_ids = set()
        for q in ALL_QUESTIONS:
            self.assertNotIn(q["id"], seen_q_ids)
            seen_q_ids.add(q["id"])
            self.assertIn(q["module_id"], MODULES_BY_ID)
            self.assertEqual(set(q["options"].keys()), {"A", "B", "C", "D"})
            self.assertIn(q["answer"], {"A", "B", "C", "D"})
            self.assertTrue(len(q["explanation"].strip()) > 20)

        for m in ALL_MODULES:
            self.assertGreaterEqual(len(m["sections"]), 3)
            self.assertGreaterEqual(len(m["quick_review"]), 5)

    def test_bootstrap_and_sessions_crud(self):
        r = self.client.get("/api/bootstrap")
        self.assertEqual(r.status_code, 200)
        body = r.json()
        self.assertEqual(body["analytics"]["daily_goal_minutes"], 120)
        self.assertEqual(len(body["modules"]), 18)

        s_res = self.client.post(
            "/api/sessions",
            json={"discipline": "ti", "module_id": "ti-01", "duration_seconds": 2700, "mode": "pomodoro50"},
        )
        self.assertEqual(s_res.status_code, 200)
        sid = s_res.json()["session"]["id"]
        self.assertGreaterEqual(s_res.json()["analytics"]["today_minutes"], 45.0)

        del_res = self.client.delete(f"/api/sessions/{sid}")
        self.assertEqual(del_res.status_code, 200)
        self.assertTrue(del_res.json()["deleted"])

    def test_module_detail_progress_and_highlights(self):
        r = self.client.get("/api/modules/ti-01")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["id"], "ti-01")

        upd = self.client.put(
            "/api/modules/ti-01/progress",
            json={"status": "completed", "notes": "Revisar match/case e MRO", "read_sections": ["ti-01-s1"]},
        )
        self.assertEqual(upd.status_code, 200)
        self.assertEqual(upd.json()["progress"]["status"], "completed")
        self.assertEqual(upd.json()["progress"]["read_sections"], ["ti-01-s1"])

        # Criar, alterar cor e excluir marca-texto
        hl = self.client.post(
            "/api/modules/ti-01/highlights",
            json={
                "section_id": "ti-01-s1",
                "quote": "tipagem dinâmica e forte",
                "prefix": "linguagem de ",
                "suffix": ": o tipo",
                "color": "yellow",
            },
        )
        self.assertEqual(hl.status_code, 200)
        hl_id = hl.json()["highlight"]["id"]

        patched = self.client.patch(f"/api/highlights/{hl_id}", json={"color": "green"})
        self.assertEqual(patched.status_code, 200)
        self.assertEqual(patched.json()["highlight"]["color"], "green")

        detail = self.client.get("/api/modules/ti-01").json()
        self.assertEqual(len(detail["highlights"]), 1)
        self.assertEqual(detail["highlights"][0]["color"], "green")

        removed = self.client.delete(f"/api/highlights/{hl_id}")
        self.assertEqual(removed.status_code, 200)

    def test_question_answering_and_official_simulado_scoring(self):
        q = ALL_QUESTIONS[0]
        ans = self.client.post(
            f"/api/questions/{q['id']}/answer",
            json={"selected_option": q["answer"]},
        )
        self.assertEqual(ans.status_code, 200)
        self.assertTrue(ans.json()["is_correct"])

        gen = self.client.post("/api/simulado/generate", json={"kind": "completo"})
        self.assertEqual(gen.status_code, 200)
        sim_q = gen.json()["questions"]
        self.assertEqual(len(sim_q), 50)
        self.assertEqual(sum(1 for x in sim_q if x["discipline"] == "ti"), 25)
        self.assertEqual(sum(1 for x in sim_q if x["discipline"] == "legislacao"), 15)
        self.assertEqual(sum(1 for x in sim_q if x["discipline"] == "portugues"), 10)

        from data.content import QUESTIONS_BY_ID
        perfect_answers = {x["id"]: QUESTIONS_BY_ID[x["id"]]["answer"] for x in sim_q}
        sub = self.client.post(
            "/api/simulado/submit",
            json={
                "kind": "completo",
                "duration_seconds": 3600,
                "question_ids": [x["id"] for x in sim_q],
                "answers": perfect_answers,
            },
        )
        self.assertEqual(sub.status_code, 200)
        self.assertEqual(sub.json()["simulado"]["score_points"], 100.0)
        self.assertTrue(sub.json()["simulado"]["approved"])

    def test_backup_export_and_import(self):
        exp = self.client.get("/api/backup/export")
        self.assertEqual(exp.status_code, 200)
        backup = exp.json()
        self.assertEqual(backup["version"], 1)

        imp = self.client.post("/api/backup/import", json=backup)
        self.assertEqual(imp.status_code, 200)
        self.assertIn("imported", imp.json())

    def test_last_activity_resume_persistence(self):
        payload = {
            "last_activity": {
                "type": "module",
                "module_id": "ti-03",
                "module_title": "Orientação a Objetos em Python, SOLID e Padrões de Projeto",
                "discipline": "ti",
                "section_id": "ti-03-s2",
                "section_heading": "2. Herança Múltipla, MRO (Linearização C3), super() e Polimorfismo",
                "updated_at": "2026-12-21T14:45:00",
            }
        }
        res = self.client.patch("/api/settings", json=payload)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["last_activity"]["module_id"], "ti-03")
        self.assertEqual(res.json()["last_activity"]["section_id"], "ti-03-s2")

        boot = self.client.get("/api/bootstrap").json()
        self.assertEqual(boot["analytics"]["settings"]["last_activity"]["section_id"], "ti-03-s2")

    def test_flashcards_and_inline_module_questions(self):
        # Detalhe da apostila agora entrega module_questions para prática embutida na Aula Guiada
        detail = self.client.get("/api/modules/ti-01").json()
        self.assertIn("module_questions", detail)
        self.assertEqual(len(detail["module_questions"]), detail["questions_count"])
        self.assertGreaterEqual(len(detail["module_questions"]), 5)

        # Endpoint de Cartões Rápidos (Flashcards)
        fc_all = self.client.get("/api/flashcards")
        self.assertEqual(fc_all.status_code, 200)
        body = fc_all.json()
        self.assertEqual(body["total"], len(body["items"]))
        self.assertEqual(body["total"], 231)

        fc_ti = self.client.get("/api/flashcards?discipline=ti").json()
        self.assertGreater(fc_ti["total"], 50)
        self.assertTrue(all(item["discipline"] == "ti" for item in fc_ti["items"]))

        fc_mod = self.client.get("/api/flashcards?module_id=ti-01").json()
        self.assertGreaterEqual(fc_mod["total"], 10)
        self.assertTrue(all(item["module_id"] == "ti-01" for item in fc_mod["items"]))

    def test_wrong_answer_persists_in_error_notebook_and_recovers(self):
        q = ALL_QUESTIONS[5]
        wrong_opt = next(opt for opt in ("A", "B", "C", "D") if opt != q["answer"])

        # Errar questão -> entra no Caderno de Erros + Header Cache-Control: no-store
        r_wrong = self.client.post(f"/api/questions/{q['id']}/answer", json={"selected_option": wrong_opt})
        self.assertEqual(r_wrong.status_code, 200)
        self.assertIn("no-store", r_wrong.headers.get("cache-control", ""))
        self.assertFalse(r_wrong.json()["is_correct"])
        self.assertGreaterEqual(r_wrong.json()["analytics"]["questions"]["error_notebook"], 1)

        # GET /api/questions?status=wrong deve trazer exatamente a questão errada
        err_list = self.client.get("/api/questions?status=wrong").json()["items"]
        err_ids = [item["id"] for item in err_list]
        self.assertIn(q["id"], err_ids)

        # Acertar depois -> sai do Caderno de Erros
        r_ok = self.client.post(f"/api/questions/{q['id']}/answer", json={"selected_option": q["answer"]})
        self.assertEqual(r_ok.status_code, 200)
        self.assertTrue(r_ok.json()["is_correct"])
        err_list_after = self.client.get("/api/questions?status=wrong").json()["items"]
        self.assertNotIn(q["id"], [item["id"] for item in err_list_after])


if __name__ == "__main__":
    unittest.main()
