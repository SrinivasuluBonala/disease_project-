from flask import Flask, render_template, request

app = Flask(__name__)

# Simple disease database
diseases = {
    "diabetes": {
        "description": "A disease that affects blood sugar levels.",
        "symptoms": "Frequent urination, increased thirst",
        "treatment": "Insulin, diet control"
    },
    "malaria": {
        "description": "A mosquito-borne infectious disease.",
        "symptoms": "Fever, chills, sweating",
        "treatment": "Antimalarial drugs"
    }
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/search', methods=['POST'])
def search():
    disease_name = request.form['disease'].lower()
    result = diseases.get(disease_name)

    return render_template("result.html", disease=disease_name, data=result)

if __name__ == "__main__":
    app.run(debug=True)