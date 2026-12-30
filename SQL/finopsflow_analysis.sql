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

use finopsflow_db;
SELECT * from cloud_resources where cost > (select Avg(cost) from cloud_resources);
SELECT cloud_provider, max(cost) As highest_cost from cloud_resources group by cloud_provider order by highest_cost desc;
select
    c.cloud_provider,
    c.vm_type,
    c.cost
from cloud_resources c
where c.cost > (
    select avg(c2.cost)
    from cloud_resources c2
    where c2.cloud_provider = c.cloud_provider
)
order by c.cost desc;
select
    cloud_provider,
    avg(cost) as average_cost
from cloud_resources
group by cloud_provider
having avg(cost) > (
    select avg(cost)
    from cloud_resources
);
select
    cloud_provider,
    region,
    vm_type,
    cost
from cloud_resources
order by cost desc
limit 5;
select
    region,
    round(avg(cost), 4) as average_cost,
    count(*) as total_resources
from cloud_resources
group by region
having avg(cost) > (
    select avg(cost)
    from cloud_resources
)
order by average_cost desc;

select
    cloud_provider,
    vm_type,
    cpu_usage,
    memory_usage,
    cost
from cloud_resources
where cpu_usage > (
    select avg(cpu_usage)
    from cloud_resources
)
order by cpu_usage desc
limit 10;

select
    cloud_provider,
    sum(cost) as total_cost,
    avg(cost) as average_cost
from cloud_resources
group by cloud_provider
having sum(cost) > (
    select sum(cost) / count(distinct cloud_provider)
    from cloud_resources
)
order by total_cost desc;

select
    cloud_provider,
    round(avg(memory_usage), 2) as average_memory
from cloud_resources
group by cloud_provider
having avg(memory_usage) < (
    select avg(memory_usage)
    from cloud_resources
)
order by average_memory asc;

select
    c.vm_type,
    c.cloud_provider,
    c.cost,
    c.cpu_usage
from cloud_resources c
where c.cost > (
    select avg(c2.cost)
    from cloud_resources c2
    where c2.vm_type = c.vm_type
)
order by c.cost desc
limit 15;

select
    cloud_provider,
    vm_type,
    avg(cost) as average_cost
from cloud_resources
group by cloud_provider, vm_type
having avg(cost) = (
    select max(vm_avg)
    from (
        select avg(cost) as vm_avg
        from cloud_resources c2
        where c2.cloud_provider = cloud_resources.cloud_provider
        group by vm_type
    ) as provider_vm_cost
)
order by cloud_provider;

select
    cloud_provider,
    round(avg(latency_ms), 2) as average_latency
from cloud_resources
group by cloud_provider
having avg(latency_ms) > (
    select avg(latency_ms)
    from cloud_resources
)
order by average_latency desc;

select
    cloud_provider,
    vm_type,
    region,
    cost
from (
    select
        cloud_provider,
        vm_type,
        region,
        cost,
        row_number() over (
            partition by cloud_provider
            order by cost desc
        ) as resource_rank
    from cloud_resources
) as ranked_resources
where resource_rank <= 5
order by cloud_provider, resource_rank;

select
    cloud_provider,
    round(avg(utilization), 2) as average_utilization,
    rank() over (
        order by avg(utilization) desc
    ) as provider_rank
from cloud_resources
group by cloud_provider;

select
    cloud_provider,
    timestamp,
    cost,
    sum(cost) over (
        partition by cloud_provider
        order by timestamp
    ) as cumulative_cost
from cloud_resources
order by cloud_provider, timestamp
limit 20;

select
    cloud_provider,
    vm_type,
    cost,
    round(avg(cost) over (
        partition by cloud_provider
    ), 4) as provider_average_cost,
    round(
        cost - avg(cost) over (
            partition by cloud_provider
        ), 4
    ) as cost_difference
from cloud_resources
order by cost_difference desc
limit 20;

select
    cloud_provider,
    region,
    vm_type,
    cost,
    utilization
