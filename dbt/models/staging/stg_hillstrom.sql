
select
    row_id,
    cast(nullif(trim(recency), '') as integer) as recency_months,
    nullif(trim(history_segment), '') as historical_spend_band,
    cast(nullif(trim(history), '') as decimal(18, 2)) as historical_spend,
    cast(nullif(trim(mens), '') as integer) as purchased_menswear,
    cast(nullif(trim(womens), '') as integer) as purchased_womenswear,
    nullif(trim(zip_code), '') as zip_category,
    cast(nullif(trim(newbie), '') as integer) as new_customer,
    nullif(trim(channel), '') as purchase_channel,
    nullif(trim(segment), '') as campaign_group,
    cast(nullif(trim(visit), '') as integer) as visited,
    cast(nullif(trim(conversion), '') as integer) as converted,
    cast(nullif(trim(spend), '') as decimal(18, 2)) as revenue

from {{ source('raw', 'hillstrom') }}
