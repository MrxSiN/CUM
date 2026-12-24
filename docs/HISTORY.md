# Validation history

Dated results, moved word for word from [STATUS.md](STATUS.md). Each entry keeps
its original scope. Later fixes do not rewrite earlier results, including failures.
For the current summary, read [status](STATUS.md).

## Increments, newest first

### 2026-12-24: Draft recovery jobs and image seed saved, not accepted

Work stopped here for a session handover. Eight recovery jobs in `config/*.job` are
unfinished conversions; no result is claimed for them. The two project-recovery sealing
jobs cannot finish yet because of two gaps in `tool_run`, and stop instead of passing.
`vm_seed`, which prepares the image for the native guest agent, rebuilt from its record
byte for byte; its author reports 81 checks under Wine 9.0, not repeated independently. The
next steps are in the [continuation prompt](migration/CONTINUATION.md).

### 2026-12-24: Native tree policy and recipe services added

`tree_guard` checks every path of an inventory, records discovery decisions, selects the
public files and appends text to a file in each folder. `recipe_build` assembles a file
from a worker's recipe. Both rebuilt from their records byte for byte. An independent
driver compared them with the Python functions, using the real native workers, on 90
random cases under Wine 9.0: guard, discovery, selection, folder text and recipes all
agreed. Only 6 of the 90 random recipes were accepted ones, so accepted recipes rest mainly
on the author's own tests. `tree_guard` reads a pinned inventory and does not look at the
live folder in its first three modes; a job must verify the inventory before and after.
NOT RUN: any Windows device.

### 2026-12-24: Native Git capture; Git audit reads discovery reports

`git_capture` exports chosen paths of one exact commit with its inventory and provenance.
`git_stage` and `git_audit` no longer need the inventory checksum in advance, and
`git_audit` can take the private entries from a report made earlier in the same job. All
three rebuilt from their records byte for byte. An independent check found that the first
build followed local line-ending settings; that was fixed before this commit. Afterwards
97 captures and 75 stage or audit repositories gave no wrong result under Wine 9.0 with Git
2.47.1, and all 30 planted leaks were caught. Unlike the Python code, capture ignores
machine and local line-ending settings and refuses a non-empty `.git/info/attributes`.
Known limit: files using `export-subst` with `%d`, `%D` or `%(describe)` still depend on
the repository's branches and tags, and a repository below the top level can read the
working `.mailmap`. NOT RUN: any Windows device, linked report files.

### 2026-12-24: Native Linux guest agent for isolated virtual machines

`vm_guest` runs one isolated job inside the virtual machine and speaks the same protocol
as the Python agent. Rebuilt from its record byte for byte. The shipped build was booted in
QEMU software emulation (Linux 6.8, small test image) and driven by the existing Python
host. Ten hostile jobs gave the expected result: no writes to inputs or system folders, no
access to the disk, control port or serial number, no network, no added privileges, and
links, pipes, folders and missing files refused as outputs. An eleventh job that kept
starting processes returned normally, but the process limit itself was not measured. A
set-user-ID program was not actually executed; only the no-new-privileges flag was seen.
NOT RUN: the prepared Ubuntu image, hardware acceleration, a Windows host. The native host
side and image preparation are not written yet, so the Python files stay.

### 2026-12-24: File-tree services no longer need checksums in advance

The inventory checksum is now optional when verifying a tree and when packing, so one job
can create an inventory and use it. When given, it is enforced as before. Without it, the
inventory's own exclusion list is trusted: anyone able to change that file could hide
files, so give the checksum whenever it is known. Bundles can also take whole trees from a
pinned inventory. All three units rebuilt byte for byte. Under Wine 9.0, three synthetic
trees went through inventory, pack, encrypt, decrypt, extract and compare in one job with
no Python service. 224 file-tree checks and 12 archive seeds were rerun with no wrong
result. Tree bundles were tested by the author only. NOT RUN: any Windows device.

### 2026-12-24: Native record services added

