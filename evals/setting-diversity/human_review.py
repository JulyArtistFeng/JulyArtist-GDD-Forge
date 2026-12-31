"""Build two independent reviewer kits. Keep keys outside both archives."""
import argparse
import csv
import io
import json
import re
import secrets
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from run_openrouter import EVAL, SUITE, read, validate_supplement


def sheet(header, rows):
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(header.split())
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8-sig")


def build(folder):
    rows = validate_supplement()
    cases = {c["id"]: c for c in json.loads(read(SUITE))["cases"]}
    rng = secrets.SystemRandom()
    folder.mkdir(mode=0o700, exist_ok=False)
    first = {}
    lookup = {(r['case_id'], r['sample_index'], r['arm']): r for r in rows}
    for reviewer in ("1", "2"):
        key = {}
        with ZipFile(folder / f"reviewer-{reviewer}.zip", "x", ZIP_DEFLATED) as z:
            z.write(EVAL / "BLIND-REVIEW-RUBRIC.md", "rubric.md")
            z.writestr("README.txt", "独立评审，请勿查看仓库或其他评分。先开发集再留出集。每阶段先逐篇填写 scores.csv 并锁定，再打开 compare.csv。按 rubric.md 顺序为七维各打1至5分并给证据。八项严重问题各填无或具体证据。confidence 为1至5。比较四项填写 X、Y、Z 或 T（并列），并说明依据。仅交回表格。")
            for prefix, split in [("1-development", "development"), ("2-held-out", "held-out")]:
                ids, pairs, answers = [], [], {}
                for cid, case in cases.items():
                    if case["split"] != split:
                        continue
                    arms = sorted({r["arm"] for r in rows})
                    rng.shuffle(arms)
                    repeats = [1, 2, 3]
                    rng.shuffle(repeats)
                    for offset, rep in enumerate(repeats):
                        block = cid, rep
                        if reviewer == "1":
                            order = arms[offset:] + arms[:offset]
                            first[block] = order
                        else:
                            order = first[block][1:] + first[block][:1]
                        group = []
                        for arm in order:
                            row = lookup[cid, rep, arm]
                            rid = secrets.token_hex(8)
                            key[rid] = [cid, rep, arm, row["output_sha256"]]
                            ids.append(rid)
                            group.append(rid)
                            text = re.sub(r"A_no_skill|B_v7\.1\.0|C_candidate|v7\.1(?:\.0)?|GDD.Forge|nemotron|OpenRouter|实验组",
                                          "[匿名]", row["output"], flags=re.I)
                            answers[rid] = (
                                       case["prompt"] + "\n\n检查点\n" + "\n".join(case["checks"]) + "\n\n正文\n" + text)
                        pairs.append(group + [""] * 5)
                rng.shuffle(ids)
                rng.shuffle(pairs)
                for rid in ids:
                    z.writestr(f"{prefix}/answers/{rid}.txt", answers[rid])
                dims = " ".join(f"score{i} evidence{i}" for i in range(1, 8))
                flags = " ".join(f"flag{i}" for i in range(1, 9))
                z.writestr(f"{prefix}/scores.csv", sheet(f"id {dims} {flags} confidence",
                           ([rid] + [""] * 23 for rid in ids)))
                z.writestr(f"{prefix}/compare.csv", sheet("X Y Z intent play scope overall evidence", pairs))
        (folder / f"private-{reviewer}.json").write_text(json.dumps(key), encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    build(parser.parse_args().folder)
