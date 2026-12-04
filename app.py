from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Basic biology knowledge base
# Expand this dictionary with your own study notes!
biology_data = {
    "mitochondria": "The mitochondria is the powerhouse of the cell, responsible for generating most of the cell's supply of ATP.",
    "photosynthesis": "The process by which green plants use sunlight to synthesize foods from carbon dioxide and water.",
    "dna": "Deoxyribonucleic acid, the carrier of genetic information present in nearly all living organisms.",
    "osmosis": "The net movement of solvent molecules through a selectively permeable membrane from high to low water potential."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.form.get("question", "").lower()

    # Simple keyword matching logic
    response = "I'm still learning! Try asking about 'mitochondria', 'photosynthesis', 'DNA', or 'osmosis'."
    
    for key in biology_data:
        if key in user_input:
            response = biology_data[key]
            break

    return jsonify({"answer": response})

if __name__ == "__main__":
    app.run(debug=True)
