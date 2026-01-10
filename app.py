from flask import Flask, render_template, jsonify
from src.parser import RepoParser
import os

app = Flask(__name__)
SQL_FOLDER = "./tests"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/graph')
def get_graph():
    parser = RepoParser(SQL_FOLDER)
    data = parser.scan()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
