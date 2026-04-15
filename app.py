from flask import Flask, render_template, request

app = Flask(__name__)

# Simple disease data (you can add more)
disease_data = {
    "diabetes": {
        "symptoms": "High blood sugar, frequent urination",
        "treatment": "Insulin therapy"
    },
    "malaria": {
        "symptoms": "Fever, chills, sweating",
        "treatment": "Antimalarial drugs"
    },
    "flu": {
        "symptoms": "Cold, cough, fever",
        "treatment": "Rest and fluids"
    }
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/search', methods=['POST'])
def search():
    disease = request.form['disease'].lower()

    if disease in disease_data:
        data = disease_data[disease]
        return render_template("result.html", 
                               disease=disease,
                               symptoms=data["symptoms"],
                               treatment=data["treatment"])
    else:
        return render_template("result.html",
                               disease="Not Found",
                               symptoms="No data available",
                               treatment="No treatment available")

if __name__ == '__main__':
    app.run(debug=True)