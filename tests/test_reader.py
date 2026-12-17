import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INITIAL_DAY = "2026-12-11"
NEW_DAY = "2026-12-12"
BILINGUAL = {"en": "Archive test fixture", "zh": "Archive test fixture"}


class ReaderTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for name in ("render_digest.py", "digest.html.template", "topics.json"):
            shutil.copyfile(ROOT / name, self.root / name)
        shutil.copytree(ROOT / "scripts", self.root / "scripts")
        shutil.copytree(ROOT / "figures", self.root / "figures")
        for folder in ("editions", "discovery"):
            (self.root / folder).mkdir()
            name = f"{folder}/{INITIAL_DAY}.json"
            shutil.copyfile(ROOT / name, self.root / name)
        self.output = self.root / "index.html"

    def load(self, folder, day=INITIAL_DAY):
        return json.loads((self.root / folder / f"{day}.json").read_text(encoding="utf-8"))

    def write(self, folder, data):
        path = self.root / folder / f"{data['date']}.json"
        path.write_text(json.dumps(data), encoding="utf-8")

    def build(self, *args, check=True):
        return subprocess.run([sys.executable, "render_digest.py", *args], cwd=self.root,
                              capture_output=True, text=True, check=check)

    def stage_new_day(self, item=None):
        original = self.load("discovery")
        selected = []
        if item:
            source = next(c for c in original["candidates"] if c["work_id"] == item["work_id"])
            rating = dict(item["rating"])
            rating["total"] = sum(rating[key] * weight for key, weight in
                                  (("evidence", 10), ("contribution", 6), ("relevance", 4)))
            selected.append(dict(source, id=item["id"], version=item["version"],
                                 rating=rating, origins=["fixture"]))
        self.write("editions", {"date": NEW_DAY, "window_start": "2026-11-21",
                                "intro": BILINGUAL, "items": [item] if item else []})
        self.write("discovery", dict(original, date=NEW_DAY, candidates=selected,
                                     review={"shortlists": {"fixture": [r["id"] for r in selected]}}))

    def test_archive_and_same_day_rerun(self):
        original = (self.root / "editions" / f"{INITIAL_DAY}.json").read_bytes()
        self.stage_new_day()
        self.build("--expect-latest", NEW_DAY)
        html = self.output.read_text(encoding="utf-8")
        payload = re.search(r'id="edition-data" type="application/json">(.*?)</script>', html)[1]
        embedded = json.loads(payload)
        self.assertEqual([entry["date"] for entry in embedded], [NEW_DAY, INITIAL_DAY])
        self.assertEqual(len(embedded[1]["items"]), 5)
        self.assertEqual((self.root / "editions" / f"{INITIAL_DAY}.json").read_bytes(), original)
        before = self.output.stat().st_mtime_ns
        self.assertIn("Reader unchanged", self.build("--expect-latest", NEW_DAY).stdout)
        self.assertEqual(self.output.stat().st_mtime_ns, before)
        self.assertEqual(self.output.read_text(encoding="utf-8"), html)
        self.build("--check")

    def test_duplicate_alias_preserves_last_good_html(self):
        self.build()
        good_html = self.output.read_bytes()
        item = self.load("editions")["items"][0]
        item["id"] = "same-paper-under-a-different-name"
        self.stage_new_day(item)
        failed = self.build(check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("Duplicate publication", failed.stderr)
        self.assertEqual(self.output.read_bytes(), good_html)

    def test_requires_primary_visual_before_results_table(self):
        edition = self.load("editions")
        feature = edition["items"][0]
        self.assertEqual(feature["visuals"][0]["asset"], "spec2repo-v2-figure-3.svg")
        visuals = feature["visuals"]
        feature["visuals"] = [visuals[-1], *visuals[:-1]]
        self.write("editions", edition)
        self.assertIn("must lead with its original figure", self.build(check=False).stderr)
        feature["visuals"] = [visuals[-1]]
        self.write("editions", edition)
        self.assertIn("documented visual gap", self.build(check=False).stderr)
        feature["visual_gap"] = BILINGUAL
        self.write("editions", edition)
        self.build()

    def test_versioned_followup_requires_update(self):
        item = self.load("editions")["items"][0]
        item.update(id="new-version-test-fixture", version="v3")
        item.pop("update", None)
        self.stage_new_day(item)
        failed = self.build(check=False)
        self.assertIn("requires a substantive update", failed.stderr)
        item["update"] = {"date": NEW_DAY, "summary": BILINGUAL}
        self.stage_new_day(item)
        self.build("--expect-latest", NEW_DAY)
