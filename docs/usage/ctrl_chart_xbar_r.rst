Control Chart X Bar/R
==================

A control chart Xbar/R, also known as the X-bar and R chart, is a statistical process control tool used to monitor processes where data is collected in subgroups. The X-bar chart monitors the mean of the subgroups, while the R chart monitors the range within each subgroup.

Different from the control chart I/MR, which is designed for situations where data is collected one observation at a time, the Xbar/R chart requires data to be collected in subgroups. The subgroup can be a set of samples collected in a short period of time, a production batch or lot. The subgroup size should be at least 2, and the subgroup size is recommended to be consistent across all subgroups.

To perform the study, choose Quality > Control Chart X Bar/R:

.. image:: images/ctrl_chart_xbar_r.png
   :align: center

- **Input Column**

  - **Values**: The column containing the process measurements to control. The values should be numerical, continuous, and in chronological order.
  - **Grouping By**: Need to specify how to group the data into subgroups. The grouping can be done by a column containing subgroup identifiers, or by specifying a fixed subgroup size.
    - **Size**: Specify the number of observations in each subgroup. 
    - **ID Col.**: Select a column containing subgroup identifiers. The values in the column should be categorical.

- **X axis setting**: 

  - **X Label**: The label for the x-axis. By default, the label is the name of the measurement data column.
  - **Axis Label Column**: By default, the x-axis ticks will be labeled with the numerical order of the data points. To specify custom labels (for example, production time), select the column containing the information. The label column should have the same number of data points as the measurement column.
  - **Max Axes Labels**: When there are a large number of data points, use this setting to customize how many x-axis tick labels should be displayed. 

- **Y Axis Settings**: Customize y-axis labels. The first setting is for the top chart. The second setting is for the bottom chart.
- **Y Ref Lines**: Additional reference lines to be displayed on the charts. The first setting is for the top chart. The second setting is for the bottom chart. Separate multiple values by commas.

- **Known Historical Parameters**:

  - **Process Mean**: The mean of the measurements from historical data. If left blank, the study will calculate the mean value from the given data. Use this input when the process data are limited and expected to follow previous observations.
  - **Process SD**: The standard deviation of the measurements from historical data. If left blank, the study will calculate the value from the given data. Use this input when the process data are limited and expected to follow previous observations. The standard deviation and mean do not need to be input together.

- **Pooled SD**: By default, the study will calculate the standard deviation for each subgroup and use the average of the subgroup standard deviations to calculate control limits. Use this option to calculate a single standard deviation from all data points and use it to calculate control limits.
- **All SD Lines**: By default, only limit lines of ±3 sigma will be displayed. Use this option to display 1 sigma and 2 sigma limits as well.


Please refer to the help page of `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ about chart interpretation. 

Though the Xbar/R chart is using grouped data, the rules for interpreting the chart are the same as those for individual data. The control limits are calculated based on the subgroup means and ranges, and the same rules for detecting out-of-control conditions apply. Since the distribution of the subgroup means and ranges are still assumed to be normal, the same rules for detecting out-of-control conditions apply. It is wrong to consider a certain trigger condition is less possible with grouped data than with individual data, for example 7 consecutive points trending up or trending down. In fully random data, the probability of 7 consecutive points trending up or down is the same for both individual data and subgroup means.

The subgropuing size is recommended to be consistent across all subgroups. If the subgroup size is not consistent, the control limits will be calculated based on the size of each subgroup, and the control limits will be different for each subgroup. If a certain subgroup has only one valid data point, the range of that subgroup will be ignored. 

.. image:: images/ctrl_chart_xbar_r2.png
   :align: center