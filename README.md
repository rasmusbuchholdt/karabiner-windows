# Windows+ for Karabiner-Elements

A [Karabiner-Elements](https://karabiner-elements.pqrs.org/) profile that makes a Mac keyboard behave
like Windows: the modifier keys sit where Windows has them, and Ctrl, Win, Alt and AltGr shortcuts do what
they do on Windows.

Built for a MacBook's built-in keyboard with the **Danish** input source (ISO). Most of it works on any
layout. The AltGr characters and the `<` key fix assume the Danish layout.

## Install

Back up your config first:

```bash
cp ~/.config/karabiner/karabiner.json ~/.config/karabiner/karabiner.backup.json
```

Add the profile (it replaces an earlier Windows+ profile and leaves your other profiles alone):

```bash
python3 build.py
```

Then select **Windows+** in Karabiner-Elements Settings → Profiles. Karabiner reloads the file on its own.

### Only the shortcuts

To keep your own key layout and import only the shortcut rules, copy `windows-plus.json` to
`~/.config/karabiner/assets/complex_modifications/` and enable the rules in Settings → Complex
Modifications → Add predefined rule. The rules expect the key swaps below.

## Key layout

| Physical Mac key | Acts as |
|---|---|
| fn (🌐) | Ctrl |
| control | Fn |
| option | Win |
| command | Alt |
| right command | AltGr |

This puts Ctrl, Fn, Win and Alt in the order of a Windows laptop.

## Shortcuts

### Everyday

| Windows | Does |
|---|---|
| Ctrl+C / V / X | Copy, paste, cut |
| Ctrl+Z / Ctrl+Y | Undo, redo |
| Ctrl+A, S, N, O, P, F, G, W, T, B, I, U, K, D | Same as Cmd+the letter on a Mac |
| Ctrl+Shift+T, Ctrl+Shift+N, … | Shift is kept, so Cmd+Shift+the letter |
| Ctrl+1 to 9 | Switch tab |
| Ctrl+Plus / Ctrl+Minus / Ctrl+0 | Zoom |
| Ctrl+Click | Open link in a new tab, select several items |
| Alt+Tab, Alt+Shift+Tab | Switch app |
| Alt+F4 | Quit app |
| Ctrl+F4 | Close tab or window |
| F5 | Reload |
| Fn+F3 | Find next |
| Fn+F11 | Full screen |
| Ctrl+Esc | Launchpad / Apps |
| Ctrl+Shift+Esc | Activity Monitor |

F3 and F11 need Fn, so the media keys on the top row keep working, as on a Windows laptop.

### Win key

| Windows | Does |
|---|---|
| Win alone | Spotlight (Start menu) |
| Win+R | Spotlight (Run) |
| Win+E | New Finder window in your home folder |
| Win+L | Lock screen |
| Win+D, Win+M | Show desktop |
| Win+I | System Settings |
| Win+Tab | Mission Control |
| Win+← / → | Snap window to the left or right half |
| Win+↑ | Fill the screen |
| Win+↓ | Back to previous size |
| Win+Shift+S | Screenshot of an area to the clipboard |
| Win+. | Emoji picker |

Window snapping uses macOS's own tiling (macOS 15 or later).

### Text

| Windows | Does |
|---|---|
| Fn+← / → (Home / End) | Start or end of line |
| Ctrl+Fn+← / → (Ctrl+Home / End) | Start or end of document |
| Ctrl+← / → | Jump a word |
| Ctrl+Backspace / Ctrl+Delete | Delete a word |
| Shift with any of these | Select |

### AltGr characters (Danish Windows layout)

AltGr is the right ⌘ key, or Ctrl+Alt.

| AltGr + | 2 | 3 | 4 | 5 / E | 7 | 8 | 9 | 0 | < | ´ | ¨ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Types | @ | £ | $ | € | { | [ | ] | } | \ | \| | ~ |

The `<` key next to Z types `<` and `>`.

### Browsers

Chrome, Safari, Firefox, Edge, Brave, Arc, Vivaldi and Opera.

| Windows | Does |
|---|---|
| Ctrl+L, Ctrl+E | Address bar |
| Ctrl+R | Reload |
| Ctrl+F5 | Reload without cache |
| Ctrl+H | History |
| Ctrl+J | Downloads |
| Ctrl+PageDown / PageUp | Next or previous tab |

### Finder (like Explorer)

| Windows | Does |
|---|---|
| Enter | Open (confirms the name while renaming) |
| F2 | Rename |
| Delete | Move to Trash |
| Ctrl+X, then Ctrl+V | Move files |
| Ctrl+Shift+N | New folder |
| Alt+Enter | Get Info |
| Alt+↑ | Parent folder |
| Alt+← / → | Back, forward |

### Terminals

Terminal, iTerm2, Warp, Ghostty, kitty, Alacritty, WezTerm and Hyper keep Ctrl as Ctrl, so Ctrl+C stops a
command and Ctrl+R searches history. As in Windows Terminal:

| Windows | Does |
|---|---|
| Ctrl+V | Paste |
| Ctrl+Shift+C / V | Copy, paste |

### Remote desktops and virtual machines

Microsoft Remote Desktop, Parallels, VMware, VirtualBox, UTM, Citrix, TeamViewer, Parsec and similar get
the keys untouched, so Windows running inside them sees the real Ctrl and Alt.

## Changing it

The rules are written in `build.py`. Edit it, then:

```bash
python3 build.py
```

```bash
python3 build.py --export
```

The first updates your Karabiner config, the second regenerates `profile.json` and `windows-plus.json` for
this repository.
