import json
import pathlib
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import build_demo  # noqa: E402
import eval as ev  # noqa: E402


def test_the_slider_shows_what_the_evaluation_measured():
    d = build_demo.data()
    assert [m["counts"] for m in d["models"]] == [False, True]
    for m, name in zip(d["models"], build_demo.NAMES):
        s = ev.score(json.loads((ROOT / f"runs/first-test/{name}.json").read_text()))
        for level, stops in d["stops"].items():
            assert sum(not c["wrong"] and c["verdict"] in stops for c in m["claims"]) == s["stops"][level]
            assert sum(c["wrong"] and c["verdict"] not in stops for c in m["claims"]) == s["wrong_through"][level]


def test_every_wrong_claim_that_gets_through_is_marked_partly_right():
    d = build_demo.data()
    assert {c["verdict"] for m in d["models"] for c in m["claims"] if c["wrong"] and c["verdict"] not in d["stops"]["relaxed"]} == {"partly"}


def test_the_download_works_on_its_own(tmp_path):
    build_demo.main()
    zipfile.ZipFile(ROOT / "_site/check-agent-data.zip").extractall(tmp_path)
    page = tmp_path / "page.md"
    page.write_text("The service has limits, and they are explained on this page. " * 8)
    script = tmp_path / "check-agent-data/scripts/check.py"
    r = subprocess.run([sys.executable, script, "save", page, tmp_path / "s"], capture_output=True, text=True)
    assert r.returncode == 0 and json.loads(r.stdout)["complete"]
