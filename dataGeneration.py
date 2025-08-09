import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set seed
random.seed(42)
np.random.seed(42)

# IPL teams and platforms
teams = ['CSK', 'MI', 'RCB', 'KKR', 'RR', 'SRH', 'DC', 'LSG', 'GT', 'PBKS']
sentiments = ['loyal', 'toxic']
platforms = ['Instagram', 'Facebook', 'Twitter', 'YouTube']

# Generate synthetic data
def generate_data(n=5000):
    start_date = datetime(2018, 1, 1)
    data = []
    for _ in range(n):
        data.append({
            'timestamp': start_date + timedelta(days=random.randint(0, 2500)),
            'team': random.choice(teams),
            'platform': random.choice(platforms),
            'fan_sentiment': random.choices(sentiments, weights=[0.7, 0.3])[0],
            'engagement': random.randint(50, 10000),
            'reach': round(random.uniform(0.2, 1.0), 2)
        })
    return pd.DataFrame(data)

df = generate_data()
df.to_csv("ipl_fan_data.csv", index=False)
