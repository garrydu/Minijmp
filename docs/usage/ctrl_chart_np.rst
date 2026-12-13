Control Chart NP
=====================

An NP control chart is a statistical process control tool used to monitor the number of nonconforming units when data is collected in subgroups. 

N here stands for the number of units in each subgroup, and P stands for the proportion of nonconforming units. Their product is the number of nonconforming units. The NP chart is recommended when the sample size is constant, and it is particularly useful for monitoring processes where the quality characteristic is a binary outcome (e.g., pass/fail, yes/no).

To perform the study, choose Quality > Control Chart NP:

.. image:: images/ctrl_chart_np.png
   :align: center
   :scale: 35 %

- **Input Column**

  - **Y, n Defective**: The column containing the counts of defective units (or events) to monitor. The values should be integers in chronological order.
  - **Grouping By**: Specify how to group the data into subgroups, either by a fixed subgroup size or by a column containing subgroup identifiers.

    - **Size**: Specify the number of observations in each subgroup.
    - **ID Col.**: Select a column containing subgroup identifiers. The values in the column should be categorical.

- **X Axis Settings**:

  - **X Label**: The label for the x-axis. By default, the label is the name of the measurement data column.
  - **Axis Label Column**: By default, the x-axis ticks will be labeled with the numerical order of the data points. To specify custom labels (for example, production time), select the column containing the information. The label column should have the same number of data points as the measurement column.
  - **Max Axes Labels**: When there are many data points, use this setting to limit how many x-axis tick labels are displayed.
  - **Slant Labels 45deg**: Use this setting to slant the x-axis tick labels by 45 degrees to improve readability.

- **Y Axis Settings**:

  - **Y Label**: Customize the y-axis labels. 
  - **Y Ref Lines**: Additional reference lines to be displayed on the charts. Separate multiple values with commas.

The NP control chart aligns with JMP 19 and Minitab 22.

Use an NP control chart when the events in the trials are independent and the probability of the event occurring is constant. The most common use case is monitoring the number of defective units in a production process, where each unit has the same probability of being defective. For example, if a part is produced in batches of 50, the chart monitors the number of defective parts in each batch.

The NP chart is appropriate when the sample size is constant. When the sample size is not constant, the P chart is more appropriate. The software can still calculate the control limits for the NP chart based on the average sample size, but using the NP chart in this case is not recommended.

The control limit formulas of both the NP and P charts use only the standard deviation of the binomial distribution.

- P chart: :math:`\bar{p} \pm 3\sqrt{\frac{\bar{p}(1-\bar{p})}{n_i}}`
- NP chart: :math:`n_i\bar{p} \pm 3\sqrt{n_i\bar{p}(1-\bar{p})}`

Here :math:`\sqrt{p(1-p)/n}` is the exact standard deviation of a binomial proportion, so no normal approximation is needed. However, the meaning of "3 sigma" does depend on the normal approximation.

The :math:`3\sigma` limit is an empirical convention established by Shewhart. Only when the distribution is approximately normal does it correspond to a false alarm rate of about 0.27% for an in-control process, with 0.135% on each side. The binomial distribution approaches the normal distribution only when :math:`np` is large; a common rule of thumb is :math:`np \ge 5` and :math:`n(1-p) \ge 5`. When :math:`np` is small, the distribution is right-skewed. As a result, the lower limit is often calculated as a negative number and truncated to 0, so the chart essentially loses its ability to signal on the low side. The actual false alarm rate on the high side is also greater than 0.135%, because the right tail is heavier than that of the normal distribution.

A sample data set is provided. Choose to import a CSV file from the `File` menu, and select the `np_p_chart.csv` file. Select `Quality > Control Chart NP` to perform the study. Select `Defective_const` as the `Y, n Defective` column, and leave `200` as the `Size` of each subgroup. You can also experiment with the X and Y axis settings. The output chart is shown below.

.. image:: images/ctrl_chart_np2.png
   :align: center
   :scale: 35 %


For chart interpretation, please refer to the `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ help page.