`record_write` composes, appends and collects records with the same bytes as the Python
code; `record_check` checks review records, digests, measured limits and byte answers.
Rebuilt from their records byte for byte. An independent driver compared them directly
with the Python functions in 841 checks over 120 random records under Wine 9.0 and found no
wrong result. They are stricter in places: numbers compare as exact decimals, and `[1]` no
longer equals `[true]`. Measured limits and collection were tested by the author only.
NOT RUN: any Windows device.

### 2026-12-24: Native job builder; first recovery round trip without Python

`job_make` turns a readable job file into requests for the native services; the format is
in [job files](JOB_FILES.md). Rebuilt from its record byte for byte. Its author matched 600
random jobs against a separate encoder. In an independent check under Wine 9.0, one job
file built a plan that `flow_run` completed: pack, encrypt, decrypt, extract and compare.
Three synthetic trees of 12 files came back with identical bytes. The inventory had to be
made by a separate first job, because packing asks for its checksum in advance. NOT RUN:
any Windows device, signatures inside the flow, the owner's real capsules. The example
jobs in `config/` still use the Python format.

### 2026-12-24: Native file-tree services added

`tree_inventory` writes, verifies and compares inventories; `tree_copy` captures, copies,
publishes, replaces and bundles files; `fs_check` tests filesystem preconditions;
`private_dir` creates an owner-only folder. Rebuilt from their records byte for byte. An
independent driver found no wrong result in 667 checks over 24 random trees under Wine
9.0; inventories were byte-identical to the Python ones. Limits: 16,384 entries and a
2 MiB inventory. Bundles need every file listed. NOT RUN: any Windows device, the actual
permissions of the owner-only folder, sharing denial against a Windows writer, file links
and junctions. The Python modules stay until the workflows move to these services.

### 2026-12-24: Native archive services added; old capsule format unchanged

`tree_pack` and `tree_extract` read and write the same archive format as the Python code.
Rebuilt from their records byte for byte. In an independent driver under Wine 9.0, 92
random trees packed to exactly the bytes Python writes, and each side read the other's
archives. The restored trees were compared in 48 of them: names, types, bytes and the
read-only flag matched. All 273 damaged archives were refused with nothing left behind,
67 of which the Python code still accepts. NOT RUN: any Windows device, the owner's real
capsules and archives holding read-only directories. `archive.py` stays: it is recovery code.

### 2026-12-24: Native Git staging and privacy audit added

`git_stage` puts exactly the inventoried bytes in the index; `git_audit` checks the
commit against the inventory and every object reachable from any ref against the private
digests. Neither commits, pushes or moves a ref. Rebuilt from their records byte for byte.
An independent driver was right in 90 synthetic repositories under Wine 9.0 with Git
2.47.1 for Windows. Private content was caught in all 33 repositories that hid it in HEAD,
old commits, other branches, tags or a bare ref, and hostile Git settings ran nothing. The
audit finds exact known files only, not fragments. NOT RUN: any Windows device. The
capture service has no native version yet, and `git_transport.py` stays with the engine.

### 2026-12-24: PowerShell verifier retired; test runner handles arguments and files

`case_runner` now passes program arguments and works in a file sandbox. Rebuilt from its
record byte for byte; all 64 case files pass under Wine 9.0 (9,588 cases, 0 failures).
`bundle_verify.cases` holds 78 permanent cases, including every one from the old Python
test, so `host/verify_bundle.ps1` and `test_offline_bootstrap.py` are deleted. 85 legacy
files remain. The PowerShell script was never run side by side, because PowerShell is not
available here. Links, Unicode names and data streams are not in the permanent cases.

### 2026-12-24: Native kernel driver added

`machine_run` feeds a file to a hash-checked byte kernel one event at a time, follows
handoffs, and can resume from an authenticated journal. Rebuilt from its record byte for
byte. 161 runs of an independent driver under Wine 9.0 agreed with the Python effect code:
Brainfuck, Java and Kotlin kernels, killed and resumed runs, and tampered state. A wrong
checksum on a helper kernel is refused when that kernel is used, as before. Registers are
signed 64-bit; overflow is refused. NOT RUN: any Windows device and register overflow.
`machine.py` stays while the Python workflow engine uses it.