from cloud_resources
where cost > (
    select avg(cost)
    from cloud_resources
)
and utilization < (
    select avg(utilization)
    from cloud_resources
)
order by cost desc;

select
    cloud_provider,
    round(sum(cost), 4) as total_cost,
    round(
        sum(cost) * 100 / (
            select sum(cost)
            from cloud_resources
        ), 2
    ) as cost_percentage
from cloud_resources
group by cloud_provider
order by cost_percentage desc;

select
    region,
    count(*) as total_resources,
    round(sum(cost), 4) as total_cost,
    round(avg(cost), 4) as average_cost
from cloud_resources
group by region
order by total_cost desc
limit 3;

select
    cloud_provider,
    region,
    vm_type,
    vcpu,
    cost,
    round(cost / vcpu, 4) as cost_per_vcpu
from cloud_resources
where vcpu > 0
order by cost_per_vcpu desc
limit 10;

select
    cloud_provider,
    region,
    vm_type,
    ram_gb,
    cost,
    round(cost / ram_gb, 4) as cost_per_gb_ram
from cloud_resources
where ram_gb > 0
order by cost_per_gb_ram desc
limit 10;

select
    vm_type,
    count(*) as total_resources,
    round(avg(cost), 4) as average_cost,
    round(avg(cpu_usage), 2) as average_cpu,
    round(avg(memory_usage), 2) as average_memory
from cloud_resources
group by vm_type
order by average_cost desc;

select
    cloud_provider,
    count(*) as total_resources,
    round(sum(cost), 4) as total_cost,
    round(avg(cost), 4) as average_cost,
    round(avg(cpu_usage), 2) as average_cpu,
    round(avg(memory_usage), 2) as average_memory,
    round(avg(utilization), 2) as average_utilization,
    round(avg(latency_ms), 2) as average_latency,
    round(avg(throughput), 2) as average_throughput
from cloud_resources
group by cloud_provider
order by total_cost desc;

-- day 15: sql join operations
use finopsflow_db;

show tables;

select count(*) as total_records
from cloud_resources;

create table cloud_provider_details (
    cloud_provider varchar(50),
    provider_type varchar(50),
    support_level varchar(50)
);

show tables;

insert into cloud_provider_details
(cloud_provider, provider_type, support_level)
values
('aws', 'public cloud', 'enterprise'),
('azure', 'public cloud', 'standard'),
('gcp', 'public cloud', 'standard');

select *
from cloud_provider_details;

select
    c.cloud_provider,
    c.region,
    c.vm_type,
    c.cost,
    p.provider_type,
    p.support_level
from cloud_resources c
inner join cloud_provider_details p
on c.cloud_provider = p.cloud_provider
limit 20;

select
    c.cloud_provider,
    c.region,
    c.vm_type,
    c.cost,
    p.provider_type,
    p.support_level
from cloud_resources c
left join cloud_provider_details p
on c.cloud_provider = p.cloud_provider
limit 20;

select
    p.cloud_provider,
    p.provider_type,
    p.support_level,
    c.region,
    c.vm_type,
    c.cost
from cloud_provider_details p
right join cloud_resources c
on p.cloud_provider = c.cloud_provider
limit 20;

select
    p.cloud_provider,
    p.provider_type,
    p.support_level,
    count(c.cloud_provider) as total_resources,
    round(sum(c.cost), 4) as total_cost,
    round(avg(c.cost), 4) as average_cost
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type,
    p.support_level
order by total_cost desc;

select
    p.provider_type,
    count(c.cloud_provider) as total_resources,
    round(sum(c.cost), 4) as total_cost,
    round(avg(c.utilization), 2) as average_utilization
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by p.provider_type;

select
    c.cloud_provider,
    c.region,
    c.vm_type,
    c.cost
from cloud_resources c
left join cloud_provider_details p
on c.cloud_provider = p.cloud_provider
where p.cloud_provider is null;

