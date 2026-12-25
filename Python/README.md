## Python Data Analysis -FinOpsFlow

## Overview:

This module performs initial data exploration,data quality checks and cloud resource cost analysis using python.

## Tools Used:

1. Python
2.Pandas
2. VS Code

## Dataset:

Multi Cloud Resource Dataset from Kaggle

## Work Completed in day 3:

1. Loaded the cloud resource dataset using pandas.
2. Explored dataset dimension and column information.
3. Checked missing values and duplicate records.

4.Identified Cloud Providers.

5. Covered timestamp into datetime format
6. Exported the processed dataset.
7. Calculated cloud provider cost metrics.
8. Analysed CPU, memory and resource utilization.



## Output Files:

1. cloud\_dataset\_cleaned.csv
2.cloud\_provider\_analysis.csv
2. resource\_utilization\_analysis.csv

## Purpose:

TO explore cloud resource usage and cost patterns across AWS, Azure and GCP as an initial step toward cloud cost intelligence and optimization.

===========================================================

## Data Cleaning and Validation

## Additional Work Completed

1. Checked numerical columns for negative values.
2. Identified potential outliers using the IQR method.
3. Validated cloud provider names and record counts.
4. Inspected categorical columns for unexpected values.
5. Checked text columns for leading and trailing spaces.
6. Standardized text values by removing unwanted spaces.
7. Performed final data-quality validation.
8. Exported the validated dataset.

## Additional Output

cloud\_dataset\_validated.csv

## Validation Approach

1. The dataset was checked for missing values, duplicate records, numerical inconsistencies, categorical consistency, and text formatting issues.
2. Potential outliers were identified for further investigation rather than automatically removed.



============================================================================================



Exploratory Data Analysis (EDA)

\------------------------------------------

Analysis Performed

\--------------------------

1.Cloud cost comparison by provider.

2.Average cost analysis.

3.Regional cost analysis.

4.CPU and memory utilization analysis.

5.Identification of top 10 highest-cost records.

6.CPU and cost correlation analysis.

7.Memory and cost correlation analysis.

8.Cloud provider cost ranking.



Visualizations Created

\-----------------------------

1.Total Cloud Cost by Provider.

2.Average CPU Usage by Provider.

3.Average Memory Usage by Provider.

4.Resource Utilization by Provider.

5.Cloud Cost Distribution.

6.Cloud Cost vs CPU Usage.



Output Files

\----------------

1.cloud\_provider\_cost\_chart.png

2.average\_cpu\_usage\_chart.png

3.average\_memory\_usage\_chart.png

4.resource\_utilization\_chart.png

5.cloud\_cost\_distribution.png

6.cloud\_cost\_vs\_cpu.png

7.eda\_summary\_report.txt

8.cloud\_provider\_eda\_summary.csv



Tools Used

\--------------

Python

Pandas

Matplotlib

VS Code

=====================================================================



Cloud Resource Efficiency Analysis

\--------------------------------------------

Analysis Performed

\-------------------------

1.Cost per vCPU calculation.

2.Cost per GB RAM calculation.

3.Cloud provider efficiency comparison.

4.Underutilized resource identification.

5.Underutilized resource cost analysis.

6.High-cost and low-utilization resource identification.

7.Cloud provider efficiency ranking.



Visualizations Created

\-----------------------------

1.Cost per vCPU comparison.

2.Cost per GB RAM comparison.

3.Underutilized resources by provider.

4.CPU and memory usage comparison.



Output Files

\----------------

1.cost\_per\_vcpu\_chart.png

2.cost\_per\_gb\_ram\_chart.png

3.underutilized\_resources\_chart.png

4.cloud\_resource\_efficiency\_chart.png

5.cloud\_efficiency\_summary.csv

6.underutilized\_resources.csv

7.cloud\_efficiency\_report.txt



Tools Used

\--------------

Python

Pandas

Matplotlib

VS Code



=============================================

Cloud Cost Anomaly Detection

\----------------------------------------

Objective

\--------------

To identify unusual cloud cost records using statistical anomaly detection techniques.



Analysis Performed

