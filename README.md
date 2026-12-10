<p align="center"><img src="images/icon.png" alt="Cyan Mono icon" width="128"></p>

# Cyan Mono

[![Release](https://img.shields.io/github/v/release/dukez7/cyan-mono)](https://github.com/dukez7/cyan-mono/releases/latest)
[![Downloads](https://vsmarketplacebadges.dev/downloads-short/dukez7.cyan-mono.svg)](https://marketplace.visualstudio.com/items?itemName=dukez7.cyan-mono)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A flat dark theme for VS Code with a cyan accent. The interface has one background color and 1px borders between areas, in the same grey and cyan palette as [TUI Firefox](https://github.com/dukez7/tui-firefox). Everything else follows VS Code's default Dark Modern theme: Dark+ syntax colors with the blue keywords changed to cyan, and the default terminal and git colors.

![Cyan Mono in VS Code, with build.py open and the terminal panel below](screenshots/editor.png)

## Install

Search for `Cyan Mono` in the Extensions view and install it, or run `code --install-extension dukez7.cyan-mono`. Then run **Preferences: Color Theme** and choose `Cyan Mono`. VS Code updates it like any other Marketplace extension. The listing is on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=dukez7.cyan-mono).

Each [release](https://github.com/dukez7/cyan-mono/releases/latest) also has a `cyan-mono-<version>.vsix` file. To install it, run **Extensions: Install from VSIX...** from the Command Palette (Ctrl+Shift+P) and pick the file.

## Recommended settings

The theme only sets colors. For the full look, add the settings below with **Preferences: Open User Settings (JSON)**.

### Cyan line on the active tab

Recent VS Code versions draw editor tabs in a rounded style that ignores a theme's top border color for the active tab. To get the cyan line back, add:

```json
"workbench.colorCustomizations": {
  "[Cyan Mono]": {
    "tab.activeBorderTop": "#2ac4cc",
    "tab.unfocusedActiveBorderTop": "#2ac4cc"
  }
}
```

The `[Cyan Mono]` key limits it to this theme.

### Monospace font in the editor, terminal and chat

A color theme can't change fonts. Install [IBM Plex Mono](https://github.com/IBM/plex) (or another monospace font) and add:

```json
"editor.fontFamily": "'IBM Plex Mono', Consolas, monospace",
"terminal.integrated.fontFamily": "'IBM Plex Mono', Consolas, monospace",
"chat.fontFamily": "'IBM Plex Mono', Consolas, monospace"
```

`chat.fontFamily` applies to chat views such as Copilot Chat and the Claude Code extension.

## Optional: monospace UI, tab line and side bar border

VS Code has no setting for the font of the sidebar, tabs, menus and status bar. Its rounded tabs in the panel (Problems, Output, Terminal...) and the secondary side bar (Chat and other views) hide the marker on the active tab. Neither side bar has a border on the side next to the editor. The [Custom UI Style](https://marketplace.visualstudio.com/items?itemName=subframe7536.custom-ui-style) extension fixes these by injecting CSS into VS Code.

1. Install Custom UI Style.
2. Add to your settings:

```json
"custom-ui-style.font.sansSerif": "'IBM Plex Mono', Consolas, monospace",
"custom-ui-style.stylesheet": {
  ".part.panel .composite-bar .action-item.checked, .part.auxiliarybar .composite-bar .action-item.checked": {
    "position": "relative"
  },
  ".part.panel .composite-bar .action-item.checked::after, .part.auxiliarybar .composite-bar .action-item.checked::after": {
    "content": "''",
    "position": "absolute",
    "display": "block !important",
    "opacity": "1 !important",
    "top": "0 !important",
    "left": "0 !important",
    "right": "0 !important",
    "margin": "0 !important",
    "width": "auto !important",
    "height": "1px !important",
    "background-color": "var(--vscode-panelTitle-activeBorder) !important",
    "z-index": "10",
    "pointer-events": "none"
  },
  ".monaco-workbench .part.auxiliarybar": {
    "--modern-ui-floating-card-left-border-color": "var(--vscode-sideBar-border) !important",
    "--modern-ui-floating-card-seam-left-color": "var(--vscode-sideBar-border) !important"
  },
  ".monaco-workbench .part.sidebar": {
    "--modern-ui-floating-card-right-border-color": "var(--vscode-sideBar-border) !important",
    "--modern-ui-floating-card-seam-right-color": "var(--vscode-sideBar-border) !important"
  }
}
```

3. Run **Custom UI Style: Reload** from the Command Palette.

Before you use it:

- The extension edits VS Code's own files, so VS Code warns that your installation "appears to be corrupt". Choose "Don't show again"; VS Code keeps working normally.
- Each VS Code update undoes the changes. Run **Custom UI Style: Reload** again after updating.
- To remove it, run **Custom UI Style: Rollback** first, then uninstall the extension.

## Build from source

`build.py` generates `themes/cyan-mono-color-theme.json`, so make changes in the script and rebuild. You need Python 3 and Node.js.

```sh
py build.py          # or python3 build.py
npx @vscode/vsce package
```

The script reads `vendor/vscode-dark-modern.json`, a copy of VS Code's built-in Dark Modern theme, and swaps its greys and blues for the theme's palette. The palette sits at the top of the script as OKLCH values, the same ones the Firefox theme uses. `OVERRIDES` pins the colors that need a specific value, and the asserts at the bottom check the output. `vsce package` writes `cyan-mono-<version>.vsix`.

## License

MIT. The base colors come from VS Code's Dark Modern and Dark+ themes (MIT, see `vendor/VSCODE-LICENSE`).
