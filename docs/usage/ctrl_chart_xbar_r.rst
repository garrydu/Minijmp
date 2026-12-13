Control Chart X Bar/R
=====================

An Xbar/R control chart, also known as the X-bar and R chart, is a statistical process control tool used to monitor processes where data is collected in subgroups. The X-bar chart monitors the mean of the subgroups, while the R chart monitors the range within each subgroup.

Unlike the I/MR control chart, which is designed for data collected one observation at a time, the Xbar/R chart requires data to be collected in subgroups. A subgroup can be a set of samples collected within a short period of time, a production batch, or a lot. The subgroup size should be at least 2, and it is recommended to keep the subgroup size consistent across all subgroups.

To perform the study, choose Quality > Control Chart X Bar/R:

.. image:: images/ctrl_chart_xbar_r.png
   :align: center
   :scale: 50 %

- **Input Column**

  - **Values**: The column containing the process measurements to control. The values should be numerical, continuous, and in chronological order.
  - **Grouping By**: Specify how to group the data into subgroups, either by a fixed subgroup size or by a column containing subgroup identifiers.

    - **Size**: Specify the number of observations in each subgroup.
    - **ID Col.**: Select a column containing subgroup identifiers. The values in the column should be categorical.

- **X Axis Settings**:

  - **X Label**: The label for the x-axis. By default, the label is the name of the measurement data column.
  - **Axis Label Column**: By default, the x-axis ticks will be labeled with the numerical order of the data points. To specify custom labels (for example, production time), select the column containing the information. The label column should have the same number of data points as the measurement column.
  - **Max Axes Labels**: When there is a large number of data points, use this setting to limit how many x-axis tick labels are displayed.
  - **Slant Labels 45deg**: Use this setting to slant the x-axis tick labels by 45 degrees to improve readability.

- **Y Axis Settings**: 

  - **Y Label**: Customize y-axis labels. The first setting is for the top chart. The second setting is for the bottom chart.
  - **Y Ref Lines**: Additional reference lines to be displayed on the charts. The first setting is for the top chart. The second setting is for the bottom chart. Separate multiple values by commas.

- **Known Historical Parameters**:

  - **Process Mean**: The mean of the measurements from historical data. If left blank, the study will calculate the mean value from the given data. Use this input when the process data are limited and expected to follow previous observations.
  - **Process SD**: The standard deviation of the measurements from historical data. If left blank, the study will calculate the value from the given data. Use this input when the process data are limited and expected to follow previous observations. The standard deviation and mean do not need to be input together.

- **Pooled SD**: By default, the study will calculate the standard deviation for each subgroup and use the average of the subgroup standard deviations to calculate control limits. Use this option to calculate a single standard deviation from all data points and use it to calculate control limits.
- **All SD Lines**: By default, only limit lines of ±3 sigma will be displayed. Use this option to display 1 sigma and 2 sigma limits as well.

The Xbar/R control chart aligns with JMP 19 and Minitab 22.

For chart interpretation, please refer to the `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ help page.

Although the Xbar/R chart uses grouped data, the rules for interpreting it are the same as those for individual data. The control limits are calculated from the subgroup means and ranges, and because the subgroup means and ranges are still assumed to be normally distributed, the same rules for detecting out-of-control conditions apply. It is a mistake to assume that a trigger condition, such as 7 consecutive points trending up or down, is less likely with grouped data than with individual data. In fully random data, the probability of 7 consecutive points trending up or down is the same for individual data and for subgroup means.

It is recommended to keep the subgroup size consistent across all subgroups. If the subgroup size varies, the control limits are calculated from the size of each subgroup, so they differ from subgroup to subgroup. If a subgroup has only one valid data point, its range is ignored.

.. image:: images/ctrl_chart_xbar_r2.png
   :align: center
   :scale: 50 %
