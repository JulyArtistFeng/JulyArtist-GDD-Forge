"""Local paired smoke check. Start a loopback llama.cpp server with reasoning disabled."""
import argparse
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.tutorial_layout import replay

TASKS = [
    ("edit", "只改按钮错字。将「确人领取」改成「确认领取」，不变更奖励、存档或流程。只返回修改后的四个字。"),
    ("lesson", "只设计一个经典推箱子教学关，单箱，先直推再转向。只能上下左右移动，一次推一格，不可拉箱，不加机制。给出教学提示、一张等宽地图和解法。地图用一个 text 代码块，# 墙，- 地板，@ 玩家，$ 箱子，. 目标。解法单独一行，以解法：开头，后接连续 UDLR。"),
    ("gdd", "写一份600字以内可交接的完整小型GDD。已批准单机港口调度、两条航线、装卸、结算、存档，首阶段两条线都要能玩。天气仅为可选想法，团队工期未知。说明核心抉择、失败恢复、依赖、可选项、试玩与QA验收。")
]


def context(rev, task):
    def read(path):
        return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=ROOT).decode()
    text = read("SKILL.md")
    if task == "gdd":
        guide = read("references/iteration-guide.md")
        for section in ("Full GDD", "Make the design decision"):
            part = guide.split("## " + section + "\n", 1)[1].split("\n## ", 1)[0]
            text += "\n## " + section + "\n" + part
    if task == "lesson":
        text += "\n" + (read("references/75-tutorial.md") if "75-tutorial.md" in text else "")
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("revisions", nargs="+")
    parser.add_argument("--port", type=int, default=18765)
    args = parser.parse_args()
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with args.output.open("x", encoding="utf8") as out:
        for i, (task, prompt) in enumerate(TASKS):
            for rev in args.revisions[::(-1 if i % 2 else 1)]:
                body = dict(messages=[dict(role="system", content=context(rev, task)),
                                      dict(role="user", content=prompt)], seed=761, temperature=0.7,
                            max_tokens=2048, chat_template_kwargs={"enable_thinking": False})
                url = f"http://127.0.0.1:{args.port}/v1/chat/completions"
                req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
                with client.open(req, timeout=300) as response:
                    data = json.load(response)
                choice = data["choices"][0]
                text = choice["message"]["content"]
                check = {"edit": text == "确认领取", "lesson": replay(text), "gdd": len(text)}[task]
                row = dict(task=task, revision=rev, output=text, check=check, finish=choice["finish_reason"],
                           usage=data["usage"], model=data["model"])
                print(json.dumps(row, ensure_ascii=False), file=out, flush=True)
                print(rev, task, check, row["finish"], flush=True)


if __name__ == "__main__":
    main()
