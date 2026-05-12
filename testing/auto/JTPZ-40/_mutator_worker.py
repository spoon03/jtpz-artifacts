"""
Mutator worker for JTPZ-40 (UI level).

Loop:
  - poll _automation_progress.json
  - for each test (status=PASSED, mutation_status=pending):
      * find primary assertion in test file
      * mutate -> run pytest -> must FAIL
      * revert -> run pytest -> must PASS
      * record result
  - exit when automator_status==done and no pending entries

Outputs append-only to:
  ui/DEBUG_REPORT.md ("## Mutation Validation" section)
  _mutator_run.log
"""
from __future__ import annotations
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:/Users/User/Projects/qa_assist_claude_code")
ISSUE = "JTPZ-40"
REPO = ROOT / "testing" / "auto" / ISSUE / "_repo_ui"
PROGRESS_FILE = REPO / "_automation_progress.json"
UI_DIR = ROOT / "testing" / "auto" / ISSUE / "ui"
LOG = UI_DIR / "_mutator_run.log"
DEBUG_REPORT = UI_DIR / "DEBUG_REPORT.md"
UI_DIR.mkdir(parents=True, exist_ok=True)

# Strategy: choose a "wrong value" mutation for the assertion line
MUTATIONS = [
    # (pattern_regex, mutated_replacement_regex, description)
    # to_have_text("...") -> wrong text
    (re.compile(r'to_have_text\(\s*(["\'])([^"\']*)\1'),
        lambda m: f'to_have_text({m.group(1)}MUTATION_WRONG_TEXT_XYZ{m.group(1)}'),
    # to_contain_text("...") -> wrong text
    (re.compile(r'to_contain_text\(\s*(["\'])([^"\']*)\1'),
        lambda m: f'to_contain_text({m.group(1)}MUTATION_WRONG_TEXT_XYZ{m.group(1)}'),
    # to_have_url("...") -> wrong url
    (re.compile(r'to_have_url\(\s*(["\'])([^"\']*)\1'),
        lambda m: f'to_have_url({m.group(1)}/MUTATION_WRONG_URL_XYZ{m.group(1)}'),
    # to_have_value("...") -> wrong value
    (re.compile(r'to_have_value\(\s*(["\'])([^"\']*)\1'),
        lambda m: f'to_have_value({m.group(1)}MUTATION_WRONG_VAL_XYZ{m.group(1)}'),
    # to_have_count(N) -> N+777
    (re.compile(r'to_have_count\(\s*(\d+)\s*\)'),
        lambda m: f'to_have_count({int(m.group(1))+777})'),
    # to_be_visible() -> not_to_be_visible()
    (re.compile(r'\.to_be_visible\s*\(\s*\)'),
        lambda m: '.not_to_be_visible()'),
    # not_to_be_visible() -> to_be_visible()
    (re.compile(r'\.not_to_be_visible\s*\(\s*\)'),
        lambda m: '.to_be_visible()'),
    # to_be_enabled() -> to_be_disabled()
    (re.compile(r'\.to_be_enabled\s*\(\s*\)'),
        lambda m: '.to_be_disabled()'),
    # to_be_disabled() -> to_be_enabled()
    (re.compile(r'\.to_be_disabled\s*\(\s*\)'),
        lambda m: '.to_be_enabled()'),
    # to_be_checked() -> not_to_be_checked()
    (re.compile(r'\.to_be_checked\s*\(\s*\)'),
        lambda m: '.not_to_be_checked()'),
    # to_have_attribute("name","val") -> wrong val
    (re.compile(r'to_have_attribute\(\s*(["\'])([^"\']*)\1\s*,\s*(["\'])([^"\']*)\3'),
        lambda m: f'to_have_attribute({m.group(1)}{m.group(2)}{m.group(1)}, {m.group(3)}MUTATION_WRONG_ATTR_XYZ{m.group(3)}'),
    # to_have_url(re.compile(r'...$')) -> wrong url pattern that never matches
    (re.compile(r"to_have_url\(\s*re\.compile\(\s*r?(['\"])[^'\"]*\1\s*\)"),
        lambda m: f"to_have_url(re.compile({m.group(1)}.*/MUTATION_NEVER_MATCHES_XYZ$/{m.group(1)})"),
    # to_have_text(<var or expr>) -> wrong literal
    (re.compile(r'to_have_text\(\s*([a-zA-Z_][\w\[\]\.\'\"() ]*)\s*\)'),
        lambda m: 'to_have_text("MUTATION_WRONG_TEXT_XYZ")'),
    # to_contain_text(<var or expr>) -> wrong literal
    (re.compile(r'to_contain_text\(\s*([a-zA-Z_][\w\[\]\.\'\"() ]*)\s*\)'),
        lambda m: 'to_contain_text("MUTATION_WRONG_TEXT_XYZ")'),
    # assert <expr> == <rhs>  -> assert <expr> == "MUTATION_WRONG_VAL_XYZ"
    (re.compile(r'^(\s*)assert\s+(.+?)\s*==\s*(.+?)\s*(#.*)?$'),
        lambda m: f'{m.group(1)}assert {m.group(2)} == "MUTATION_WRONG_VAL_XYZ_DO_NOT_LEAVE"  # mutated'),
    # assert <list_var> == []  (already covered above generically); explicit not strictly needed
    # assert not <expr>  -> assert <expr>  (invert)
    (re.compile(r'^(\s*)assert\s+not\s+(.+?)\s*(#.*)?$'),
        lambda m: f'{m.group(1)}assert {m.group(2)}  # mutated_invert'),
]


