from flask import Flask, request, render_template, send_file, url_for, send_from_directory, flash, redirect
from PIL import Image
import imageio.v2 as imageio
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'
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
    print("Received request to create GIF")
    filenames = request.form.getlist('filenames')
    if not filenames:
        flash('No images selected for GIF creation.')
        print("No filenames received")
        return redirect('/')

    print(f"Filenames received: {filenames}")
    
    delay = int(request.form['delay'])
    loop = int(request.form['loop'])
    print(f"Delay: {delay}, Loop: {loop}")

    images = []
    for filename in filenames:
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.exists(filepath):
            print(f"Reading file: {filepath}")
            images.append(Image.open(filepath))
        else:
            print(f"File does not exist: {filepath}")
    
    if not images:
        flash('No images found to create GIF.')
        print("No images found after reading files")
        return redirect('/')

    gif_path = os.path.join(GIF_FOLDER, 'output.gif')
    try:
        print("Saving GIF to path:", gif_path)
        images[0].save(
            gif_path,
            save_all=True,
            append_images=images[1:],
            duration=delay,
            loop=loop
        )
        print("GIF saved successfully")
    except Exception as e:
        flash(f'An error occurred while creating the GIF: {e}')
        print(f"Error occurred: {e}")
        return redirect('/')

    return send_file(gif_path, as_attachment=True)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/gifs/<filename>')
def serve_gif(filename):
    return send_from_directory(GIF_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