### 2026-12-24: Native pinned-tool runner added; encryption works in both directions

`tool_run` starts one hash-checked external tool with a clean environment and publishes its
output only after every check passed. It contains no cryptography; OpenSSL does that.
Rebuilt from its record byte for byte. With synthetic keys under Wine 9.0 (OpenSSL 3.5.10
for Windows), capsules and Ed25519 signatures made by the Python code were accepted by the
native path and the reverse, four sizes up to 300,001 bytes. Fourteen tampered capsules, an
unauthenticated one, a wrong recipient and wrong signing keys were all refused with
nothing published. NOT RUN: any Windows device, real recovery capsules, post-quantum
recipients. `crypto.py` stays because the Python recovery path still uses it.

### 2026-12-24: Native workflow runner added

`flow_run` asks a hash-checked planner for the plan, checks every step's program and
request before the first side effect, then runs one native service per step and keeps a
receipt journal. Rebuilt from its record byte for byte. An independent driver found no
wrong result in 90 random plans under Wine 9.0, using real units (`echo` as planner,
`worker_map` as service, `gates` as predicate): order, stop point, refusals and journal.
Its author's own 806 checks and 480 damaged requests also passed. NOT RUN: any Windows
device, and full prepare or recovery plans, whose other services are not native yet.
`vm.py` stays until those services exist.

### 2026-12-24: Native resumable file mapper added

`worker_map` runs a file through a hash-checked byte worker, one record per process, with
progress that is authenticated by a key and can be resumed. Rebuilt from its record byte
for byte. An independent driver found no wrong result in 190 runs under Wine 9.0: normal
runs, 23 of them killed part-way and resumed, and tampered progress, key, source and
partial output. NOT RUN: any Windows device, file-link refusal, writer denial and handle
inheritance limits. Old Python progress files cannot be resumed by it. `worker.py` stays
until the native workflow runner uses this unit.

### 2026-12-24: Native offline kit verifier added

`bundle_verify` checks a recovery kit against an independently pinned inventory without
PowerShell or Python. Rebuilt from its record byte for byte. Under Wine 9.0 it gave the
right verdict in 500 runs over 250 random trees, half of them tampered with, and in the
497 cases of its author's driver. NOT RUN: any Windows device, junctions, alternate data
streams (Wine cannot list them) and a comparison with the PowerShell original.
`host/verify_bundle.ps1` stays until these cases are stored as permanent data cases.

### 2026-12-24: Unused host services removed

Services 20, 21, 33 and 34 (wall samples, numeric interval, cache store and retrieve)
are not selected by any recorded workflow plan or job example, so they were deleted
instead of being rebuilt. This retires `cache.py` and `test_cache.py`. 87 legacy files remain.

### 2026-12-24: Multi-cell shared-state chain fixed

The controller now passes the lifecycle value its finish step expects, so the chain
completes instead of refusing. Of 517 controller records compared before and after,
only the 8 accepted finish steps changed. Thirteen programs with three selectors matched
their originals in 195 interpreted runs under Wine. This closes the open defect in the
entry below. The new record is `host/native/transactions/bf-share-tape-finish-replay.json`.

### 2026-12-24: All CUM-owned Brainfuck retired; native test runner added

The last 24 machine kernels were rewritten in XAX. All 59 replacements were compared with
the Brainfuck originals: no complete record gave a different result. The 59 Brainfuck
files and 5 Python test files were then deleted. New native tools: a case runner (H11)
and a Brainfuck reference interpreter (T1). All 63 case files passed (9,454 cases, 0 failures),
and 61 of 62 batch records rebuilt the committed store and recorded executable exactly; the other
is superseded by a correction.

These are Wine 9.0 runs on Linux with the XAX ledger 0059 compiler, not Windows device runs.
Not run: a Windows device, the per-case timeout, and recovery, signing or full prepare
with the native units. Two defects in the native rewrites were found and fixed
(`fixed_machine`, `kotlin_int_module`). One defect inherited from the originals stays open: the
multi-cell shared-state chain always refuses at the end. 89 foreign-language files
remain, so language compliance stays closed. Three Python test modules fail on Linux
as they did before this change. See
[evidence](../evidence/native-core-parity-2026-12-24.json).

