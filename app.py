from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # The main dashboard
    return render_template('index.html')

@app.route('/applications')
def applications():
    # Page 1: List of job applications
    return render_template('applications.html')

@app.route('/interviews')
def interviews():
    # Page 2: Interview schedule
    return render_template('interviews.html')

if __name__ == '__main__':
    app.run(debug=True)