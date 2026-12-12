"""Tạo hai bản thử đồng bộ gid 3 ở frame 18, giữ nguyên bài nộp."""
from copy import deepcopy
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)


def track(job, gid):
    return next(t for t in job["tracks"] if {"name": "gid", "value": str(gid)} in t["attributes"])


def key(t, frame):
    return next(s for s in t["shapes"] if s["frame"] == frame)


jobs = [json.loads((root / f"nop_bai/p2/{i}.json").read_text(encoding="utf8")) for i in (2, 3)]
left, right = [track(j[0], 3) for j in jobs]
a, b = key(left, 15), key(right, 21)
assert a["points"][6:9] == b["points"][6:9]
assert left["shapes"][-1]["frame"] == 16 and left["shapes"][-1]["outside"]
assert right["shapes"][0]["frame"] == 21
bridge = []
# Đáy tham khảo theo xe đỗ cùng lề ở từng frame.
for f, bottom in enumerate([-0.456, -0.080, 0.186, 0.333, 0.469], 16):
    s = deepcopy(a)
    p = s["points"]
    for i in (0, 1, 5):
        p[i] = round(p[i] + (b["points"][i] - p[i]) * (f - 15) / 6, 7)
    p[2] = round(bottom + p[8] / 2, 7)
    s.update(frame=f, outside=False, occluded=f >= 17)
    for attr in s["attributes"]:
        if attr["name"] == "uncertain":
            attr["value"] = "có"
        if attr["name"] == "occlusion":
            attr["value"] = "2"
    bridge.append(s)
left["shapes"][-1:] = bridge[:3]
right["frame"] = 18
right["shapes"][:0] = bridge[2:]
for i, job in enumerate(jobs, 2):
    (out / f"{i}.json").write_text(json.dumps(job, ensure_ascii=False), encoding="utf8")
