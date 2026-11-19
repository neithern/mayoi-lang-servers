# mayoi-lang-servers

Language server plugins for [Mayoi](https://github.com/sorrycc/Mayoi) that it
does not bundle: **Vala** and **Swift**.

Mayoi ships five language servers of its own — Go, C/C++, TypeScript, Python
and Rust — as folders under `plugins/` in its repository. These two are the
ones it leaves out.

## What they are

Each folder is a Mayoi plugin: a `plugin.json` declaring a `languageServers`
entry, and nothing else. Mayoi starts the server itself when a file of its
language opens, on the machine of the folder — an SSH host too.

| Language | Server | Language id | Install |
|---|---|---|---|
| Vala | `vala-language-server` | `vala` | `brew install vala-language-server` |
| Swift | `sourcekit-lsp` | `swift` | ships with Xcode |

Both follow the shape of Mayoi's bundled plugins:

- a `path` setting, so the program is a name on `PATH` by default and a full
  path when someone needs one;
- `${settings.path}` in `command`, which Mayoi expands before the server starts;
- an `install` command, which Mayoi shows when the program is not found;
- `enabled: false`, so no server starts that nobody asked for.

## Install

Copy the folders into Mayoi's plugins folder and restart it:

```sh
./install.sh          # into ~/.mayoi/plugins
```

Or by hand:

```sh
mkdir -p ~/.mayoi/plugins
cp -R vala swift ~/.mayoi/plugins/
```

Then open a **folder** (a server needs a workspace; a lone file gets little)
and open a `.vala` or `.swift` file. **Go → Go to Definition** (F12), hover,
**Selection → Complete Word** (Ctrl+Space) and **Show Problems** answer from
there.

## Requirements

**Vala.** The server tells the flags of a file from a build description:
`meson.build`, a `compile_commands.json`, or a `#!/usr/bin/env vala` shebang.
Without one it still answers hover and completion from the VAPI files, and
does not report problems.

```sh
brew install vala-language-server   # brings libvala, jsonrpc-glib and libgee
```

The server can be noisy on stderr with `vala-CRITICAL` assertions. They are its
own and do not stop it from answering.

**Swift.** `sourcekit-lsp` comes with the Xcode toolchain, at
`/usr/bin/sourcekit-lsp`. A `Package.swift` or an Xcode project gives it the
semantics; a lone file gets syntax only.

sourcekitd and SwiftPM write to `~/Library`. Where that is forbidden — a
container, a read-only home — the server aborts on the first request. Point
the caches elsewhere:

```sh
export CLANG_MODULE_CACHE_PATH=/tmp/mc
export SWIFT_MODULE_CACHE_PATH=/tmp/mc
export TMPDIR=/tmp
```

## What Mayoi asks a server

The language server client of Mayoi 0.24 implements `hover`, `definition`,
`completion`, `formatting` and `publishDiagnostics`. Both servers offer more —
`references`, `rename`, `documentSymbol`, `codeAction`, `inlayHint` — that the
client does not ask for yet, so they do not show.

## Why not the plugin index

Mayoi's index (`mayoi-editor/plugins`) answers with an empty list, so there is
nothing to install from by name. These are dropped in by hand.

## Verify

```sh
make check     # each manifest: named for its folder, off by default, path set
```

## License

MIT.