\--------------------------

1\. Loaded and inspected the validated cloud dataset.

2\. Calculated average cost and standard deviation.

3\. Applied Z-score anomaly detection using a threshold of 3.

4\. Applied IQR (Interquartile Range) to identify cost outliers.

5\. Compared anomalies across AWS, Azure and GCP.

6\. Identified high-cost unusual records.

7\. Created an anomaly comparison chart.

8\. Exported detected anomaly records to CSV.

9\. Generated a cloud cost anomaly detection report.



Techniques and Libraries

\---------------------------------

Python

Pandas

Matplotlib

Z-score

Interquartile Range (IQR)



Output Files

\----------------

`cloud\_cost\_anomaly\_comparison.png`

`cloud\_cost\_anomalies.csv`

`cloud\_cost\_anomaly\_report.txt`



Key Observation

\----------------------

The Z-score method detected zero anomalies using the threshold of 3. The IQR method was also used to identify potential cost outliers. Results are based on the available sample dataset and do not establish actual billing errors.



Dataset Limitation

\------------------------

The analysis uses a 1,000-record sample dataset covering four days. The findings should not be treated as conclusions about actual cloud billing behaviour.

===============================================================

Cloud Cost Optimization Analysis
--------------------------------------------
Objective
-------------
To identify underutilized cloud resources and potential cost optimization opportunities across AWS, Azure and GCP.

Analysis Performed
---------------------------
1. Loaded and inspected the validated cloud dataset.
2. Identified underutilized resources using CPU and memory usage below 30%.
3. Calculated the cost associated with underutilized resources.
4. Estimated the percentage of total cost associated with underutilized resources.
5. Compared optimization opportunities across cloud providers.
6. Identified expensive and underutilized resources using the 75th percentile cost threshold.
7. Created charts for underutilized cost and resource count.
8. Exported optimization results into CSV files.
9. Generated a cloud cost optimization report.

Tools and Libraries
-------------------------
Python
Pandas
Matplotlib

Output Files
-----------------
underutilized_cost_by_provider.png
underutilized_resource_count.png
cloud_optimization_summary.csv
underutilized_cloud_resources.csv
expensive_underutilized_resources.csv
cloud_cost_optimization_report.txt

Key Observation
----------------------
The analysis identifies resources with low CPU and memory utilization and calculates the cost associated with them. These resources may be candidates for further optimization investigation.

Methodology Note
--------------------------
The CPU and memory threshold of 30% and the 75th percentile cost threshold are project-defined screening rules. The calculated underutilized cost represents potentially optimizable spend, not guaranteed savings.

Dataset Limitation
-------------------------
The analysis is based on a 1,000-record sample dataset covering four days. Findings should not be interpreted as actual cloud billing savings.

===========================================================================================

Cloud Performance Analysis
-------------------------------------

Objective
-----------
To compare cloud provider performance based on latency, throughput, CPU and memory usage.

Analysis Performed
---------------------------
1. Compared average CPU and memory usage.
2. Calculated average latency by cloud provider.
3. Calculated average throughput by cloud provider.
4. Analysed cost and performance correlations.
5. Ranked cloud providers based on latency and throughput.
6. Created latency and throughput comparison charts.
7. Created cost vs latency and cost vs throughput scatter plots.
8. Exported performance summary and ranking CSV files.
9. Generated a performance analysis report.

Tools and Libraries
--------------------------
Python
Pandas
Matplotlib

Output Files
-----------------
average_latency_by_provider.png
average_throughput_by_provider.png
cloud_cost_vs_latency.png
cloud_cost_vs_throughput.png
cloud_performance_summary.csv
cloud_provider_performance_ranking.csv
cloud_performance_report.txt

Key Observation
----------------------
AWS achieved the lowest average latency and highest average throughput among the three providers in this sample dataset.

Dataset Limitation
------------------------
The analysis uses a 1,000-record sample dataset covering four days. Results should not be treated as universal cloud provider benchmarks.

========================================================================================================================

Cloud Region Analysis
------------------------------
Objective
------------
Analysed cloud costs, resource utilization and performance across different cloud regions using Python.

