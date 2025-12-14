import os
import sys
from pathlib import Path

# 1. Phát hiện môi trường
IS_COLAB = 'google.colab' in sys.modules
IS_KAGGLE = 'kaggle_secrets' in sys.modules or os.path.exists('/kaggle/working')
IS_LOCAL = not (IS_COLAB or IS_KAGGLE)

# 2. Định nghĩa đường dẫn gốc (ROOT_DIR)
if IS_COLAB:
    from google.colab import drive
    drive.mount('/content/drive')
    # LƯU Ý: Bạn có thể sửa đường dẫn này nếu muốn lưu chỗ khác trên Drive
    ROOT_DIR = Path(f'/content/drive/MyDrive/{os.path.basename(os.getcwd())}')
    
elif IS_KAGGLE:
    ROOT_DIR = Path('/kaggle/working')
    
else:
    # Local Machine
    ROOT_DIR = Path(__file__).parent.resolve()

# 3. Định nghĩa các thư mục con
DATA_DIR = ROOT_DIR / 'data'
OUTPUT_DIR = ROOT_DIR / 'outputs'
SRC_DIR = ROOT_DIR / 'src'

# Tạo thư mục output nếu chưa có (tránh lỗi khi save model)
os.makedirs(OUTPUT_DIR, exist_ok=True)

print(f"✅ Environment Detected: {'COLAB' if IS_COLAB else 'KAGGLE' if IS_KAGGLE else 'LOCAL'}")
print(f"📂 Root Path: {ROOT_DIR}")
