#!/usr/bin/env python3
"""Health watcher for long shell jobs. It only warns: it never stops or changes a job.
  watch.py start NAME --minutes 7 [--cores 1] [--idle-ok] -- 'command'   run a job and watch it
  watch.py attach NAME     watch it again after a warning
  watch.py status          one line for every job
  watch.py --hook          PostToolUse hook: reminds me when a background job has no watcher
Run start and attach with run_in_background. They end when the job ends OR when something looks wrong, which wakes the session.
The job itself runs on its own and carries on after a warning. Each warning is given once; "late" again at 4, 8 ... times.
Exit codes: the job's own code when it ended, 99 for a warning."""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path
JOBS = Path(__file__).resolve().parents[1] / "state/jobs"
TICK = os.sysconf("SC_CLK_TCK")
STUCK, WARN = 0.02, 99  # below 2% of one core counts as doing nothing
ERRORS = re.compile(r"^(Traceback \(most recent|\w*Error\b|Killed|Segmentation fault|.*\bFAILED\b)", re.M)

def session(pid):
    """Every live process of the job: total processor seconds, and how many there are. A process belongs to the job if it is in the
    job's session or was started by a process that belongs (Jupyter gives its kernels a session of their own)."""
    seen = {}
    for stat in Path("/proc").glob("[0-9]*/stat"):
        try: seen[int(stat.parent.name)] = stat.read_text().rpartition(")")[2].split()
        except OSError: continue  # it ended while I was looking
    mine = {p for p, f in seen.items() if int(f[3]) == pid}
    while more := {p for p, f in seen.items() if int(f[1]) in mine} - mine: mine |= more
    live = [seen[p] for p in mine if seen[p][0] != "Z"]
    return sum(sum(map(int, f[11:15])) for f in live) / TICK, len(live)

def free_memory():
    m = dict(l.split(":") for l in Path("/proc/meminfo").read_text().splitlines())
    return int(m["MemAvailable"].split()[0]) / int(m["MemTotal"].split()[0])

def problems(job, samples, log):
    """What looks wrong now: {kind: sentence}. `samples` is [(time, processor seconds)] over the last window."""
    found, age = {}, time.time() - job["started"]
    (t0, c0), (t1, c1) = samples[0], samples[-1]
    if t1 - t0 >= job["window"]:
        used = max(0, c1 - c0) / (t1 - t0)  # can dip when a child ends
        if used < STUCK and not job["idle_ok"]: found["stuck"] = f"almost no processor use for {t1 - t0:.0f} s: it may be stuck"
        if used > 2 * job["cores"]: found["cores"] = f"uses {used:.1f} cores, planned {job['cores']:g}: threads may be in each other's way"
    times, step = age / 60 / job["minutes"], 2
    while times > step:
        found = {k: v for k, v in found.items() if not k.startswith("late")}
        found[f"late{step}"] = f"running for {age / 60:.1f} min, planned {job['minutes']:g}"; step *= 2
    hit = ERRORS.search(log)
    if hit: found["error"] = f"the log shows: {hit.group(0)[:100]}"
    if free_memory() < 0.1: found["memory"] = f"only {free_memory():.0%} of the memory is free"
    return found

def paths(name): return [JOBS / f"{name}{end}" for end in (".json", ".log", ".exit")]
def tail(log, n=12): return "\n".join(l[:200] for l in log.splitlines()[-n:])

def start(o):
    if not re.fullmatch(r"[\w.-]+", o.name): sys.exit("NAME: letters, digits, dot, dash and underscore only")
    JOBS.mkdir(parents=True, exist_ok=True)
    state, log, code = paths(o.name)
    if state.exists() and session(json.loads(state.read_text())["pid"])[1]: sys.exit(f"{o.name} is still running: use attach, or another name")
    code.unlink(missing_ok=True)
    with open(log, "w") as out:
        p = subprocess.Popen(["bash", "-c", 'bash -c "$1"; echo $? > "$2"', "job", " ".join(o.command), str(code)],
                             stdin=subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True)
    state.write_text(json.dumps({"pid": p.pid, "started": time.time(), "minutes": o.minutes, "cores": o.cores, "idle_ok": o.idle_ok,
                                 "window": o.window, "told": [], "command": " ".join(o.command)}))
    print(f"{o.name}: started, planned {o.minutes:g} min on {o.cores:g} core(s). Log: {log}", flush=True)

