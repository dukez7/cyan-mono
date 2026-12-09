# system24 for VS Code

A dark color theme for VS Code based on [system24](https://github.com/refact0r/system24), the TUI-style Discord theme by refact0r. It uses the same palette as [TUI Firefox](https://github.com/dukez7/tui-firefox).

The interface has one flat background, 1px borders between areas and a cyan accent. Everything else follows VS Code's default Dark Modern theme: Dark+ syntax colors with the blue keywords changed to cyan, and the default terminal and git colors.

![system24 in VS Code, with build.py open and the terminal panel below](screenshots/editor.png)

## Install

1. Download `system24-<version>.vsix` from the [latest release](https://github.com/dukez7/system24-vscode/releases/latest).
2. In VS Code, open the Command Palette (Ctrl+Shift+P), run **Extensions: Install from VSIX...** and pick the file. From a terminal, `code --install-extension system24-<version>.vsix` does the same.
3. Run **Preferences: Color Theme** and choose `system24`.

To update, install the new `.vsix` the same way and run **Developer: Reload Window**.

## Recommended settings

The theme only sets colors. For the full look, add the settings below with **Preferences: Open User Settings (JSON)**.

### Cyan line on the active tab

Recent VS Code versions draw editor tabs in a rounded style that ignores a theme's top border color for the active tab. To get the cyan line back, add:

```json
"workbench.colorCustomizations": {
  "[system24]": {
    "tab.activeBorderTop": "#2ac4cc",
    "tab.unfocusedActiveBorderTop": "#2ac4cc"
  }
}
```

The `[system24]` key limits it to this theme.

### Monospace font in the editor, terminal and chat

A color theme can't change fonts. Install [IBM Plex Mono](https://github.com/IBM/plex) (or another monospace font) and add:

```json
"editor.fontFamily": "'IBM Plex Mono', Consolas, monospace",
"terminal.integrated.fontFamily": "'IBM Plex Mono', Consolas, monospace",
"chat.fontFamily": "'IBM Plex Mono', Consolas, monospace"
```

`chat.fontFamily` applies to chat views such as Copilot Chat and the Claude Code extension.

## Optional: monospace UI and panel tab line

VS Code has no setting for the font of the sidebar, tabs, menus and status bar. Its rounded panel tabs (Problems, Output, Terminal...) also hide the marker on the active tab. The [Custom UI Style](https://marketplace.visualstudio.com/items?itemName=subframe7536.custom-ui-style) extension fixes both by injecting CSS into VS Code.

1. Install Custom UI Style.
2. Add to your settings:

```json
"custom-ui-style.font.sansSerif": "'IBM Plex Mono', Consolas, monospace",
"custom-ui-style.stylesheet": {
  ".part.panel .composite-bar .action-item.checked": {
    "position": "relative"
  },
  ".part.panel .composite-bar .action-item.checked::after": {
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
  }
}
```

3. Run **Custom UI Style: Reload** from the Command Palette.

Before you use it:

- The extension edits VS Code's own files, so VS Code warns that your installation "appears to be corrupt". Choose "Don't show again"; VS Code keeps working normally.
- Each VS Code update undoes the changes. Run **Custom UI Style: Reload** again after updating.
- To remove it, run **Custom UI Style: Rollback** first, then uninstall the extension.

## Build from source

`build.py` generates `themes/system24-color-theme.json`, so make changes in the script and rebuild. You need Python 3 and Node.js.

```sh
py build.py          # or python3 build.py
npx @vscode/vsce package
```

The script reads `vendor/vscode-dark-modern.json`, a copy of VS Code's built-in Dark Modern theme, and swaps its greys and blues for the system24 palette. The palette sits at the top of the script as OKLCH values, the same ones the Firefox theme uses. `OVERRIDES` pins the colors that need a specific value, and the asserts at the bottom check the output. `vsce package` writes `system24-<version>.vsix`.

## License

MIT. The base colors come from VS Code's Dark Modern and Dark+ themes (MIT, see `vendor/VSCODE-LICENSE`).
