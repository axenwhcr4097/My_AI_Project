import os
import sys
# Import đường dẫn từ config
try:
    from config import DATA_DIR, OUTPUT_DIR
except ImportError:
    # Fallback cho lần chạy đầu tiên nếu chưa setup path
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from config import DATA_DIR, OUTPUT_DIR

def main():
    print("-" * 30)
    print("🚀 BẮT ĐẦU CHƯƠNG TRÌNH AI")
    print("-" * 30)

    # 1. Thử đọc dữ liệu
    data_path = DATA_DIR / 'dataset.csv'
    if data_path.exists():
        print(f"📖 Đã tìm thấy dữ liệu tại: {data_path}")
        with open(data_path, 'r', encoding='utf-8') as f:
            print(f"   Nội dung mẫu: {f.read().strip()}")
    else:
        print(f"⚠️ Không tìm thấy file data tại: {data_path}")

    # 2. Thử lưu kết quả (Test quyền ghi file)
    output_file = OUTPUT_DIR / 'test_log.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Test ghi file thành công!")
    
    print(f"💾 Đã lưu thử file log tại: {output_file}")
    print("-" * 30)
    print("✅ CHƯƠNG TRÌNH HOÀN TẤT")

if __name__ == "__main__":
    # Tự động cài thư viện nếu chạy trên Colab
    if 'google.colab' in sys.modules:
        os.system('pip install -r requirements.txt')
        
    main()
