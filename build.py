import json
import math
from pathlib import Path

ROOT = Path(__file__).parent


def oklch(l, c=0.0, h=0.0):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    l_, m_, s_ = (l + 0.3963377774 * a + 0.2158037573 * b,
                  l - 0.1055613458 * a - 0.0638541728 * b,
                  l - 0.0894841775 * a - 1.2914855480 * b)
    l3, m3, s3 = l_ ** 3, m_ ** 3, s_ ** 3
    rgb = (4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3,
           -1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3,
           -0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3)

    def gamma(x):
        x = min(max(x, 0.0), 1.0)
        return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055

    return '#' + ''.join(f'{round(gamma(x) * 255):02x}' for x in rgb)


# Same values as the TUI Firefox theme's --s24-* variables
S = {
    'bg1': oklch(.27), 'bg2': oklch(.23), 'bg3': oklch(.19), 'bg4': oklch(.17764),
    't1': oklch(.95), 't2': oklch(.85), 't3': oklch(.75), 't4': oklch(.60), 't5': oklch(.42),
    'c1': oklch(.80, .11, 200), 'c2': oklch(.75, .12, 200), 'c3': oklch(.68, .12, 200),
    'grey': oklch(.54),
}
HOVER, ACTIVE = S['grey'] + '1a', S['grey'] + '33'

# Dark Modern greys and blues -> the palette above (UI colors only)
SWAP = {
    '#181818': 'bg4', '#1f1f1f': 'bg4', '#1e1e1e': 'bg4', '#202020': 'bg4', '#222222': 'bg4', '#252526': 'bg4',
    '#010409': 'bg4', '#313131': 'bg3', '#37373d': 'bg2', '#383a49': 'bg2', '#383b3d': 'bg2', '#3a3d41': 'bg2',
    '#2b2b2b': 'bg1', '#303031': 'bg1', '#3c3c3c': 'bg1', '#404040': 'bg1', '#454545': 'bg1', '#21262d': 'bg1',
    '#616161': 't5', '#6e7681': 't5', '#707070': 't5', '#868686': 't5',
    '#989898': 't4', '#9d9d9d': 't4', '#cccccc': 't3', '#d0d0d0': 't2', '#d7d7d7': 't2',
    '#f1f1f1': 't1', '#f8f8f8': 't1', '#ffffff': 't1',
    '#0078d4': 'c2', '#007acc': 'c2', '#2488db': 'c2', '#2489db': 'c3', '#026ec1': 'c3',
    '#4daafc': 'c1', '#6caddf': 'c1', '#85b6ff': 'c1',
}

