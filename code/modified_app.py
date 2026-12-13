from tkinter import Toplevel, Label, CENTER, LEFT
import pandas as pd
import matplotlib
import scipy
import statsmodels
import prettytable
import seaborn
import platform
from version import __version__
import os
from PIL import Image, ImageTk
##############
from pandastable_local.app import DataExplore
from pandastable_local.dialogs import getParentGeometry
#### Own Modules ####
from help_link import help_link, help_window


class Minijmp_pre(DataExplore):
    def online_documentation(self, event=None, key=""):
        """Open the online documentation"""
        import webbrowser
        link = help_link(key)
        print("Open help link by browser:", link)
        webbrowser.open(link, autoraise=1)
        return

    def dialog_help_msg(self, event=None, key=""):
        txt = help_window(key)
        #  print("App got txt", txt)
        return txt

    def about(self):
        """About dialog"""

        abwin = Toplevel()
        x, y, w, h = getParentGeometry(self.main)
        abwin.geometry('+%d+%d' % (x + w / 2 - 200, y + h / 2 - 200))
        abwin.title('About')
        abwin.transient(self)
        abwin.grab_set()
        abwin.resizable(width=False, height=False)
        abwin.configure(background=self.bg)
        # Through PIL, like the main window icon: Tk 8.5 (Python 3.9 on
        # macOS) cannot read PNG files itself.
        logo = ImageTk.PhotoImage(Image.open(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "icon.png")))
        label = Label(abwin, image=logo, anchor=CENTER)
        label.image = logo
        label.grid(row=0, column=0, sticky='ew', padx=4, pady=4)
        pandasver = pd.__version__
        pythonver = platform.python_version()
        mplver = matplotlib.__version__
        scipyver = scipy.__version__
        smver = statsmodels.__version__
        ptver = prettytable.__version__
        sbver = seaborn.__version__
        # The running Tk (a second tk.Tk() just to read it is risky on
        # macOS with Tk 9, and printed the version to the terminal).
        tkver = abwin.tk.call("info", "patchlevel")

        text = 'Minijmp\n'\
            + 'version ' + __version__ + '\n'\
            + 'Copyright (C) G.Du 2024-\n'
        tmp = Label(abwin, text=text, anchor=CENTER, justify=CENTER)
        tmp.grid(row=1, column=0, sticky='news', pady=2, padx=4)
        text = 'This program is free software; you can redistribute it and/or\n'\
            + 'modify it under the terms of the GNU General Public License\n'\
            + 'as published by the Free Software Foundation; either version 3\n'\
            + 'of the License, or (at your option) any later version.\n'\
            + """
This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied
warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public
License along with this program. If not, write to

   The Free Software Foundation, Inc.
   51 Franklin Street, Fifth Floor
   Boston, MA 02110-1335  USA
""" \
            + '\nUsing: \n'\
            + 'DataExplore 0.13 D. Farrell\n' \
            + 'Python v%s, Tk v%s\n' % (pythonver, tkver)\
            + 'pandas v%s, matplotlib v%s\n' % (pandasver, mplver) \
            + 'Scipy v%s, Statsmodels v%s\n' % (scipyver, smver)\
            + 'PrettyTable v%s, Seaborn v%s\n' % (ptver, sbver)\
            + """
Calibration:
Every statistic gives the same result as JMP 17, Minitab 20, or
both (they do not always agree with each other). Where they differ,
the help page of each function says which one MiniJMP follows.
For example, Fit Distributions: normal and exponential estimates
as both, likelihood measures as JMP, Anderson-Darling p-values
as Minitab.
"""

        # for line in text:
        tmp = Label(abwin, text=text, anchor='w', justify=LEFT)
        tmp.grid(row=2, column=0, sticky='w', pady=2, padx=4)

        return
