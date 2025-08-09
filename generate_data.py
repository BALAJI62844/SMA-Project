import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data():
    parties = ['Party A', 'Party B', 'Party C', 'Party D']
    platforms = ['Instagram', 'Facebook', 'Twitter', 'YouTube']
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2025, 4, 1)
    data = []

    for party in parties:
        for platform in platforms:
            date = start_date
            followers = random.randint(10000, 50000)
            while date <= end_date:
                posts = random.randint(3, 10)
                for _ in range(posts):
                    reach = np.random.randint(1000, 100000)
                    likes = np.random.randint(100, max(101, reach // 2))
                    comments = np.random.randint(1, max(2, likes // 10))
                    shares = np.random.randint(1, max(2, comments))
                    data.append([
                        party,
                        platform,
                        date.strftime('%Y-%m-%d'),
                        followers,
                        reach,
                        likes,
                        comments,
                        shares
                    ])
                # simulate monthly growth
                date += timedelta(days=30)
                followers += random.randint(500, 5000)

    df = pd.DataFrame(data, columns=[
        'party', 'platform', 'date', 'followers', 'reach', 'likes', 'comments', 'shares'
    ])
    df.to_csv('political_social_data.csv', index=False)
    print("✅ Data saved to political_social_data.csv")

if __name__ == '__main__':
    generate_sample_data()
