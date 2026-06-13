from flask import Flask, request, jsonify, render_template_string
from deep_translator import GoogleTranslator

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Language Translator</title>
    <style>
        body{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: auto;
            padding: 20px;
        }

        textarea{
            width: 100%;
            height: 150px;
            margin-bottom: 15px;
        }

        select, button{
            padding: 10px;
            margin: 5px;
        }

        #output{
            border: 1px solid #ccc;
            padding: 15px;
            min-height: 80px;
            margin-top: 15px;
            background-color: #f5f5f5;
        }
    </style>
</head>
<body>

    <h2>Language Translation Tool</h2>

    <textarea id="text" placeholder="Enter text here"></textarea>

    <br>

    <select id="source">
        <option value="en">English</option>
        <option value="hi">Hindi</option>
        <option value="fr">French</option>
        <option value="de">German</option>
        <option value="es">Spanish</option>
    </select>

    <select id="target">
        <option value="hi">Hindi</option>
        <option value="en">English</option>
        <option value="fr">French</option>
        <option value="de">German</option>
        <option value="es">Spanish</option>
    </select>

    <button onclick="translateText()">Translate</button>

    <h3>Translated Text:</h3>

    <div id="output"></div>

    <script>
        async function translateText(){

            const text = document.getElementById("text").value;
            const source = document.getElementById("source").value;
            const target = document.getElementById("target").value;

            const response = await fetch("/translate",{
                method:"POST",
                headers:{
                    "Content-Type":"application/json"
                },
                body:JSON.stringify({
                    text:text,
                    source:source,
                    target:target
                })
            });

            const data = await response.json();

            document.getElementById("output").innerText =
            data.translation;
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/translate", methods=["POST"])
def translate():

    data = request.get_json()

    text = data["text"]
    source = data["source"]
    target = data["target"]

    try:

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        return jsonify({
            "translation": translated
        })

    except Exception as e:

        return jsonify({
            "translation": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)

