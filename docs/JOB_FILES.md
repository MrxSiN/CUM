# Native job files

`job_make` turns a readable job file into the binary requests that the native services
and `flow_run` read. It knows nothing about workflows or services; it only encodes.

```text
job_make.exe C:\path\job.txt C:\path\new-output-directory
```

It prints `PASS <requests> <SHA-256 of the job file>` or `FAIL <code> <line>`. Codes: 1
malformed, 2 bad path, link or missing file, 5 too large, 6 host failure, 7 output exists.

## Format

UTF-8 without a byte order mark. The first line is `CUMJOB1`. Blank lines and lines that
start with `#` are ignored. Trailing spaces belong to the value.

| Line | Meaning |
|---|---|
| `V NAME=value` | define a variable once; capital letters, digits and `_` |
| `Q name` | start the request file `name.brec` |
| `<id> <atom>` or `<id> <atom> \| <atom>` | add one field; ids go up, repeats allowed |

`${NAME}` inserts a variable and `${OUT}` the output directory. `$$` is a dollar sign and
`||` a vertical bar.

| Atom | Value written |
|---|---|
| `p:` | absolute path, UTF-16LE |
| `lp:` / `bp:` | the same after its length as u16, in units / in bytes; `lp` may be empty |
| `w:` / `t:` | text as UTF-16LE / UTF-8 |
| `bt:` | UTF-8 text after its length in bytes as u16 |
| `x:` | hex bytes |
| `b:` / `d:` / `q:` | decimal number as one byte / u32 / u64, little-endian |
| `f:` | SHA-256 of an existing file, computed now |
| `r:` | SHA-256 of a request built earlier in this job |

Write the checksums of programs and tools as `x:` values you have reviewed. `f:` accepts
whatever the file holds when the job is built, so use it only for inputs made here.

Limits: 4 MiB of job text, 1,024 requests, 1 MiB per request. The fields of each service
are in [protocol](PROTOCOL.md) and in the service's replay record under
`host/native/transactions/`.