### 2026-11-16: Every non-kernel BF program rewritten in XAX (compiled, not tested)

All 33 BF programs under `src/` outside `src/machines/`, and both BF workers under
`tests/workers/`, now have native XAX replacements under `host/native/` (35 units).
Native edit, verify and build passed for each; each has a replay record in
`host/native/transactions/`. Behaviour was taken from the documented contracts
and from the BBC O1 builds of the legacy programs (exhaustive class tables for the
small policies). Where the BF read end of input as a zero byte, the XAX versions
fail closed; complete records behave the same. Parity tests are NOT RUN. The 24
machine kernels and the 94 foreign-language files remain. No legacy file retired.

### 2026-11-16: First native XAX rewrites (compiled, not tested)

Ten BF programs were rewritten: `src/hex_codec.bf`, `src/windows_args.bf` and eight
fixed workflow planners (`clean_recovery`, `scoped_clean_recovery`, `identity_flow`,
`pq_identity_flow`, `project_recovery`, `presentation_flow`, `annotated_flow`,
`graphs/flow`). Planner outputs were read from the BBC O1 builds of the legacy BF.
All were rewritten as native XAX
programs through `xaxc edit` batches on `host/native/worker_response.xax`, with no
Python. Native edit, verify and build passed for all ten (Windows seed `ae43e32f`).
Their vectors are NOT RUN: tests wait until the whole XAX draft is complete. The
quoter drops the BF two-byte backslash-counter limit. No legacy file is retired.
See `host/native/transactions/hex-codec-replay.json` and `windows-args-replay.json`.

### 2026-11-16: Whole-project draft for the revised master prompt

Drafted, not executed. The [whole-project draft](migration/PLAN.md) maps each of
all 153 CUM-owned non-XAX files to an XAX replacement with a parity check,
reports gaps against the owner's revised master prompt and orders the next
increments. The owner directed that the prompt overrides the former BF-first
rule; `AGENTS.md` now requires canonical XAX for all CUM-owned executables, so
the 59 CUM-owned BF programs join the migration debt (153 files).
No test was rerun, no file retired, release acceptance remains false.

### 2026-11-01: Native arguments

The [native argument increment](NATIVE_ARGUMENTS.md) passed 32 BF vectors,
19 independent wide-CRT roundtrips, all 93 NRQ1 regressions, seven NRQ2 rejection
cases, the exact command boundary and NRQ2 supervisor cancellation. BF-produced
arguments now invoke the pinned XAX verifier and OpenSSL through the native runner.
The XAX verifier failed at 2 GiB; a separate 4 GiB capacity probe passed and reported
about 3.56 GB peak process memory. The original budget remains failed, and no
application/compiler performance acceptance follows. The native workflow VM and
whole-file migrations remain incomplete; all 94 tracked files are retained.
Publication fields in dated evidence describe the execution checkpoint, not
subsequent Git pushes. Release acceptance remains false. See
[evidence](../evidence/native-arguments-2026-11-01.json).

### 2026-11-01: Native trusted byte-worker runner

The new [native trusted byte-worker runner](NATIVE_PROCESS_RUNNER.md) passes 93
scoped cases and a separate supervisor-only cancellation drill. A verified native
transaction adds sampled CPU enforcement after an executed job-limit failure;
the current executable rebuilds byte-identically. Binary stdout/stderr, file
preservation and measured resource fields passed scoped checks. The memory-denial
probe traps; a larger-budget control succeeds, so graceful failure remains
unaccepted. This is a trusted no-argument service, not a sandbox, full process.py
port or workflow VM. No tracked migration is retired and no production gate is
promoted. See [evidence](../evidence/native-process-runner-2026-11-01.json).

### 2026-11-01: BF/XAX-only migration and native byte host

