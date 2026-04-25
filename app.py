from flask import Flask, render_template

app = Flask(__name__)

# Sample restaurant menu data
menu = {
    "Starters": [
        {"name": "Tomato Soup", "price": 120},
        {"name": "Spring Rolls", "price": 150},
    ],
    "Main Course": [
        {"name": "Paneer Butter Masala", "price": 250},
        {"name": "Chicken Biryani", "price": 300},
    ],
    "Desserts": [
        {"name": "Gulab Jamun", "price": 100},
        {"name": "Ice Cream", "price": 120},
    ]
}

@app.route("/")
def home():
    return render_template("menu.html", menu=menu)

if __name__ == "__main__":
    app.run(debug=True)
