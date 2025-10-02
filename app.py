import random
from flask import Flask, request, render_template_string

# Initialize the Flask application
app = Flask(__name__)

# HTML Template with embedded CSS (Tailwind) and JavaScript
# This keeps everything in a single file for simplicity.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rock, Paper, Scissors</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        body {
            font-family: 'Inter', sans-serif;
        }
        .choice-btn {
            transition: all 0.2s ease-in-out;
        }
        .choice-btn:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        }
    </style>
</head>
<body class="bg-gray-100 flex items-center justify-center min-h-screen">
    <div class="w-full max-w-2xl mx-auto bg-white rounded-2xl shadow-xl p-8 text-center">
        
        <h1 class="text-4xl md:text-5xl font-bold text-gray-800 mb-4">Rock, Paper, Scissors</h1>
        <p class="text-gray-600 mb-8">Choose your weapon to challenge the computer!</p>

        <!-- Form for user to make a choice -->
        <form action="/" method="post" class="flex justify-center space-x-4 md:space-x-8 mb-8">
            <button type="submit" name="choice" value="rock" class="choice-btn bg-blue-500 text-white rounded-xl p-4 md:p-6 w-32 h-32 md:w-40 md:h-40 flex flex-col items-center justify-center">
                <span class="text-4xl md:text-5xl">✊</span>
                <span class="mt-2 font-semibold">Rock</span>
            </button>
            <button type="submit" name="choice" value="paper" class="choice-btn bg-green-500 text-white rounded-xl p-4 md:p-6 w-32 h-32 md:w-40 md:h-40 flex flex-col items-center justify-center">
                <span class="text-4xl md:text-5xl">✋</span>
                <span class="mt-2 font-semibold">Paper</span>
            </button>
            <button type="submit" name="choice" value="scissors" class="choice-btn bg-red-500 text-white rounded-xl p-4 md:p-6 w-32 h-32 md:w-40 md:h-40 flex flex-col items-center justify-center">
                <span class="text-4xl md:text-5xl">✌️</span>
                <span class="mt-2 font-semibold">Scissors</span>
            </button>
        </form>

        <!-- Display results if they exist -->
        {% if result %}
        <div class="bg-gray-50 rounded-lg p-6 animate-fade-in">
            <h2 class="text-2xl font-semibold text-gray-700 mb-4">Result</h2>
            <div class="flex justify-around items-center text-lg">
                <p><strong>Your choice:</strong> <span class="capitalize">{{ player_choice }}</span></p>
                <p><strong>Computer's choice:</strong> <span class="capitalize">{{ computer_choice }}</span></p>
            </div>
            <p class="mt-4 text-3xl font-bold 
                {% if 'Win' in result %} text-green-600 
                {% elif 'Lose' in result %} text-red-600 
                {% else %} text-blue-600 {% endif %}">
                {{ result }}
            </p>
        </div>
        {% endif %}

    </div>
</body>
</html>
"""

def get_winner(player_choice, computer_choice):
    """Determines the winner of a Rock, Paper, Scissors game."""
    if player_choice == computer_choice:
        return "It's a Tie!"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        return "You Win!"
    else:
        return "You Lose!"

@app.route("/", methods=["GET", "POST"])
def play_game():
    """Handles the main game logic."""
    result = None
    player_choice = None
    computer_choice = None

    if request.method == "POST":
        player_choice = request.form.get("choice")
        if player_choice in ["rock", "paper", "scissors"]:
            choices = ["rock", "paper", "scissors"]
            computer_choice = random.choice(choices)
            result = get_winner(player_choice, computer_choice)

    return render_template_string(
        HTML_TEMPLATE,
        result=result,
        player_choice=player_choice,
        computer_choice=computer_choice
    )

if __name__ == "__main__":
    # Run the app on host 0.0.0.0 to be accessible from the container
    app.run(host='0.0.0.0', port=5000, debug=True)
