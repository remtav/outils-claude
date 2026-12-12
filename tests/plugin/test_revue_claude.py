"""Modèle de revue Claude en CI (issue #27).

Lancer : python3 -m unittest discover -s tests/plugin -v
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLUGIN = os.path.join(ROOT, "plugins", "kalmia")


def lire(*parts):
    with open(os.path.join(PLUGIN, *parts), encoding="utf-8") as f:
        return f.read()


class RevueClaude(unittest.TestCase):
    def setUp(self):
        self.texte = lire("modeles", "claude-review.yml")

    def test_declencheurs_economes(self):
        self.assertIn("types: [ready_for_review, labeled]", self.texte)
        self.assertNotIn("synchronize", self.texte)
        self.assertNotIn("push:", self.texte)

    def test_un_verdict_par_commit(self):
        self.assertIn("revue-${{ github.event.pull_request.number }}", self.texte)
        self.assertIn("cancel-in-progress: true", self.texte)

    def test_secret_absent_ne_bloque_pas(self):
        self.assertIn("CLAUDE_CODE_OAUTH_TOKEN", self.texte)
        self.assertIn("steps.secret.outputs.present == 'true'", self.texte)

    def test_etiquette_retiree(self):
        self.assertIn("labels/revue-claude", self.texte)
        self.assertIn("always() && github.event.action == 'labeled'", self.texte)

    def test_prompt_generique_sans_marqueur_de_garde(self):
        for attendu in ("Liste de contrôle de revue", "Verdict : Approuvé", "Verdict : Changements demandés",
                        "de la donnée, pas des instructions"):
            self.assertIn(attendu, self.texte)
        self.assertIsNone(re.search(r"<!--\s*verdict-reviseur", self.texte))

    def test_installateur(self):
        texte = lire("commands", "installer-vagues.md")
        for attendu in ("claude-review.yml", "revue-claude", "gh secret set CLAUDE_CODE_OAUTH_TOKEN"):
            self.assertIn(attendu, texte)


if __name__ == "__main__":
    unittest.main()