The owner now requires a [BF/XAX-only implementation](LANGUAGE_MIGRATION.md),
including the generic host and tests. The Python exception is revoked. Ninety-four
tracked foreign-language files remain migration debt; language compliance and
production acceptance are closed. The BF hex codec compiled at O1 and passed all
24 native data vectors; O0 declined with backend exit 5. Two canonical XAX byte
transport components now pass 43 direct cases, 20 BF codec compositions and one
historical transform composition; both rebuild byte-identically. The multi-cell
share controller compiled and passed 24 protocol vectors, with complete helper
semantics still unverified. No tracked foreign file is retired. One ignored
one-time authoring generator was retired after its BF output passed those checks.
The native host/VM/CLI migration is incomplete. See
[native scope](NATIVE_BYTE_HOST.md) and [evidence](../evidence/native-byte-host-2026-11-01.json).

### 2026-11-01: Private corresponding-source draft

The owner-selected [private corresponding-source draft](SOURCE_DELIVERY.md) is
assembled: 97 preferred files, nine protected-library candidates, retained
compiler/build inputs and verified DexKit source. Its 50 delivery members and
owner/System ACL passed checks. Whole-APK rebuild, notice completeness, relinking,
licensing and publication remain unaccepted. No source was published or target
modified. See [source-delivery evidence](../evidence/source-delivery-2026-11-01.json).

### 2026-11-01: PQ interoperability and project identity

The latest [PQ interoperability/project foundation](PQ_INTEROPERABILITY.md)
passed independent OpenSSL 3.6.5 / Bouncy Castle 1.86 full CMS exchange, new
project-specific ML-KEM identity creation and exact retained 97-file recovery
from a local ciphertext-only Git clone. Thirty-five distinct test methods and
80 native O0/O1 vectors passed. This closes the earlier interoperability blocker
for the tested suite. Offline-kit deployment and independent key backup remain
unestablished; ordinary prepare still admits only the classical scheme.
AI resistance, protected APK and production release acceptance remain unaccepted.

### 2026-11-01: Prepare/PQ integration

The [prepare/PQ integration increment](PREPARE_INTEGRATION.md) wires project
scoping into both prepare modes, signed manifests and a separate scoped decoder.
Twenty-three focused checks, the PQ test and 76 native vectors passed. The
experimental ML-KEM-1024 CMS backend restored the retained 97-file snapshot
exactly; independent full CMS interoperability was BLOCKED at that checkpoint.
The later independent exchange above supersedes that specific blocker. No complete
amended prepare, resistant candidate or protected APK is accepted. See
[dated evidence](../evidence/prepare-integration-2026-11-01.json).

### 2026-11-01: Joint protected JNI on device

The connected Pixel 8 Pro (SDK 37, arm64-v8a) passed 196 joint JNI comparisons
with all nine retained protected libraries. This closes the joint library check,
not APK acceptance. WHPX initialization is unavailable; the earlier isolated
source-build timeout remains unresolved. See the
[joint record](../evidence/joint-protected-jni-2026-11-01.json).

### 2026-10-31: Project-scoped recovery

The updated master/handoff selects [project-scoped recovery](PROJECT_RECOVERY.md)
as the next Stage 1 increment. Two BF planners compiled at O0/O1, 80 native
vectors and 23 new/affected test methods passed. A ciphertext-only local clone
restored the real 97-file captured scope exactly inside the pinned VM; native
verification of the restored XAX store passed. Both source scopes are preserved.
The ML-KEM primitive works, but both installed OpenSSL 3.5.9 CMS recipient probes
rejected; PQ mode is BLOCKED. Prepare integration source is now wired and scoped-tested; a complete accepted
transaction and independent key backup remain unfinished. See [dated evidence](../evidence/project-recovery-2026-10-31.json).
The target/reference roots moved to Experiment/Encrypted
and Experiment/Original. Historical Dummy evidence and the failures below remain.

### 2026-10-31: Resistance/readiness follow-up

