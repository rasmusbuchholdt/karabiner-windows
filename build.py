"""Build the Karabiner-Elements "Windows+" profile: Windows shortcuts on a Mac (MacBook, Danish ISO).

  python3 build.py              add or replace the profile in ~/.config/karabiner/karabiner.json
  python3 build.py --export     write profile.json and windows-plus.json in this folder

Physical keys after the profile's simple modifications:
  fn key      -> left_control  (Windows Ctrl)
  control key -> fn            (Windows laptop Fn)
  option key  -> left_command  (Windows Win)
  command key -> left_option   (Windows Alt)
  right cmd   -> right_option  (Windows AltGr)
"""
import json
import os
import sys

NEW_NAME = "Windows+"

REMOTE = [
    "^com\\.microsoft\\.rdc$", "^com\\.microsoft\\.rdc\\.mac$", "^com\\.microsoft\\.rdc\\.macos$",
    "^com\\.microsoft\\.rdc\\.osx\\.beta$", "^com\\.microsoft\\.rdc\\.osx\\.", "^net\\.sf\\.cord$",
    "^com\\.thinomenon\\.RemoteDesktopConnection$", "^com\\.itap-mobile\\.qmote$",
    "^com\\.nulana\\.remotixmac$", "^com\\.p5sys\\.jump\\.mac\\.viewer$",
    "^com\\.p5sys\\.jump\\.mac\\.viewer\\.web$", "^com\\.teamviewer\\.TeamViewer$",
    "^com\\.vmware\\.horizon$", "^com\\.2X\\.Client\\.Mac$", "^com\\.vmware\\.fusion$",
    "^com\\.vmware\\.view$", "^com\\.parallels\\.desktop$", "^com\\.parallels\\.vm$",
    "^com\\.parallels\\.desktop\\.console$", "^org\\.virtualbox\\.app\\.VirtualBoxVM$",
    "^com\\.citrix\\.XenAppViewer$", "^com\\.vmware\\.proxyApp\\.", "^com\\.parallels\\.winapp\\.",
    "^tv\\.parsec\\.www$", "^com\\.utmapp\\.UTM$",
]
TERMINALS = [
    "^org\\.macports\\.X11$", "^com\\.apple\\.Terminal$", "^com\\.googlecode\\.iterm2$",
    "^co\\.zeit\\.hyperterm$", "^co\\.zeit\\.hyper$", "^org\\.alacritty$",
    "^net\\.kovidgoyal\\.kitty$", "^com\\.github\\.wez\\.wezterm$", "^dev\\.warp\\.Warp",
    "^com\\.mitchellh\\.ghostty$",
]
BROWSERS = [
    "^org\\.mozilla\\.firefox$", "^org\\.mozilla\\.firefoxdeveloperedition$", "^org\\.mozilla\\.nightly$",
    "^com\\.microsoft\\.edgemac", "^com\\.google\\.Chrome", "^com\\.brave\\.Browser",
    "^com\\.apple\\.Safari", "^company\\.thebrowser\\.Browser$", "^com\\.vivaldi\\.Vivaldi$",
    "^com\\.operasoftware\\.Opera$",
]
FINDER = ["^com\\.apple\\.finder$"]


def unless(ids):
    return {"type": "frontmost_application_unless", "bundle_identifiers": ids}


def only(ids):
    return {"type": "frontmost_application_if", "bundle_identifiers": ids}


NOT_REMOTE = [unless(REMOTE)]
NOT_REMOTE_OR_TERM = [unless(REMOTE + TERMINALS)]
IN_TERM = [only(TERMINALS)]
FIREFOX = [b for b in BROWSERS if "mozilla" in b]
IN_BROWSER = [only(BROWSERS)]
IN_FIREFOX = [only(FIREFOX)]
IN_FINDER = [only(FINDER)]


def key(code, mods=None, **extra):
    out = {"key_code": code}
    if mods:
        out["modifiers"] = mods
    out.update(extra)
    return out


