from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Secret word (later you can randomize this if you want)
SECRET_WORD = "python"

@app.route("/", methods=["GET", "POST"])
def index():
    # Initialize session variables
    if "secret_word" not in session:
        session["secret_word"] = SECRET_WORD
        session["guessed_word"] = "_" * len(SECRET_WORD)   # store as string
        session["wrong_guesses"] = []
        session["max_tries"] = 6

    last_guess = ""

    if request.method == "POST":
        guess = request.form.get("guess", "").lower()
        last_guess = guess

        if guess and guess.isalpha() and len(guess) == 1:
            secret_word = session["secret_word"]
            guessed_word = list(session["guessed_word"])  # convert to list for editing

            if guess in secret_word:
                for i, letter in enumerate(secret_word):
                    if letter == guess:
                        guessed_word[i] = guess
                session["guessed_word"] = "".join(guessed_word)
            else:
                if guess not in session["wrong_guesses"]:
                    session["wrong_guesses"].append(guess)

    # Check status
    if "_" not in session["guessed_word"]:
        result = f"🎉 You WON! The word was: {session['secret_word']}"
        game_over = True
    elif len(session["wrong_guesses"]) >= session["max_tries"]:
        result = f"💀 You LOST! The word was: {session['secret_word']}"
        game_over = True
    else:
        result = None
        game_over = False

    return render_template(
        "index.html",
        guessed_word=" ".join(session["guessed_word"]),
        wrong_guesses=session["wrong_guesses"],
        remaining=session["max_tries"] - len(session["wrong_guesses"]),
        result=result,
        game_over=game_over,
        last_guess=last_guess
    )

@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
