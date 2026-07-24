from flask import Flask, render_template, request, send_file, redirect, flash
from core.downloader import TwitterDownloader
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

app.secret_key = "twitter"

downloader = TwitterDownloader()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/download", methods=["POST"])
def download():

    url = request.form.get("url")

    if not url:
        flash("Masukkan URL terlebih dahulu")
        return redirect("/")

    try:

        filename = downloader.download(url)

        return send_file(
            filename,
            as_attachment=True
        )

    except Exception as e:

        flash(str(e))
        return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)