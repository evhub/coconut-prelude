"""
Runs each test file by itself, a few at a time, so that whatever goes wrong in
one (a test that hangs, or a file that can't be imported) doesn't hide the rest:

    python .github/each_test_file.py [NAME...]

Everything that failed or hung is shown at the end, with its output. A test that
hangs is left out, once it has said where, and the rest of its file is run again.
"""

import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HANGS = 100  # seconds


def text_of(output):
    return output.decode("utf-8", "replace").replace("\r\n", "\n")


def run(path, skipped=()):
    """The output and the hung tests of a file, if anything is wrong with it."""
    command = [
        sys.executable, "-m", "pytest", path.as_posix(), "-v", "--tb=short", "-p", "no:cacheprovider",
        "-o", f"faulthandler_timeout={HANGS}", *(f"--deselect={name}" for name in skipped),
    ]
    try:
        # (runs that share a folder for pytest's temporary files can delete each other's)
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            done = subprocess.run(
                command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=900,
                env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTEST_DEBUG_TEMPROOT": folder},
            )
        code, output = done.returncode, text_of(done.stdout)
    except subprocess.TimeoutExpired as err:
        code, output = -1, text_of(err.stdout or b"")
    # (what faulthandler says is on the same line as the name of the test)
    started = re.findall(r"^(prelude/tests/\S+::.*?) *(?:Timeout \(.*|(PASSED|FAILED|SKIPPED|ERROR|XFAIL)?(?: +\[ *\d+%\])?)$", output, re.M)
    if "Timeout (" in output and started and not started[-1][1] and len(skipped) < 12:
        name = started[-1][0].strip()
        rest, hung = run(path, (*skipped, name))
        return output + "\n" + (rest or ""), [name, *hung]
    return (None if code in (0, 5) and not skipped else output), []


def timed(path):
    start = time.monotonic()
    result = run(path)
    print(f"{'ok    ' if result[0] is None else 'FAILED'} {path.name} ({time.monotonic() - start:.0f} s)", flush=True)
    return result


def main():
    names = sys.argv[1:]
    paths = [p for p in sorted(Path("prelude/tests").glob("test_*.py")) if not names or p.stem in names]
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(timed, paths))
    bad = [(path, output, hung) for path, (output, hung) in zip(paths, results) if output is not None]
    for path, output, _ in bad:
        print(f"\n::group::{path.name}\n{output}\n::endgroup::", flush=True)
    summary = [
        line
        for path, output, hung in bad
        for line in [f"{path.name}:"]
        + [f"    HUNG {name}" for name in hung]
        + [f"    {line.strip()}" for line in dict.fromkeys(re.findall(r"^(?:FAILED|ERROR) .*$", output, re.M))]
    ]
    print("\n".join(["", f"{len(paths) - len(bad)} of {len(paths)} files passed", *summary]))
    sys.exit(bool(bad))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
