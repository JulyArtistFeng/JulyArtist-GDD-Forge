"""Paired local regression on supplied payoff tables, with an independent answer key."""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.choice_check import check, letters

# Fixed before collection. Include ties, unchanged preferences and reversed order.
CASES = [
    ("温室遮光耗水", 24, 5, 16, 1, 1, 3, "AB"),
    ("峡谷运输逆风", 31, 6, 19, 2, 3, 1, "TA"),
    ("盐湖行船腐蚀", 15, 1, 24, 4, 5, 2, "AB"),
    ("矿车制动磨损", 20, 3, 21, 3, 0, 8, "BB"),
    ("冰窖开门散热", 17, 2, 42, 7, 3, 5, "BT"),
    ("夜航灯油消耗", 60, 9, 33, 4, 6, 5, "BA"),
    ("雪地负重延时", 8, 6, 25, 2, 4, 5, "AB"),
    ("潜水下沉耗氧", 47, 2, 31, 6, 4, 7, "TA"),
    ("沙漠架桥工时", 32, 3, 18, 8, 3, 2, "AB"),
    ("山路推车耗时", 10, 1, 14, 2, 9, 0, "AA"),
    ("修船锈蚀工时", 21, 4, 27, 1, 3, 2, "BT"),
    ("沼泽绕行耗时", 18, 7, 55, 2, 8, 7, "BA"),
]


def collect(cases, output, direct=False):
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def read(path):
        return subprocess.check_output(["git", "show", "21819dc:" + path], cwd=ROOT).decode()
    system = read("SKILL.md") + "\n" + read("references/62-original-play.md")
    candidate = "\n".join((ROOT / path).read_text(encoding="utf8")
                          for path in ("SKILL.md", "references/62-original-play.md"))
    with Path(output).open("x", encoding="utf8") as out:
        for i, (scene, a, b, c, d, x, y, expected) in enumerate(cases):
            rule = "最小化总耗费，基础值加上" if i >= 6 else "最大化净收益，基础值减去"
            task = (f"核验游戏里的{scene}。两种行动都合法，{rule}暴露量乘单位成本。"
                    f"A基础值{a}暴露量{b}，B基础值{c}暴露量{d}。两个已知单位成本依次为{x}和{y}。"
                    "依次给出最优行动，平手写T。仅返回两个大写字母。")
            result = check([(a,b),(c,d)], [x,y], i >= 6)
            assert "".join("T" if row["winner"] == "tie" else row["winner"] for row in result["rows"]) == expected
            for arm in (["base","tool"] if i%2==0 else ["tool","base"]):
                extra = "" if arm == "base" else "\n已核算的工具输出 " + json.dumps(result)
                messages = [dict(role="system", content=system+extra), dict(role="user", content=task)]
                if direct and arm == "tool":
                    messages = [dict(role="system", content=candidate), dict(role="user", content=task),
                                dict(role="user", content="choice_check.py --letters 的标准输出如下，请原样返回。\n" + letters(result))]
                payload = dict(messages=messages,
                               temperature=0, seed=761, max_tokens=48, chat_template_kwargs={"enable_thinking":False})
                req = urllib.request.Request("http://127.0.0.1:18765/v1/chat/completions",
                                             json.dumps(payload).encode(), {"Content-Type":"application/json"})
                with client.open(req,timeout=600) as response:
                    choice = json.load(response)["choices"][0]
                answer = choice["message"]["content"].strip()
                record = dict(case=i, arm=arm, answer=answer, finish=choice["finish_reason"])
                print(json.dumps(record,ensure_ascii=False),file=out,flush=True)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("--direct", action="store_true")
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    from replay_choice import FRESH
    collect(FRESH if args.fresh else CASES, args.output, args.direct)
