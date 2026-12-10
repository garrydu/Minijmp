import seaborn as sb
import numpy as np
from matplotlib import pyplot as plt
from utilities import set_axis_range


def add_fig_legend_best_loc(ax, fig):
    #  ax.legend(loc='best')  # 'upper left', bbox_to_anchor=(1, 0.8))
    # Add a legend with automatic placement
    legend = ax.legend(loc='best')

    # Get the position of the legend in figure coordinates
    bbox = legend.get_bbox_to_anchor().transformed(fig.transFigure.inverted())
    # Remove the ax legend
    legend.remove()
    # add the fig one at the previous ax legend loc
    fig.legend(loc='upper left', bbox_to_anchor=bbox)
    return


def histo_xy(xlabel=None, x_max=None, x_min=None, grid=False,
             ylabel=None, y_max=None, y_min=None,
             ax_margin=0.1, ax=None, **kwargs):

    if ax is None:
        fig, ax = plt.subplots()
    sb.histplot(ax=ax, zorder=2, **kwargs)
    # Margin pads the Auto ends of both axes; typed Min / Max win.
    set_axis_range(ax, ax_margin, x_min, x_max, axis='x')
    set_axis_range(ax, ax_margin, y_min, y_max, axis='y')
    if ylabel is not None:
        ax.set_ylabel(ylabel)
    if xlabel is not None:
        ax.set_xlabel(xlabel)
    if grid:
        ax.grid(grid, zorder=1)
    return


def histo_full(xlabel=None, x_max=None, x_min=None, grid=False,
               ax_margin=0.1, ax=None, **kwargs):

    if ax is None:
        fig, ax = plt.subplots()
    sb.histplot(ax=ax, zorder=2, **kwargs)
    # Margin pads the Auto ends of the X axis (the count axis keeps
    # starting at 0); typed Min / Max win.
    set_axis_range(ax, ax_margin, x_min, x_max, axis='x')
    if xlabel is not None:
        ax.set_xlabel(xlabel)
    if grid:
        ax.grid(grid, zorder=1)
    return


def histo_n_fit(df=None, xkey=None,
                xlabel=None, x_max=None, x_min=None,
                bins='auto', binwidth=None,
                stat='count', rv=None, ax=None, fig=None,
                ax_margin=0.1, legend=False, grid=False,
                fill_color='lightblue', edge_color='k',
                fit_color='k'
                ):
    if df is None or xkey is None:
        return

    if ax is None:
        fig, ax = plt.subplots()

    # Blank cells come in as NaN; min()/max() return NaN when the first
    # value is NaN, so use only the finite numbers for the axis range.
    x = []
    for v in df[xkey]:
        try:
            v = float(v)
        except (TypeError, ValueError):
            continue
        if np.isfinite(v):
            x.append(v)
    if not x:
        raise ValueError("No valid numbers in column %s." % xkey)
    if x_min is None:
        x_min = min(x) - (max(x) - min(x)) * ax_margin
    if x_max is None:
        x_max = max(x) + (max(x) - min(x)) * ax_margin
    ax.set_xlim(left=x_min, right=x_max)
    if grid:
        ax.grid(grid, zorder=1)

    sb.histplot(data=df, x=xkey, ax=ax, zorder=2,
                color=fill_color, edgecolor=edge_color, linewidth=1,
                stat=stat, bins=bins, binwidth=binwidth,
                legend=False,
                label=xkey if xlabel is None else xlabel)
    if rv is not None:
        ax2 = ax.twinx()
        sb.histplot(data=df, x=xkey, ax=ax2, alpha=0, edgecolor=None,
                    #  color='lightblue', edgecolor='k', linewidth=1,
                    stat='density', bins=bins, binwidth=binwidth,
                    legend=False)
        rvx = np.linspace(x_min, x_max, 100)
        rvy = rv.pdf(rvx)
        ax2.plot(rvx, rvy, color=fit_color, linewidth=2, label="Fitted Dist.",
                 zorder=3)

    if xlabel is not None:
        ax.set_xlabel(xlabel)

    if legend:
        add_fig_legend_best_loc(ax=ax, fig=fig)

    return
