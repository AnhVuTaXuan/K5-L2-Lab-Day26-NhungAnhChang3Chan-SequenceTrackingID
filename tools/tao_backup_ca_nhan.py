"""Dong goi JSON ca nhan voi backup de de mo bang Create from backup trong CVAT."""
import argparse
import json
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json", type=Path)
    parser.add_argument("--goc", type=Path, required=True)
    parser.add_argument("--ra", type=Path, required=True)
    parser.add_argument("--ten", required=True)
    args = parser.parse_args()
    if args.ra.suffix.lower() != ".zip":
        parser.error("--ra phai co duoi .zip")
    if args.ra.exists():
        parser.error("Tep dau ra da ton tai; chon ten khac de giu nguyen backup cu")
    data = json.loads(args.json.read_text(encoding="utf-8-sig"))
    docs = data if isinstance(data, list) else [data]
    if len(docs) != 1 or not isinstance(docs[0], dict):
        parser.error("Can dung mot doi tuong annotations cua task")
    doc = docs[0]
    shapes = doc.get("shapes", []) + [s for t in doc.get("tracks", []) for s in t["shapes"]]
    if not shapes or any(s.get("type") != "cuboid" or len(s.get("points", [])) != 16 for s in shapes):
        parser.error("Can cuboid 3D CVAT hop le voi 16 gia tri points")
    with zipfile.ZipFile(args.goc) as source:
        if not {"annotations.json", "task.json"}.issubset(source.namelist()):
            parser.error("Backup goc thieu annotations.json hoac task.json")
        task = json.loads(source.read("task.json"))
        task["name"] = args.ten
        with zipfile.ZipFile(args.ra, "x", zipfile.ZIP_DEFLATED) as output:
            for entry in source.namelist():
                payload = source.read(entry)
                if entry == "annotations.json":
                    payload = json.dumps(docs, ensure_ascii=False).encode("utf-8")
                elif entry == "task.json":
                    payload = json.dumps(task, ensure_ascii=False).encode("utf-8")
                output.writestr(entry, payload)
    print(f"Da tao {args.ra}; JSON nguon va backup de giu nguyen")


if __name__ == "__main__":
    main()
