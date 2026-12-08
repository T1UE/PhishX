

import subprocess
from flask import Flask, request, render_template
import threading
import threading
import time

# app = Flask(__name__)
app = Flask(__name__, static_folder=".", static_url_path="")



@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        print("\n========== NEW SUBMISSION ==========")
        print(f"Username: {username}")
        print(f"Password: {password}")
        print("====================================\n")
        with open("users.txt", "a") as file:
            file.write("Username : ", password)
            file.write("password : ", username)
            file.write("\n---------------------------")


        return render_template("index.html", success=True)

    return render_template("index.html", success=False)


if __name__ == "__main__":
    subprocess.Popen(["ngrok", "http", "5001"])
    app.run(host="127.0.0.1", port=5001)
    # time.sleep(4)
    # subprocess.run(["ngrok", "http", "5001"])
    # threading.Thread(target=ngrok).start()