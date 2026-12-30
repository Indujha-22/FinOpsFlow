SQL Database Setup \& Cloud Resource Analysis

\-------------------------------------------------------------------



Objective

\-------------

To integrate the FinOpsFlow cloud resource dataset into MySQL Workbench and perform SQL-based data analysis.



Tasks Completed

\-----------------------



1\. Created the MySQL database `finopsflow\_db`.

2\. Imported the validated cloud resource dataset into the `cloud\_resources` table.

3\. Retrieved all records using SELECT queries.

4\. Verified the total record count (1,000 records).

5\. Checked missing values in the dataset.

6\. Analyzed cloud resource distribution across AWS, Azure and GCP.

7\. Calculated total and average cloud costs by provider.

8\. Compared average CPU usage, memory usage and resource utilization.

9\. Analyzed total cloud cost across different regions.

10\. Identified the top 10 highest-cost resources.

11\. Identified underutilized resources using CPU and memory usage below 30%.

12\. Calculated underutilized resource counts and associated costs by provider.

13\. Analyzed average latency and throughput.

14\. Performed VM type-wise and region-wise resource analysis.

15\. Created a consolidated cloud provider summary query.



Tools \& Technologies

\---------------------------

MySQL Workbench

SQL

MySQL Database



SQL Concepts Learned

\-----------------------------

CREATE DATABASE

USE

SELECT

COUNT()

SUM()

AVG()

ROUND()

WHERE

GROUP BY

ORDER BY

LIMIT

HAVING

IS NULL



Key Findings

\----------------

Successfully imported 1,000 cloud resource records.

AWS, Azure and GCP resource distribution was analyzed.

GCP recorded the highest total cost in the sample dataset.

AWS recorded the highest average CPU and memory usage.

Asia-south recorded the highest regional total cost.

Identified 49 resources with both CPU and memory usage below 30%.

Azure had the highest cost associated with these underutilized resources.



Learning Outcomes

\-------------------------

Learned how to create and manage a MySQL database.

Understood how to import CSV datasets into MySQL.

Practiced writing SQL queries for data retrieval and analysis.

Learned aggregate functions and grouping operations.

Gained experience in analyzing cloud costs and resource utilization using SQL.



Deliverables

\----------------

`finopsflow\_analysis.sql`

`cloud\_resources` MySQL table

SQL analysis results

=======================================================================================

Day 14 – Advanced SQL Analysis
------------------------------------------
Objective
-------------
To perform advanced SQL analysis on cloud resources using subqueries, correlated subqueries and window functions.

Tasks Completed
----------------------
Compared individual resource costs with overall average cost.
Identified highest-cost resources across AWS, Azure and GCP.
Analysed provider wise average CPU and memory usage.
Identified resources with above-average cost and below-average utilization.
Calculated cloud provider cost contribution percentages.
Ranked top 5 expensive resources in each cloud provider.
Calculated cumulative cloud costs.
Compared individual resource costs with provider average costs.
Analysed cost per vCPU and cost per GB of RAM.
Created a consolidated cloud performance summary.

SQL Concepts Learned
-----------------------------
Subqueries
Correlated subqueries
Nested subqueries
Aggregate functions
Window functions
ROW_NUMBER()
RANK()
PARTITION BY
Cumulative SUM()
HAVING and ORDER BY

Tools Used
---------------
MySQL
MySQL Workbench
SQL

Learning Outcomes
---------------------------
Improved understanding of advanced SQL queries.
Learned to compare cloud resource costs.
Practised ranking and filtering cloud resources.
Used SQL to identify potential cloud cost optimization opportunities.

================================================================

Day 15 – SQL JOIN Operations
--------------------------------------

Objective
------------
To practice SQL JOIN operations and combine cloud resource data with reference information for comparative analysis.

Tasks Completed
------------------------
Created a sample cloud provider reference table.
Practiced INNER JOIN, LEFT JOIN and RIGHT JOIN.
Combined cloud resource records with provider reference data.
Performed provider-wise cost analysis using JOIN.
Analyzed resource utilization and performance.
Compared cloud costs across regions.
Identified underutilized resources and their associated costs.
Practiced ranking and aggregation with JOIN operations.
Created and queried a provider cost summary view.

SQL Concepts Learned
-----------------------------
INNER JOIN
LEFT JOIN
RIGHT JOIN
GROUP BY
Aggregate functions (SUM, AVG, COUNT)
Subqueries and window functions
CREATE VIEW
ORDER BY

Tools Used
-----------------
MySQL
MySQL Workbench

Key Learnings
--------------------
Learned how to combine records from multiple tables.
Understood how JOIN operations support comparative analysis.
Practiced combining resource, cost and performance information.
Learned to create reusable SQL views for reporting.