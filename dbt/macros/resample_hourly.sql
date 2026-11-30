{% macro resample_hourly(relation, ts_col='timestamp', value_cols=[], group_cols=[], agg='avg') %}
select
    date_trunc('hour', {{ ts_col }}) as {{ ts_col }},
    {%- for c in group_cols %}
    {{ c }},
    {%- endfor %}
    {%- for c in value_cols %}
    {{ agg }}({{ c }}) as {{ c }}{{ "," if not loop.last }}
    {%- endfor %}
from {{ relation }}
group by all
{% endmacro %}