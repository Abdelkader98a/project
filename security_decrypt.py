from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

def decrypt(cipher_text: bytes, key: bytes) -> bytes:
    # 1. إعداد عملية فك التشفير
    decryptor = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    padded_data = decryptor.update(cipher_text) + decryptor.finalize()
    
    # 2. إزالة الحشو (Unpadding) لاستعادة النص الأصلي
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()
    return data

# يجب أن يكون هذا هو نفس المفتاح المستخدم في التشفير تماماً
key = bytes.fromhex("00112233445566778899aabbccddeeff")

try:
    # فتح الملف المشفر
    with open("data.txt", "rb") as file:
        cipher_payload = file.read()
        
    # تنفيذ عملية فك التشفير
    plain_text = decrypt(cipher_payload, key)

    # حفظ النص المستعاد في الملف (أو طباعته)
    with open("data.txt", "wb") as file:
        file.write(plain_text)
        
    print("تم فك التشفير بنجاح! يمكنك الآن فتح ملف data.txt لرؤية النص.")
    # لنطبع النص أيضاً في الشاشة للتأكد
    print("النص المستعاد:", plain_text.decode('utf-8'))

except Exception as e:
    print(f"حدث خطأ أثناء فك التشفير: {e}")
    print("تأكد من أن المفتاح صحيح وأن الملف مشفر بالفعل.")