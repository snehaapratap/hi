# digital_auth_short.pywithoutflask 
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
import jwt, time

# (a) Digital Signature
priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
pub = priv.public_key()
msg = b"Secure transaction"
sig = priv.sign(msg, padding.PKCS1v15(), hashes.SHA256())
pub.verify(sig, msg, padding.PKCS1v15(), hashes.SHA256())
print("✅ Digital signature verified")

# (b) Authentication with JWT
key = "secretkey"
tok = jwt.encode({"user": "alice", "exp": time.time()+60}, key, algorithm="HS256")
print("Token:", tok)
user = jwt.decode(tok, key, algorithms=["HS256"])["user"]
print("✅ Authenticated user:", user)
