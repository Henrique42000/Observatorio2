#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Testes do gate temporal no gerador de dossie (E-02).

Executar:
  python tests/test_motor_gate.py
"""

import importlib.util
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MOTOR = RAIZ / "scripts" / "motor_dossie_universal.py"

spec = importlib.util.spec_from_file_location("motor", MOTOR)
motor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(motor)

HASHES = {"comments": "c" * 64, "forense": "f" * 64}
META = {"_num_dossie": "999", "title": "Teste", "channel": "Canal"}
TEL_VALIDA = {
    "granularidade": {
        "resolucao_mediana_seg": 1,
        "buckets_distintos": 394,
        "cadencia_valida": True,
        "motivo": "timestamps de segundos reais",
    },
    "cadencia_valida": True,
    "bucket_seg": 60,
    "periodo": {"inicio": "a", "fim": "b", "duracao_minutos": 10},
    "picos_anomalos": [{"minuto": "12:00", "mensagens": 40, "zscore": 4.2}],
}
TEL_INVALIDA = {
    "granularidade": {
        "resolucao_mediana_seg": 3600,
        "buckets_distintos": 6,
        "cadencia_valida": False,
        "motivo": "resolucao temporal de 3600s",
    },
    "cadencia_valida": False,
    "bucket_seg": 3600,
    "periodo": {"inicio": "a", "fim": "b", "duracao_minutos": 268},
    "picos_anomalos": [],
}


def vol03(tele):
    return motor.gerar_vol03("VID", META, {"telemetria": tele}, HASHES)


class TestGateCamada1(unittest.TestCase):
    def test_cadencia_valida_lista_picos(self):
        texto = vol03(TEL_VALIDA)
        self.assertIn("`cadencia_valida = true`", texto)
        self.assertIn("**SIM**", texto)
        self.assertIn("Z = 4.20", texto)
        self.assertNotIn("Nao aplicavel", texto)

    def test_cadencia_invalida_suprime_picos(self):
        texto = vol03(TEL_INVALIDA)
        self.assertIn("`cadencia_valida = false`", texto)
        self.assertIn("**NÃO**", texto)
        self.assertIn("Não aplicável", texto)
        self.assertIn("Os timestamps não distinguem minutos", texto)
        self.assertIn("Conclusões não autorizadas", texto)
        self.assertNotIn("Nenhum pico com Z", texto)

    def test_sem_gate_nao_afirma_ausencia(self):
        texto = vol03({})
        self.assertIn("NÃO AUDITADO", texto)
        self.assertIn("não auditado", texto)
        self.assertNotIn("Nenhum pico com Z", texto)
        self.assertNotIn("Não aplicável", texto)
        self.assertNotIn("Não é possível afirmar", texto)

    def test_granularidade_sem_campo_de_cadencia_usa_fallback(self):
        self.assertEqual(motor.ler_gate({})["status"], "nao_auditado")
        self.assertEqual(motor.ler_gate(TEL_VALIDA)["status"], "valida")
        self.assertEqual(motor.ler_gate(TEL_INVALIDA)["status"], "invalida")
        self.assertIn("GATE TEMPORAL", motor.gate_readme(motor.ler_gate(TEL_INVALIDA)))
        self.assertIn("suprimida", motor.gate_readme(motor.ler_gate(TEL_INVALIDA)))
        self.assertIn("auditável", motor.gate_readme(motor.ler_gate(TEL_VALIDA)))
        self.assertIn("não auditado", motor.gate_readme(motor.ler_gate({})))


if __name__ == "__main__":
    unittest.main(verbosity=2)
