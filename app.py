from flask import Flask, render_template,url_for
from flask_sqlalchemy import SQLAlchemy  # type: ignore
import random

app = Flask(__name__)

@app.after_request
def add_header(response):
    response.cache_control.no_store = True
    return response

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer,primary_key= True)
    username = db.Column(db.String(100))
    profile_photo = db.Column(db.String(100))


user_names=[
    "LuckyPlayer",
    "SmartPlayer",
    "ProPlayer",
    "ShadowPlayer",
    "FastPlayer"
]
photos=[
    "img/avtar1.png",
    "img/avtar2.png",
    "img/avtar3.png",
    "img/avtar4.png",
    "img/avtar5.png"
]

def genrate_num():
    num = list(range(1,26))
    random.shuffle(num)
    return num

user_name= random.choice(user_names)
photo = random.choice(photos)
newuser = User(
    username = user_name,
    profile_photo = photo
)
with app.app_context():
    db.create_all()
    user = User.query.first()

    if user is None:
        db.session.add(newuser)
        db.session.commit()

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_grid = db.Column(db.Text)
    opponent_grid = db.Column(db.Text)

with app.app_context():
    db.create_all()
    
@app.route("/")
def home():
    user = User.query.first()
    Game.query.delete()
    db.session.commit()
    return render_template ("index.html", user= user)

@app.route("/settings") 
def settings():
    return render_template("settings.html")

@app.route("/account")
def accounts():
    
    user = User.query.first()
    return render_template("account.html",user = user)

@app.route("/sound")
def sound():
    return render_template("sound.html")

@app.route("/privacy")
def privacy():
    return render_template("policy.html")

@app.route("/easy")
def easy():
    game=Game.query.first()

    if game is None:
        user_grid  = genrate_num()
        opponent_grid = genrate_num()

        game=Game(
            user_grid = str(user_grid),
            opponent_grid = str(opponent_grid)
        )
        db.session.add(game)
        db.session.commit()

    else:
        user_grid= eval(game.user_grid)
        opponent_grid=eval(game.opponent_grid)

    return render_template("easy.html",user_grid=user_grid,opponent_grid=opponent_grid)

@app.route("/medium")
def medium():
    game=Game.query.first()

    if game is None:
        user_grid  = genrate_num()
        opponent_grid = genrate_num()

        game=Game(
            user_grid = str(user_grid),
            opponent_grid = str(opponent_grid)
        )
        db.session.add(game)
        db.session.commit()

    else:
        user_grid= eval(game.user_grid)
        opponent_grid=eval(game.opponent_grid)

    return render_template("medium.html",user_grid=user_grid,opponent_grid=opponent_grid)

@app.route("/hard")
def hard():
    game=Game.query.first()

    if game is None:
        user_grid  = genrate_num()
        opponent_grid = genrate_num()

        game=Game(
            user_grid = str(user_grid),
            opponent_grid = str(opponent_grid)
        )
        db.session.add(game)
        db.session.commit()
    else:
        user_grid= eval(game.user_grid)
        opponent_grid=eval(game.opponent_grid)

    return render_template("hard.html",user_grid=user_grid,opponent_grid=opponent_grid)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')