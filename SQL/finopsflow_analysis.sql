
USE finopsflow_db;

-- 1. Total Records
SELECT COUNT(*) AS total_records
FROM cloud_resources;

-- 2. Incomplete Records Validation
SELECT COUNT(*) AS incomplete_records
FROM cloud_resources
WHERE timestamp IS NULL
   OR cpu_usage IS NULL
   OR memory_usage IS NULL
   OR net_io IS NULL
   OR disk_io IS NULL
   OR cloud_provider IS NULL
   OR region IS NULL
   OR vm_type IS NULL
   OR vCPU IS NULL
   OR RAM_GB IS NULL
   OR price_per_hour IS NULL
   OR target IS NULL
   OR latency_ms IS NULL
   OR throughput IS NULL
   OR cost IS NULL
   OR utilization IS NULL;

-- 3. Total Resources by Cloud Provider
SELECT
    cloud_provider,
    COUNT(*) AS total_records
FROM cloud_resources
GROUP BY cloud_provider;

-- 4. Total Cost by Cloud Provider
SELECT
    cloud_provider,
    ROUND(SUM(cost), 4) AS total_cost
FROM cloud_resources
GROUP BY cloud_provider;

-- 5. Average Cost by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(cost), 4) AS average_cost
FROM cloud_resources
GROUP BY cloud_provider;

-- 6. Average CPU Usage by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(cpu_usage), 2) AS average_cpu_usage
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY average_cpu_usage DESC;

-- 7. Average Memory Usage by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(memory_usage), 2) AS average_memory_usage
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY average_memory_usage DESC;

-- 8. Total Cost by Region
SELECT
    region,
    ROUND(SUM(cost), 4) AS total_cost
FROM cloud_resources
GROUP BY region
ORDER BY total_cost DESC;

-- 9. Average Utilization by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(utilization), 2) AS average_utilization
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY average_utilization DESC;

-- 10. Top 10 Expensive Resources
SELECT
    cloud_provider,
    region,
    vm_type,
    cost
FROM cloud_resources
ORDER BY cost DESC
LIMIT 10;

-- 11. Underutilized Resources
SELECT
    cloud_provider,
    region,
    vm_type,
    cpu_usage,
    memory_usage,
    cost
FROM cloud_resources
WHERE cpu_usage < 30
  AND memory_usage < 30;

-- 12. Underutilized Resource Count by Provider
SELECT
    cloud_provider,
    COUNT(*) AS underutilized_count
FROM cloud_resources
WHERE cpu_usage < 30
  AND memory_usage < 30
GROUP BY cloud_provider
ORDER BY underutilized_count DESC;

-- 13. Cost Associated with Underutilized Resources
SELECT
    cloud_provider,
    ROUND(SUM(cost), 4) AS underutilized_cost
FROM cloud_resources
WHERE cpu_usage < 30
  AND memory_usage < 30
GROUP BY cloud_provider
ORDER BY underutilized_cost DESC;

-- 14. Average Latency by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(latency_ms), 2) AS average_latency
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY average_latency ASC;

-- 15. Average Throughput by Cloud Provider
SELECT
    cloud_provider,
    ROUND(AVG(throughput), 2) AS average_throughput
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY average_throughput DESC;

-- 16. Resource Analysis by VM Type
SELECT
    vm_type,
    COUNT(*) AS total_resources,
    ROUND(AVG(cost), 4) AS average_cost,
    ROUND(AVG(cpu_usage), 2) AS average_cpu
FROM cloud_resources
GROUP BY vm_type
ORDER BY total_resources DESC;

-- 17. Resource Analysis by Region
SELECT
    region,
    COUNT(*) AS total_resources,
    ROUND(AVG(cost), 4) AS average_cost
FROM cloud_resources
GROUP BY region
ORDER BY total_resources DESC;

