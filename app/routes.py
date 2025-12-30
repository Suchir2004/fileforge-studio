import os
import uuid
from flask import Blueprint, render_template, request, send_file, current_app, url_for
from werkzeug.utils import secure_filename
from .converters.image import ImageConverter

main = Blueprint('main', __name__)
image_converter = ImageConverter()

@main.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@main.route('/upload', methods=['POST'])
def upload_file():
    if 'files' not in request.files:
        return '<div class="text-red-500">No files uploaded.</div>', 400
    
    files = request.files.getlist('files')
    if not files or files[0].filename == '':
        return '<div class="text-red-500">No selected file</div>', 400

    # Get Form Options
    # ... inside upload_file function ...

    # Get Crop Coordinates
    crop_x = request.form.get('crop_x')
    crop_y = request.form.get('crop_y')
    crop_w = request.form.get('crop_width')
    crop_h = request.form.get('crop_height')
    
    crop_box = None
    if crop_x and crop_y and crop_w and crop_h:
        # Only apply crop if values are valid numbers and width > 0
        if float(crop_w) > 0 and float(crop_h) > 0:
            crop_box = [float(crop_x), float(crop_y), float(crop_w), float(crop_h)]

    options = {
        'filter': request.form.get('filter'),
        'width': request.form.get('width'),
        'height': request.form.get('height'),
        'crop': crop_box  # <--- PASS CROP DATA
    }
    
    # ... rest of the code remains the same ...
    

    results = []
    saved_paths = []

    # 1. Save all files first
    for file in files:
        filename = secure_filename(file.filename)
        unique_id = uuid.uuid4().hex
        input_filename = f"{unique_id}_{filename}"
        input_path = os.path.join(current_app.config['UPLOAD_FOLDER'], input_filename)
        file.save(input_path)
        saved_paths.append((filename, input_path))

    # 2. HANDLE MERGE (All images -> 1 PDF)
    if action == 'merge':
        try:
            # Gather just the paths
            paths_only = [p[1] for p in saved_paths]
            output_filename = f"Merged_{uuid.uuid4().hex[:8]}.pdf"
            output_path = os.path.join(current_app.config['PROCESSED_FOLDER'], output_filename)
            
            image_converter.merge_to_pdf(paths_only, output_path)
            
            results.append({
                'status': 'success', 
                'name': 'Merged_Document.pdf', 
                'download_url': output_filename
            })
        except Exception as e:
            results.append({'status': 'error', 'name': 'Merge Failed', 'msg': str(e)})

    # 3. HANDLE CONVERT (Individual Processing)
    else:
        for original_name, input_path in saved_paths:
            name, ext = os.path.splitext(original_name)
            output_filename = f"{name}_processed.{target_format}"
            output_path = os.path.join(current_app.config['PROCESSED_FOLDER'], output_filename)

            try:
                # We reuse the process method for convert/resize/filter
                image_converter.process(input_path, output_path, target_format, options)
                results.append({'status': 'success', 'name': original_name, 'download_url': output_filename})
            except Exception as e:
                results.append({'status': 'error', 'name': original_name, 'msg': str(e)})

    return render_template('partials/download_list.html', results=results)

@main.route('/download/<filename>')
def download(filename):
    return send_file(os.path.join(current_app.config['PROCESSED_FOLDER'], filename), as_attachment=True)