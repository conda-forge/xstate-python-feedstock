from __future__ import annotations

import os
import subprocess
import sys
import textwrap

from pathlib import Path
from tempfile import TemporaryDirectory

COV_FAIL_UNDER = os.environ["COV_FAIL_UNDER"]
XSTATE_JS_VERSION = os.environ["XSTATE_JS_VERSION"]

TEST_DIR = Path(__file__).parent
REF_JS = TEST_DIR / "tests/reference.cjs"

def main() -> int:
    with TemporaryDirectory() as td:
        ref_prefix = Path(td) / ".xstate-js-ref"
        env = {
            **os.environ,
            "XSTATE_JS": f"""{ref_prefix / "node_modules/xstate"}""",
            "XSTATE_TEST_TEMPORAL": "1"
        }

        return (
            do(
                ["npm", "install", "--prefix", ref_prefix, "--ignore-scripts", f"xstate@{XSTATE_JS_VERSION}"]
            )
            or do(
                ["coverage", "run", "--source=xstate", "--branch", "-m", "pytest", "-vv", "--tb=long"],
                env=env
            )
            or do(
                ["coverage", "report", "--show-missing", "--skip-covered", f"--fail-under={COV_FAIL_UNDER}"]
            )
        )


def do(args: list[str | Path], *, env:dict[str, str] | None=None) -> int:
    str_args = [*map(str, args)]
    print(">>>", *str_args, flush=True)
    return subprocess.call(str_args, env=env)


if __name__ == "__main__":
    sys.exit(main())
