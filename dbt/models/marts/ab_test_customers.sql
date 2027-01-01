
select
    *,
    case
        when campaign_group = 'No E-Mail' then 'A'
        when campaign_group = 'Mens E-Mail' then 'B'
    end as variant

from {{ ref('stg_hillstrom') }}

where campaign_group in ('No E-Mail', 'Mens E-Mail')
