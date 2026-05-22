from flask import Flask, render_template, request
from ciphers import caesar, vigenere, aes_cipher

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    encrypted = decrypted = ""
    if request.method == "POST":
        msg = request.form["message"]
        key = request.form["key"]
        cipher = request.form["cipher"]
        action = request.form["action"]

        try:
            if cipher == "caesar":
                shift = int(key)
                if action == "encrypt":
                    encrypted = caesar.encrypt(msg, shift)
                else:
                    decrypted = caesar.decrypt(msg, shift)

            elif cipher == "vigenere":
                if action == "encrypt":
                    encrypted = vigenere.encrypt(msg, key)
                else:
                    decrypted = vigenere.decrypt(msg, key)

            elif cipher == "aes":
                if len(key) not in [16, 24, 32]:
                    encrypted = decrypted = "AES key must be 16,24,32 chars"
                else:
                    if action == "encrypt":
                        encrypted = aes_cipher.encrypt(msg, key)
                    else:
                        decrypted = aes_cipher.decrypt(msg, key)
        except Exception as e:
            encrypted = decrypted = f"Error: {e}"

    return render_template("index.html", encrypted=encrypted, decrypted=decrypted)

if __name__ == "__main__":
    app.run(debug=True)
