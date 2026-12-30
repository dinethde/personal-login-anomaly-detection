# Long shell jobs
- Any shell job that can take over a minute runs through the watcher, with `run_in_background`:
  `python3 .claude/hooks/watch.py start NAME --minutes M --cores N -- 'command'`. Give an honest time and the cores it should use.
- It wakes the session when the job ends or looks wrong: stuck, too many cores, past twice the time, an error in the log, memory low.
- It only warns. On a warning: look, tell the user in one line, then decide. Watch it again with `watch.py attach NAME`.
- `--idle-ok` for jobs that mostly wait (a download, for example). `watch.py status` shows every job.
- Jobs print progress.
