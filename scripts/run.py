"""Cross-platform entry point (Windows / macOS / Linux).

Loads settings from .env (see .env.example) and runs one pipeline step:

    python scripts/run.py demo     # offline: replay the saved LLM response and re-run all checks
    python scripts/run.py pilot    # call the LLM on the pilot paper (needs DASHSCOPE_API_KEY)
    python scripts/run.py core     # call the LLM on the core corpus (needs parsed full texts)

Extra arguments after the step name are passed to the underlying script,
e.g. `python scripts/run.py core --paper R3 --force`.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
PILOT = "s41524-020-00432-1"
DEMO_LABEL = "demo_replay"


def load_dotenv(path: Path) -> None:
    """Minimal .env reader; values already set in the environment win."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if value:
            os.environ.setdefault(key, value)


def run(script: str, *args: str, env: dict | None = None) -> None:
    cmd = [sys.executable, str(SCRIPTS / script), *args]
    print(">>", " ".join(cmd[1:]), flush=True)
    result = subprocess.run(cmd, cwd=ROOT, env={**os.environ, **(env or {})})
    if result.returncode != 0:
        sys.exit(result.returncode)


def require_api() -> None:
    missing = [k for k in ("DASHSCOPE_API_KEY", "LLM_BASE_URL") if not os.getenv(k)]
    if missing:
        sys.exit(f"Missing {', '.join(missing)}. Copy .env.example to .env and fill it in.")


def demo() -> None:
    """No API call: re-verify the saved V2 model response, then score it against the baseline."""
    src = ROOT / "data" / "extracted" / PILOT / "llm_v2"
    dst = ROOT / "data" / "extracted" / PILOT / DEMO_LABEL
    dst.mkdir(parents=True, exist_ok=True)
    for name in ("raw_model_response.json", "evidence_llm.json"):
        shutil.copy2(src / name, dst / name)
    run("replay_llm_response.py", env={"LLM_RUN_LABEL": DEMO_LABEL})
    run("compare_llm_to_baseline.py", "--candidate", str(dst / "evidence_llm.json"))
    print("\nDemo finished. Outputs are in", dst.relative_to(ROOT).as_posix(),
          "and data/evaluation/" + PILOT + "/")


def main() -> None:
    load_dotenv(ROOT / ".env")
    os.environ.setdefault("LLM_MODEL", "qwen3.7-plus")
    if len(sys.argv) < 2 or sys.argv[1] not in {"demo", "pilot", "core"}:
        sys.exit(__doc__)
    step, extra = sys.argv[1], sys.argv[2:]
    if step == "demo":
        demo()
    elif step == "pilot":
        require_api()
        prompt = ROOT / "prompts" / "material_extraction_system_v2.txt"
        run("llm_extract_pilot.py", *extra,
            env={"LLM_RUN_LABEL": "llm_v2", "LLM_SYSTEM_PROMPT": str(prompt)})
    elif step == "core":
        require_api()
        prompt = ROOT / "prompts" / "material_extraction_system_v2.txt"
        run("llm_extract_core_v1.py", *extra, env={"LLM_SYSTEM_PROMPT": str(prompt)})


if __name__ == "__main__":
    main()
