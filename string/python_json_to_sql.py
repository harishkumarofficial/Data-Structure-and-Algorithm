# Define the JSON-like input
data = {
    "tableName": "invoice_items",
    "fields": ["invoice_id", "unit_price", "quantity"],
    "where": {
        "and": [
            {
                "or": [
                    {
                        "and": [
                            {"field": "unit_price", "operator": ">", "value": 50},
                            {"field": "quantity", "operator": "<", "value": 10}
                        ]
                    },
                    {
                        "field": "invoice__r.customer__r.region__r.region_name",
                        "operator": "=",
                        "value": "North"
                    }
                ]
            },
            {
                "and": [
                    {
                        "field": "invoice_date",
                        "operator": "between",
                        "value": ["2024-01-01", "2024-12-31"]
                    },
                    {
                        "or": [
                            {"field": "total_price", "operator": ">", "value": 500},
                            {"field": "total_price", "operator": "<", "value": 100}
                        ]
                    }
                ]
            }
        ]
    },
    "order_by": [{"field": "invoice_date", "direction": "DESC"}],
    "limit": 10,
    "offset": 0,
    "distinct": False
}

# Helper function to build condition strings
def build_condition(condition):
    if 'field' in condition:
        field = condition["field"]
        op = condition["operator"]
        val = condition["value"]

        if op.lower() == "between":
            return f"{field} BETWEEN '{val[0]}' AND '{val[1]}'"
        elif isinstance(val, str):
            return f"{field} {op} '{val}'"
        else:
            return f"{field} {op} {val}"

    elif 'and' in condition:
        parts = [build_condition(c) for c in condition['and']]
        return '(' + ' AND '.join(parts) + ')'

    elif 'or' in condition:
        parts = [build_condition(c) for c in condition['or']]
        return '(' + ' OR '.join(parts) + ')'

    return ""

# Build the SQL string
fields = ", ".join(data["fields"])
table = data["tableName"]
where_clause = build_condition(data["where"])
order_by_clause = ", ".join(
    f"{order['field']} {order['direction']}" for order in data.get("order_by", [])
)

query = f"SELECT {fields}\nFROM {table}\n"
if where_clause:
    query += f"WHERE {where_clause}\n"
if order_by_clause:
    query += f"ORDER BY {order_by_clause}\n"
if data.get("limit") is not None:
    query += f"LIMIT {data['limit']} "
    if data.get("offset"):
        query += f"OFFSET {data['offset']}"
    query += ";"

print(query)
