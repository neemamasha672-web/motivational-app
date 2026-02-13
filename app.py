import sqlite3

conn = sqlite3.connect('quotes.db')
c = conn.cursor()

# Tengeneza table ya quotes
c.execute('''
CREATE TABLE IF NOT EXISTS quotes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL
)
''')

# Ongeza quote sample
c.execute('INSERT INTO quotes (text) VALUES (?)', ("Jiamini, unaweza!",))
conn.commit()
conn.close()

from flask import Flask, render_template_string, request, redirect
import sqlite3
import random

app = Flask(__name__)


def get_quotes():
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()
    c.execute("SELECT text FROM quotes")
    all_quotes = [row[0] for row in c.fetchall()]
    conn.close()
    return all_quotes


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        new_quote = request.form.get("quote")
        if new_quote:
            conn = sqlite3.connect('quotes.db')
            c = conn.cursor()
            c.execute("INSERT INTO quotes (text) VALUES (?)", (new_quote,))
            conn.commit()
            conn.close()
        return redirect("/")

    quotes = get_quotes()
    quote = random.choice(quotes) if quotes else "Hakuna quote bado."

    return render_template_string("""
        <html>
            <head>
                <title>Motivational App</title>
            </head>
            <body style="text-align:center; margin-top:50px;">
                <h1>{{ quote }}</h1>
                <form method="POST">
                    <input type="text" name="quote" placeholder="Andika quote yako" required>
                    <button type="submit">Ongeza Quote</button>
                </form>
                <br>
                <a href="/">Pata Quote Nyingine</a>
            </body>
        </html>
    """, quote=quote)


if __name__ == "__main__":
    app.run(debug=True)
