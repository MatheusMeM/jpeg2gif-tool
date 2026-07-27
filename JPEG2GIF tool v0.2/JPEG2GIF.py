from flask import Flask, request, render_template, send_file, url_for, send_from_directory
from PIL import Image
import imageio
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
GIF_FOLDER = 'gifs'

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

if not os.path.exists(GIF_FOLDER):
    os.makedirs(GIF_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    files = request.files.getlist('images')
    filenames = []
    for file in files:
        filename = file.filename
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        filenames.append(filename)
    
    return render_template('reorder.html', filenames=filenames)

@app.route('/create_gif', methods=['POST'])
def create_gif():
    filenames = request.form.getlist('filenames')
    delay = int(request.form['delay'])
    loop = int(request.form['loop'])

    images = []
    for filename in filenames:
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        images.append(imageio.imread(filepath))
    
    gif_path = os.path.join(GIF_FOLDER, 'output.gif')
    imageio.mimsave(gif_path, images, duration=delay / 1000, loop=loop)
    
    return send_file(gif_path, as_attachment=True)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
