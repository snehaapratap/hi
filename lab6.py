from cryptography.fernet import Fernet

# === key generation (each user has their own secret key) ===
alice_key = Fernet.generate_key()
bob_key = Fernet.generate_key()

alice_cipher = Fernet(alice_key)
bob_cipher   = Fernet(bob_key)

# --- simulate "key exchange" (securely sharing each other's keys) ---
# In real TLS/E2EE, this is done with asymmetric crypto; here we just swap for demo.
shared_key = Fernet.generate_key()
alice = Fernet(shared_key)
bob   = Fernet(shared_key)

# === Alice sends a secure message to Bob ===
plain_text = "Hi Bob! This is Alice (secret message )"
cipher_text = alice.encrypt(plain_text.encode())  # E2E encryption
print("\n Alice sends (encrypted):", cipher_text)

# --- The server only relays this ciphertext ---
server_relay = cipher_text  # server sees only ciphertext, not plaintext

# === Bob receives & decrypts ===
decrypted = bob.decrypt(server_relay).decode()
print(" Bob decrypts and reads:", decrypted)

# === TLS concept (simulated) ===
print("\n Transport Layer Security (TLS): connection is encrypted during transit.")
print(" End-to-End Encryption (E2EE): only Alice & Bob can see the real message.\n")