-- 18. Consolidated Cloud Provider Summary
SELECT
    cloud_provider,
    COUNT(*) AS total_resources,
    ROUND(SUM(cost), 4) AS total_cost,
    ROUND(AVG(cpu_usage), 2) AS average_cpu,
    ROUND(AVG(memory_usage), 2) AS average_memory,
    ROUND(AVG(utilization), 2) AS average_utilization,
    ROUND(AVG(latency_ms), 2) AS average_latency,
    ROUND(AVG(throughput), 2) AS average_throughput
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY total_cost DESC;

-- 19. Resources Above Their Provider Average Cost
SELECT
    c.cloud_provider,
    c.vm_type,
    c.cost
FROM cloud_resources c
WHERE c.cost > (
    SELECT AVG(c2.cost)
    FROM cloud_resources c2
    WHERE c2.cloud_provider = c.cloud_provider
)
ORDER BY c.cost DESC;

-- 20. Top 5 Expensive Resources per Provider
SELECT
    cloud_provider,
    vm_type,
    region,
    cost
FROM (
    SELECT
        cloud_provider,
        vm_type,
        region,
        cost,
        ROW_NUMBER() OVER (
            PARTITION BY cloud_provider
            ORDER BY cost DESC
        ) AS resource_rank
    FROM cloud_resources
) AS ranked_resources
WHERE resource_rank <= 5
ORDER BY cloud_provider, resource_rank;

-- 21. Provider Utilization Ranking
SELECT
    cloud_provider,
    ROUND(AVG(utilization), 2) AS average_utilization,
    RANK() OVER (
        ORDER BY AVG(utilization) DESC
    ) AS provider_rank
FROM cloud_resources
GROUP BY cloud_provider;

-- 22. Resource Cost Difference from Provider Average
SELECT
    cloud_provider,
    vm_type,
    cost,
    ROUND(
        AVG(cost) OVER (
            PARTITION BY cloud_provider
        ), 4
    ) AS provider_average_cost,
    ROUND(
        cost - AVG(cost) OVER (
            PARTITION BY cloud_provider
        ), 4
    ) AS cost_difference
FROM cloud_resources
ORDER BY cost_difference DESC
LIMIT 20;

-- 23. High-Cost and Low-Utilization Resources
SELECT
    cloud_provider,
    region,
    vm_type,
    cost,
    utilization
FROM cloud_resources
WHERE cost > (
    SELECT AVG(cost)
    FROM cloud_resources
)
AND utilization < (
    SELECT AVG(utilization)
    FROM cloud_resources
)
ORDER BY cost DESC;

-- 24. Cloud Provider Cost Percentage
SELECT
    cloud_provider,
    ROUND(SUM(cost), 4) AS total_cost,
    ROUND(
        SUM(cost) * 100 / (
            SELECT SUM(cost)
            FROM cloud_resources
        ), 2
    ) AS cost_percentage
FROM cloud_resources
GROUP BY cloud_provider
ORDER BY cost_percentage DESC;

-- 25. Cost per vCPU
SELECT
    cloud_provider,
    region,
    vm_type,
    vCPU,
    cost,
    ROUND(cost / vCPU, 4) AS cost_per_vcpu
FROM cloud_resources
WHERE vCPU > 0
ORDER BY cost_per_vcpu DESC
LIMIT 10;

-- 26. Cost per GB RAM
SELECT
    cloud_provider,
    region,
    vm_type,
    RAM_GB,
    cost,
    ROUND(cost / RAM_GB, 4) AS cost_per_gb_ram
FROM cloud_resources
WHERE RAM_GB > 0
ORDER BY cost_per_gb_ram DESC
LIMIT 10;

SELECT
    cloud_provider,
    COUNT(*) AS total_resources,
    ROUND(SUM(cost), 4) AS total_cost,
    ROUND(AVG(cpu_usage), 2) AS average_cpu,
    ROUND(AVG(memory_usage), 2) AS average_memory,
    ROUND(AVG(utilization), 2) AS average_utilization
FROM cloud_resources
GROUP BY cloud_provider;