from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.x509 import CertificateBuilder, Name, NameAttribute
from cryptography.hazmat.primitives import hashes
from cryptography.x509.oid import NameOID
import datetime

# Tạo khóa riêng RSA 2048-bit
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Lưu khóa riêng vào file
with open("C:\Users\pc\58KTPM_BaiTap02_ChuKiSo\\signer_key.pem", "wb") as key_file:
    key_file.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# Tạo khóa công khai từ khóa riêng
public_key = private_key.public_key()

# Tạo chứng chỉ tự ký (self-signed certificate)
subject = issuer = Name([
    NameAttribute(NameOID.COUNTRY_NAME, u"VN"),
    NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"Thai Nguyen"),
    NameAttribute(NameOID.LOCALITY_NAME, u"Thai Nguyen"),
    NameAttribute(NameOID.ORGANIZATION_NAME, u"K58KTP"),
    NameAttribute(NameOID.COMMON_NAME, u"Nguyen Giang Long")
])

cert = CertificateBuilder().subject_name(subject).issuer_name(issuer).public_key(public_key).serial_number(1000).not_valid_before(datetime.datetime.utcnow()).not_valid_after(datetime.datetime.utcnow() + datetime.timedelta(days=365)).sign(private_key, hashes.SHA256())

# Lưu chứng chỉ vào file
with open("C:\Users\pc\58KTPM_BaiTap02_ChuKiSo\\signer_cert.pem", "wb") as cert_file:
    cert_file.write(cert.public_bytes(serialization.Encoding.PEM))

print("Key và Certificate đã được tạo!")