def log(msg: str) -> None:
    ts = datetime.utcnow().strftime("%H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_progress() -> dict:
    return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))


def save_progress(data: dict) -> None:
    data["updated_at"] = datetime.utcnow().isoformat() + "Z"
    tmp = PROGRESS_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(PROGRESS_FILE)


def find_test_function(file_path: Path, test_function: str) -> tuple[int, int] | None:
    """Return (start_line_index, end_line_index_exclusive) of the function body."""
    if not file_path.exists():
        return None
    lines = file_path.read_text(encoding="utf-8").splitlines()
    start = None
    func_indent = None
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)def\s+' + re.escape(test_function) + r'\s*\(', line)
        if m:
            start = i
            func_indent = len(m.group(1))
            break
    if start is None:
        return None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        s = lines[j]
        if s.strip() == "":
            continue
        cur_indent = len(s) - len(s.lstrip())
        if cur_indent <= func_indent and s.lstrip().startswith(("def ", "class ", "@")):
            end = j
            break
    return (start, end)


def choose_mutation(lines: list[str], body_range: tuple[int, int]) -> tuple[int, str, str, str] | None:
    """Find LAST expect() in the function body and produce mutated line.
    Returns (line_idx, original_line, mutated_line, mutation_desc) or None.
    """
    s, e = body_range
    candidates: list[tuple[int, str, str, str]] = []
    for idx in range(s, e):
        line = lines[idx]
        # Consider expect(...) AND assert ... statements
        stripped = line.strip()
        if (
            "expect(" not in line
            and "expect (" not in line
            and not stripped.startswith("assert ")
        ):
            continue
        for rx, repl in MUTATIONS:
            if rx.search(line):
                new_line = rx.sub(repl, line, count=1)
                if new_line != line:
                    candidates.append((idx, line, new_line, rx.pattern[:60]))
                    break
    if not candidates:
        return None
    # prefer the LAST candidate (final assertion)
    return candidates[-1]


def run_pytest(test_file: str, test_function: str) -> tuple[int, str]:
    """Run pytest for a single test. Returns (returncode, tail of output)."""
    cmd = [
        "python", "-m", "pytest",
        f"{test_file}::{test_function}" if "::" not in test_function else test_file,
        "-v", "--tb=short", "--no-header", "-p", "no:cacheprovider",
    ]
    # Use -k since some functions may not be addressable by node-id if file is module path
    cmd = [
        "python", "-m", "pytest",
        test_file,
        "-k", test_function,
        "-v", "--tb=short", "--no-header", "-p", "no:cacheprovider",
    ]
    try:
        proc = subprocess.run(
            cmd, cwd=str(REPO), capture_output=True, text=True, timeout=300,
        )
        out = (proc.stdout or "") + "\n" + (proc.stderr or "")
        return proc.returncode, out[-4000:]
    except subprocess.TimeoutExpired as ex:
        return 124, f"TIMEOUT: {ex}"
    except Exception as ex:
        return 99, f"RUNNER_ERR: {ex}"


def mutate_and_validate(tc_id: str, test_entry: dict) -> dict:
    """Return result dict with keys: caught(bool), original, mutated, fail_run, pass_run, error."""
    test_file = test_entry.get("test_file", "")
    test_function = test_entry.get("test_function", "")
    res: dict = {
        "tc_id": tc_id,
        "test_file": test_file,
        "test_function": test_function,
        "caught": False,
        "original": "",
        "mutated": "",
        "fail_run_status": None,
        "pass_run_status": None,
        "error": None,
    }
    if not test_file or not test_function:
        res["error"] = "missing test_file/test_function in progress entry"
        return res
    fpath = REPO / test_file
    if not fpath.exists():
        res["error"] = f"test file not found: {test_file}"
        return res

    original_text = fpath.read_text(encoding="utf-8")
    lines = original_text.splitlines(keepends=False)
    rng = find_test_function(fpath, test_function)
    if not rng:
        res["error"] = f"test function {test_function} not found in {test_file}"
        return res
    chosen = choose_mutation(lines, rng)
    if not chosen:
        res["error"] = "no mutable expect() assertion found in function body"
        return res

    idx, original_line, mutated_line, desc = chosen
    res["original"] = original_line.strip()
    res["mutated"] = mutated_line.strip()
    res["mutation_pattern"] = desc

    # Apply mutation
    new_lines = list(lines)
    new_lines[idx] = mutated_line
    # Preserve trailing newline if original ended with one
    suffix = "\n" if original_text.endswith("\n") else ""
    backup_text = original_text
    try:
        fpath.write_text("\n".join(new_lines) + suffix, encoding="utf-8")
        log(f"  mutated {tc_id} line {idx+1}: {original_line.strip()[:80]} -> {mutated_line.strip()[:80]}")
        rc, out = run_pytest(test_file, test_function)
        res["fail_run_status"] = "FAIL" if rc != 0 else "PASS"
        res["fail_run_tail"] = out[-1500:]
        if rc == 0:
            log(f"  MUTATION_NOT_CAUGHT for {tc_id} (test still passed after mutation)")
        else:
            log(f"  mutation FAIL (expected) for {tc_id}")
    finally:
        # Revert
        fpath.write_text(backup_text, encoding="utf-8")

    # Verify revert produces PASS
    rc2, out2 = run_pytest(test_file, test_function)
    res["pass_run_status"] = "PASS" if rc2 == 0 else "FAIL"
    res["pass_run_tail"] = out2[-1500:]
    if rc2 != 0:
        log(f"  WARNING: post-revert run FAILED for {tc_id} (unexpected)")

    res["caught"] = (res["fail_run_status"] == "FAIL") and (res["pass_run_status"] == "PASS")
    return res


def append_debug_report(results: list[dict]) -> None:
    if not results:
        return
    header_exists = False
    if DEBUG_REPORT.exists():
        existing = DEBUG_REPORT.read_text(encoding="utf-8")
        header_exists = "## Mutation Validation" in existing
    with open(DEBUG_REPORT, "a", encoding="utf-8") as f:
        if not header_exists:
            f.write("\n\n# Debug Report: JTPZ-40 — Mutation Section\n")
            f.write("\n## Mutation Validation\n\n")
            f.write("Дата: " + datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC") + "\n\n")
            f.write("| TC ID | Test Function | Original Assertion | Mutated To | Mutated Run | Post-Revert Run | Caught |\n")
            f.write("|-------|---------------|--------------------|-----------|--------------|------------------|--------|\n")
        for r in results:
            f.write(
                f"| {r['tc_id']} | `{r['test_function']}` | `{r['original'][:80]}` | `{r['mutated'][:80]}` | "
                f"{r['fail_run_status'] or '-'} | {r['pass_run_status'] or '-'} | "
                f"{'YES' if r['caught'] else ('NO (weakness)' if not r.get('error') else 'ERROR')} |\n"
            )
        f.write("\n")
        # Append details for any errors or weaknesses
        for r in results:
            if r.get("error") or not r["caught"]:
                f.write(f"### Detail: {r['tc_id']}\n\n")
                if r.get("error"):
                    f.write(f"- error: {r['error']}\n")
                f.write(f"- mutation_pattern: {r.get('mutation_pattern','-')}\n")
                f.write(f"- original: `{r['original']}`\n")
                f.write(f"- mutated: `{r['mutated']}`\n")
                if r.get("fail_run_tail"):
                    f.write("\n<details><summary>mutated run tail</summary>\n\n```\n")
                    f.write(r["fail_run_tail"])
                    f.write("\n```\n\n</details>\n")
                if r.get("pass_run_tail"):
                    f.write("\n<details><summary>post-revert run tail</summary>\n\n```\n")
                    f.write(r["pass_run_tail"])
                    f.write("\n```\n\n</details>\n")
                f.write("\n")


def main() -> int:
    log("mutator worker starting")
    summary = {"validated": 0, "failed": 0, "errors": 0, "weakness": []}
    processed: set[str] = set()
    poll_iv = 5.0
    max_iv = 30.0
    idle_iterations = 0
    all_results: list[dict] = []

    deadline = time.time() + 60 * 90  # 90 min hard cap
    while time.time() < deadline:
        try:
            progress = load_progress()
        except Exception as ex:
            log(f"  progress read error: {ex}")
            time.sleep(poll_iv)
            continue

        auto_status = progress.get("automator_status", "running")
        tests = progress.get("tests", {})

        pending = [
            (tc, t) for tc, t in tests.items()
            if t.get("status") == "PASSED"
            and t.get("mutation_status") == "pending"
            and tc not in processed
        ]

        if pending:
            poll_iv = 5.0
            idle_iterations = 0
            for tc_id, entry in pending:
                # Claim
                progress = load_progress()
                if tc_id in progress["tests"]:
                    progress["tests"][tc_id]["mutation_status"] = "in_progress"
                    save_progress(progress)
                log(f"processing mutation for {tc_id} ({entry.get('test_function')})")

                try:
                    res = mutate_and_validate(tc_id, entry)
                except Exception as ex:
                    res = {
                        "tc_id": tc_id, "test_file": entry.get("test_file", ""),
                        "test_function": entry.get("test_function", ""),
                        "caught": False, "original": "", "mutated": "",
                        "fail_run_status": None, "pass_run_status": None,
                        "error": f"exception: {ex}",
                    }
                all_results.append(res)
                processed.add(tc_id)

                # Update progress with result
                progress = load_progress()
                if tc_id in progress["tests"]:
                    if res.get("error") and "no mutable" in res.get("error", ""):
                        progress["tests"][tc_id]["mutation_status"] = "not_applicable"
                    elif res["caught"]:
                        progress["tests"][tc_id]["mutation_status"] = "validated"
                    else:
                        progress["tests"][tc_id]["mutation_status"] = "mutation_failed"
                    msum = progress.get("mutation_summary", {})
                    msum["validated"] = sum(1 for t in progress["tests"].values() if t.get("mutation_status") == "validated")
                    msum["failed"] = sum(1 for t in progress["tests"].values() if t.get("mutation_status") == "mutation_failed")
                    msum["total_to_validate"] = sum(1 for t in progress["tests"].values() if t.get("status") == "PASSED")
                    progress["mutation_summary"] = msum
                    save_progress(progress)

                # Track
                if res["caught"]:
                    summary["validated"] += 1
                elif res.get("error"):
                    summary["errors"] += 1
                else:
                    summary["failed"] += 1
                    summary["weakness"].append(tc_id)
        else:
            # No pending right now. If automator done and no pending, exit.
            if auto_status == "done":
                # Verify no test is still pending (race condition guard)
                still_pending = any(
                    t.get("status") == "PASSED" and t.get("mutation_status") == "pending"
                    for t in tests.values()
                )
                if not still_pending:
                    log("automator_status=done and no pending. exiting.")
                    break
            if auto_status == "error":
                log("automator_status=error. exiting.")
                break
            idle_iterations += 1
            poll_iv = min(poll_iv * 1.5, max_iv)
            log(f"  idle, automator={auto_status}, sleeping {poll_iv:.0f}s (idle_iter={idle_iterations})")
            time.sleep(poll_iv)

    # Final report append
    append_debug_report(all_results)
    log(f"DONE summary: validated={summary['validated']}, missed={summary['failed']}, errors={summary['errors']}")
    if summary["weakness"]:
        log(f"  weakness TCs (mutation not caught): {summary['weakness']}")
    # Final summary JSON for caller
    summary_path = UI_DIR / "_mutator_summary.json"
    summary_path.write_text(json.dumps({
        "status": "success" if summary["failed"] == 0 and summary["errors"] == 0 else ("partial" if summary["validated"] > 0 else "failed"),
        "mode": "mutator",
        "tests_mutated": summary["validated"] + summary["failed"],
        "mutations_caught": summary["validated"],
        "mutations_missed": summary["failed"],
        "weakness_tests": summary["weakness"],
        "errors_count": summary["errors"],
        "processed_tcs": sorted(processed),
    }, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
