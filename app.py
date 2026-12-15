from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

RIDDLES = [
    {"question": "What has keys but cannot open locks?", "answer": "piano"},
    {"question": "What gets wetter the more it dries?", "answer": "towel"},
    {"question": "What has a neck but no head?", "answer": "bottle"},
    {"question": "What can travel around the world while staying in a corner?", "answer": "stamp"},
    {"question": "What has hands but cannot clap?", "answer": "clock"},
    {"question": "What has many teeth but cannot bite?", "answer": "comb"},
    {"question": "What goes up but never comes down?", "answer": "age"},
    {"question": "What has one eye but cannot see?", "answer": "needle"},
    {"question": "What has words but never speaks?", "answer": "book"},
    {"question": "What has a bed but never sleeps?", "answer": "river"},
]

def fetch_riddle():
    riddle_id = random.randrange(len(RIDDLES))
    return {"id": riddle_id, "question": RIDDLES[riddle_id]["question"]}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_riddle', methods=['GET'])
def get_riddle():
    riddle = fetch_riddle()
    return jsonify(riddle)

@app.route('/reveal/<int:riddle_id>', methods=['GET'])
def reveal_answer(riddle_id):
    if not 0 <= riddle_id < len(RIDDLES):
        return jsonify({"error": "Unknown riddle"}), 404
    return jsonify({"answer": RIDDLES[riddle_id]["answer"]})

@app.route('/check_answer', methods=['POST'])
def check_answer():
    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get('answer'), str) or type(data.get('riddle_id')) is not int:
            return jsonify({"error": "Invalid request data"}), 400
        riddle_id = data['riddle_id']
        if not 0 <= riddle_id < len(RIDDLES):
            return jsonify({"error": "Unknown riddle"}), 404
        user_answer = data['answer'].strip().lower()
        correct_answer = RIDDLES[riddle_id]['answer'].lower()
        
        if user_answer == correct_answer:
            return jsonify({"correct": True, "message": "✅ Correct! Next riddle coming up."})
        else:
            return jsonify({"correct": False, "message": "❌ Incorrect. Try again!"})
    except Exception as e:
        print(f"Error processing answer: {e}")
        return jsonify({"error": "Server error"}), 500

if __name__ == '__main__':
    app.run()
