from flask import Flask, render_template, request
from textblob import TextBlob

print("App started")

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""
    
    if request.method == 'POST':
        review = request.form['review']
        polarity = TextBlob(review).sentiment.polarity
        
        if polarity > 0:
            result = "Positive 😊"
        elif polarity < 0:
            result = "Negative 😞"
        else:
            result = "Neutral 😐"
            
    return render_template('index.html', result=result)

if __name__ == '__main__':
    print("Running Flask")
    app.run(debug=True)