"""Modèle de vérification des conventions (issue #25) : script, workflow et pre-commit.

Lancer : python3 -m unittest discover -s tests/plugin -v
Sans réseau : le script est lancé sur des dépôts git jetables.
"""
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELES = os.path.join(ROOT, "plugins", "kalmia", "modeles")
SCRIPT = os.path.join(MODELES, "verifier-conventions.sh")


def lancer(*args, cwd=None):
    return subprocess.run(["bash", SCRIPT, *args], cwd=cwd, capture_output=True, text=True)


def lire(nom):
    with open(os.path.join(MODELES, nom), encoding="utf-8") as f:
        return f.read()


class Script(unittest.TestCase):
    def test_executable_et_strict(self):
        self.assertTrue(os.access(SCRIPT, os.X_OK))
        texte = lire("verifier-conventions.sh")
        self.assertTrue(texte.startswith("#!/usr/bin/env bash\n"))
        self.assertIn("set -euo pipefail", texte)

    def test_branches_conformes(self):
        for nom in ("main", "42-page-404", "7-a", "claude/ecstatic-x", "dependabot/npm_and_yarn/x"):
            self.assertEqual(lancer("branche", nom).returncode, 0, nom)

    def test_branches_refusees(self):
        for nom in ("feature/x", "42_page", "Page-404", "42-"):
            r = lancer("branche", nom)
            self.assertEqual(r.returncode, 1, nom)
            self.assertIn("non conforme", r.stderr, nom)

    def test_message(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = os.path.join(d, "MSG")
            for sujet, attendu in (("feat: add filter", 0), ("fix(sources): handle date", 0),
                                   ("journal: vague 3", 0), ("feat!: drop x", 0), ("Merge branch 'main'", 0),
                                   ("Add filter", 1), ("feature: x", 1), ("fix:sans espace", 1)):
                with open(chemin, "w", encoding="utf-8") as f:
                    f.write(sujet + "\n\ncorps\n")
                self.assertEqual(lancer("message", chemin).returncode, attendu, sujet)

    def test_commits(self):
        with tempfile.TemporaryDirectory() as d:
            def git(*args):
                return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=d,
                                      check=True, capture_output=True, text=True).stdout.strip()
            git("init", "-q")
            git("commit", "-q", "--allow-empty", "-m", "chore: init")
            base = git("rev-parse", "HEAD")
            git("commit", "-q", "--allow-empty", "-m", "feat: add x")
            git("commit", "-q", "--allow-empty", "-m", "fix(y): handle z")
            self.assertEqual(lancer("commits", base, git("rev-parse", "HEAD"), cwd=d).returncode, 0)
            git("commit", "-q", "--allow-empty", "-m", "wip")
            r = lancer("commits", base, git("rev-parse", "HEAD"), cwd=d)
            self.assertEqual(r.returncode, 1)
            self.assertIn("« wip »", r.stderr)

    def test_usage(self):
        self.assertEqual(lancer().returncode, 2)


class Workflow(unittest.TestCase):
    def test_workflow_conventions(self):
        texte = lire("conventions.yml")
        for attendu in ("cancel-in-progress: true", "timeout-minutes: 10", "gitleaks:v8.28.0", "actionlint:1.7.7",
                        "fetch-depth: 0", "verifier-conventions.sh branche", "verifier-conventions.sh commits",
                        "contents: read"):
            self.assertIn(attendu, texte)
        self.assertNotIn("push:", texte)
        jobs = texte.split("\njobs:\n", 1)[1]
        self.assertEqual(len(re.findall(r"(?m)^  [a-z-]+:$", jobs)), 1, "un seul job")

    def test_pre_commit(self):
        texte = lire("pre-commit-config.yaml")
        for attendu in ("commit-msg", "pre-push", "verifier-conventions.sh message", "verifier-conventions.sh branche"):
            self.assertIn(attendu, texte)


if __name__ == "__main__":
    unittest.main()
