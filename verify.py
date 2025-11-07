# verify.py - Kiểm tra chữ ký hợp lệ và phát hiện sửa đổi
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import validate_pdf_signature
import os

def check(file):
    if not os.path.exists(file):
        print(f"LỖI: Không tìm thấy {file}")
        return
    try:
        with open(file, "rb") as f:
            reader = PdfFileReader(f)
            sigs = reader.embedded_signatures
            if not sigs:
                print(f"{file}: KHÔNG CÓ CHỮ KÝ")
                return
            print(f"\n{file}: TÌM THẤY {len(sigs)} CHỮ KÝ")
            for i, sig in enumerate(sigs):
                status = validate_pdf_signature(sig)
                print(f"   Chữ ký #{i+1}: {'HỢP LỆ' if status.valid else 'KHÔNG HỢP LỆ'}")
                if status.modification_level:
                    print(f"      Phát hiện sửa đổi: {status.modification_level}")
    except Exception as e:
        print(f"{file}: LỖI - {e}")

print("BẮT ĐẦU KIỂM TRA CHỮ KÝ\n")
check("test_clean.pdf")
check("signed.pdf")
check("tampered.pdf")