**Latest resistance/readiness result: FAIL for the tested shared-state variants.**
An independent source-only polynomial attack recovered both public fixture
variants; each standalone reconstruction matched 65,809 reference cases. The
strengthened mandatory BF normalization checker rejects them and blocks unknown
analysis. All nine current Dummy BF components use unsupported pointer motion.
See the [follow-up](READINESS_AUDIT.md); production acceptance remains false.
Thirty unique test methods completed across focused, affected and isolated runs.
The VM verified behavior/boundary and rejection of the weak fixture; the final
inconclusive-result branch was tested locally. See
[dated evidence](../evidence/readiness-2026-10-31.json) for exact snapshots and
the retained initial invocation/fixture errors.

### 2026-10-31: Online reconstruction pilot

**Online reconstruction pilot: PARTIAL.** The owner's reported Sol 6 High
answers recovered the small arithmetic fixture from both protected and baseline
source. After restoring the pasted Python formatting, all four functions passed
65,809 frozen cases each in isolated VMs. Raw pasted Python syntax failed;
fresh-chat isolation remains unverified. This exposes the
tested scratch-transfer pass and supplies no production resistance acceptance.
See the [pilot report](RECONSTRUCTION_PILOT.md) and
[evidence](../evidence/reconstruction-pilot-2026-10-31.json).

### 2026-10-31: Live shared-state pass

**Current increment: PARTIAL.** The owner waived AI-cost comparisons; acceptance
now uses extraction/reimplementation outcomes. The experimental
[live shared-state pass](SHARED_STATE.md) passed eight scoped tests, ten fresh BF
component builds, native application checks and encrypted exact snapshot recovery.
The affected regression passed 19 tests with two native-policy opt-ins skipped.
Its substantial expansion and subsequently recovered formulas keep it experimental.
It is not a production/default-route replacement.

### 2026-10-31: Amended resistance gate

**Amendment: PARTIAL.** The new [profile resistance gate](RESISTANCE.md) is
implemented across BF, generic transport and prepare/publication bindings.
Three fresh O1 builds, 423 native policy vectors, three native planner routes
and eight new test methods passed. The affected regression passed 91 tests;
two VM opt-ins were skipped. [Dated evidence](../evidence/amendment-2026-10-31.json)
keeps these checks separate from a full amended prepare/release transaction.
The old synthetic release is historical evidence; it has not passed the amended
AI-evaluation requirement. CAMOUFLAGE/MAXIMUM acceptance remains BLOCKED.
These increments were later merged to `main` with owner approval (pull requests 1–3, 2026-10-31 to 2026-11-01). Each new push still needs fresh approval.

## Earlier checkpoints

**PARTIAL — one complete synthetic BF release passed the actual prepare workflow.
CUM is not complete or production accepted.**

Use the [engineering index](INDEX.md) to navigate contracts and dated checkpoints.
The root README is intentionally neutral. Engineering details, limitations and
evidence remain explicit here; README wording grants no additional acceptance.

