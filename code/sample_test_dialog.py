import tkinter as tk
from tkinter import TOP, BOTH, LEFT, X, ttk
###################################
#  from pandastable_local.dialogs import addListBox
########### Own Modules ###########
from dialog import Dialogs, addListBox
from utilities import number_list, get_number, event_count, number_2lists
from t_test import t_test_1sample, z_test_1sample, t_test_2samples, paired_t_test
from chi_sq import var_1sample, multi_pop_var_test
from proportion_test import prop_test_1sample, prop_2sample


class Mean1SampleDialog(Dialogs):
    def createWidgets(self, m):
        """Create a set of grp-agg-func options together"""
        #  w = ttk.Label(
        #      m, anchor="e", justify=LEFT, wraplength=300,
        #      text="Calculated probability of the population where the samples came " +
        #      "from has its mean equal to the hypothesized mean. When hypothesized " +
        #      "standard deviation given, Z-test will be performed, otherwise, " +
        #      "t-test will be performed.")
        #  w.pack(side=TOP, fill=BOTH, padx=2)
        f = ttk.LabelFrame(m, text='Sample Values')
        f.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)

        master = ttk.LabelFrame(m, text='Summarized Data (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.sample_mean = tk.StringVar(value="")
        self.sample_std = tk.StringVar(value="")
        self.sample_n = tk.StringVar(value="")
        w = ttk.Label(master, text="N")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_n, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_std, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Mean")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_mean, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Hypothesis Test')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.u0 = tk.StringVar(value="")
        w = ttk.Label(master, text="Mean")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.u0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        self.add_alpha(m)
        return

    def apply(self):
        mean = get_number(self.sample_mean)
        std = get_number(self.sample_std)
        n = get_number(self.sample_n)
        u0 = get_number(self.u0)
        alpha = get_number(self.alpha)
        summarized = None not in (mean, std, n)

        if u0 is None:
            self.error(msg="Hypothesized Mean is empty or not a number.")
            return
        if not summarized and len(self.xvar.get()) == 0:
            self.error(msg="Select a sample column, or fill in all of "
                       "N, Std Dev and Mean under Summarized Data.")
            return

        if summarized:
            x = []
        else:
            x = number_list(self.df[self.xvar.get()],
                            col_name=self.xvar.get(),
                            print_out=True, print_port=self.app.print)
            mean = std = n = None
        t_test_1sample(x, u0, print_out=True,
                       sample_mean=mean, sample_n=n,
                       sample_std=std, alpha=alpha,
                       print_port=self.app.print)
        return


class Mean1SampleZDialog(Dialogs):
    def createWidgets(self, m):
        f = ttk.LabelFrame(m, text='Sample Values')
        f.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)

        master = ttk.LabelFrame(m, text='Summarized Data (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.sample_mean = tk.StringVar(value="")
        self.sample_n = tk.StringVar(value="")
        w = ttk.Label(master, text="N")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_n, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Mean")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_mean, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Hypothesis Test')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.u0 = tk.StringVar(value="")
        self.s0 = tk.StringVar(value="")
        w = ttk.Label(master, text="Mean")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.u0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        master = ttk.LabelFrame(m, text='Known Value')
        master.pack(side=TOP, fill=BOTH, padx=2)
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.s0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        self.add_alpha(m)
        return

    def apply(self):
        mean = get_number(self.sample_mean)
        n = get_number(self.sample_n)
        u0 = get_number(self.u0)
        s0 = get_number(self.s0)
        summarized = None not in (mean, n)

        if u0 is None:
            self.error(msg="Hypothesized Mean is empty or not a number.")
            return
        if s0 is None:
            self.error(msg="Known Std Dev is empty or not a number.")
            return
        if not summarized and len(self.xvar.get()) == 0:
            self.error(msg="Select a sample column, or fill in both "
                       "N and Mean under Summarized Data.")
            return

        if summarized:
            x = []
        else:
            x = number_list(self.df[self.xvar.get()],
                            col_name=self.xvar.get(),
                            print_out=True, print_port=self.app.print)
            mean = n = None
        alpha = get_number(self.alpha)
        z_test_1sample(x, u0, s0, print_out=True,
                       sample_mean=mean, sample_n=n,
                       alpha=alpha,
                       print_port=self.app.print)
        return


class Var1SampleDialog(Dialogs):
    def createWidgets(self, m):
        """Create a set of grp-agg-func options together"""
        f = ttk.LabelFrame(m, text='Sample Values')
        f.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)

        master = ttk.LabelFrame(m, text='Summarized Data (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.sample_n = tk.StringVar(value="")
        self.sample_std = tk.StringVar(value="")
        w = ttk.Label(master, text="N")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_n, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.sample_std, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Hypothesis Test')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.s0 = tk.StringVar(value="")
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.s0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        self.add_alpha(m)
        return

    def apply(self):
        std = get_number(self.sample_std)
        n = get_number(self.sample_n)
        s0 = get_number(self.s0)
        alpha = get_number(self.alpha)
        summarized = None not in (std, n)

        if s0 is None:
            self.error(msg="Hypothesized Std Dev is empty or not a number.")
            return
        if not summarized and len(self.xvar.get()) == 0:
            self.error(msg="Select a sample column, or fill in both "
                       "N and Std Dev under Summarized Data.")
            return

        if summarized:
            x = None
        else:
            x = number_list(self.df[self.xvar.get()],
                            col_name=self.xvar.get(),
                            print_out=True, print_port=self.app.print)
            std = n = None
        var_1sample(data=x, s0=s0, print_out=True,
                    sample_n=n, sample_std=std, alpha=alpha,
                    print_port=self.app.print)
        return


class Mean2SampleDialog(Dialogs):
    def createWidgets(self, m):
        """Create a set of grp-agg-func options together"""
        master = ttk.LabelFrame(m, text='Sample Values')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        self.yvar = tk.StringVar(value="")
        w = ttk.Label(master, text="Sample 1")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Combobox(
            master, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)
        w = ttk.Label(master, text="Sample 2")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Combobox(
            master, values=self.cols, textvariable=self.yvar,
            width=14)
        w.pack(side=LEFT, padx=2)

        f = ttk.LabelFrame(m, text='Summarized Data (Overriding)')
        f.pack(side=TOP, fill=BOTH, padx=2)
        master = ttk.LabelFrame(f, text='Sample 1')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.u1 = tk.StringVar(value="")
        self.s1 = tk.StringVar(value="")
        self.n1 = tk.StringVar(value="")
        w = ttk.Label(master, text="N")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.n1, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.s1, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Mean (u1)")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.u1, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        master = ttk.LabelFrame(f, text='Sample 2')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.u2 = tk.StringVar(value="")
        self.s2 = tk.StringVar(value="")
        self.n2 = tk.StringVar(value="")
        w = ttk.Label(master, text="N")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.n2, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Std Dev")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.s2, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Mean (u2)")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.u2, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Hypothesis Test')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.d0 = tk.StringVar(value="0")
        w = ttk.Label(master, text="u2 - u1 = ")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.d0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        self.pooled = tk.BooleanVar(value=False)
        w = ttk.Checkbutton(master, text=' Assume Equal Variances',
                           variable=self.pooled)
        w.pack(side=LEFT, padx=2, pady=2)

        self.add_alpha(m)
        return

    def apply(self):
        if len(self.xvar.get()) > 0:
            x = number_list(self.df[self.xvar.get()],
                            col_name=self.xvar.get(),
                            print_out=True, print_port=self.app.print)
        else:
            x = None

        if len(self.yvar.get()) > 0:
            y = number_list(self.df[self.yvar.get()],
                            col_name=self.yvar.get(),
                            print_out=True, print_port=self.app.print)
        else:
            y = None

        u1 = get_number(self.u1)
        s1 = get_number(self.s1)
        n1 = get_number(self.n1)
        u2 = get_number(self.u2)
        s2 = get_number(self.s2)
        n2 = get_number(self.n2)
        d0 = get_number(self.d0)

        alpha = get_number(self.alpha)
        pooled = self.pooled.get()

        t_test_2samples(l1=x, l2=y, print_out=True,
                        u1=u1, u2=u2, s1=s1, s2=s2,
                        n1=n1, n2=n2,
                        d0=d0 if d0 is not None else 0,
                        alpha=alpha, pooled=pooled,
                        print_port=self.app.print)
        return


