import json, os, time
from pathlib import Path
import data

game = content = None
last = time.monotonic()

def init(save_dir):
    global game, content
    os.environ["CAFE_SAVE_DIR"] = save_dir
    from cafe_sim import engine
    from cafe_sim.content import load_content
    if game is None:
        content = load_content(Path(data.__file__).parent)
        game = engine.menu_game(content)
    return (Path(data.__file__).parent / "locales" / "tr.json").read_text("utf-8")

def call(cmd, args):
    """One command (or a tick, if cmd is empty). Returns the state as JSON."""
    global game, last
    from dataclasses import asdict
    from cafe_sim import engine
    from cafe_sim.commands import run_command, Refusal, BadRequest
    from cafe_sim.snapshot import build_snapshot
    error = None
    now = time.monotonic()
    if cmd:
        try:
            game = run_command(game, cmd, json.loads(args))
        except Refusal as r:
            error = asdict(r.text)
        except BadRequest as b:
            error = {"key": str(b), "args": {}}
    elif not game.paused and not game.story:
        engine.advance(game, min(now - last, 0.5))
    if not cmd:
        last = now
    return json.dumps({"s": build_snapshot(game), "e": error}, ensure_ascii=False)

def save():
    from cafe_sim import saves
    if game is not None:
        saves.save(game)