def frm(code, mandatory=None, optional=None):
    f = {"key_code": code}
    m = {}
    if mandatory:
        m["mandatory"] = mandatory
    if optional:
        m["optional"] = optional
    if m:
        f["modifiers"] = m
    return f


def manip(from_, to, conditions=None, **extra):
    m = {"type": "basic", "from": from_, "to": to if isinstance(to, list) else [to]}
    if conditions:
        m["conditions"] = conditions
    m.update(extra)
    return m


def rule(description, manipulators):
    return {"description": description, "manipulators": manipulators}


rules = []

# AltGr characters, Danish Windows layout. AltGr is Ctrl+Alt or the right Cmd key.
ALTGR = [
    ("2", "@", key("backslash", ["left_option"])),
    ("3", "£", key("4", ["left_option"])),
    ("4", "$", key("3", ["left_option", "left_shift"])),
    ("5", "€", key("4", ["left_shift"])),
    ("e", "€", key("4", ["left_shift"])),
    ("7", "{", key("8", ["left_option", "left_shift"])),
    ("8", "[", key("8", ["left_option"])),
    ("9", "]", key("9", ["left_option"])),
    ("0", "}", key("9", ["left_option", "left_shift"])),
    ("grave_accent_and_tilde", "\\", key("7", ["left_option", "left_shift"])),
    ("equal_sign", "|", key("i", ["left_option"])),
    ("close_bracket", "~", key("close_bracket", ["left_option"])),
]
altgr_manips = []
for code, _char, out in ALTGR:
    for trigger in (["control", "option"], ["right_option"]):
        altgr_manips.append(manip(frm(code, trigger), out, NOT_REMOTE))
rules.append(rule("AltGr (Ctrl+Alt or right Cmd) + 2 3 4 5 E 7 8 9 0 < ´ ¨ => @ £ $ € € { [ ] } \\ | ~ (Danish Windows layout)",
                  altgr_manips))

# Explorer behaviour in Finder. Ctrl+X then Ctrl+V moves files, like Windows.
rules.append(rule("Finder: Ctrl+X, Ctrl+V => cut and move files (Cmd+C, Cmd+Option+V)", [
    manip(frm("x", ["control"]), [key("c", ["left_command"]), {"set_variable": {"name": "finder_cut", "value": 1}}], IN_FINDER),
    manip(frm("v", ["control"]), [key("v", ["left_command", "left_option"]), {"set_variable": {"name": "finder_cut", "value": 0}}],
          IN_FINDER + [{"type": "variable_if", "name": "finder_cut", "value": 1}]),
    manip(frm("c", ["control"]), [key("c", ["left_command"]), {"set_variable": {"name": "finder_cut", "value": 0}}], IN_FINDER),
]))
RENAMING = {"set_variable": {"name": "finder_renaming", "value": 1}}
DONE_RENAMING = {"set_variable": {"name": "finder_renaming", "value": 0}}
rules.append(rule("Finder: Enter => open (confirms while renaming), F2 => rename, Delete => trash", [
    manip(frm("return_or_enter"), [key("return_or_enter"), DONE_RENAMING],
          IN_FINDER + [{"type": "variable_if", "name": "finder_renaming", "value": 1}]),
    manip(frm("escape"), [key("escape"), DONE_RENAMING],
          IN_FINDER + [{"type": "variable_if", "name": "finder_renaming", "value": 1}]),
    manip(frm("return_or_enter"), key("o", ["left_command"]), IN_FINDER),
    manip(frm("f2", optional=["fn"]), [key("return_or_enter"), RENAMING], IN_FINDER),
    manip(frm("n", ["control", "shift"]), [key("n", ["left_command", "left_shift"]), RENAMING], IN_FINDER),
    manip(frm("delete_forward", optional=["fn"]), key("delete_or_backspace", ["left_command"]),
          IN_FINDER + [{"type": "variable_unless", "name": "finder_renaming", "value": 1}]),
    manip(frm("delete_or_backspace", ["fn"]), key("delete_or_backspace", ["left_command"]),
          IN_FINDER + [{"type": "variable_unless", "name": "finder_renaming", "value": 1}]),
]))
rules.append(rule("Finder: Alt+Enter => Get Info, Alt+Up => parent folder, Alt+Left/Right => back/forward", [
    manip(frm("return_or_enter", ["option"]), key("i", ["left_command"]), IN_FINDER),
    manip(frm("up_arrow", ["option"]), key("up_arrow", ["left_command"]), IN_FINDER),
    manip(frm("left_arrow", ["option"]), key("open_bracket", ["left_command"]), IN_FINDER),
    manip(frm("right_arrow", ["option"]), key("close_bracket", ["left_command"]), IN_FINDER),
]))

