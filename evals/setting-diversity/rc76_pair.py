"""Six independent text calls. Predetermined reference selection. No writes to 7.2."""
import json
import run_openrouter as r

TASKS = [
    ("edit", "只改按钮错字。将「确人领取」改成「确认领取」，不变更奖励、存档或流程。只返回修改后的四个字。"),
    ("lesson", "只设计一个经典推箱子教学关，单箱，先直推再转向。只能上下左右移动，一次推一格，不可拉箱，不加机制。给出教学提示、一张等宽地图和解法。地图用一个 text 代码块，# 墙，- 地板，@ 玩家，$ 箱子，. 目标。解法单独一行，以解法：开头，后接连续 UDLR。"),
    ("gdd", "写一份600字以内可交接的完整小型GDD。已批准单机港口调度、两条航线、装卸、结算、存档，首阶段两条线都要能玩。天气仅为可选想法，团队工期未知。说明核心抉择、失败恢复、依赖、可选项、试玩与QA验收。")
]


def compare():
    source = r.read(r.EVAL / "rc76-context.json")
    if r.sha(source) != "331f051a449f7f70d6f226e83b8f1d8b10ebdcee4ebddaae7548b97382072d46":
        raise ValueError("Changed candidate inputs")
    versions = json.loads(source)
    seen = set()
    failures = 0
    for n, (task, prompt) in enumerate(TASKS):
        for rev in list(versions)[::(-1 if n % 2 else 1)]:
            files = versions[rev]
            system = files["SKILL.md"]
            if task == "gdd":
                system += "\n" + files["references/iteration-guide.md"]
            if task == "lesson":
                system += "\n" + files.get("references/75-tutorial.md", "")
            messages = [{"role": "system", "content": system}, {"role": "user", "content": prompt}]
            result = r.request(r.MODEL, messages, 0.7, r.BUDGET)
            if isinstance(result, dict) and "error" in result:
                error = result["error"]
                code = error.get("code") if isinstance(error, dict) else None
                print("provider error", task, code if type(code) is int else "unknown", flush=True)
                if code == 429 or any(k in result for k in ("usage","choices","id")):
                    return 2
                failures += 1
                continue
            try:
                answer = r.parse_response(result, seen)
            except r.LengthStop:
                answer = None
                failures += 1
            seen.add(result["id"])
            record = dict(task=task, revision=rev, output=answer, response_id=result["id"],
                          model=r.MODEL, tokens=result["usage"]["completion_tokens"],
                          prompt_sha256=r.sha(json.dumps(messages, ensure_ascii=False, sort_keys=True)))
            print("rc76_result " + json.dumps(record, ensure_ascii=True), flush=True)
    return 2 if failures else 0
