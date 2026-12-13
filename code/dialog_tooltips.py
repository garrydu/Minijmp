"""Hover tooltips for the controls of the dialog windows.

All tooltip texts of the program live in tooltips.json next to this file
(toolbar buttons and option lists too, see pandastable_local/dialogs.py).
The dialog part:
    {"shared": [{"section": ..., "label": ..., "tooltip": ...}, ...],
     "dialogs": {"<window title>": [{"section", "label", "tooltip"}, ...]}}
A control is found by the text of the label next to it (or its own text,
for check boxes and buttons) and by the titles of the frames around it
("section", outer to inner, joined by " / "). Entries for a dialog win
over shared ones, so a dialog can say something more specific.
"""
from pandastable_local.dialogs import ToolTip, tooltip_data

# Widget classes that take input and get a tooltip
CONTROLS = ('TEntry', 'Entry', 'TCombobox', 'Listbox', 'TCheckbutton',
            'Checkbutton', 'TRadiobutton', 'Radiobutton', 'TSpinbox',
            'Spinbox', 'Scale', 'TScale', 'TButton', 'Button')
LABELS = ('TLabel', 'Label')
FRAMES = ('TLabelframe', 'Labelframe')

_cache = None


def load_tooltips():
    """The tooltips file as {title or None: {(section, label): text}}
    (None holds the shared texts). Missing file: no tooltips."""
    global _cache
    if _cache is None:
        _cache = {}
        data = tooltip_data()  # code/tooltips.json, read once
        _cache[None] = {(e['section'], e['label']): e['tooltip']
                        for e in data.get('shared', [])}
        for title, entries in data.get('dialogs', {}).items():
            _cache[title] = {(e['section'], e['label']): e['tooltip']
                             for e in entries}
    return _cache


def _text(w):
    try:
        return str(w.cget('text') or '')
    except Exception:
        return ''


def _siblings(parent):
    """Children of parent in layout order (pack, else grid)."""
    sibs = parent.pack_slaves()
    if not sibs:
        sibs = sorted(parent.grid_slaves(),
                      key=lambda s: (int(s.grid_info().get('row', 0)),
                                     int(s.grid_info().get('column', 0))))
    return list(sibs)


def control_label(w):
    """(label text, label widget or None) for a control: its own text
    for check boxes and buttons, else the nearest label before it."""
    own = _text(w)
    if own and w.winfo_class() not in ('TCombobox', 'TEntry', 'Entry'):
        return own, None
    if w.winfo_class() == 'Listbox':
        # addListBox: the label sits in the list box's own frame
        for s in w.master.winfo_children():
            if s.winfo_class() in LABELS and _text(s):
                return _text(s), s
        w = w.master
    sibs = _siblings(w.master)
    if w in sibs:
        for s in reversed(sibs[:sibs.index(w)]):
            if s.winfo_class() in LABELS and _text(s):
                return _text(s), s
            if s.winfo_class() in CONTROLS:
                break
    return '', None


def control_section(w, top):
    """Titles of the labeled frames around w, outer first."""
    out = []
    p = w.master
    while p is not None and p is not top:
        if p.winfo_class() in FRAMES and _text(p):
            out.append(_text(p))
        p = p.master
    return ' / '.join(reversed(out))


def iter_controls(top):
    """(widget, section, label, label widget) for each control in top."""
    stack = list(top.winfo_children())
    while stack:
        w = stack.pop(0)
        if w.winfo_class() in CONTROLS:
            label, lw = control_label(w)
            yield w, control_section(w, top), label, lw
        stack[0:0] = w.winfo_children()


def find_tooltip(title, section, label):
    tips = load_tooltips()
    key = (section, label)
    return tips.get(title, {}).get(key) or tips.get(None, {}).get(key)


def _bind_tip(widget, control, section, title):
    """Show the tooltip of control when the mouse is over widget. The
    text is looked up on each hover, so a label renamed later (e.g. the
    parameter names of a newly chosen distribution) gets its own text."""
    tip = ToolTip(widget)

    def enter(event):
        text = find_tooltip(title, section, control_label(control)[0])
        if text:
            tip.showtip(text, event)

    widget.bind('<Enter>', enter)
    widget.bind('<Leave>', tip.hidetip)
    # A click (e.g. opening a combobox list) hides the tip; otherwise
    # the list pops up over it and the tip is left showing behind.
    widget.bind('<ButtonPress>', tip.hidetip, add='+')


def attach_tooltips(top, title):
    """Give every control in the dialog window top its tooltip (and the
    label next to it the same one). A text from the tooltips file
    replaces a tooltip the code set up itself; without one, that tooltip
    is kept. Returns the number of controls with a text from the file."""
    n = 0
    for w, section, label, lw in iter_controls(top):
        has_text = bool(find_tooltip(title, section, label))
        if w.bind('<Enter>') and not has_text:
            continue  # keep the tooltip the code gave it
        _bind_tip(w, w, section, title)
        if lw is not None and (has_text or not lw.bind('<Enter>')):
            _bind_tip(lw, w, section, title)
        n += has_text
    return n


# The table's own windows (Data and Tools menus) use the pandastable
# dialogs, which call this hook once their controls are built.
from pandastable_local import dialogs as _pt_dialogs  # noqa: E402
_pt_dialogs.TOOLTIP_HOOK = attach_tooltips
