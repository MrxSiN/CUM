# Binary records and continuation

## Outer physical record: BFRAME-NUL-01

An exchange accepts exactly one record:

```text
8 bytes magic 42 46 52 41 4d 45 00 01
canonical unsigned base-128 header-byte-length
canonical ASCII JSON header
payload bytes
32-byte SHA-256 of all preceding bytes
physical EOF
```

Header keys are exactly `operation`, `request`, `sequence`, `state` and
`payload_bytes`. The last two integer-valued fields are canonical unsigned decimal
strings; sequence and payload length have no fixed integer-width field.
`state` is the opaque worker state in hex. Unknown keys/formats, noncanonical
lengths, trailing bytes, wrong digests and mismatched expected identity are errors.
Header and payload budgets are explicit per-operation transport policy.

`read_frame` obtains every declared byte and validates the physical end before a
worker starts. An empty stream produces PHYSICAL_EOF. A short header, payload or
checksum produces TRUNCATED. A genuine zero payload byte is normal data.
The checksum detects transport corruption, not malicious provenance; persistent
checkpoints use HMAC and public releases use independent signatures.

## Inner BF worker ABI

```text
Input:  state byte A | state byte B | (01 | data byte)* | 00
Output: emitted payload | new state byte A | new state byte B | status
```

The host constructs the inner stream only after it has physically complete
payload bytes. The marker byte and data byte occupy distinct positions, so any
data byte including zero is representable. BF reads no byte after the terminal
marker. An empty payload still has the two state bytes and one terminal marker.
On a nonzero status the entire response and staged mapped file are unusable.

The output trailer allows BF to discover an ineligible byte late in a record
without buffering the whole record. Prefix output is never accepted as success.
Statuses in the transformation worker are 0 success, 1 unsupported pointer/source
domain, and 2 unknown profile. Native process failures remain separate host errors.

`transform.bf` defines state A as profile 1..4 and state B as diversification
selector. Zero chooses one transfer representation; nonzero chooses the other in
the CAMOUFLAGE profile. State is returned unchanged. There is no claimed PRNG.

The `transform.bf` pass is byte-local and preserves loop punctuation. It needs
no open-bracket parse stack across records: BBC validates the final concatenated
source. A loop may span any record boundary. This property must not be assumed
for other passes. Any continuation facts must fit their declared state format;
otherwise a separately specified format is required.

`annotated_filter.bf` uses state A = 1 and state B = 0/1/2 for leading whitespace,
code or whole-line comment. Line state crosses records, including CR/LF boundaries;
arbitrary bytes, including zero, are accepted inside comments. Unsupported code
or mode/state rejects. `presentation.bf` instead uses state A as mode and state B
to retain header/markup context. These workers share framing, not state meanings.
See [annotated BF](ANNOTATED_BF.md) and [presentation](PRESENTATION.md).

## Restart checkpoints

`BYTE-MAP-STATE-HMAC-SHA256` stores input/worker/config digests, unbounded decimal
sequence/cursors, committed-output digest, opaque worker state and completion.
HMAC-SHA256 uses a separately retained random key. This is authentication, not
encryption: source-bearing future state must additionally be kept confidential.

Write order is output append → fsync → authenticated checkpoint atomic replace.
On restart, verify bindings/HMAC and the committed prefix, truncate an uncommitted
tail, and continue from the committed input offset. Complete operations reject
replay. Different inputs, workers, profiles, budgets or changed output reject.
This prevents duplicate committed bytes following ordinary interruptions.

Local storage is trusted against rollback of an entire authenticated checkpoint
and its filesystem history. HMAC alone cannot detect wholesale rollback of both
valid state and expected state; a stronger threat model needs an independent
monotonic ledger. No rollback-proof hardware guarantee is claimed.

## Transport versus compiler resources

Per-process capacities must come from verified selected-tool observations, not a
historic BBC constant. Example record payload 512 is an owner-editable transport
budget, not a file-size maximum. Two input bytes per payload byte, two state bytes
and one marker must fit the selected process input budget. Expanded output and
trailer must fit its output budget. Fresh processes per record do not bypass a
per-process restriction. Chunking cannot make an unsupported final build valid.

## Event-machine worker ABI

The multi-cell/JVM kernels use a distinct record:
`177 | event | byte | profile | selector | five facts | sixteen opaque bytes`.
Events are start, data and end. The host reads actual file bytes before choosing
data versus physical end. Zero data is still a data event. Facts report integer
zero/negative, equality to stack-top, stack-empty and explicit integer-budget
exhaustion. Null integer budget reports no integer ceiling. BF assigns every
fact's application meaning and chooses all effects.

Response is `178 | effects | sixteen new opaque bytes | status`. Effects provide
literal output, opaque buffer/stack operations, integer operations or a pinned
kernel handoff. Unknown/truncated effects, rejected status, missing kernels and
explicit storage/time/output budgets abort. This is a generic machine, not a
host parser or camouflage service.

