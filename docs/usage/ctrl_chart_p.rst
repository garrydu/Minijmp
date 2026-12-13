.. raw:: html

   <style>
      .tight-table td {
             white-space: normal !important;
                       }
                          </style>
                          
Control Chart P
=====================

A P control chart is a statistical process control tool used to monitor the proportion of nonconforming units when data is collected in subgroups. 

P stands for the proportion of nonconforming units. Multiplying it by the sample size gives the number of nonconforming units. The P chart works whether the sample size is constant or varies, and it is particularly useful for monitoring processes where the quality characteristic is a binary outcome (e.g., pass/fail, yes/no).

To perform the study, choose Quality > Control Chart P:

.. image:: images/ctrl_chart_p.png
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

  - **Y Label**: Customize the y-axis label.
  - **Y Ref Lines**: Additional reference lines to be displayed on the charts. Separate multiple values with commas.

The P control chart aligns with JMP 19 and Minitab 22.

Use a P control chart when the events in the trials are independent and the probability of the event occurring is constant. The most common use case is monitoring the number of defective units in a production process, where each unit has the same probability of being defective. For example, the chart can be used to monitor the defective rate of each production day, especially when the production volume is not consistent from day to day.

When calculating the control limits for the P chart, the algorithm gives more accurate results when the sample size is large. Please refer to the `Control Chart NP <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_np.html>`_ help page for more information on the control limit formulas of both the NP and P charts.

The NP chart is appropriate when the sample size is constant. When the sample size is not constant, the P chart is more appropriate. The software can still calculate the control limits for the NP chart based on the average sample size, but using the NP chart in this case is not recommended.

A sample data set is provided. Choose to import a CSV file from the `File` menu, and select the `np_p_chart.csv` file. Select `Quality > Control Chart P` to perform the study. Select `Defective_var` as the `Y, n Defective` column, and select `n_var` as the `Size Col.` of each subgroup. Repeat the operation with the NP chart. You will get the two charts below.

.. list-table::
   :widths: 50 50

   * - .. image:: images/ctrl_chart_p2.png
     - .. image:: images/ctrl_chart_p3.png

Although the NP chart can handle inconsistent sample sizes, the P chart is easier to interpret and makes it easier to identify out-of-control points.

For chart interpretation, please refer to the `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ help page.

**Can I use NG% directly to plot a P chart?**

No, P chart relies on Binomial distribution, which requires the number of trials and the number of successes. NG% is a proportion, which is not enough to calculate the control limits. You need to know the sample size for each subgroup to plot a P chart. If you only have NG%, you can convert it back to counts by multiplying it by the sample size for each subgroup.