def watch(name):
    state, log, code = paths(name)
    if not state.exists(): sys.exit(f"No job called {name}")
    job, samples = json.loads(state.read_text()), []
    while True:
        cpu, alive = session(job["pid"])
        text = log.read_text(errors="replace")
        if code.exists() or not alive:
            time.sleep(0.2)
            result = code.read_text().strip() if code.exists() else ""
            print(f"{name}: " + (f"finished with exit code {result}" if result else "ended without an exit code: it was probably killed"))
            if samples and samples[-1][0] - job["started"] > 10:  # too short to say otherwise
                took = samples[-1][0] - job["started"]; used = samples[-1][1] / took
                print(f"about {took / 60:.1f} min, {used:.1f} core(s) on average" + (f": MORE THAN PLANNED ({job['cores']:g})" if used > 2 * job["cores"] else ""))
            print(tail(text)); sys.exit(int(result or 1))
        now = time.time()
        samples.append((now, cpu))
        while len(samples) > 1 and now - samples[1][0] >= job["window"]: samples.pop(0)  # always keep one full window
        new = {k: v for k, v in problems(job, samples, text).items() if k not in job["told"]}
        if new:
            job["told"] += new; state.write_text(json.dumps(job))
            print(f"WARNING {name}: " + "; ".join(new.values()))
            print(f"The job is still running (session {job['pid']}). Look at it, tell the user in one line, then: watch.py attach {name}\n{tail(text)}")
            sys.exit(WARN)
        time.sleep(min(5, job["window"] / 10))

def status():
    jobs = sorted(JOBS.glob("*.json"), key=lambda p: p.stat().st_mtime) if JOBS.exists() else []
    if not jobs: print("no jobs"); return
    first = {p: session(json.loads(p.read_text())["pid"]) for p in jobs}
    if any(alive for _, alive in first.values()): time.sleep(2)
    for p in jobs:
        job, code = json.loads(p.read_text()), p.with_suffix(".exit")
        if not first[p][1] or code.exists():
            print(f"{p.stem}: ended, exit code {code.read_text().strip() if code.exists() else 'none'}"); continue
        used = max(0, session(job["pid"])[0] - first[p][0]) / 2
        print(f"{p.stem}: running {(time.time() - job['started']) / 60:.1f} of {job['minutes']:g} min, {used:.1f} of {job['cores']:g} core(s), "
              f"last output {time.time() - p.with_suffix('.log').stat().st_mtime:.0f} s ago, warnings: {', '.join(job['told']) or 'none'}")

def hook():
    d = json.load(sys.stdin); i = d.get("tool_input", {}); command = i.get("command", "")
    alone = i.get("run_in_background") or re.search(r"\b(nohup|setsid)\b|(?<![&>|])&\s*(\n|$)", command)
    if d.get("tool_name") == "Bash" and alone and "watch.py" not in command:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext":
              "This background job has no health watcher. If it can take over a minute, start such jobs with: "
              "python3 .claude/hooks/watch.py start NAME --minutes M --cores N -- 'command' (see .claude/rules/jobs.md)."}}))

def main():
    if sys.argv[1:] == ["--hook"]: return hook()
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="do", required=True)
    b = s.add_parser("start"); b.add_argument("name"); b.add_argument("--minutes", type=float, required=True)
    b.add_argument("--cores", type=float, default=1); b.add_argument("--idle-ok", action="store_true")
    b.add_argument("--window", type=float, default=60, help="seconds of processor use to judge"); b.add_argument("command", nargs="+")
    s.add_parser("attach").add_argument("name"); s.add_parser("status")
    o = a.parse_args()
    if o.do == "status": return status()
    if o.do == "start": start(o)
    watch(o.name)
if __name__ == "__main__": main()
