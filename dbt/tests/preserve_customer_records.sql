with expected as (
    select row_id, campaign_group
    from {{ ref('stg_hillstrom') }}
    where campaign_group in ('No E-Mail', 'Mens E-Mail')
),
actual as (
    select row_id, campaign_group, variant
    from {{ ref('ab_test_customers') }}
)
select
    coalesce(expected.row_id, actual.row_id) as row_id
from expected
full outer join actual on expected.row_id = actual.row_id
where expected.row_id is null
   or actual.row_id is null
   or expected.campaign_group is distinct from actual.campaign_group
   or actual.variant is distinct from
       case expected.campaign_group
           when 'No E-Mail' then 'A'
           when 'Mens E-Mail' then 'B'
       end

union all

select raw.row_id
from {{ source('raw', 'hillstrom') }} as raw
full outer join {{ ref('stg_hillstrom') }} as staged
    on raw.row_id = staged.row_id
where raw.row_id is null or staged.row_id is null