class PairedTDialog(Dialogs):
    def createWidgets(self, m):
        master = ttk.LabelFrame(m, text='Sample Values')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        self.yvar = tk.StringVar(value="")
        w = ttk.Label(master, text="Sample 1")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Combobox(
            master, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)
        w = ttk.Label(master, text="Sample 2")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Combobox(
            master, values=self.cols, textvariable=self.yvar,
            width=14)
        w.pack(side=LEFT, padx=2)

        master = ttk.LabelFrame(
            m, text='Hypothesized mean of the differences')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.d0 = tk.StringVar(value="0")
        w = ttk.Label(master, text="Sample 1 - Sample 2")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.d0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        self.add_alpha(m)
        return

    def apply(self):
        # An empty box means the default difference of 0; anything else must
        # be a number.
        if self.d0.get().strip() == "":
            u0 = 0.0
        else:
            u0 = get_number(self.d0)
            if u0 is None:
                self.error(msg="Hypothesized mean of the differences must "
                           "be a number.")
                return

        if len(self.xvar.get()) > 0 and len(self.yvar.get()) > 0:
            x, y = number_2lists(self.df[self.xvar.get()], self.df[self.yvar.get()],
                                 col_name2=self.yvar.get(),
                                 col_name1=self.xvar.get(),
                                 print_out=True, print_port=self.app.print)
        else:
            self.error(msg="Invalid sample values received.")
            return
        #      x = number_list(self.df[self.xvar.get()],
        #                      col_name=self.xvar.get(),
        #                      print_out=True, print_port=self.app.print)
        #  else:
        #      x = None
        #
        #  if len(self.yvar.get()) > 0:
        #      y = number_list(self.df[self.yvar.get()],
        #                      col_name=self.yvar.get(),
        #                      print_out=True, print_port=self.app.print)
        #  else:
        #      y = None

        alpha = get_number(self.alpha)

        paired_t_test(l1=x, l2=y, print_out=True,
                      alpha=alpha, u0=u0,
                      print_port=self.app.print)
        return


