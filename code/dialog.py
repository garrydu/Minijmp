from pandastable_local.dialogs import (
    BaseDialog, EasyListbox, FindReplaceDialog,
    apply_dialog_theme, dialog_style, listbox_colors)
from tkinter import TOP, LEFT, X, BOTH, Listbox, VERTICAL, N, S, E, W, END, EXTENDED
from tkinter import ttk
import tkinter as tk
import numpy as np
from prettytable import PrettyTable as PT
import textwrap
#  import pandas as pd
############### Own Modules ############
from utilities import is_void, get_number
from pandastable_local import util
from dialog_tooltips import attach_tooltips


class findRepDialog(FindReplaceDialog):

    def find(self):
        """Do string search. Creates a masked dataframe for results and then stores each cell
        coordinate in a list."""

        table = self.table
        df = table.model.df
        df = df.astype('object').astype('str')
        s = self.searchvar.get()
        case = self.casevar.get()
        self.search_changed = False
        self.clear()
        if s == '':
            return
        s = s if case else s.upper()
        found = df.copy()
        for y in range(df.shape[0]):
            for x in range(df.shape[1]):
                found.iloc[y, x] = False
                if is_void(df.iloc[y, x]):
                    continue
                a = str(df.iloc[y, x]) if case else str(df.iloc[y, x]).upper()
                found.iloc[y, x] = (a == s)

        table.highlighted = found
        self.coords = [(x, y) for y in range(df.shape[0])
                       for x in range(df.shape[1]) if found.iloc[y, x]]
        self.current = 0
        return

    def replace(self):
        """Replace all instances of search text"""

        table = self.table
        table.storeCurrent()
        df = table.model.df
        self.find()
        r = self.replacevar.get()
        for x, y in self.coords:
            df.iloc[y, x] = r
        table.redraw()
        self.search_changed = True
        return

    def findNext(self):
        return


