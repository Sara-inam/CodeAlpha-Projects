from flask import Flask, jsonify, request
from flask_cors import CORS
import random
from words import words

app = Flask(__name__)
CORS(app)

game_data = {}

MAX_ATTEMPTS = 6


@app.route('/start', methods=['GET'])
def start_game():
    selected = random.choice(words)

    word = selected["word"]

    game_data["word"] = word
    game_data["guessed"] = []
    game_data["attempts"] = MAX_ATTEMPTS
    game_data["hint"] = selected["hint"]
    game_data["category"] = selected["category"]

    hidden_word = "_ " * len(word)

    return jsonify({
        "hidden_word": hidden_word.strip(),
        "attempts": MAX_ATTEMPTS,
        "hint": game_data["hint"],
        "category": game_data["category"],
        "message": "Game Started!"
    })


@app.route('/guess', methods=['POST'])
def guess_letter():

    data = request.json
    letter = data.get("letter", "").lower()

    word = game_data.get("word")
    guessed = game_data.get("guessed")
    attempts = game_data.get("attempts")

    if not word:
        return jsonify({"error": "Start the game first!"})

    if letter in guessed:
        return jsonify({
            "message": "Already guessed!",
            "attempts": attempts
        })

    guessed.append(letter)

    if letter not in word:
        attempts -= 1
        game_data["attempts"] = attempts

    hidden_word = ""

    for char in word:
        if char in guessed:
            hidden_word += char + " "
        else:
            hidden_word += "_ "

    game_over = attempts == 0
    win = "_" not in hidden_word

    response = {
        "hidden_word": hidden_word.strip(),
        "attempts": attempts,
        "game_over": game_over,
        "win": win
    }

    if game_over:
        response["word"] = word
        response["message"] = "Game Over!"

    if win:
        response["message"] = "You Won!"

    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)