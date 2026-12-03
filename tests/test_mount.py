"""STYLE.md §9c: mounts (the horse) — skeleton/clip settings documented, the horse prop names every joint."""
import json
from pathlib import Path

from server.style import load_style

REPO = Path(__file__).resolve().parents[1]
STYLE_MD = (REPO / "STYLE.md").read_text()
M = load_style("lowpoly")["mount"]


def test_mount_documented():
    sec = STYLE_MD.split("## 9c.")[1].split("## 10.")[0]
    for b in M["bones"]:
        name = b["name"].replace("_fl_", "_<leg>_").replace("_fr_", "_<leg>_").replace("_bl_", "_<leg>_").replace("_br_", "_<leg>_")
        assert f"`{name}`" in sec, b["name"]
    for c in M["clips"]:
        assert f"`{c}`" in sec, c
    assert "`saddle`" in sec and "joint_blend_m" in sec and "body_split" in sec
    assert load_style("lowpoly")["props"]["types"]["mount"]["budget"] == "mount"


def test_horse_names_every_joint():
    meta = json.loads((REPO / "styles/lowpoly/props/horse-lowpoly.json").read_text())
    need = {b[k] for b in M["bones"] for k in ("head", "tail") if isinstance(b[k], str)}
    assert need <= set(meta["anchors"]), sorted(need - set(meta["anchors"]))


def test_seated_clips_have_no_floor_rules():
    seated = [c for c in load_style("lowpoly")["animations"]["extra_clips"] if c.get("seat")]
    assert {c["name"] for c in seated} == {"ride_idle", "ride_attack"}
    for c in seated:
        assert set(c["seat"]) == {"hips_z", "thigh", "shin"} and not c["arms_only"]