class Dialogs(BaseDialog):
    def __init__(self, parent=None, df=None, title='', app=None):

        BaseDialog.__init__(self, parent, df, title)
        # Kept hidden until it is fully laid out (see fit_help_text), so
        # it doesn't appear at one size and then jump to another.
        self.main.withdraw()
        self.app = app
        self._wrap_apply()
        m = ttk.Frame(self.main)
        m.pack(side=TOP)

        self.cols = list(self.df.columns)
        self.valcols = list(
            self.df.select_dtypes(
                include=[
                    np.float64,
                    np.int32,
                    np.int64]))
        #  self.vars = OrderedDict()
        self.title = title
        self.add_window_help(m)
        self.createWidgets(m)
        self.buttonsFrame()
        attach_tooltips(self.main, title)  # texts from tooltips.json
        apply_dialog_theme(self.main)
        self.fit_help_text()
        self.main.deiconify()
        try:
            self.main.grab_set()  # again, after being hidden
        except tk.TclError:
            pass
        return

    def fit_help_text(self):
        """Wrap the help text to the width the controls give the window
        (at least 400 px), so it fills the window without making it wider.
        Done once while the window is hidden: rewrapping after it is shown
        resized it on screen, and macOS drew it cut off for a moment."""
        w = getattr(self, 'help_label', None)
        if w is None:
            return
        w.configure(wraplength=1)  # narrowest: the controls set the width
        self.main.update_idletasks()
        f, m = w.master, w.master.master
        frame_extra = f.winfo_reqwidth() - w.winfo_reqwidth()
        width = m.winfo_reqwidth() - 4 - frame_extra  # 4: f's padx
        w.configure(wraplength=max(400, width - 4))  # keep off the edge
        return

    def add_window_help(self, m):
        f = ttk.LabelFrame(m, text='')
        f.pack(side=TOP, fill=BOTH, padx=2)
        txt = self.app.dialog_help_msg(key=self.title)
        #  print("Receive txt", txt)
        if len(txt) == 0:
            return
        txt = txt + " [Click HELP for more info.]"
        # The wrap width is set by fit_help_text once all controls exist.
        w = ttk.Label(
            f,
            anchor="w",
            justify=LEFT,
            wraplength=400,
            text=txt)
        w.pack(side=TOP, fill=BOTH, padx=3, pady=3)
        self.help_label = w
        return

    def help(self):
        self.app.online_documentation(key=self.title)
        return

    def buttonsFrame(self):
        bf = ttk.Frame(self.main)
        bf.pack(side=TOP, fill=BOTH)
        ttk.Button(bf, text="OK", command=self.ok).pack(
            side=LEFT, fill=X, expand=1, pady=2)
        ttk.Button(bf, text="Cancel", command=self.quit).pack(
            side=LEFT, fill=X, expand=1, pady=2)
        ttk.Button(bf, text="Help", command=self.help).pack(
            side=LEFT, fill=X, expand=1, pady=2)
        return

    def ok(self):
        self.quit()
        self.apply()
        return

    def _wrap_apply(self):
        """While apply() runs, tell the app which dialog is plotting, so
        a stored plot can be named after it (see MiniJMP.addPlot)."""
        apply = self.apply

        def named_apply(*args, **kwargs):
            if self.app is None:
                return apply(*args, **kwargs)
            self.app.plot_source = self.title
            try:
                return apply(*args, **kwargs)
            finally:
                self.app.plot_source = None
        self.apply = named_apply

    def add_xy_plot_settings(self, m):
        self.add_x_plot_settings(m)
        self.add_y_plot_settings(m)
        self.add_misc_plot_settings(m)
        return

    def add_x_plot_settings(self, m):
        self.xlabel = tk.StringVar(value="")
        self.x_min = tk.StringVar(value="Auto")
        self.x_max = tk.StringVar(value="Auto")

        master = ttk.LabelFrame(m, text='X Axis')
        master.pack(side=TOP, fill=BOTH, padx=2)
        ttk.Label(master, text="Label").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.xlabel, width=15).pack(
            side=LEFT, padx=2, pady=2)
        ttk.Label(master, text="Min").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.x_min, width=5).pack(
            side=LEFT, padx=2, pady=2)
        ttk.Label(master, text="Max").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.x_max, width=5).pack(
            side=LEFT, padx=2, pady=2)
        return

    def add_y_plot_settings(self, m):
        self.ylabel = tk.StringVar(value="")
        self.y_min = tk.StringVar(value="Auto")
        self.y_max = tk.StringVar(value="Auto")

        master = ttk.LabelFrame(m, text='Y Axis')
        master.pack(side=TOP, fill=BOTH, padx=2)
        ttk.Label(master, text="Label").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.ylabel, width=15).pack(
            side=LEFT, padx=2, pady=2)
        ttk.Label(master, text="Min").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.y_min, width=5).pack(
            side=LEFT, padx=2, pady=2)
        ttk.Label(master, text="Max").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.y_max, width=5).pack(
            side=LEFT, padx=2, pady=2)
        return

    def add_misc_plot_settings(self, m):
        self.grid = tk.BooleanVar(value=False)
        self.show_legend = tk.BooleanVar(value=False)
        self.ax_margin = tk.DoubleVar(value=0.1)

        master = ttk.LabelFrame(m, text='Plot Setting')
        master.pack(side=TOP, fill=BOTH, padx=2)
        ttk.Checkbutton(master, text='Show Grid',
                        variable=self.grid).pack(side=LEFT, padx=2, pady=2)
        ttk.Checkbutton(master, text='Show Legend',
                        variable=self.show_legend).pack(side=LEFT, padx=2, pady=2)
        ttk.Label(master, text="Margin").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.ax_margin, width=5).pack(
            side=LEFT, padx=2, pady=2)
        return

    def add_alpha(self, m):
        self.alpha = tk.DoubleVar(value=0.05)
        master = ttk.LabelFrame(m, text='Alpha for CI and etc.')
        master.pack(side=TOP, fill=BOTH, padx=2)
        ttk.Label(master, text="Alpha").pack(side=LEFT, fill=X, padx=2)
        ttk.Entry(master, textvariable=self.alpha, width=5).pack(
            side=LEFT, padx=2, pady=2)
        return

    def get_plot_settings(self):
        self.get_x_plot_settings()
        self.get_y_plot_settings()
        self.get_misc_plot_settings()
        return

    def get_x_plot_settings(self):
        self.x_max = get_number(self.x_max)
        self.x_min = get_number(self.x_min)
        self.xlabel = None if self.xlabel.get() == "" else self.xlabel.get()
        return

    def get_y_plot_settings(self):
        self.y_max = get_number(self.y_max)
        self.y_min = get_number(self.y_min)
        self.ylabel = None if self.ylabel.get() == "" else self.ylabel.get()
        return

    def get_misc_plot_settings(self):
        self.ax_margin = self.ax_margin.get()
        self.show_legend = self.show_legend.get()
        self.grid = self.grid.get()
        return

    def update_vars(self):
        """ Do nothing, can be updated """
        return

    ERROR_WIDTH = 60  # characters per line inside the ERROR box

    def error(self, msg=None):
        if msg is None:
            return
        # Wrap long messages so the box fits in the output window; keep the
        # message's own line breaks.
        lines = []
        for line in str(msg).splitlines() or [""]:
            lines += textwrap.wrap(line, self.ERROR_WIDTH) or [""]
        t = PT()
        t.field_names = ["ERROR"]
        t.add_row(["\n".join(lines)])
        if len(lines) > 1:
            t.align["ERROR"] = "l"  # wrapped text reads better left-aligned
        self.app.print("\n" + str(t))
        return


class superEasyListbox(EasyListbox):
    def __init__(
            self,
            parent,
            width,
            height,
            yscrollcommand,
            listItemSelected):
        self._listItemSelected = listItemSelected
        Listbox.__init__(self, parent,
                         width=width, height=height,
                         yscrollcommand=yscrollcommand,
                         selectmode=EXTENDED, exportselection=0)
        util.listbox_command_click(self)  # Cmd-click to toggle on macOS
        self.bind("<<ListboxSelect>>", self.triggerListItemSelected)
        try:
            style = dialog_style(self.winfo_toplevel())
            self.configure(**listbox_colors(style))
        except Exception:
            self.configure(background='white', foreground='black',
                           selectbackground='#0174DF',
                           selectforeground='white')
        return


def addListBox(parent, values=[], width=10, height=6, label=''):
    """Add an EasyListBox"""

    frame = ttk.Frame(parent)
    ttk.Label(frame, text=label).grid(row=0)
    yScroll = ttk.Scrollbar(frame, orient=VERTICAL)
    yScroll.grid(row=1, column=1, sticky=N + S)

    def listItemSelected(index):
        return index
    lbx = superEasyListbox(frame, width, height, yScroll.set, listItemSelected)
    lbx.grid(row=1, column=0, sticky=N + S + E + W)
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(0, weight=1)
    yScroll["command"] = lbx.yview
    for i in values:
        lbx.insert(END, i)
    return frame, lbx
