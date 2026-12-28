CREATE DATABASE finopsflow_db;
USE finopsflow_db;
SELECT * from cloud_resources ;
SELECT COUNT(*) from cloud_resources;
SELECT COUNT(*) from cloud_resources where cloud_provider is null;
SELECT Count(*) As incomplete_records
from cloud_resources
where timestamp IS NULL
   or cpu_usage IS NULL
   or memory_usage IS NULL
   or net_io IS NULL
   or disk_io IS NULL
   or cloud_provider IS NULL
   or region IS NULL
   or vm_type IS NULL
   or vCPU IS NULL
   or RAM_GB IS NULL
   or price_per_hour IS NULL
   or target IS NULL
   or latency_ms IS NULL
   or throughput IS NULL
   or cost IS NULL
   or utilization IS NULL;
SELECT cloud_provider,count(*) As total_records from cloud_resources group by cloud_provider;
SELECT cloud_provider,SUM(cost) As total_cost from cloud_resources group by cloud_provider;
SELECT cloud_provider,Round(SUM(cost),4) As total_cost from cloud_resources group by cloud_provider;
SELECT cloud_provider,Round(Avg(cost),4) As average_cost from cloud_resources group by cloud_provider;
SELECT cloud_provider,Round(avg(cpu_usage),2) As Average_cpu_usage from cloud_resources group by cloud_provider order by average_cpu_usage Desc;
SELECT cloud_provider,Round(avg(memory_usage),2) As Average_memory_usage from cloud_resources group by cloud_provider order by average_memory_usage Desc;
SELECT region,Round(SUM(cost),4) As total_cost from cloud_resources group by region order by total_cost desc;
SELECT cloud_provider,ROUND(AVG(utilization),2) As Average_utilization from cloud_resources group by cloud_provider order by average_utilization Desc;
SELECT cloud_provider,region,vm_type,cost from cloud_resources order by cost Desc limit 10;
SELECT cloud_provider,region,vm_type,cpu_usage,memory_usage,cost from cloud_resources where cpu_usage <30 and memory_usage <30;
SELECT cloud_provider, Count(*) As underutilized_count from cloud_resources where cpu_usage <30 and memory_usage <30 group by cloud_provider order by underutilized_count Desc;
SELECT cloud_provider, Round(SUM(cost),4) As underutilized_cost from cloud_resources where cpu_usage <30 and memory_usage <30 group by cloud_provider order by underutilized_cost Desc; 
SELECT cloud_provider,Round(Avg(cpu_usage),2) As average_cpu from cloud_resources group by cloud_provider having Avg(cpu_usage)>53;
SELECT cloud_provider, Round(Avg(latency_ms),2) As average_latency from cloud_resources group by cloud_provider order by average_latency Asc;
SELECT cloud_provider,Round(Avg(throughput),2) As average_throughput from cloud_resources group by cloud_provider order by average_throughput Desc;
SELECT vm_type,Count(*) As total_resources, Round(Avg(cost),4) As average_cost, Round(Avg(cpu_usage),2) As average_cpu from cloud_resources group by vm_type order by total_resources Desc;
SELECT region, Count(*) As total_resources, Round(Avg(cost),4) As average_cost from cloud_resources group by region order by total_resources desc;
SELECT
    cloud_provider,
    Count(*) As total_resources,
    Round(Sum(cost), 4) As total_cost,
    Round(Avg(cpu_usage), 2) As average_cpu,
    Round(Avg(memory_usage), 2) As average_memory,
    Round(Avg(utilization), 2) As average_utilization,
    Round(Avg(latency_ms), 2) As average_latency,
    Round(Avg(throughput), 2) As average_throughput
from cloud_resources
group by cloud_provider
order by total_cost Desc;