from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "my_super_secret_key"


@app.route("/", methods=["GET", "POST"])
def home():

    # Start a new game
    if "secret_number" not in session:
        session["secret_number"] = random.randint(1, 100)
        session["attempts"] = 0

    message = "Guess a number between 1 and 100"
    color = "black"

    if request.method == "POST":

        # Reset Game
        if request.form.get("action") == "reset":
            session["secret_number"] = random.randint(1, 100)
            session["attempts"] = 0
            message = "🎮 New Game Started!"
            color = "green"

        else:
            guess = request.form.get("guess", "")

            if not guess.isdigit():
                message = "Please enter a valid number."
                color = "red"

            else:
                guess = int(guess)
                session["attempts"] += 1

                if guess < session["secret_number"]:
                    message = "⬆ Too Low!"
                    color = "blue"

                elif guess > session["secret_number"]:
                    message = "⬇ Too High!"
                    color = "red"

                else:
                    message = (
                        f"🎉 Congratulations! "
                        f"You guessed the number in {session['attempts']} attempts."
                    )
                    color = "green"

                    # Start another game
                    session["secret_number"] = random.randint(1, 100)
                    session["attempts"] = 0

    return render_template(
        "index.html",
        message=message,
        color=color,
        attempts=session["attempts"],
    )


if __name__ == "__main__":
    app.run(debug=True)