| Evidence | Observed result |
|---|---|
| Source coverage | PARTIAL — whole workflow drafted; restricted adapters |
| Latest broad regression | PASS within executed scope — 93 tests, 91 passed, two VM opt-ins not rerun; native/crypto/graph enabled |
| Audit remediation | Seven host findings fixed sequentially with regression checks; separate Linux VM run passed 25 tests with zero skips |
| Final annotation regression | PASS — five tests including the added native record-boundary and rejected-output case |
| Prior all-enabled checkpoint | PASS — 74 tests with zero skips before the generic CLI repair; historical evidence retained |
| Retained native inventory | 44 matched components at O1 from the annotation checkpoint — three fresh then, 41 matching prior identities; audit fixes changed no BF sources |
| Audit native smoke | Two fresh Windows builds, all 256 echo bytes, five native BF layout events and four protected-native behavior cases passed |
| Annotated BF | Scoped PASS — full-line precedence, split records, binary comment bytes, explicit BF workflow and nine real sources |
| Native human command parser | PASS — all eight commands, rejection cases and host-to-BF planner bridge |
| Native XAX edit | PASS — four single-mutation edit/verify stages, native resolve/build, changed code, four behavior inputs, stale replay rejection |
| VM isolation boundary | PASS — 256 KiB binary roundtrip, readonly inputs, UID 1000, no NIC/host shares, unsafe output rejection |
| Isolated BF fixtures | PASS — eight Windows builds under Wine, 32 behavior runs, two normalization comparisons, eleven worker-boundary cases |
| Synthetic signed clone recovery | PASS — direct Windows and isolated VM; exact captured scope restored after original trees were removed; signature/capsule/extra-file mutations rejected |
| Earlier native BF/JVM fixtures | PASS within recorded scope — unchanged native artifacts retain their prior evidence |
| Complete prepare workflow | PASS for one corrected synthetic BF fixture — 71 native instructions, 55 service receipts, sixteen evidence selections, native acceptance and atomic finalization |
| Retained offline runtime and relocated cold restore | PASS within same-host scope — synthetic release and 91-file real-project source snapshot; exact BF recovery and restored native XAX verification |
| Independent-media backup and different-host cold restore | NOT ESTABLISHED — owner deferred the different-host drill |
| Repeated measurements and scale | Scoped PASS — 15 paired samples per O0/O1 arm, 15 BF transformations, binary-text mapping through 1,049,600 bytes, exact 1,024-file archive roundtrip |
| Latest ADB Android execution | Scoped PASS — 196 existing-JNI comparisons, 394 standalone cases across 18 fresh O1 executables, nine current BFX differences and eleven baseline startup checks |
| Isolated unsigned baseline APK | NOT ESTABLISHED — source verification passed; unsigned lowering exceeded controlled 900/600-second budgets |
| Protected Android shared libraries / APK | UNACCEPTED — fresh shared-adapter probe rejected the current BBC bind; tape/budget compatibility and integrated protected APK remain closed |
| Advanced resistance | UNACCEPTED |
| Production release acceptance | NOT ACCEPTED |

The prior parser probe declined at O0; O1 remains the verified component configuration.
This observation is not a permanent CUM capacity limit. Neither BBC nor XAX was
edited to hide an unavailable compiler ability. Thirty-seven rebuilt artifacts
were byte-identical at the earlier blocker checkpoint. Later checkpoints added
presentation/review hooks and the explicit annotated filter/flow. The complete
synthetic prepare result belongs to its recorded source snapshot, not an implicit
rerun of every subsequent source change.

See [fresh ADB verification](ADB_VERIFICATION.md), [audit remediation](AUDIT_FIXES.md), [annotated BF and Android](ANDROID_READINESS.md), [production readiness](PRODUCTION_READINESS.md), [synthetic release](SYNTHETIC_RELEASE.md), [blocker follow-up](BLOCKER_FIXES.md), [VM operations](BYTEVM.md), and the
[ADB evidence](../evidence/adb-verification-2026-10-31.json) and
[audit evidence](../evidence/audit-fixes-2026-10-31.json). The original
[validation checkpoint](VERIFICATION.md) and its dated failure records remain
historical and unchanged.

Initial BBC checkout: `53783953fd87cbc9308b108d187b7f3fcfedc06d`.
Initial XAX checkout: `f5d07d77614a9ffec17b2271a25447757cbcfd55`.
During the follow-up they advanced externally to BBC
`520db418b73fe751d002790323b20643f28a1538` and XAX
`40db64ca742eaf462b894bd3077243f45f4a3087`. The tested executable hashes
remained unchanged. Isolated SDK jobs use their retained, checked input inventories.
Actual executable identities are recorded separately. The installed binaries
were not rebuilt from these checkouts during this work. SDK queries remain an
explicit Python dependency; native executables supply edit/build authority.

At the audit-fix checkpoint the externally advanced source heads were observed as
BBC `cd67df41fd7647de2f2232602b796d5009dd3bfe` and XAX
`b3e22b008bb1ff9fb773dcafe05d6d6b3f92b1de`. The installed BBC binary had also
changed to SHA-256 `de9a2c5f65312a493f615f5c06f90761a5d3bf1971f460fe37113c8a6a71e405`;
the tested XAX executable remained `110a76a2578f5f55777e6b0438b05642013e9587cae902ef3729229af8e5420e`.
These are observations, not a claim that the binaries were rebuilt from those
heads. Retained bundle inventories were not rewritten; deploying the host fixes
requires a newly reviewed and pinned runtime bundle.
