# mayoi-lang-servers

Language server plugins for [Mayoi](https://github.com/sorrycc/Mayoi) that it
does not bundle: **Vala**, **Swift**, **Java** and **Lua**.

Mayoi ships five language servers of its own — Go, C/C++, TypeScript, Python
and Rust — as folders under `plugins/` in its repository. These are the ones
it leaves out.

## Two ways to install

**As one plugin.** The `plugin.json` at the root declares all four servers,
each with its own settings. One entry in the Plugins page turns all of them on
or off.

```sh
mayoi plugin install neithern/mayoi-lang-servers
```

Or copy a local clone directly:

```sh
mkdir -p ~/.mayoi/plugins && cp -R "$(pwd)" ~/.mayoi/plugins/mayoi-lang-servers
```

**As four plugins.** Each folder under `vala/`, `swift/`, `java/` and `lua/` is a
plugin of its own, so one language can be turned on without the others.

```sh
./install.sh          # copies the four folders into ~/.mayoi/plugins
```

Both read the same settings; the root plugin's are named `valaPath`,
`swiftPath`, `swiftArgs`, `javaPath`, `javaArgs`, `luaPath` and `luaArgs` so
they cannot collide.

| Language | Server | Language id | Install |
|---|---|---|---|
| Vala | `vala-language-server` | `vala` | `brew install vala-language-server` |
| Swift | `sourcekit-lsp` | `swift` | ships with Xcode |
| Java | **`jdtls` (default)**, or `jj-language-server` | `java` | `brew install jdtls`, or `npm install -g jj-language-server` |
| Lua | `lua-language-server` | `lua` | `brew install lua-language-server` |

Every server follows the shape of Mayoi's bundled ones:

- a path setting, so the program is a name on `PATH` by default and a full
  path when someone needs one;
- `${settings.…}` in `command`, which Mayoi expands before the server starts;
- an `install` command, which Mayoi shows when the program is not found;
- `enabled: false`, so no server starts that nobody asked for.

## Java: two servers, one plugin

`jdtls` is the default, and the one to use. It is Eclipse's server: it
resolves the classpath, reads `pom.xml` and Gradle builds, and answers
everything.

`jj-language-server` is a pure JavaScript server that **needs no JVM**. It
starts in seconds and uses ~345 MB against jdtls's ~2.5 GB, and it parses
source rather than compiling it. In exchange it resolves fewer cross-file
types.

Switching is the `path` setting alone — `javaPath` in the root plugin,
`path` in `java/plugin.json`:

```jsonc
{ "languageServers": { "mayoi-lang-servers.java": { "initializationOptions": null } } }
```

The server carries `programArgs`, so `jj-language-server` gets `--stdio` by
itself when `args` is left alone. Setting `args` yourself takes over.

## Requirements

**Vala.** The server tells the flags of a file from a build description:
`meson.build`, a `compile_commands.json`, or a `#!/usr/bin/env vala` shebang.
Without one it still answers hover and completion from the VAPI files, and
does not report problems.

```sh
brew install vala-language-server   # brings libvala, jsonrpc-glib and libgee
```

The server can be noisy on stderr with `vala-CRITICAL` assertions. They are
its own and do not stop it from answering.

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

**Java.** `jdtls` needs a JDK on `PATH`; `jj-language-server` needs Node and
no JVM at all. Neither works well on a lone `.java` file: jdtls wants a
`pom.xml`, `build.gradle` or an Eclipse project, and jj builds its own index
of the folder.

```sh
brew install jdtls                                 # or:
npm install -g jj-language-server
```

**Lua.** `lua-language-server` works out of the box on lone `.lua` files and
folders. A `.luarc.json` (or `.luarc.jsonc`) in the project root sets the Lua
version, globals and workspace libraries when needed.

```sh
brew install lua-language-server
```

## What Mayoi asks a server

The language server client of Mayoi implements `hover`, `definition`,
`typeDefinition`, `implementation`, `references`, `completion`, `formatting`,
`codeAction` and `publishDiagnostics`. Servers may offer more — such as
`rename`, `documentSymbol` and `inlayHint` — that the client does not ask for
yet, so they do not show.

## Why not the plugin index

Mayoi's index (`mayoi-editor/plugins`) answers with an empty list, so install
directly from GitHub with `mayoi plugin install neithern/mayoi-lang-servers` or
copy the folders by hand.

## Verify

```sh
make check     # checks all four sub-plugin manifests and the root plugin.json
```

## License

MIT.