select
    p.cloud_provider,
    p.support_level,
    count(c.cloud_provider) as total_resources,
    round(avg(c.cpu_usage), 2) as average_cpu,
    round(avg(c.memory_usage), 2) as average_memory,
    round(avg(c.latency_ms), 2) as average_latency,
    round(avg(c.throughput), 2) as average_throughput
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.support_level
order by average_cpu desc;

select
    p.cloud_provider,
    p.provider_type,
    c.region,
    count(*) as total_resources,
    round(sum(c.cost), 4) as total_cost,
    round(avg(c.cost), 4) as average_cost
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type,
    c.region
order by total_cost desc;

select
    cloud_provider,
    region,
    total_cost
from (
    select
        c.cloud_provider,
        c.region,
        round(sum(c.cost), 4) as total_cost,
        rank() over (
            partition by c.cloud_provider
            order by sum(c.cost) desc
        ) as region_rank
    from cloud_resources c
    group by c.cloud_provider, c.region
) as ranked_regions
where region_rank = 1
order by total_cost desc;

select
    p.cloud_provider,
    p.support_level,
    count(*) as underutilized_resources,
    round(sum(c.cost), 4) as underutilized_cost,
    round(avg(c.utilization), 2) as average_utilization
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
where c.cpu_usage < 30
and c.memory_usage < 30
group by
    p.cloud_provider,
    p.support_level
order by underutilized_cost desc;

select
    p.cloud_provider,
    p.provider_type,
    count(c.cloud_provider) as total_resources,
    round(avg(c.cost), 4) as average_cost,
    round(sum(c.cost), 4) as total_cost
from cloud_provider_details p
left join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type
having avg(c.cost) > (
    select avg(cost)
    from cloud_resources
)
order by average_cost desc;

select
    p.cloud_provider,
    round(sum(c.cost), 4) as underutilized_cost,
    round(
        sum(c.cost) * 100 / (
            select sum(cost)
            from cloud_resources
            where cpu_usage < 30
            and memory_usage < 30
        ), 2
    ) as cost_percentage
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
where c.cpu_usage < 30
and c.memory_usage < 30
group by p.cloud_provider
order by cost_percentage desc;

select
    c.cloud_provider,
    p.provider_type,
    p.support_level,
    c.region,
    c.vm_type,
    c.cost,
    c.utilization
from cloud_resources c
inner join cloud_provider_details p
on c.cloud_provider = p.cloud_provider
order by c.cost desc
limit 10;

select
    p.cloud_provider,
    p.provider_type,
    count(*) as total_resources,
    sum(c.vcpu) as total_vcpu,
    round(sum(c.ram_gb), 2) as total_ram,
    round(avg(c.utilization), 2) as average_utilization
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type
order by total_vcpu desc;

select
    p.cloud_provider,
    p.provider_type,
    count(*) as total_resources,
    round(avg(c.throughput), 2) as average_throughput,
    round(avg(c.latency_ms), 2) as average_latency
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type
order by average_throughput desc;

select
    p.cloud_provider,
    p.provider_type,
    p.support_level,
    count(c.cloud_provider) as total_resources,
    round(sum(c.cost), 4) as total_cost,
    round(avg(c.cost), 4) as average_cost,
    round(avg(c.cpu_usage), 2) as average_cpu,
    round(avg(c.memory_usage), 2) as average_memory,
    round(avg(c.utilization), 2) as average_utilization,
    round(avg(c.latency_ms), 2) as average_latency,
    round(avg(c.throughput), 2) as average_throughput
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type,
    p.support_level
order by total_cost desc;

create or replace view provider_cost_summary as
select
    p.cloud_provider,
    p.provider_type,
    count(c.cloud_provider) as total_resources,
    round(sum(c.cost), 4) as total_cost,
    round(avg(c.cost), 4) as average_cost,
    round(avg(c.utilization), 2) as average_utilization
from cloud_provider_details p
inner join cloud_resources c
on p.cloud_provider = c.cloud_provider
group by
    p.cloud_provider,
    p.provider_type;
    
select *
from provider_cost_summary
order by total_cost desc;