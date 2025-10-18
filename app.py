from flask import Flask, render_template, request, send_file
from scraper import run_scraper

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    metadata = None
    zip_path = None

    if request.method == "POST":
        # Get form data
        state = request.form["state"]
        district = request.form["district"]
        court_complex = request.form["court_complex"]
        date = request.form["date"]

        # Run scraper
        metadata, zip_path = run_scraper(state, district, court_complex, date)

    return render_template("index.html", metadata=metadata, zip_path=zip_path)

@app.route("/download/<path:filename>")
def download(filename):
    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
