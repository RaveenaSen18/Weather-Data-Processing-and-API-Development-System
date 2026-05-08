import pandas as pd

df = pd.read_csv("data/delhi_weather.csv")

print(df.head())

print(df.columns)

print(df.info())

df['dt_txt'] = pd.to_datetime(df['dt_txt'])

df['year'] = df['dt_txt'].dt.year

df['month'] = df['dt_txt'].dt.month

print(df.isnull().sum())

print(df.duplicated().sum())

print(df.head())