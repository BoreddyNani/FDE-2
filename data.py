import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)

Bases=["MacDill AFB", "Eglin AFB", "Patrick SFB", "NAS Jacksonville", "Camp Blanding"]
Type=["HMMWV", "M1 Abrams", "CH-47 Chinook", "Stryker", "M109 Paladin"]
Status = ["Operational", "Maintenance", "Critical"] 

def gen_data(n=50):
    rows=[]
    for i in range(n):
        last_maint=datetime.now()-timedelta(days=random.randint(1,180))
        next_maint=datetime.now() + timedelta(days=random.randint(30,90))
        rows.append({
            "unitId": f"UNIT-{i+1:03d}",
            "Type": random.choice(Type),
            "Base": random.choice(Bases),
            "Status": random.choice(Status),
            "Last Maintenance": last_maint.date(),
            "Next Maintenance": next_maint.date(),
            "Anomaly": random.random()< 0.15
        })
    return pd.DataFrame(rows)
df=gen_data()
df.to_csv('data.csv', index=False)