class MultiVarDialog(Dialogs):
    def createWidgets(self, m):
        f = ttk.LabelFrame(m, text='Variables')
        f.pack(side=TOP, fill=BOTH, padx=2)
        w, self.grpvar = addListBox(
            f, values=self.cols, width=20, label='columns')
        w.pack(side=LEFT, fill=X, padx=10)

        self.add_alpha(m)
        return

    def ok(self):
        self.grpcols = self.grpvar.getSelectedItem()
        self.quit()
        self.apply()
        return

    def apply(self):

        data = []
        for col in self.grpcols:
            data.append(
                number_list(
                    self.df[col],
                    col_name=col,
                    print_out=True,
                    print_port=self.app.print))
        try:
            alpha = self.alpha.get()
        except BaseException:
            alpha = 0.05

        try:
            multi_pop_var_test(data, self.grpcols, print_out=True,
                               print_port=self.app.print,
                               alpha=alpha)
        except ValueError as e:
            self.error(str(e))
        return


class Prop1SDialog(Dialogs):
    def createWidgets(self, m):
        f = ttk.LabelFrame(m, text='Sample Values')
        f.pack(side=TOP, fill=BOTH, padx=2)
        w = ttk.Label(f, text="Sample")
        w.pack(side=LEFT, fill=X, padx=2)
        self.xvar = tk.StringVar(value="")
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)
        w = ttk.Label(f, text="Name of Event")
        w.pack(side=LEFT, fill=X, padx=2)
        self.event_name = tk.StringVar(value="")
        w = ttk.Entry(f, textvariable=self.event_name, width=15)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Summarized Data (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.ttl_cnt = tk.StringVar(value="")
        self.event_cnt = tk.StringVar(value="")
        w = ttk.Label(master, text="Number of events")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.event_cnt, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Number of trials")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.ttl_cnt, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Hypothesis Test')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.p0 = tk.DoubleVar(value=0.5)
        w = ttk.Label(master, text="Hypothesized proportion")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.p0, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        self.add_alpha(m)
        return

    def apply(self):
        if len(self.xvar.get()) > 0:
            x = list(self.df[self.xvar.get()])
        else:
            x = None

        p0 = get_number(self.p0)
        event_cnt = get_number(self.event_cnt)
        ttl_cnt = get_number(self.ttl_cnt)
        event_name = self.event_name.get()
        alpha = get_number(self.alpha)

        if event_cnt is None or ttl_cnt is None:
            if x is None:
                return
            ttl_cnt, event_cnt = event_count(x, event_name)

        if p0 is None:
            return

        prop_test_1sample(N=int(ttl_cnt), events=int(event_cnt),
                          p0=p0, alpha=alpha, print_out=True,
                          print_port=self.app.print)
        return


class Prop2SDialog(Dialogs):
    def createWidgets(self, m):
        f = ttk.LabelFrame(m, text='Sample 1')
        f.pack(side=TOP, fill=BOTH, padx=2)
        self.xvar = tk.StringVar(value="")
        w = ttk.Label(f, text="Col.")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.xvar,
            width=14)
        w.pack(side=LEFT, padx=2)
        self.event_name = tk.StringVar(value="")
        w = ttk.Label(f, text="Name of Event")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(f, textvariable=self.event_name, width=15)
        w.pack(side=LEFT, padx=2, pady=2)

        f = ttk.LabelFrame(m, text='Sample 2')
        f.pack(side=TOP, fill=BOTH, padx=2)
        w = ttk.Label(f, text="Col.")
        w.pack(side=LEFT, fill=X, padx=2)
        self.yvar = tk.StringVar(value="")
        w = ttk.Combobox(
            f, values=self.cols, textvariable=self.yvar,
            width=14)
        w.pack(side=LEFT, padx=2)
        self.event_name2 = tk.StringVar(value="")
        w = ttk.Label(f, text="Name of Event")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(f, textvariable=self.event_name2, width=15)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Summarized Sample 1 (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.ttl_cnt = tk.StringVar(value="")
        self.event_cnt = tk.StringVar(value="")
        w = ttk.Label(master, text="Number of events")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.event_cnt, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Number of trials")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.ttl_cnt, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        master = ttk.LabelFrame(m, text='Summarized Sample 2 (Overriding)')
        master.pack(side=TOP, fill=BOTH, padx=2)
        self.ttl_cnt2 = tk.StringVar(value="")
        self.event_cnt2 = tk.StringVar(value="")
        w = ttk.Label(master, text="Number of events")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.event_cnt2, width=5)
        w.pack(side=LEFT, padx=2, pady=2)
        w = ttk.Label(master, text="Number of trials")
        w.pack(side=LEFT, fill=X, padx=2)
        w = ttk.Entry(master, textvariable=self.ttl_cnt2, width=5)
        w.pack(side=LEFT, padx=2, pady=2)

        self.add_alpha(m)
        return

    def apply(self):
        if len(self.xvar.get()) > 0:
            x = list(self.df[self.xvar.get()])
        else:
            x = None
        if len(self.yvar.get()) > 0:
            y = list(self.df[self.yvar.get()])
        else:
            y = None
        event_cnt = get_number(self.event_cnt)
        ttl_cnt = get_number(self.ttl_cnt)
        event_cnt2 = get_number(self.event_cnt2)
        ttl_cnt2 = get_number(self.ttl_cnt2)
        event_name = self.event_name.get()
        event_name2 = self.event_name2.get()
        alpha = get_number(self.alpha)

        if event_cnt is None or ttl_cnt is None:
            if x is None:
                self.error("Sample 1 is missing: choose a column, or enter"
                           " the number of events and trials.")
                return
            ttl_cnt, event_cnt = event_count(x, event_name)

        if event_cnt2 is None or ttl_cnt2 is None:
            if y is None:
                self.error("Sample 2 is missing: choose a column, or enter"
                           " the number of events and trials.")
                return
            ttl_cnt2, event_cnt2 = event_count(y, event_name2)

        prop_2sample(n1=int(ttl_cnt), e1=int(event_cnt),
                     n2=int(ttl_cnt2), e2=int(event_cnt2),
                     alpha=alpha, print_out=True,
                     print_port=self.app.print)
        return
