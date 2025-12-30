from PIL import Image, ImageFilter, ImageOps
import img2pdf

class ImageConverter:
    def process(self, input_path, output_path, format, options=None):
        options = options or {}
        
        with Image.open(input_path) as img:
            if format in ['jpg', 'jpeg', 'pdf'] or img.mode == 'RGBA':
                img = img.convert('RGB')

            # 1. APPLY CROP (New Feature)
            # crop_data is expected to be [x, y, width, height]
            crop_data = options.get('crop')
            if crop_data:
                # PIL crop expects (left, top, right, bottom)
                x, y, w, h = map(int, crop_data)
                img = img.crop((x, y, x + w, y + h))

            # 2. Apply Filters
            filter_type = options.get('filter')
            if filter_type == 'grayscale': img = ImageOps.grayscale(img)
            elif filter_type == 'blur': img = img.filter(ImageFilter.BLUR)
            elif filter_type == 'sharpen': img = img.filter(ImageFilter.SHARPEN)
            elif filter_type == 'contour': img = img.filter(ImageFilter.CONTOUR)

            # 3. Apply Resizing
            width = options.get('width')
            height = options.get('height')
            if width or height:
                cur_w, cur_h = img.size
                new_w = int(width) if width else cur_w
                new_h = int(height) if height else cur_h
                img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

            img.save(output_path, format.upper())

    def merge_to_pdf(self, input_paths, output_path):
        with open(output_path, "wb") as f:
            f.write(img2pdf.convert(input_paths))