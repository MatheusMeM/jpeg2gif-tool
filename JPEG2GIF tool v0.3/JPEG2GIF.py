from flask import Flask, request, render_template, send_file, send_from_directory, redirect, flash
import imageio
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
GIF_FOLDER = 'gifs'
app.secret_key = 'supersecretkey'  # Necessary for flashing messages

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

if not os.path.exists(GIF_FOLDER):
    os.makedirs(GIF_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'jpg', 'jpeg', 'png'}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    files = request.files.getlist('images')
    filenames = []
    for file in files:
        if file and allowed_file(file.filename):
            filename = file.filename
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            filenames.append(filename)
    
    if not filenames:
        flash('No files uploaded.')
        return redirect('/')
    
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
            images.append(imageio.imread(filepath))
        else:
            print(f"File does not exist: {filepath}")
    
    if not images:
        flash('No images found to create GIF.')
        print("No images found after reading files")
        return redirect('/')

    gif_path = os.path.join(GIF_FOLDER, 'output.gif')
    try:
        print("Saving GIF to path:", gif_path)
        imageio.mimsave(gif_path, images, duration=delay / 1000, loop=loop)
        print("GIF saved successfully")
    except Exception as e:
        flash(f'An error occurred while creating the GIF: {e}')
        print(f"Error occurred: {e}")
        return redirect('/')

    return send_file(gif_path, as_attachment=True)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