OVERRIDES = {
    **{k: S['bg1'] for k in (
        'sideBar.border', 'activityBar.border', 'titleBar.border', 'statusBar.border', 'panel.border',
        'editorGroupHeader.tabsBorder', 'editorGroupHeader.border', 'tab.border', 'editorGroup.border',
        'sideBarSectionHeader.border', 'editorWidget.border', 'widget.border', 'menu.border',
        'notifications.border', 'notificationCenter.border', 'notificationToast.border',
        'input.border', 'dropdown.border', 'checkbox.border', 'button.border', 'panelSection.border',
        'editor.lineHighlightBorder', 'sideBarStickyScroll.border', 'editorStickyScroll.border')},
    'focusBorder': S['c2'], 'contrastActiveBorder': '#00000000', 'contrastBorder': '#00000000',
    'foreground': S['t3'], 'descriptionForeground': S['t4'], 'icon.foreground': S['t3'],
    'activityBar.foreground': S['t1'], 'activityBar.inactiveForeground': S['t5'],
    'activityBar.activeBorder': S['c2'], 'activityBar.activeBackground': '#00000000',
    'activityBarBadge.background': S['c3'], 'activityBarBadge.foreground': S['bg4'],
    'badge.background': S['c3'], 'badge.foreground': S['bg4'],
    'tab.activeBackground': S['bg4'], 'tab.inactiveBackground': S['bg4'],
    'tab.activeForeground': S['t1'], 'tab.inactiveForeground': S['t4'],
    'tab.activeBorderTop': S['c2'], 'tab.activeBorder': S['bg4'], 'tab.hoverBackground': HOVER,
    'tab.unfocusedActiveBorderTop': S['c2'],
    'editorGroupHeader.tabsBackground': S['bg4'],
    'list.hoverBackground': HOVER, 'list.activeSelectionBackground': ACTIVE,
    'list.activeSelectionForeground': S['t1'], 'list.inactiveSelectionBackground': HOVER,
    'list.focusOutline': S['c2'], 'list.inactiveFocusOutline': S['bg1'],
    'list.highlightForeground': S['c1'], 'list.focusHighlightForeground': S['c1'],
    'button.background': S['c3'], 'button.foreground': S['bg4'], 'button.hoverBackground': S['c2'],
    'button.secondaryBackground': S['bg2'], 'button.secondaryForeground': S['t2'],
    'button.secondaryHoverBackground': S['bg1'],
    'input.background': S['bg3'], 'dropdown.background': S['bg3'], 'checkbox.background': S['bg3'],
    'editorWidget.background': S['bg3'], 'notifications.background': S['bg3'],
    'quickInput.background': S['bg3'], 'menu.background': S['bg4'], 'menu.selectionBackground': ACTIVE,
    'statusBarItem.remoteBackground': S['c3'], 'statusBarItem.remoteForeground': S['bg4'],
    'statusBar.foreground': S['t4'], 'statusBar.noFolderBackground': S['bg4'],
    'statusBar.debuggingBackground': S['c3'], 'statusBar.debuggingForeground': S['bg4'],
    'titleBar.activeForeground': S['t4'], 'titleBar.inactiveForeground': S['t5'],
    'sideBarTitle.foreground': S['t4'], 'sideBarSectionHeader.foreground': S['t2'],
    'panelTitle.activeForeground': S['t1'], 'panelTitle.inactiveForeground': S['t4'],
    'panelTitle.activeBorder': S['c2'],
    'textLink.foreground': S['c1'], 'textLink.activeForeground': S['c2'],
    'progressBar.background': S['c2'],
    'pickerGroup.foreground': S['c1'], 'editorLink.activeForeground': S['c1'], 'tab.activeModifiedBorder': S['c2'],
    'peekView.border': S['c2'], 'peekViewTitle.background': S['bg3'], 'peekViewResult.selectionBackground': ACTIVE,
    'textCodeBlock.background': S['bg2'], 'textPreformat.background': S['bg2'],
    'editor.findMatchHighlightBackground': S['c3'] + '33', 'editor.findRangeHighlightBackground': S['c3'] + '1a',
    'editorCursor.foreground': S['c2'],
    'editorLineNumber.foreground': S['t5'], 'editorLineNumber.activeForeground': S['t2'],
    'editor.lineHighlightBackground': HOVER,
    'editor.selectionBackground': S['c3'] + '40', 'editor.inactiveSelectionBackground': S['c3'] + '26',
    'editor.selectionHighlightBackground': S['c3'] + '26',
    'terminal.selectionBackground': S['c3'] + '40', 'terminalCursor.foreground': S['c2'],
    'scrollbarSlider.background': S['grey'] + '33', 'scrollbarSlider.hoverBackground': S['grey'] + '4d',
    'scrollbarSlider.activeBackground': S['grey'] + '66',
}


def swap(value):
    name = SWAP.get(value[:7].lower())
    return S[name] + value[7:] if name else value


# Dark+ keyword/tag blue -> palette cyan
DARK_PLUS_BLUE = '#569cd6'


def recolor(value):
    return S['c2'] if isinstance(value, str) and value.lower() == DARK_PLUS_BLUE else value


def build():
    src = json.loads((ROOT / 'vendor' / 'vscode-dark-modern.json').read_text(encoding='utf-8'))
    colors = {k: swap(v) for k, v in src['colors'].items()}
    colors.update(OVERRIDES)
    colors['editor.foreground'] = src['colors']['editor.foreground']
    token_colors = [{**r, 'settings': {k: recolor(v) for k, v in r['settings'].items()}} for r in src['tokenColors']]
    theme = {
        'name': 'Cyan Mono',
        'type': 'dark',
        'semanticHighlighting': True,
        'colors': colors,
        'semanticTokenColors': src['semanticTokenColors'],
        'tokenColors': token_colors,
    }
    out = ROOT / 'themes' / 'cyan-mono-color-theme.json'
    out.write_text(json.dumps(theme, indent=2) + '\n', encoding='utf-8', newline='\n')
    return theme


if __name__ == '__main__':
    t = build()
    assert oklch(1) == '#ffffff' and oklch(0) == '#000000'
    assert DARK_PLUS_BLUE not in json.dumps(t).lower()
    assert not any(v.lower()[:7] in ('#0078d4', '#007acc', '#1f1f1f', '#181818') for v in t['colors'].values())
    assert t['tokenColors'] and all(v.startswith('#') and len(v) in (4, 5, 7, 9) for v in t['colors'].values())
    print(f"themes/cyan-mono-color-theme.json: {len(t['colors'])} colors, {len(t['tokenColors'])} token rules")
