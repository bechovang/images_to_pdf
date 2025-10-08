import img2pdf
import os
import sys
from pathlib import Path

def images_to_pdf(image_folder, output_pdf):
    """
    Gộp tất cả ảnh trong thư mục thành 1 file PDF.
    Hỗ trợ: .jpg, .jpeg, .png, .tiff, .bmp, ...
    """
    # Lấy tất cả file ảnh (mở rộng phổ biến)
    extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff', '*.webp']
    image_paths = []
    
    folder = Path(image_folder)
    for ext in extensions:
        image_paths.extend(folder.glob(ext))
        image_paths.extend(folder.glob(ext.upper()))  # cả chữ hoa
    
    # Sắp xếp theo tên file (rất quan trọng!)
    image_paths = sorted(image_paths, key=lambda x: x.name)

    if not image_paths:
        print("❌ Không tìm thấy ảnh nào trong thư mục.")
        return

    print(f"📁 Tìm thấy {len(image_paths)} ảnh. Đang tạo PDF...")
    
    # Đọc dữ liệu ảnh và ghi vào PDF
    with open(output_pdf, "wb") as f:
        f.write(img2pdf.convert([str(p) for p in image_paths]))
    
    print(f"✅ Đã lưu PDF tại: {os.path.abspath(output_pdf)}")

# --- Sử dụng ---
if __name__ == "__main__":
    # Bạn có thể sửa đường dẫn ở đây
    IMAGE_FOLDER = "./images"      # thư mục chứa ảnh
    OUTPUT_PDF = "output.pdf"      # tên file PDF xuất ra

    # Hoặc nhận từ dòng lệnh: python images_to_pdf.py ./my_images result.pdf
    if len(sys.argv) == 3:
        IMAGE_FOLDER = sys.argv[1]
        OUTPUT_PDF = sys.argv[2]

    images_to_pdf(IMAGE_FOLDER, OUTPUT_PDF)