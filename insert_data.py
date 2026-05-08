import pandas as pd

from app import app
from database import db
from weather_model import Weather

df = pd.read_csv("data/delhi_weather.csv")

df['dt_txt'] = pd.to_datetime(df['dt_txt'])

df['year'] = df['dt_txt'].dt.year
df['month'] = df['dt_txt'].dt.month

with app.app_context():

    for index, row in df.iterrows():

        weather = Weather(

            dt_txt=str(row['dt_txt']),

            temp=row['temp'],

            temp_min=row['temp_min'],

            temp_max=row['temp_max'],

            pressure=row['pressure'],

            humidity=row['humidity'],

            main=row['main'],

            description=row['description'],

            wind_speed=row['wind_speed'],

            year=row['year'],

            month=row['month'],

            date=row['date'],
        )

        db.session.add(weather)

    db.session.commit()

    print("Data Inserted Successfully")