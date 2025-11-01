import os
from flask import Flask, request
from pathlib import Path
from textblob import TextBlob
from uuid import uuid4
from markdown import markdown

app = Flask(__name__)

@app.post('/ping')
def ping():
    '''Greet method'''
    return {
        'msg': 'pong'
    }

@app.post('/check_grammer')
def grammer():
    '''This will check grammer'''
    data = request.get_json()
    text = data['data']
    blob = TextBlob(text)
    return {
        'data': str(blob.correct())
    }

@app.post('/save')
def save_file():
    '''save file at uploads folder'''
    Path.mkdir(Path.cwd() / 'uploads', exist_ok=True)
    file = request.files['file']
    data = file.read().decode('utf-8')
    name = f"{uuid4()}.html"
    html_file = Path.cwd() / 'uploads' / name
    html_file.write_text(markdown(data))
    return {
        'msg': 'file saved',
        'file': name
    }, 201

@app.post('/files')
def files():
    '''return list of files'''
    files_path = Path.cwd() / 'uploads'
    if not files_path.exists():     #uploads file does not exist so create one
        return {
            'files': []
        }, 404
    files = [file.name for file in files_path.iterdir()]
    return {
        'files': files
    }

@app.post('/get_file')
def html():
    '''This will return html version of markdown file that store in uploads folder'''
    data = request.get_json()
    file_name = data['name']
    html_file = Path.cwd() / 'uploads' / file_name
    if not html_file.exists():
        return {
            'msg': 'file not found'
        }, 404
    return {
        'html': html_file.read_text()
    }

if __name__ == "__main__":
    app.run(debug=True)