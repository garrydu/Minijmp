.. raw:: html

   <style>
      .tight-table td {
             white-space: normal !important;
                       }
                          </style>
                          
Control Chart U
=====================

A U control chart is a statistical process control tool used to monitor the count of events occurring in a unit sample or time interval, where the counts follow a Poisson distribution. Examples include the number of particles found on one wafer, or the number of car accidents happening in one day in a city. Its use cases differ from those of the NP chart, as discussed below.

The difference between the C chart and the U chart is that the C chart monitors the count of events in a fixed sample size, while the U chart monitors the count of events per unit sample size. The U chart is appropriate when the sample size varies, while the C chart is appropriate when the sample size is constant.

To perform the study, choose Quality > Control Chart U:

.. image:: images/ctrl_chart_u.png
   :align: center
   :scale: 45 %

- **Input Column**

  - **Y, n Defects**: The column containing the counts of defects (or events) to monitor. The values should be integers in chronological order.
  - **Unit Size**: Specify size of the unit subgroups, either by a fixed subgroup size or by a column containing subgroup size.

    - **Size**: Specify the number of observations in each subgroup.
    - **Size Col.**: Select a column containing subgroup sizes. The values in the column should be integers.

- **X Axis Settings**:

  - **X Label**: The label for the x-axis. By default, the label is the name of the measurement data column.
  - **Axis Label Column**: By default, the x-axis ticks will be labeled with the numerical order of the data points. To specify custom labels (for example, production time), select the column containing the information. The label column should have the same number of data points as the measurement column.
  - **Max Axes Labels**: When there are many data points, use this setting to limit how many x-axis tick labels are displayed.
  - **Slant Labels 45deg**: Use this setting to slant the x-axis tick labels by 45 degrees to improve readability.

- **Y Axis Settings**:

  - **Y Label**: Customize the y-axis label.
  - **Y Ref Lines**: Additional reference lines to be displayed on the charts. Separate multiple values with commas.

The U control chart aligns with JMP 19 and Minitab 22.

The U chart is based on the Poisson distribution, which is used to model the number of events occurring in a fixed interval of time or space. The U chart is appropriate when the events are independent and occur at a constant rate. It has fundamental differences from the P chart, which is based on the binomial distribution.

**When to use a C chart?**

Use a C chart when the unit size or the area of opportunity is exactly the same for every observation, and you directly count the number of defects within that unit:

- **A continuous medium of fixed area, length, or volume**: for example, the number of flaws per 100 square meters of fabric, the number of insulation breaks per 10 meters of wire, or the number of bubbles on each glass panel of the same specification.
- **A fixed inspection unit**: for example, the number of entry errors on each standard-format order form, or the number of missing screws in the assembly of each server rack shipped.

Prerequisite: the area of opportunity for each sample (exposed area, time, length, or quantity) must stay the same. If the inspection scope changes for any sample, the control limits of the C chart become distorted.

**When to use a U chart?**

Use a U chart when the inspection scope, area, length, or sample size varies between observations, and the defect count needs to be converted to an average number of defects per unit. U chart can also be used when the inspection scope is constant, but the number of defects per unit is of interest. Examples include:

- **Varying inspected area or length**: for example, 12 square meters of fabric are inspected today and 18 square meters tomorrow, and you track the number of flaws per square meter.
- **Varying batch size or workload**: for example, the number of customer tickets handled differs each day, and you track the number of errors per hundred tickets; or the number of wards or machines covered by each inspection round differs, and you track the average number of hazards per machine.

Conversion formula: if the inspection scope of a sample is :math:`n_i` and the number of defects found is :math:`c_i`, the number of defects per unit for that sample is:

.. math::

   u_i = \frac{c_i}{n_i}

For chart interpretation, please refer to the `Control Chart I/MR <https://minijmp.readthedocs.io/en/latest/usage/ctrl_chart_imr.html>`_ help page.