# Terminals keep Ctrl+C as interrupt; paste and copy work like Windows Terminal.
rules.append(rule("Terminals: Ctrl+V => paste, Ctrl+Shift+C/V => copy/paste (Ctrl+C stays interrupt)", [
    manip(frm("c", ["control", "shift"]), key("c", ["left_command"]), IN_TERM),
    manip(frm("v", ["control", "shift"]), key("v", ["left_command"]), IN_TERM),
    manip(frm("v", ["control"]), key("v", ["left_command"]), IN_TERM),
]))

# Browser-only Ctrl shortcuts, where the Mac equivalent is not Cmd+same key.
rules.append(rule("Browsers: Ctrl+L, Ctrl+E => address bar, Ctrl+R => reload, Ctrl+H => history, Ctrl+J => downloads, Ctrl+F5 => hard reload", [
    manip(frm("l", ["control"], ["any"]), key("l", ["left_command"]), IN_BROWSER),
    manip(frm("e", ["control"]), key("l", ["left_command"]), IN_BROWSER),
    manip(frm("r", ["control"], ["any"]), key("r", ["left_command"]), IN_BROWSER),
    # Firefox on a Mac: Cmd+Shift+H history sidebar, Cmd+J downloads. Chrome and Safari: Cmd+Y, Cmd+Option+L.
    manip(frm("h", ["control"]), key("h", ["left_command", "left_shift"]), IN_FIREFOX),
    manip(frm("j", ["control"]), key("j", ["left_command"]), IN_FIREFOX),
    manip(frm("h", ["control"]), key("y", ["left_command"]), IN_BROWSER),
    manip(frm("j", ["control"]), key("l", ["left_command", "left_option"]), IN_BROWSER),
    manip(frm("f5", ["control"], ["fn"]), key("r", ["left_command", "left_shift"]), IN_BROWSER),
    manip(frm("page_down", ["control"], ["shift"]), key("tab", ["left_control"]), IN_BROWSER),
    manip(frm("page_up", ["control"], ["shift"]), key("tab", ["left_control", "left_shift"]), IN_BROWSER),
    manip(frm("down_arrow", ["fn", "control"]), key("tab", ["left_control"]), IN_BROWSER),
    manip(frm("up_arrow", ["fn", "control"]), key("tab", ["left_control", "left_shift"]), IN_BROWSER),
]))

# Ctrl+letter => Cmd+letter everywhere except terminals and remote desktops.
CTRL_LETTERS = "abcdfgiknopstuvwx"
rules.append(rule("Ctrl+A B C D F G I K N O P S T U V W X => Cmd+same (keeps Shift, so Ctrl+Shift+T, Ctrl+Shift+N and so on work)", [
    manip(frm(c, ["control"], ["any"]), key(c, ["left_command"]), NOT_REMOTE_OR_TERM) for c in CTRL_LETTERS
]))
rules.append(rule("Ctrl+Z => undo, Ctrl+Y => redo", [
    manip(frm("z", ["control"], ["any"]), key("z", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("y", ["control"], ["any"]), key("z", ["left_command", "left_shift"]), NOT_REMOTE_OR_TERM),
]))
rules.append(rule("Ctrl+1..9 => switch tab, Ctrl+Plus / Ctrl+Minus / Ctrl+0 => zoom", [
    manip(frm(c, ["control"], ["shift"]), key(c, ["left_command"]), NOT_REMOTE_OR_TERM)
    for c in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "hyphen", "slash"]
]))

