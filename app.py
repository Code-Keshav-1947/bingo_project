from flask import Flask, render_template, url_for , request, jsonify
from flask_sqlalchemy import SQLAlchemy   # type: ignore
import random
import json

app = Flask(__name__)
app.secret_key = 'bingo_secret'  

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
    called_numbers = db.Column(db.Text, default="[]") # Store drawn numbers

with app.app_context():
    db.create_all()

def reshape_grid(flat_grid, size):
    return [flat_grid[i:i+size] for i in range(0, len(flat_grid),size)]

def check_bingo(grid, selected):
    size = len(grid)
    bingo_count = 0
    
    # Rows
    for row in grid:
        if all(num in selected for num in row):
            bingo_count += 1
            
    # Columns
    for col_idx in range(size):
        if all(grid[row_idx][col_idx] in selected for row_idx in range(size)):
            bingo_count += 1
            
    # Diagonals
    if all(grid[i][i] in selected for i in range(size)):
        bingo_count += 1
    if all(grid[i][size - 1 - i] in selected for i in range(size)):
        bingo_count += 1
    
    return bingo_count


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
        user_grid  = json.dumps(genrate_num())
        opponent_grid = json.dumps(genrate_num())

        game=Game(
            user_grid = user_grid,
            opponent_grid = opponent_grid
        )
        db.session.add(game)
        db.session.commit()

    else:
        user_grid= json.loads(game.user_grid)
        opponent_grid=json.loads(game.opponent_grid)

    return render_template("easy.html",user_grid=user_grid,opponent_grid=opponent_grid)

@app.route("/medium")
def medium():
    game=Game.query.first()

    if game is None:
        user_grid  = json.dumps(genrate_num())
        opponent_grid = json.dumps(genrate_num())

        game=Game(
            user_grid = user_grid,
            opponent_grid = opponent_grid
        )
        db.session.add(game)
        db.session.commit()

    else:
        user_grid= json.loads(game.user_grid)
        opponent_grid=json.loads(game.opponent_grid)

    return render_template("medium.html",user_grid=user_grid,opponent_grid=opponent_grid)

@app.route("/hard")
def hard():
    game=Game.query.first()

    if game is None:
        user_grid  = json.dumps(genrate_num())
        opponent_grid = json.dumps(genrate_num())

        game=Game(
            user_grid = user_grid,
            opponent_grid = opponent_grid
        )
        db.session.add(game)
        db.session.commit()
    else:
        user_grid= json.loads(game.user_grid)
        opponent_grid=json.loads(game.opponent_grid)

    return render_template("hard.html",user_grid=user_grid,opponent_grid=opponent_grid)

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    selected = data.get('selected') # User's marked numbers
    game = Game.query.first()
    
    # 1. Check User's Bingo
    user_grid = reshape_grid(json.loads(game.user_grid), 5)
    user_bingo = check_bingo(user_grid, selected)

    # 2. Opponent AI Logic
    # The opponent automatically "marks" any number the user just called 
    # OR you can draw a new random number for both.
    opp_grid_flat = json.loads(game.opponent_grid)
    # Filter opponent's grid against numbers already called
    opp_selected = [n for n in opp_grid_flat if n in selected] 
    opp_bingo = check_bingo(reshape_grid(opp_grid_flat, 5), opp_selected)

    return jsonify({
        'user_bingo': user_bingo,
        'opponent_bingo': opp_bingo
    })

import random
import json

# Add 'called_numbers' to your Game model if you haven't already
# class Game(db.Model):
#    ...
#    called_numbers = db.Column(db.Text, default='[]')

@app.route('/draw_number', methods=['POST'])
def draw_number():
    game = Game.query.first()
    called = json.loads(game.called_numbers)
    
    # Create a pool of remaining numbers
    all_numbers = list(range(1, 26))
    available = [n for n in all_numbers if n not in called]
    
    if not available:
        return jsonify({'message': 'All numbers called!', 'over': True})
    
    new_number = random.choice(available)
    called.append(new_number)
    
    game.called_numbers = json.dumps(called)
    db.session.commit()
    
    return jsonify({'new_number': new_number, 'called': called})


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')