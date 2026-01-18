from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def regex_matcher():
    matches = None
    test_string = ""
    regex = ""
    
    if request.method == "POST":
        test_string = request.form.get("test_string", "")
        regex = request.form.get("regex", "")
        try:
            pattern = re.compile(regex)
            matches = pattern.findall(test_string)
        except re.error:
            matches = []
    
    return render_template("value.html", matches=matches, test_string=test_string, regex=regex)

if __name__ == "__main__":
    app.run(debug=True)