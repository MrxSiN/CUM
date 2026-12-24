# Continuation prompt: retiring the Python host

Paste everything below into a new session opened on this repository, on branch
`claude/jolly-cray-ibpnxv`. Attach `cum-scratch-tools.tar.gz` if you have it.

---

Continue the XAX-only migration of CUM. Read `AGENTS.md`, `CLAUDE.md`, `docs/STATUS.md`, the
December 2026 entries of `docs/HISTORY.md`, `docs/PROTOCOL.md`, `docs/JOB_FILES.md` and
`docs/migration/PLAN.md` first. Work on branch `claude/jolly-cray-ibpnxv` and check its
latest commits before trusting this page.

## What I asked for

- Retire all Python and other foreign-language files. Only native XAX. Keep going until the
  Python host is fully retired.
- Push each piece to `claude/jolly-cray-ibpnxv` as it passes the checks. No other branch,
  no pull request, no force-push.
- You orchestrate and validate. Sonnet subagents do complex implementation, Haiku ones
  simple searches. Verify delegated work yourself. Keep token use low.
- A legacy file goes only after its replacement passes executed parity and nothing still
  runs it. Never weaken a check. Never edit BBC or XAX. No foreign-language helper may be
  added here; test drivers stay in scratch.
- No AI attribution in commits. Update the documentation in the same change.

## Where it stands

9 of 94 foreign-language files are retired; 85 remain (81 Python, 3 Java, 1 Kotlin). All
results are from Wine or Linux; nothing has run on a Windows device.

Independently checked and committed under `host/native/`: `bundle_verify`, `worker_map`,
`flow_run`, `tool_run`, `machine_run`, `case_runner`, `git_stage`, `git_audit`,
`git_capture`, `tree_pack`, `tree_extract`, `tree_inventory`, `tree_copy`, `fs_check`,
`private_dir`, `job_make`, `record_check`, `record_write`, `recipe_build`, `tree_guard`,
`vm_guest`. Field layouts and differences from Python are in each replay record under
`host/native/transactions/`.

Committed as drafts, not independently checked:

- `vm_seed`: rebuilds from its record; its author reports 81 checks. Never applied to a
  real Ubuntu image.
- `config/*.job`: eight converted recovery jobs, unfinished. Their author stopped
  mid-task and reported no results.

## Next steps

1. Close two gaps in `tool_run` that stop the draft project-recovery jobs. It does not
   create the missing parent folder of its output. It can check the format of a capsule
   only when the capsule's checksum is known in advance, which is impossible inside one
   job. Python did both. Make the checksum optional for that check, keep it enforced when
   given, and check and use the same single read.
2. Finish the recovery jobs. Prove each with the real planner: results match Python, each
   side reads the other's output, and tampering stops the job at the right step. Write a
   table of every Python recovery test and whether an equivalent check was really run.
3. Check `vm_seed`, then write `vm_run` (host side of the virtual machine; barely started,
   nothing in the repository) and `container_run` (Docker or Podman; must always remove
   the container, also after a timeout). `vm_run` must send canonical JSON and must also
   work with the existing Python guest agent.
4. Convert the remaining jobs: maintenance, sharing, annotated flow, dispatch, graph job,
   then the five large build jobs. Decide how these fit the one-service-per-step model:
   9 map_tree, 26 machine_tree, 29 dispatch, 36 paired_metrics. Native inventories stop at
   16,384 entries; Python allowed 100,000.
5. Move the remaining Python tests to `tests/cases/*.cases`, then delete the host modules
   in groups, updating the inventory, the counts and the documentation.
6. Replace the test tools `normalize.py` and `symbolic.py` and the provider `xax_query.py`.

## Questions for the owner, still open

1. May the Python recovery code be deleted after passing under Wine, or only after a
   Windows run? Keep it until this is answered.
2. Can the owner supply a Windows `bbc.exe`? `build.py` and its test stay until then.
3. What should happen to `StandardCms.java`?

## Not proven anywhere yet

Real permissions of the owner-only folder, files staying locked during capture, links and
junctions on Windows, the owner's real capsules, the prepared Ubuntu image, the process
limit inside the virtual machine, and disk-full failures.

## Rebuilding the workspace

- Clone `MrxSiN/xax`, `MrxSiN/xax-mcp` and `MrxSiN/BBC` read-only. Last used commits:
  `e1920f9`, `d308e79`, `8fdf3bb`. The compiler is
  `compiler/bootstrap/seed/xaxc-linux-x86_64` in XAX.
- To rebuild a unit: `xaxc edit <base> <batch> <out>`, `xaxc verify`, then `xaxc build`.
  If the replay record lists a `resolve` step, run it before the build. Compare with the
  committed store and the recorded executable checksum.
- Install Wine from the Ubuntu packages and set `LC_ALL=C.UTF-8` for non-ASCII names.
  OpenSSL and Git for Windows are also needed.
- The archive holds the subagent brief (`HOST.md`), my checking drivers (`*/my.py`,
  `*/my2.py`, `jb/e2e2.py`), agents' drivers and abbreviated sources, `chk.sh`, `h.py`
  (adds a history entry) and `retire.py` (removes files and updates the counts). Paths
  inside them point to the old scratch folder and need changing. None of it belongs in
  the repository.
- Earlier subagents cannot be resumed from a new session; start new ones with the brief.
