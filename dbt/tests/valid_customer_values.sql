select row_id
from {{ ref('stg_hillstrom') }}
where recency_months not between 1 and 12
   or historical_spend < 0
   or revenue < 0
   or (converted = 0 and revenue > 0)
   or (converted = 1 and revenue = 0)
