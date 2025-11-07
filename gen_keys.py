# gen_keys.py - SỬA ĐƯỜNG DẪN ĐÚNG
import os
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta

# === DÙNG r"" ĐỂ TRÁNH LỖI \U ===
BASE_DIR = r"C:\Users\pc\58KTPM_BaiTap02_ChuKiSo"
KEYS_DIR = os.path.join(BASE_DIR, "keys")
os.makedirs(KEYS_DIR, exist_ok=True)

PRIVATE_KEY_PATH = os.path.join(KEYS_DIR, "signer_key.pem")
CERT_PATH = os.path.join(KEYS_DIR, "signer_cert.pem")

# === 1. Sinh khóa riêng ===
print("Đang tạo private key RSA 2048-bit...")
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

# === 2. Tạo chứng chỉ tự ký ===
print("Đang tạo chứng chỉ tự ký...")
subject = issuer = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "VN"),
    x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Ho Chi Minh"),
    x509.NameAttribute(NameOID.LOCALITY_NAME, "TP.HCM"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "UEH - IS"),
    x509.NameAttribute(NameOID.COMMON_NAME, "Nguyen Giang Long K58KTP"),
])

cert = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(issuer)
    .public_key(private_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.utcnow())
    .not_valid_after(datetime.utcnow() + timedelta(days=365))
    .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
    .sign(private_key, hashes.SHA256())
)

# === 3. Lưu khóa ===
with open(PRIVATE_KEY_PATH, "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )
print(f"ĐÃ LƯU: {PRIVATE_KEY_PATH}")

# === 4. Lưu chứng chỉ ===
with open(CERT_PATH, "wb") as f:
    f.write(cert.public_bytes(serialization.Encoding.PEM))
print(f"ĐÃ LƯU: {CERT_PATH}")

print("\nTẠO KHÓA & CHỨNG CHỈ THÀNH CÔNG!")