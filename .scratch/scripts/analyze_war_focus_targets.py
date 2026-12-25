#!/usr/bin/env python3
"""Read the real war target of every focus that gated or weighed on its own
country (ticket scenario-engine-regressions/77).

The focuses are found in the .include files of a git ref (default: the state
before the fix). Their targets are read from the compiled Rt56 trees: the
reward, will_lead_to_war_with, the events the reward fires and the scripted
effects it calls. Nothing is written; the output is a report.

Usage:
    python .scratch/scripts/analyze_war_focus_targets.py            # summary
    python .scratch/scripts/analyze_war_focus_targets.py --dump     # per focus
    python .scratch/scripts/analyze_war_focus_targets.py --list "open set"
    python .scratch/scripts/analyze_war_focus_targets.py --focus ID
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

MOD = Path(__file__).resolve().parents[2]
VANILLA = Path("C:/Games/Steam/steamapps/common/Hearts of Iron IV")
RT56 = Path("C:/Games/Steam/steamapps/workshop/content/394360/820260968")

SELF_GATE = re.compile(r"\$(PREV|ROOT)->can_PREV_get_wargoal_on_THIS\(\)")
SELF_COOP = re.compile(r"\$ai_cooperation_modifier\(\$(PREV|ROOT)\)")
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|#[^\n]*|[{}]|>=|<=|!=|[=<>]|[^\s{}=<>#"!]+')


def parse(text: str) -> list:
    """Paradox script as a list of (key, value); a value is a str or a list."""
    tokens = [t for t in TOKEN.findall(text) if t[0] != "#"]
    pos = 0

    def block() -> list:
        nonlocal pos
        out = []
        while pos < len(tokens):
            tok = tokens[pos]
            pos += 1
            if tok == "}":
                break
            if tok == "{":
                out.append(("", block()))
                continue
            if pos < len(tokens) and tokens[pos] in ("=", "<", ">", ">=", "<=", "!="):
                pos += 1
                val = tokens[pos]
                pos += 1
                out.append((tok, block() if val == "{" else val.strip('"')))
            else:
                out.append((tok, None))
        return out

    return block()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def overlay(sub: str, pattern: str = "*.txt") -> list[Path]:
    """Files of a directory as the game sees them: Rt56 over vanilla."""
    replaced = f'replace_path="{sub}"' in read(RT56 / "descriptor.mod")
    files: dict[str, Path] = {}
    for root in ([] if replaced else [VANILLA]) + [RT56, MOD]:
        for f in (root / sub).glob(pattern):
            files[f.name.lower()] = f
    return list(files.values())


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(MOD), *args], check=True, capture_output=True,
                          encoding="utf-8").stdout


def affected(ref: str) -> dict[str, dict]:
    """Focus id -> include file, gate scope and cooperation scope."""
    found: dict[str, dict] = {}
    listing = git("ls-tree", "-r", "--name-only", ref, "common/national_focus").split()
    includes = [p for p in listing if p.endswith(".include")]
    blob = subprocess.run(["git", "-C", str(MOD), "cat-file", "--batch"], check=True, capture_output=True,
                          input="".join(f"{ref}:{p}\n" for p in includes).encode()).stdout
    offset = 0
    for path in includes:
        end = blob.index(b"\n", offset)
        size = int(blob[offset:end].split()[-1])
        text = blob[end + 1:end + 1 + size].decode("utf-8", errors="replace")
        offset = end + size + 2
        focus = None
        for line in text.splitlines():
            m = re.match(r"\s*(?:\w*focus)\[id\s*=\s*([^\]\s]+)\]", line)
            if m:
                focus = m.group(1)
                continue
            for key, rx in (("gate", SELF_GATE), ("coop", SELF_COOP)):
                hit = rx.search(line)
                if hit:
                    found.setdefault(focus, {"file": Path(path).stem})[key] = hit.group(1)
    return found


def walk_blocks(tree: list, want: tuple):
    for key, val in tree:
        if isinstance(val, list):
            if key in want:
                yield key, val
            else:
                yield from walk_blocks(val, want)


def field(body: list, name: str) -> str | None:
    for key, val in body:
        if key == name and isinstance(val, str):
            return val
    return None


class Game:
    def __init__(self) -> None:
        self.focuses: dict[str, list] = {}
        self.owners: dict[str, set] = {}  # focus id -> tags of the trees that hold it
        uses: list[tuple] = []
        for f in (MOD / "common/national_focus").glob("*.txt"):
            tree = parse(read(f))
            for _, body in walk_blocks(tree, ("focus", "shared_focus", "joint_focus")):
                fid = field(body, "id")
                if fid:
                    self.focuses[fid] = body
            for _, body in walk_blocks(tree, ("focus_tree",)):
                tags = set(re.findall(r"\b(?:original_)?tag=(\w{3})\b",
                                      " ".join(flat(v, 100000) for k, v in body if k == "country")))
                ids = [field(v, "id") for k, v in body if k == "focus"]
                ids += [v for k, v in body if k == "shared_focus" and isinstance(v, str)]
                uses.append((tags, [i for i in ids if i]))
        for tags, ids in uses:
            for fid in ids:
                self.owners.setdefault(fid, set()).update(tags)
        self.effects: dict[str, list] = {}
        for f in overlay("common/scripted_effects"):
            for key, val in parse(read(f)):
                if isinstance(val, list):
                    self.effects[key] = val
        self.event_files: dict[str, Path] = {}
        for f in overlay("events"):
            for m in re.finditer(r"^\s*id\s*=\s*([\w.]+\.\d+)", read(f), re.M):
                self.event_files.setdefault(m.group(1), f)
        self.triggers: dict[str, list] = {}
        for f in overlay("common/scripted_triggers"):
            for key, val in parse(read(f)):
                if isinstance(val, list):
                    self.triggers[key] = val
        self.parsed: dict[Path, dict] = {}
        self.aliases = {k for f in overlay("common/country_tag_aliases") for k, v in parse(read(f))
                        if isinstance(v, list)}

    def event(self, eid: str) -> list | None:
        path = self.event_files.get(eid)
        if path is None:
            return None
        if path not in self.parsed:
            self.parsed[path] = {field(v, "id"): v for _, v in parse(read(path)) if isinstance(v, list)}
        return self.parsed[path].get(eid)


TRANSPARENT = {"if", "else", "else_if", "hidden_effect", "effect_tooltip", "random", "random_list",
               "option", "immediate", "after", "while_loop_effect", "for_loop_effect"}
EVENTS = {"country_event", "news_event"}
ITERATOR = re.compile(r"^(every|random|any|all)_|^for_each_scope_loop$")


class Scan:
    """Every war effect one focus can lead to, with the scopes resolved."""

    def __init__(self, game: Game) -> None:
        self.game = game
        self.wars: list[tuple] = []  # (victim, attacker, path)
        self.other: list[tuple] = []  # (effect, scope, detail)
        self.seen: set = set()
        self.iters: dict[str, tuple] = {}  # label -> (iterator, limit)

    def scope(self, name: str, stack: list, ctx: dict) -> str:
        head, _, tail = name.partition(".")
        if head == "THIS":
            out = stack[-1]
        elif head == "ROOT":
            out = ctx["root"]
        elif head == "PREV":
            out = stack[-2] if len(stack) > 1 else stack[-1]
            if tail.startswith("PREV"):
                out = stack[-3] if len(stack) > 2 else stack[0]
                tail = tail[4:].lstrip(".")
        elif head == "FROM":
            out = ctx["from"]
            if tail.startswith("FROM"):
                out, tail = "FROM.FROM", tail[4:].lstrip(".")
        elif head in ("OWNER", "owner"):
            out = f"owner of {stack[-1]}"
        elif head in ("CONTROLLER", "controller"):
            out = f"controller of {stack[-1]}"
        else:
            out = head
        return f"{out}.{tail}" if tail else out

    def run(self, body: list, stack: list, ctx: dict, depth: int = 0, random: bool = False) -> None:
        for key, val in body:
            if key.lower() in ("if", "else", "else_if", "limit", "option"):
                key = key.lower()
            if key == "limit" or key == "trigger" or key == "ai_chance":
                continue
            if key in ("create_wargoal", "declare_war_on") and isinstance(val, list):
                target = field(val, "target")
                if target:
                    self.wars.append((self.scope(target, stack, ctx), stack[-1], ctx["path"]))
                continue
            if key in EVENTS:
                eid = field(val, "id") if isinstance(val, list) else val
                self.fire(eid, stack, ctx, depth)
                continue
            if isinstance(val, str):
                if val == "yes" and key in self.game.effects and depth < 6:
                    self.run(self.game.effects[key], stack, ctx, depth + 1)
                elif key in ("add_state_claim", "add_state_core", "add_claim_by", "add_core_of", "puppet",
                             "annex_country", "add_to_faction", "give_guarantee", "transfer_state",
                             "add_to_war"):
                    self.other.append((key, stack[-1], self.scope(val, stack, ctx)))
                continue
            if not isinstance(val, list):
                continue
            if key in ("annex_country", "set_autonomy", "diplomatic_relation", "add_opinion_modifier",
                       "add_ai_strategy", "give_guarantee", "reverse_add_opinion_modifier"):
                who = field(val, "target") or field(val, "country") or field(val, "id") or "?"
                self.other.append((key, stack[-1], self.scope(who, stack, ctx)))
                continue
            if key in TRANSPARENT or key == "" or (random and key.replace(".", "").isdigit()):
                self.run(val, stack, ctx, depth, random=key == "random_list")
            elif key in self.game.effects and depth < 6:
                self.run(self.game.effects[key], stack, ctx, depth + 1)
            elif ITERATOR.match(key):
                limit = next((v for k, v in val if k.lower() == "limit"), [])
                label = f"<{key} {flat(limit)}>"
                self.iters.setdefault(label, (key, limit))
                self.run(val, stack + [label], ctx, depth)
            elif re.fullmatch(r"\d+", key):
                self.run(val, stack + [f"state {key}"], ctx, depth)
            else:
                self.run(val, stack + [self.scope(key, stack, ctx)], ctx, depth)

    def fire(self, eid: str | None, stack: list, ctx: dict, depth: int) -> None:
        recipient, sender = stack[-1], ctx["root"]
        if eid is None or depth > 4 or (eid, recipient, sender) in self.seen:
            return
        self.seen.add((eid, recipient, sender))
        body = self.game.event(eid)
        if body is None:
            self.other.append(("missing_event", recipient, eid))
            return
        inner = {"root": recipient, "from": sender, "path": ctx["path"] + [f"{eid}->{recipient}"]}
        for key, val in body:
            if key in ("option", "immediate", "after") and isinstance(val, list):
                self.run(val, [recipient], inner, depth + 1)


def flat(tree: list, limit: int = 90) -> str:
    parts = []
    for key, val in tree:
        parts.append(key if val is None else f"{key}={val}" if isinstance(val, str) else f"{key}{{{flat(val)}}}")
    text = " ".join(parts)
    return text if len(text) <= limit else text[:limit] + "..."


SET = ("tag", "original_tag")


def selector(game: Game, conds: list, any_of: bool, depth: int = 0) -> tuple:
    """(kind, members) of the finite set a condition list restricts to.

    In an AND one finite member restricts the whole list, the others only
    filter it. In an OR every member has to be finite and of one kind.
    """
    parts = []
    for key, val in conds:
        low = key.lower()
        part = ("open", set())
        if low in SET and isinstance(val, str) and val not in ("ROOT", "PREV", "THIS", "FROM"):
            part = ("tags", {val.removeprefix("event_target:")})
        elif low in ("owns_state", "controls_state", "state"):
            part = ("states", {val})
        elif low in ("or", "and") and isinstance(val, list):
            part = selector(game, val, low == "or", depth)
        elif low in ("any_owned_state", "any_controlled_state") and isinstance(val, list):
            part = selector(game, val, False, depth)
        elif key in game.triggers and val == "yes" and depth < 4:
            part = selector(game, game.triggers[key], False, depth + 1)
        elif low == "custom_trigger_tooltip" and isinstance(val, list):
            part = selector(game, [c for c in val if c[0] != "tooltip"], False, depth)
        elif low == "tooltip":
            continue
        parts.append(part)
    if not parts:
        return "open", set()
    if any_of:
        kinds = {k for k, _ in parts}
        if "open" in kinds or len(kinds) > 1:
            return "open", set()
        return parts[0][0], set().union(*(m for _, m in parts))
    for kind in ("tags", "states"):
        for k, members in parts:
            if k == kind:
                return k, members
    return "open", set()


def classify(game: Game, scan: "Scan", victim: str) -> tuple:
    """(kind, members) of one war target."""
    m = re.fullmatch(r"(?:owner|controller) of state (\d+)", victim)
    if m:
        return "states", {m.group(1)}
    m = re.fullmatch(r"(?:owner|controller) of (<.*>)", victim)
    label = m.group(1) if m else victim
    if label in scan.iters:
        name, limit = scan.iters[label]
        if "neighbor" in name:
            return "open", set()
        return selector(game, limit, False)
    if re.fullmatch(r"[A-Z][A-Z0-9]{2}", victim):
        return ("alias" if victim in game.aliases else "tags"), {victim}
    return "other", {victim}


def analyze(game: Game, fid: str) -> dict:
    body = game.focuses[fid]
    scan = Scan(game)
    start = {"root": "self", "from": "self", "path": []}
    for key, val in body:
        if key in ("completion_reward", "select_effect") and isinstance(val, list):
            scan.run(val, ["self"], start)
    lead = []
    for key, val in body:
        if key == "will_lead_to_war_with":
            lead.append(val)
    own = game.owners.get(fid, set()) | {"self"}
    for key, val in body:
        if key in ("available", "allow_branch") and isinstance(val, list):
            own |= {v for k, v in val if k in ("tag", "original_tag")}
    ours = sorted({v for v, a, _ in scan.wars if a in own and v not in own})
    theirs = sorted({(v, a) for v, a, _ in scan.wars if a not in own})
    if not ours:  # no war goal: the focus still names the war it prepares
        ours = sorted({t for t in lead if isinstance(t, str) and t not in own})
    sets: dict[str, set] = {}
    for victim in ours:
        kind, members = classify(game, scan, victim)
        sets.setdefault(kind, set()).update(members or {victim})
    if not ours:
        kind = "no war goal"
    elif "open" in sets:
        kind = "open set"
    elif "other" in sets and not ("tags" in sets and all(v.startswith("event_target:") for v in sets["other"])):
        kind = "other"
    elif "states" in sets:
        kind = "one listed state" if len(sets["states"]) == 1 and len(sets) == 1 else "listed states"
    elif "alias" in sets:
        kind = "tag alias"
    else:
        kind = "one tag" if len(sets["tags"]) == 1 else "several tags"
    return {"kind": kind, "sets": sets, "own": sorted(own - {"self"}), "wars": ours, "theirs": theirs, "lead": lead, "other": sorted(set(scan.other)),
            "events": sorted({p[-1] for _, _, p in scan.wars if p})}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ref", default="486a841", help="git ref whose includes list the affected focuses")
    ap.add_argument("--dump", action="store_true", help="one line per focus")
    ap.add_argument("--list", help="ids of one target kind")
    ap.add_argument("--focus", action="append", help="full detail of one focus")
    args = ap.parse_args()
    found = affected(args.ref)
    game = Game()
    if args.focus:
        for fid in args.focus:
            print(fid, found.get(fid), analyze(game, fid))
        return 0
    missing = [f for f in found if f not in game.focuses]
    print(f"gates={sum('gate' in v for v in found.values())} coop={sum('coop' in v for v in found.values())} "
          f"focuses={len(found)} not_in_trees={missing}")
    if args.dump:
        for fid, info in found.items():
            if fid in missing:
                continue
            r = analyze(game, fid)
            kind = "+".join(k for k in ("gate", "coop") if k in info)
            extra = f" lead={r['lead']}" if r["lead"] else ""
            if not r["wars"]:
                extra += f" theirs={r['theirs'][:4]} other={r['other'][:6]}"
            sets = {k: sorted(v)[:12] for k, v in r["sets"].items()}
            print(f"{info['file']} {fid} [{kind}] {r['kind']}: {sets if r['wars'] else ''}{extra}")
        return 0
    if args.list:
        for fid, info in found.items():
            if fid not in missing and analyze(game, fid)["kind"] == args.list:
                print(f"{info['file']} {fid}")
        return 0
    table: dict[str, list] = {}
    for fid in found:
        if fid not in missing:
            table.setdefault(analyze(game, fid)["kind"], []).append(fid)
    for name, ids in sorted(table.items(), key=lambda kv: -len(kv[1])):
        gates = sum("gate" in found[i] for i in ids)
        print(f"{name:18} {len(ids):4}  gates={gates:4}  e.g. {', '.join(ids[:3])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
