from database import db

class Weather(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    dt_txt = db.Column(db.String(100))

    temp = db.Column(db.Float)

    temp_min = db.Column(db.Float)

    temp_max = db.Column(db.Float)

    pressure = db.Column(db.Integer)

    humidity = db.Column(db.Integer)

    main = db.Column(db.String(50))

    description = db.Column(db.String(100))

    wind_speed = db.Column(db.Float)

    year = db.Column(db.Integer)

    month = db.Column(db.Integer)

    date = db.Column(db.String(50))