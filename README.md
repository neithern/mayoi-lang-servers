# mayoi-lang-servers

Language server plugins for [Mayoi](https://github.com/sorrycc/Mayoi) that it
does not bundle: **Vala**, **Swift** and **Java**.

Mayoi ships five language servers of its own — Go, C/C++, TypeScript, Python
and Rust — as folders under `plugins/` in its repository. These are the ones
it leaves out.

## What they are

Each folder is a Mayoi plugin: a `plugin.json` declaring a `languageServers`
entry, and nothing else. Mayoi starts the server itself when a file of its
language opens, on the machine of the folder — an SSH host too.

| Language | Server | Language id | Install |
|---|---|---|---|
| Vala | `vala-language-server` | `vala` | `brew install vala-language-server` |
| Swift | `sourcekit-lsp` | `swift` | ships with Xcode |
| Java | **`jdtls` (default)**, or `jj-language-server` | `java` | `brew install jdtls`, or `npm install -g jj-language-server` |

Both follow the shape of Mayoi's bundled plugins:

- a `path` setting, so the program is a name on `PATH` by default and a full
  path when someone needs one;
- `${settings.path}` in `command`, which Mayoi expands before the server starts;
- an `install` command, which Mayoi shows when the program is not found;
- `enabled: false`, so no server starts that nobody asked for.

## Java: two servers, one plugin

`jdtls` is the default, and the one to use. It is Eclipse's server: it resolves
the classpath, reads `pom.xml` and Gradle builds, and answers everything.

`jj-language-server` is a pure JavaScript server that **needs no JVM**. It is
much faster to start and lighter (~345 MB against jdtls's ~2.5 GB), and it
parses source rather than compiling it. See its own README for the trade-offs.

Switching is the `path` setting alone:

```jsonc
// ~/.mayoi/plugins/java/plugin.json — or the Plugins page
{ "contributes": { "settings": { "path": { "default": "jj-language-server" } } } }
```

The plugin carries `programArgs`, so `jj-language-server` gets `--stdio` by
itself when `args` is left alone. Setting `args` yourself takes over.

## Install

Copy the folders into Mayoi's plugins folder and restart it:

```sh
./install.sh          # into ~/.mayoi/plugins
```

Or by hand:

```sh
mkdir -p ~/.mayoi/plugins
cp -R vala swift java ~/.mayoi/plugins/
```

Then open a **folder** (a server needs a workspace; a lone file gets little)
and open a `.vala`, `.swift` or `.java` file. **Go → Go to Definition** (F12),
hover, **Selection → Complete Word** (Ctrl+Space) and **Show Problems** answer
from there.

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

**Java.** `jdtls` needs a JDK on `PATH`; `jj-language-server` needs Node and no
JVM at all. Neither works well on a lone `.java` file: jdtls wants a
`pom.xml`, `build.gradle` or an Eclipse project, and jj builds its own index
of the folder.

```sh
brew install jdtls                                 # or:
npm install -g jj-language-server
```

## What Mayoi asks a server

The language server client of Mayoi implements `hover`, `definition`,
`completion`, `formatting` and `publishDiagnostics`. All three servers offer
more — `references`, `rename`, `documentSymbol`, `codeAction`, `inlayHint` —
that the client does not ask for yet, so they do not show.

## Why not the plugin index

Mayoi's index (`mayoi-editor/plugins`) answers with an empty list, so there is
nothing to install from by name. These are dropped in by hand.

## Verify

```sh
make check     # each manifest: named for its folder, off by default, path set
```

## License

MIT.
