import json
import pandas as pd

# Load JSON
with open("in_network_rates.json", "r") as f:
    data = json.load(f)

# Extract "in_network" section
in_network = data.get("in_network", [])

# Flatten into a DataFrame
records = []
for item in in_network:
    name = item.get("name")
    tin = item.get("tin", {}).get("value")
    for rate in item.get("negotiated_rates", []):
        for price in rate.get("negotiated_prices", []):
            records.append({
                "provider_name": name,
                "tin": tin,
                "billing_code": rate.get("billing_code"),
                "billing_code_type": rate.get("billing_code_type"),
                "negotiated_rate": price.get("negotiated_rate"),
                "service_code": price.get("service_code"),
            })

df = pd.DataFrame(records)

# Save as CSV and Excel
df.to_csv("in_network_rates.csv", index=False)
df.to_excel("in_network_rates.xlsx", index=False)

print("✅ Data exported to CSV and Excel")
