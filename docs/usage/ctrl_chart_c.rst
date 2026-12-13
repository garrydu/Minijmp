.. raw:: html

   <style>
      .tight-table td {
             white-space: normal !important;
                       }
                          </style>
                          
Control Chart C
=====================

A C control chart is a statistical process control tool used to monitor the count of events occurring in a unit sample or time interval, where the counts follow a Poisson distribution. C stands for the count of events. Examples include the number of particles found on one wafer, or the number of car accidents happening in one day in a city. Its use cases differ from those of the NP chart, as discussed below.

To perform the study, choose Quality > Control Chart C:

.. image:: images/ctrl_chart_c.png
   :align: center
   :scale: 45 %

- **Input Column**

  - **Y, n Defective**: The column containing the counts of defects (or events) to monitor. The values should be integers in chronological order.

- **X Axis Settings**:

  - **X Label**: The label for the x-axis. By default, the label is the name of the measurement data column.
  - **Axis Label Column**: By default, the x-axis ticks will be labeled with the numerical order of the data points. To specify custom labels (for example, production time), select the column containing the information. The label column should have the same number of data points as the measurement column.
  - **Max Axes Labels**: When there are many data points, use this setting to limit how many x-axis tick labels are displayed.
  - **Slant Labels 45deg**: Use this setting to slant the x-axis tick labels by 45 degrees to improve readability.

- **Y Axis Settings**:

  - **Y Label**: Customize the y-axis label.
  - **Y Ref Lines**: Additional reference lines to be displayed on the charts. Separate multiple values with commas.

The C control chart aligns with JMP 19 and Minitab 22.

The C chart is based on the Poisson distribution, which is used to model the number of events occurring in a fixed interval of time or space. The C chart is appropriate when the events are independent and occur at a constant rate. It has fundamental differences from the NP chart, which is based on the binomial distribution. The NP chart is used to monitor the number of nonconforming units in a set of units, while the C chart is used to monitor the count of events in a fixed sample or time interval.

For example, when counting the number of particles found on one wafer, the particle counts are independent and should be monitored with a C chart. The number of particles found on 25 wafers, i.e. a cassette of wafers, can also be monitored with a C chart. One wafer can have 0, 1, or multiple particles. However, if we are monitoring the number of defective wafers in a cassette of 25 wafers, then we should use an NP chart.

Now let's do an experiment. With the same data set, the C chart and the NP chart will give different results. Import a CSV file from the `File` menu and select the `np_p_chart.csv` file. Select `Quality > Control Chart NP` to perform the study. Select `Defective_const` as the `Y, n Defective` column, and leave `200` as the `Size` of each subgroup. Then select `Quality > Control Chart C` to perform the study. Select `Defective_const` as the `Y, n Defective` column. You will get the results below in the printout window.

.. code:: none

    ---- Control Chart ----
    Count (Defective_const)
    mean = 9.7400
    UCL = 18.872   LCL=0.608

    ---- Control Chart ----
    Count (Defective_const)
    mean = 9.7400
    UCL = 19.103   LCL=0.377

The mean values of the two charts are the same, but the control limits are different. The C chart has wider control limits than the NP chart. This is because the C chart is based on the Poisson distribution, which has a larger variance than the binomial distribution used in the NP chart.

That's why we need to pick the right chart for the right use case.

For chart interpretation, please refer to the `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ help page.


