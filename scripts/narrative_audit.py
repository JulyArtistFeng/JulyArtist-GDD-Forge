#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit narrative architecture, chapter beats, quest graph and dialogue coverage.

A PASS means the supplied structure is internally connected; it does not mean the story is good.
"""
import argparse
import json
from pathlib import Path


def _cycle_nodes(graph):
    visiting, visited, cyclic = set(), set(), set()

    def visit(node, trail):
        if node in visiting:
            cyclic.update(trail[trail.index(node):])
            return
        if node in visited:
            return
        visiting.add(node)
        trail.append(node)
        for nxt in graph.get(node, []):
            visit(nxt, trail)
        trail.pop()
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node, [])
    return cyclic


def audit(data):
    errors, warnings = [], []

    def require(ok, message):
        if not ok:
            errors.append(message)

    def valid_id(value):
        return isinstance(value, str) and bool(value.strip())

    def refs(row, key, owner):
        values = row.get(key, [])
        if not isinstance(values, list) or not all(map(valid_id, values)):
            errors.append(f"{owner}: {key} must be a list of nonempty IDs")
            return []
        require(len(values) == len(set(values)), f"{owner}: duplicate reference in {key}")
        return values

    if not isinstance(data, dict):
        return ["manifest must be an object"], [], {}
    for key in ("story_bible", "qa_policy", "localization", "narrative_policy"):
        require(isinstance(data.get(key, {}), dict), f"{key} must be an object")
    for key in ("chapters", "scenes", "characters", "quests"):
        rows = data.get(key)
        require(isinstance(rows, list) and all(isinstance(x, dict) for x in rows),
                f"{key} must be a list of objects")
    if errors:
        return errors, warnings, {}

    policy = data.get("narrative_policy", {})
    for key, value in policy.items():
        require(key in ("choices", "antagonist") and type(value) is bool,
                f"invalid narrative_policy.{key}")
    bible = data.get("story_bible", {})
    for field in ("theme_question", "world_canon_ref", "protagonist_arc",
                  "antagonist_plan", "continuity_ledger_ref", "ending_states"):
        if field == "antagonist_plan" and policy.get("antagonist") is False and field not in bible:
            continue
        require(valid_id(bible.get(field)) if field == "antagonist_plan" else bool(bible.get(field)), f"story_bible.{field} is required")

    chapters = data.get("chapters", [])
    scenes = data.get("scenes", [])
    quests = data.get("quests", [])
    characters = data.get("characters", [])
    require(bool(chapters), "at least one chapter is required")

    chapter_index = {}
    chapter_scenes = {}
    for i, chapter in enumerate(chapters):
        cid = chapter.get("chapter_id")
        require(valid_id(cid), f"chapters[{i}] is missing chapter_id")
        if not valid_id(cid):
            continue
        require(cid not in chapter_index, f"duplicate chapter_id: {cid}")
        chapter_index[cid] = chapter
        for field in ("entry_state", "player_goal", "opposition", "escalation",
                      "reveal", "choice", "cost", "aftermath", "exit_hook",
                      "non_boss_conflict", "relationship_change", "conflict_type",
                      "emotional_register"):
            if field == "choice" and policy.get("choices") is False and field not in chapter:
                continue
            require(valid_id(chapter.get(field)) if field == "choice" else bool(chapter.get(field)), f"{cid}: {field} is required")
        chapter_scenes[cid] = refs(chapter, "scene_ids", cid)
        require(bool(chapter_scenes[cid]), f"{cid}: scene_ids must not be empty")

    for left, right in zip(chapters, chapters[1:]):
        if (left.get("conflict_type") and left.get("conflict_type") == right.get("conflict_type")
                and left.get("emotional_register") == right.get("emotional_register")):
            warnings.append(
                f"adjacent chapters {left.get('chapter_id')} and {right.get('chapter_id')} "
                "share conflict_type and emotional_register; review chapter sameness"
            )

    scene_index = {}
    for i, scene in enumerate(scenes):
        sid = scene.get("scene_id")
        require(valid_id(sid), f"scenes[{i}] is missing scene_id")
        if not valid_id(sid):
            continue
        require(sid not in scene_index, f"duplicate scene_id: {sid}")
        scene_index[sid] = scene
        cid = scene.get("chapter_id")
        if valid_id(cid) and cid in chapter_index:
            require(sid in chapter_scenes[cid], f"{sid}: not listed in owning chapter {cid}")
        require(valid_id(cid) and cid in chapter_index, f"{sid}: chapter_id does not resolve")
        for field in ("purpose", "entry_state", "turn", "consequence", "exit_state"):
            require(bool(scene.get(field)), f"{sid}: {field} is required")
    for cid, chapter in chapter_index.items():
        for sid in chapter_scenes[cid]:
            require(sid in scene_index, f"{cid}: unknown scene_id {sid!r}")
            if sid in scene_index:
                require(scene_index[sid].get("chapter_id") == cid,
                        f"{cid}: scene {sid} belongs to a different chapter")

    quest_index = {}
    choice_ids = set()
    graph = {}
    for i, quest in enumerate(quests):
        qid = quest.get("quest_id")
        require(valid_id(qid), f"quests[{i}] is missing quest_id")
        if not valid_id(qid):
            continue
        require(qid not in quest_index, f"duplicate quest_id: {qid}")
        quest_index[qid] = quest
        graph[qid] = refs(quest, "prerequisite_quest_ids", qid)
        for link in refs(quest, "main_story_links", qid):
            require(link in chapter_index, f"{qid}: main_story_links unknown chapter {link!r}")
        require(valid_id(quest.get("quest_type")), f"{qid}: invalid quest_type")
        for dep in graph[qid]:
            require(dep != qid, f"{qid}: cannot depend on itself")
        for field in ("quest_type", "trigger", "objective_contract", "fail_state"):
            require(bool(quest.get(field)), f"{qid}: {field} is required")
        if quest.get("quest_type") in ("mainline", "character_story", "world_story"):
            contribution = any(quest.get(k) for k in (
                "main_story_links", "character_changes", "world_state_changes", "theme_questions"
            ))
            require(contribution, f"{qid}: narrative quest has no recorded narrative contribution")
        points = quest.get("choice_points", [])
        if not isinstance(points, list):
            errors.append(f"{qid}: choice_points must be a list")
            points = []
        for choice in points:
            if not isinstance(choice, dict) or not valid_id(choice.get("choice_id")):
                errors.append(f"{qid}: choice point is missing choice_id")
                continue
            ident = choice["choice_id"]
            require(ident not in choice_ids, f"{qid}: duplicate choice_id {ident}")
            choice_ids.add(ident)
            require(bool(choice.get("immediate_feedback")),
                    f"{qid}: choice {choice.get('choice_id')} lacks immediate_feedback")
            if not choice.get("delayed_feedback"):
                warnings.append(f"{qid}: choice {choice.get('choice_id')} has no delayed_feedback")
        if quest.get("quest_type") in ("character_story", "world_story"):
            require(bool(quest.get("miss_compensation")),
                    f"{qid}: optional narrative quest must define miss_compensation")

    for qid, dependencies in graph.items():
        for dep in dependencies:
            require(dep in quest_index, f"{qid}: prerequisite quest {dep!r} does not resolve")
    cycles = _cycle_nodes({k: [x for x in v if x in quest_index] for k, v in graph.items()})
    for qid in sorted(cycles):
        errors.append(f"quest prerequisite cycle includes {qid}")

    min_lines = data.get("qa_policy", {}).get("min_voice_sample_lines", 12)
    if type(min_lines) is not int or min_lines < 1:
        errors.append("min_voice_sample_lines must be a positive integer")
        min_lines = 12
    character_index = {}
    for i, character in enumerate(characters):
        char_id = character.get("character_id")
        require(valid_id(char_id), f"characters[{i}] is missing character_id")
        if not valid_id(char_id):
            continue
        require(char_id not in character_index, f"duplicate character_id: {char_id}")
        character_index[char_id] = character
        voice = character.get("voice_profile", {})
        if not isinstance(voice, dict):
            errors.append(f"{char_id}: voice_profile must be an object")
            continue
        require(type(character.get("has_dialogue", True)) is bool, f"{char_id}: invalid has_dialogue")
        if character.get("has_dialogue", True):
            for field in ("sentence_rhythm", "vocabulary", "address_terms", "avoidances",
                          "knowledge_boundary"):
                require(bool(voice.get(field)), f"{char_id}: voice_profile.{field} is required")
            lines = character.get("dialogue_sample_lines", [])
            if not isinstance(lines, list):
                errors.append(f"{char_id}: dialogue_sample_lines must be a list")
                continue
            if len(lines) < min_lines:
                warnings.append(
                    f"{char_id}: only {len(lines)} dialogue sample lines; "
                    f"configured minimum is {min_lines}"
                )

    loc = data.get("localization", {})
    if loc:
        require(loc.get("source_key_count") == loc.get("target_key_count"),
                "localization source/target key counts do not match")
        require(loc.get("placeholder_mismatch_count", 0) == 0,
                "localization placeholder mismatches must be zero")
        if loc.get("native_review_status") != "passed":
            warnings.append("native-language editorial review is not marked passed")
        if loc.get("read_aloud_status") != "passed":
            warnings.append("target-language read-aloud review is not marked passed")
    else:
        warnings.append("localization coverage status is not supplied")

    summary = {
        "chapters": len(chapter_index),
        "scenes": len(scene_index),
        "quests": len(quest_index),
        "characters": len(character_index),
        "narrative_edges": sum(len(v) for v in graph.values()),
    }
    return errors, warnings, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="narrative QA manifest JSON")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"BLOCK: cannot read JSON: {exc}")
        return 2
    errors, warnings, summary = audit(data)
    for warning in warnings:
        print("WARN:", warning)
    for error in errors:
        print("BLOCK:", error)
    print("COUNTS:", json.dumps(summary, ensure_ascii=False, sort_keys=True))
    if errors:
        print(f"RESULT: BLOCK ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"RESULT: PASS ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

