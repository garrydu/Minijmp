"""Plot viewer and stored plots for the main window: opening a plot
window, storing plots (by hand or automatically when a new plot replaces
one), the Plots > Stored Plots submenu, and the PDF report."""

from tkinter import Menu, Toplevel, END
import pickle
import time

from pandastable_local import plotting, dialogs
from plots import plot_viewer


def copy_figure(fig):
    """A separate copy of fig for the Stored Plots menu, made by pickling
    it. Some figures can't be pickled: on Python 3.14 a plot with text
    categories on an axis (e.g. a line plot of dates) fails, because
    matplotlib keeps an itertools.count there, which 3.14 no longer
    pickles. Then the figure itself is stored; that is safe because each
    new plot gets a new figure, so the old one isn't drawn on again."""

    try:
        return pickle.loads(pickle.dumps(fig))
    except Exception:
        return fig


def write_pdf_report(filename, plots):
    """Write the figures in plots ({name: figure}) to a PDF, one per page,
    with the name above each plot. The page is trimmed to the plot plus
    the name, so the name never covers anything."""

    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages(filename) as pdf:
        for name, fig in plots.items():
            title = fig.text(0.5, 1.0, name, ha='center', va='bottom',
                             fontsize=12, fontweight='bold')
            try:
                pdf.savefig(fig, bbox_inches='tight', pad_inches=0.3)
            finally:
                title.remove()  # leave the stored figure unchanged


class PlotStoreMixin:
    """Mixed into the main window class (MiniJMP.Minijmp). Uses its
    self.table, self.main, self.plots, self.plots_menu, self.plot_source
    and self.defaultsavedir."""

    def add_stored_plots_menu(self):
        """Put the 'Stored Plots' submenu right under 'Store plot'."""

        menu = self.plots_menu['var']
        self.stored_plots_menu = Menu(menu, tearoff=0)
        dialogs.applyStyle(self.stored_plots_menu)
        index = END
        for i in range(menu.index(END) + 1):
            if (menu.type(i) == 'command'
                    and menu.entrycget(i, 'label').strip() == 'Store plot'):
                index = i + 1
                break
        menu.insert_cascade(index, label='Stored Plots',
                            menu=self.stored_plots_menu, state='disabled')
        self.stored_plots_index = menu.index('Stored Plots')
        return

    def addPlot(self, auto=False):
        """Store the current plot so it can be re-loaded. It is listed in
        the Stored Plots submenu as 'HH:MM  <name of the dialog that made
        it>', with ' [auto]' added when it was stored automatically
        because a new plot replaced it."""

        table = self.getCurrentTable()
        pf = getattr(table, 'pf', None)
        if pf is None or getattr(pf, 'fig', None) is None:
            return
        label = time.strftime("%H:%M")
        label += "  " + (getattr(pf, 'plot_name', None) or "Plot")
        if auto:
            label += " [auto]"
        base, n = label, 2
        while label in self.plots:  # same plot type in the same minute
            label = "%s (%d)" % (base, n)
            n += 1
        self.plots[label] = copy_figure(pf.fig)

        def func(label=label):
            fig = self.plots[label]
            win = Toplevel()
            win.title(label)
            plotting.addFigure(win, fig)

        self.stored_plots_menu.add_command(label=label, command=func)
        self.plots_menu['var'].entryconfigure(
            self.stored_plots_index, state='normal')
        return

    def updatePlotsMenu(self, clear=True):
        """Clear stored plots"""

        if clear:
            self.plots = {}
        self.stored_plots_menu.delete(0, END)
        self.plots_menu['var'].entryconfigure(
            self.stored_plots_index, state='disabled')
        return

    def pdfReport(self):
        """Save all stored plots to one PDF, one plot per page, each page
        headed by the plot's name from the Stored Plots menu."""

        from tkinter import filedialog, messagebox
        if not self.plots:
            messagebox.showinfo("PDF report", "No stored plots yet.",
                                parent=self.main)
            return
        filename = filedialog.asksaveasfilename(
            parent=self.main, defaultextension='.pdf',
            initialdir=self.defaultsavedir, filetypes=[("pdf", "*.pdf")])
        if not filename:
            return
        write_pdf_report(filename, self.plots)
        return

    def plot_selected(self):
        if hasattr(self.table, 'pf') and self.table.pf is not None:
            self.addPlot(auto=True)
            self.table.pf.close()
        self._call('plotSelected')
        if getattr(self.table, 'pf', None) is not None:
            self.table.pf.plot_name = 'Plot Wizard'
        return

    def showPlotViewer(self, parent=None, figsize=(10, 7), save_last=True):
        """Create plot frame"""

        if hasattr(self.table, 'pf') and self.table.pf is not None:
            if save_last:
                self.addPlot(auto=True)
            self.table.pf.close()

        self.table.pf = plot_viewer(
            table=self.table,
            parent=parent,
            figsize=figsize)
        # Name of the dialog making this plot, for the Stored Plots menu
        self.table.pf.plot_name = getattr(self, 'plot_source', None)
        if hasattr(self.table, 'child') and self.table.child is not None:
            self.table.child.pf = self.table.pf
        return self.table.pf