Analysis Performed
---------------------------
Region-wise record distribution.
Total, average, minimum and maximum cloud cost.
Average CPU, memory and resource utilization.
Average latency and throughput.
Region cost ranking.
Top 3 most expensive regions.
Latency and throughput performance ranking.

Visualizations Created
------------------------------
Region-wise total cost.
Region-wise average cost.
Region-wise CPU usage.
Region-wise memory usage.
Region-wise latency.
Region-wise throughput.

Output Files
-----------------
region_wise_total_cost.png
region_wise_average_cost.png
region_wise_cpu_usage.png
region_wise_memory_usage.png
region_wise_latency.png
region_wise_throughput.png
cloud_region_analysis_summary.csv
top_expensive_cloud_regions.csv
region_performance_ranking.csv
cloud_region_analysis_report.txt

Key Findings
-----------------
Asia South recorded the highest total cost (20.8888).
Asia South recorded the lowest average latency (244.41 ms).
Asia South recorded the highest average throughput (1097.81).
US West recorded the lowest total cost (18.1382).

Tools Used
---------------
Python, Pandas, Matplotlib and VS Code.

============================================================

Cloud Provider and Region Comparison
----------------------------------------------------
Objective
--------------
Compared AWS, Azure and GCP across different cloud regions using Python.

Analysis Performed
-----------------------------
Provider-wise and region-wise cost comparison.
Total, average, minimum and maximum cost analysis.
CPU, memory and resource utilization comparison.
Latency and throughput comparison.
Provider-region cost ranking.
Top 5 expensive provider-region combinations.
Provider-region performance ranking.

Visualizations Created
-------------------------------
Total cloud cost by provider and region.
Average cloud cost by provider and region.
Average CPU usage by provider and region.
Average memory usage by provider and region.
Average latency by provider and region.
Average throughput by provider and region.

Output Files
------------------
provider_region_total_cost.png
provider_region_average_cost.png
provider_region_cpu_usage.png
provider_region_memory_usage.png
provider_region_latency.png
provider_region_throughput.png
provider_region_analysis_summary.csv
top_5_expensive_provider_regions.csv
provider_region_performance_ranking.csv
provider_region_analysis_report.txt

Tools Used
----------------
Python, Pandas, Matplotlib and VS Code.

=====================================================

Cloud Resource Allocation Analysis
----------------------------------------------
Objective
-------------
Analyze allocated cloud resources and identify potentially underutilized resources across AWS, Azure, and GCP.

Analysis Performed
--------------------------
Provider-wise vCPU and RAM allocation analysis.
CPU and memory usage comparison.
Identification of underutilized CPU resources.
Identification of underutilized memory resources.
Identification of resources underutilized in both CPU and memory.
Potential cost optimization exposure analysis.
Provider-wise resource usage ranking.
Resource allocation comparison by provider, region, and VM type.

Key Findings
-----------------
Total records analyzed: 1,000
Total allocated vCPU: 1,000
Total allocated RAM: 1,935 GB
Underutilized CPU records: 243
Underutilized memory records: 226
Resources underutilized in both: 49
Cost associated with underutilized resources: 2.0578
Potential optimization exposure: 3.54%

 Generated Outputs
----------------------------
cpu_allocation_by_provider.png
ram_allocation_by_provider.png
average_cpu_usage_allocation.png
average_memory_usage_allocation.png
underutilized_resources_by_provider.png
underutilized_resource_cost_by_provider.png
cloud_resource_allocation_summary.csv
underutilized_resource_allocation.csv
underutilized_cost_summary_by_provider.csv
cloud_resource_usage_ranking.csv
complete_resource_allocation_analysis.csv
cloud_resource_allocation_report.txt

Methodology
------------------
Resources with CPU usage below 30% and memory usage below 30% were classified as potentially underutilized.
The 30% threshold is a project-defined screening criterion, not an industry standard.

Limitation
-------------
The identified cost represents the cost associated with potentially underutilized resources. It does not represent guaranteed savings. The analysis uses a sample dataset rather than actual cloud billing records.