Each physical event may use a fresh native process. Authenticated checkpoints bind
source/config identities, opaque state, dynamically stored integers/stacks/buffers,
input/output positions and output digest. BF end-event checks reject unfinished
parses. Prefix output is not an accepted final file. Restart retains the local
rollback limitation above. Fixed protocol registers/state bytes identify the
machine ABI; they do not bound source length, project size or bracket depth.
# Amended policy record

`resistance_policy.bf` consumes exactly twelve numeric bytes selected from
authenticated records. Its profile, claim, evidence-state and output codes are
defined in [RESISTANCE.md](RESISTANCE.md). Generic opcode 24 accepts either the
existing literal `input_hex` or explicit JSON `input_fields` observations,
rejecting ambiguous sources, non-integer/non-byte values and physical length
mismatch before launching BF. Opcode 19 also supports typed `equal_fields`
comparisons between records. These operations contain no profile policy.

## Native service requests: BREC

Every native host service reads one request from stdin: `BRC1`, then fields (id u16,
length u32, bytes; little-endian) in ascending id order, an end field with id 0 and
length 0, and physical EOF. Paths are drive-absolute UTF-16LE. Unknown, missing,
unordered or trailing data is refused before any side effect. The reply is a result
followed by one status byte, which is also the exit code: 0 ok, 1 malformed, 2 path or
link refused, 3 identity mismatch, 4 integrity mismatch, 5 budget, 6 host failure,
7 destination exists, 8 worker refused.

### `worker_map`

Fields: 1 source, 2 destination, 3 journal, 4 key file, 5 worker, 6 worker SHA-256,
7 record bytes, 8 input capacity, 9 output capacity, 10 maximum output, 11 timeout in
milliseconds (7 to 11 are u64), 12 two state bytes. Result: input bytes, output bytes and
records (u64), output SHA-256.

The journal is 200 bytes: `CUMWMAP1`; SHA-256 of source, worker and request at 8, 40 and
72; sequence, input and output offsets (u64) at 104, 112 and 120; output SHA-256 at 128;
state at 160; complete flag at 162; five zero bytes; HMAC-SHA256 of the first 168 bytes.

### `machine_run`

Fields: 1 source, 2 destination, 3 journal, 4 key file, 5 controller, 6 its SHA-256,
7 kernel (repeatable: number u32, SHA-256, path), 8 profile u8, 9 selector u8, 10 optional
integer limit, 11 maximum output, 12 maximum storage, 13 maximum stack entries, 14 maximum
response, 15 maximum handoffs per event, 16 checkpoint interval in events, 17 process
timeout, 18 overall timeout (10 to 18 are u64, times in milliseconds). Result: events and
output bytes (u64), output SHA-256.

The journal is: `CUMMRUN1`; SHA-256 of request, source and committed output at 8, 40 and
72; kernel state at 104; four i64 registers at 120; input offset, output offset, events,
phase and complete flag (u64) at 152 to 184; eight u64 buffer lengths at 192; four u64
stack counts at 256; buffers and stacks from 288; HMAC-SHA256 of everything before it.

### `flow_run`

Fields: 1 journal, 2 planner, 3 planner SHA-256, 4 planner request bytes, 5 planner input
capacity, 6 planner timeout, 7 maximum plan bytes, 8 overall timeout (5 to 8 are u64,
times in milliseconds), 9 bindings (repeatable), 10 optional receipt directory.

A binding is: opcode u8, operand u8, service SHA-256, timeout u64, maximum stdout u64,
path length u16 in units and service path, path length u16 and request-file path,
request-file SHA-256, expected count u32. For opcode 16, the predicate, the request path
is empty, its digest is zero and the count is the exact number of selected bytes. All
other opcodes use count 0. Plan opcode and binding opcode must match.

The journal is: `CUMFLOW1`; SHA-256 of planner, planner request and whole request at 8,
40 and 72; status at 104 (0 partial, 1 pass, 2 fail); three zero bytes; plan length u32 at
108; plan; receipt count u32; then 48-byte receipts: index u32, opcode, operand, outcome,
low byte of the exit code, wall milliseconds u64, SHA-256 of stdout. An existing journal
refuses the flow. Limits: request 196,608 bytes, planner request 65,536, plan 4,097.

### `tool_run`

Fields: 1 executable; 2 its SHA-256; 3 argument (repeatable, UTF-16LE); 4 optional
working directory; 5 optional stdin file; 6 pinned input (repeatable, SHA-256 then path);
7 `NAME=value` (repeatable; the tool gets only these and `SystemRoot`); 8 timeout in
milliseconds; 9 maximum stdout plus stderr; 10 optional SHA-256 of the exact stdout;
11 optional output file, with 12 its maximum size: an argument equal to `@@OUT` becomes a
temporary file that is published after all checks; 13 value 1 requires that output to be
an authenticated CMS envelope; 14 index of a field 6 input that must be one; 15 optional
report. Result: exit u32, stdout length u64 and SHA-256, output length u64 and SHA-256,
stdout. The 192-byte report layout is in `host/native/transactions/tool-run-replay.json`.