# Function keys. Physical Ctrl key is Fn, so Fn+F3/F11 behaves like a Windows laptop's Fn row.
rules.append(rule("Alt+F4 => quit app, Ctrl+F4 => close tab, F5 => reload, Fn+F3 => find next, Fn+F11 => full screen", [
    manip(frm("f4", ["option"], ["fn"]), key("q", ["left_command"]), NOT_REMOTE),
    manip(frm("f4", ["control"], ["fn"]), key("w", ["left_command"]), NOT_REMOTE),
    manip(frm("f5", optional=["any"]), key("r", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("f3", ["fn"], ["shift"]), key("g", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("f11", ["fn"]), key("f", ["left_command", "left_control"]), NOT_REMOTE),
]))

# Text navigation. Fn+Left/Right on the built-in keyboard is Home/End, as on a Windows laptop.
rules.append(rule("Home/End and Fn+Left/Right => start/end of line; Ctrl+Home/End => start/end of document", [
    manip(frm("home", ["control"], ["shift"]), key("up_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("end", ["control"], ["shift"]), key("down_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("left_arrow", ["fn", "control"], ["shift"]), key("up_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("right_arrow", ["fn", "control"], ["shift"]), key("down_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("home", optional=["shift"]), key("left_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("end", optional=["shift"]), key("right_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("left_arrow", ["fn"], ["shift"]), key("left_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
    manip(frm("right_arrow", ["fn"], ["shift"]), key("right_arrow", ["left_command"]), NOT_REMOTE_OR_TERM),
]))
rules.append(rule("Ctrl+Left/Right => word jump, Ctrl+Up/Down => plain arrows, Ctrl+Backspace/Delete => delete word", [
    manip(frm("left_arrow", ["control"], ["shift"]), key("left_arrow", ["left_option"]), NOT_REMOTE_OR_TERM),
    manip(frm("right_arrow", ["control"], ["shift"]), key("right_arrow", ["left_option"]), NOT_REMOTE_OR_TERM),
    manip(frm("up_arrow", ["control"], ["shift"]), key("up_arrow"), NOT_REMOTE_OR_TERM),
    manip(frm("down_arrow", ["control"], ["shift"]), key("down_arrow"), NOT_REMOTE_OR_TERM),
    manip(frm("delete_or_backspace", ["control"]), key("delete_or_backspace", ["left_option"]), NOT_REMOTE_OR_TERM),
    manip(frm("delete_forward", ["control"]), key("delete_forward", ["left_option"]), NOT_REMOTE_OR_TERM),
]))

# Win key.
rules.append(rule("Win+arrows => snap window (Left/Right half, Up fill, Down previous size)", [
    manip(frm("left_arrow", ["command"]), key("left_arrow", ["fn", "left_control"]), NOT_REMOTE),
    manip(frm("right_arrow", ["command"]), key("right_arrow", ["fn", "left_control"]), NOT_REMOTE),
    manip(frm("up_arrow", ["command"]), key("f", ["fn", "left_control"]), NOT_REMOTE),
    manip(frm("down_arrow", ["command"]), key("r", ["fn", "left_control"]), NOT_REMOTE),
]))
rules.append(rule("Win+L lock, Win+D/M desktop, Win+E Finder, Win+R search, Win+I settings, Win+Tab Mission Control, Win+Shift+S snip, Win+. emoji", [
    manip(frm("l", ["command"]), key("q", ["left_command", "left_control"]), NOT_REMOTE),
    manip(frm("d", ["command"]), key("f11", ["fn"]), NOT_REMOTE),
    manip(frm("m", ["command"]), key("f11", ["fn"]), NOT_REMOTE),
    manip(frm("e", ["command"]), {"shell_command": "open ~"}, NOT_REMOTE),
    manip(frm("r", ["command"]), key("spacebar", ["left_command"]), NOT_REMOTE),
    manip(frm("i", ["command"]), {"shell_command": "open -a 'System Settings'"}, NOT_REMOTE),
    manip(frm("tab", ["command"], ["shift"]), key("mission_control"), NOT_REMOTE),
    manip(frm("s", ["command", "shift"]), key("4", ["left_command", "left_control", "left_shift"]), NOT_REMOTE),
    manip(frm("period", ["command"]), key("spacebar", ["left_command", "left_control"]), NOT_REMOTE),
]))
rules.append(rule("Win key alone => Spotlight (Start menu)", [
    manip(frm("left_command", optional=["any"]), key("left_command"), NOT_REMOTE,
          to_if_alone=[key("spacebar", ["left_command"])]),
]))

rules.append(rule("Alt+Tab, Alt+Shift+Tab => switch app", [
    manip(frm("tab", ["option"], ["shift"]), key("tab", ["left_command"]), NOT_REMOTE),
]))
rules.append(rule("Ctrl+Esc => Launchpad / Apps, Ctrl+Shift+Esc => Activity Monitor", [
    manip(frm("escape", ["control", "shift"]), {"shell_command": "open -a 'Activity Monitor'"}, NOT_REMOTE),
    manip(frm("escape", ["control"]), key("launchpad"), NOT_REMOTE),
]))
rules.append(rule("Ctrl+Click => Cmd+Click (open link in new tab, select several items)", [
    manip({"pointing_button": "button1", "modifiers": {"mandatory": ["control"], "optional": ["any"]}},
          {"pointing_button": "button1", "modifiers": ["left_command"]}, NOT_REMOTE),
]))

# Keep the Danish < > fix from the original profile.
rules.append(rule("< key => < and Shift+< => > (Danish keyboard, from the original profile)", [
    manip(frm("grave_accent_and_tilde", optional=["shift"]), key("non_us_backslash")),
]))

SIMPLE_MODIFICATIONS = [
    {"from": {"apple_vendor_top_case_key_code": "keyboard_fn"}, "to": [{"key_code": "left_control"}]},
    {"from": {"key_code": "left_control"}, "to": [{"apple_vendor_top_case_key_code": "keyboard_fn"}]},
    {"from": {"key_code": "left_option"}, "to": [{"key_code": "left_command"}]},
    {"from": {"key_code": "left_command"}, "to": [{"key_code": "left_option"}]},
    {"from": {"key_code": "right_command"}, "to": [{"key_code": "right_option"}]},
]
PROFILE = {
    "name": NEW_NAME,
    "simple_modifications": SIMPLE_MODIFICATIONS,
    "complex_modifications": {"rules": rules},
    "virtual_hid_keyboard": {"keyboard_type_v2": "iso"},
}


def write_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        f.write("\n")


def export():
    here = os.path.dirname(os.path.abspath(__file__))
    write_json(os.path.join(here, "profile.json"), PROFILE)
    write_json(os.path.join(here, "windows-plus.json"), {"title": "Windows+ (Windows shortcuts on a Mac)", "rules": rules})


def install():
    path = os.path.expanduser("~/.config/karabiner/karabiner.json")
    config = {"profiles": []}
    if os.path.exists(path):
        with open(path) as f:
            config = json.load(f)
    profiles = config.setdefault("profiles", [])
    existing = next((i for i, p in enumerate(profiles) if p.get("name") == NEW_NAME), None)
    profile = dict(PROFILE, selected=bool(existing is not None and profiles[existing].get("selected")) or not profiles)
    if existing is None:
        profiles.append(profile)
    else:
        profiles[existing] = profile
    os.makedirs(os.path.dirname(path), exist_ok=True)
    write_json(path, config)
    print(f"{NEW_NAME}: {len(rules)} rules written to {path}")


if __name__ == "__main__":
    export() if "--export" in sys.argv else install()
