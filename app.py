from flask import Flask
from database import db
from weather_model import Weather
import statistics

app = Flask(__name__)

# DATABASE CONFIG
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# CREATE TABLES
with app.app_context():
    db.create_all()


# ---------------- HOME API ----------------
@app.route('/')
def home():
    return "Weather API Running Successfully"


# ---------------- TEST API ----------------
@app.route('/test')
def test():
    return "TEST WORKING"


# ---------------- API 1: DATE FILTER ----------------
@app.route('/weather/date/<date_value>')
def get_weather_by_date(date_value):

    records = Weather.query.filter_by(date=date_value).all()

    result = []

    for record in records:

        result.append({

            "date": record.date,
            "temperature": record.temp,
            "humidity": record.humidity,
            "pressure": record.pressure,
            "weather_condition": record.main,
            "description": record.description

        })

    return result


# ---------------- API 2: MONTH FILTER ----------------
@app.route('/weather/month/<int:month_value>')
def get_weather_by_month(month_value):

    records = Weather.query.filter_by(month=month_value).all()

    result = []

    for record in records:

        result.append({

            "date": record.date,
            "temperature": record.temp,
            "humidity": record.humidity,
            "pressure": record.pressure,
            "weather_condition": record.main,
            "description": record.description

        })

    return result


# ---------------- API 3: STATISTICS ----------------
@app.route('/weather/stats/<int:year_value>/<int:month_value>')
def weather_stats(year_value, month_value):

    records = Weather.query.filter_by(year=year_value, month=month_value).all()

    temps = [r.temp for r in records]

    if not temps:
        return {"message": "No data found"}

    return {

        "year": year_value,
        "month": month_value,

        "max_temp": max(temps),
        "min_temp": min(temps),
        "median_temp": statistics.median(temps),
        "average_temp": sum(temps) / len(temps)

    }


# ---------------- RUN SERVER ----------------
if __name__ == '__main__':
    app.run(debug=True)