"""Modèles de CI de base et de Dependabot (issue #26).

Lancer : python3 -m unittest discover -s tests/plugin -v
"""
import os
import subprocess
import tempfile
import textwrap
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLUGIN = os.path.join(ROOT, "plugins", "kalmia")


def lire(*parts):
    with open(os.path.join(PLUGIN, *parts), encoding="utf-8") as f:
        return f.read()


def etape_de_verification():
    """Bloc `run: |` de l'étape « Vérification rapide » de modeles/ci.yml, sans indentation."""
    lignes = lire("modeles", "ci.yml").split("- name: Vérification rapide", 1)[1].splitlines()
    debut = next(i for i, l in enumerate(lignes) if l.strip() == "run: |") + 1
    corps = []
    for ligne in lignes[debut:]:
        if ligne.strip() and not ligne.startswith(" " * 10):
            break
        corps.append(ligne)
    return textwrap.dedent("\n".join(corps))


class CiDeBase(unittest.TestCase):
    def test_ci_lit_la_verification(self):
        texte = lire("modeles", "ci.yml")
        for attendu in (".claude/verification-implementeur", "cancel-in-progress: true", "timeout-minutes: 20",
                        "permissions:\n  contents: read", "on:\n  pull_request:"):
            self.assertIn(attendu, texte)
        self.assertNotIn("push:", texte)

    def test_ci_repere_seul_en_colonne_0(self):
        self.assertIn("{{PREPARATION}}", lire("modeles", "ci.yml").splitlines())

    def lancer(self, contenu):
        with tempfile.TemporaryDirectory() as d:
            if contenu is not None:
                os.makedirs(os.path.join(d, ".claude"))
                with open(os.path.join(d, ".claude", "verification-implementeur"), "w", encoding="utf-8") as f:
                    f.write(contenu)
            return subprocess.run(["bash", "-c", etape_de_verification()], cwd=d, capture_output=True, text=True)

    def test_etape_de_verification_fonctionne(self):
        r = self.lancer("# commentaire\n\ntrue\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Commande : true", r.stdout)
        self.assertNotEqual(self.lancer("# commentaire\nfalse\n").returncode, 0)
        r = self.lancer("# rien\n\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("Aucune commande", r.stdout)

    def test_dependabot(self):
        texte = lire("modeles", "dependabot.yml")
        for attendu in ("version: 2", "package-ecosystem: github-actions", "rebase-strategy: disabled",
                        "interval: monthly", "dependances"):
            self.assertIn(attendu, texte)
        self.assertIn("{{ECOSYSTEMES}}", texte.splitlines())

    def test_installateur_decrit_la_preparation(self):
        texte = lire("commands", "installer-vagues.md")
        for attendu in ("{{PREPARATION}}", "{{ECOSYSTEMES}}", "--frozen-lockfile", "npm ci", "setup-python",
                        "dependances"):
            self.assertIn(attendu, texte)


if __name__ == "__main__":
    unittest.main()
