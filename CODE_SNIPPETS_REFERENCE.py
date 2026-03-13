"""
Ephemeral Session Keys - Code Snippets Reference
Extracted from: 2026-03-13_ephemeral-session-keys.html

This is a standalone Python reference file for the code examples
discussed in the ISO 7816-4 Secure Messaging page.
"""

import struct
import hmac
import hashlib
from Crypto.Cipher import AES
from Crypto.Hash import CMAC


def derive_session_key(master_key: bytes, counter: int, 
                       label: str, key_len: int = 16) -> bytes:
    """Derive a session key using KDF-Counter (ISO 18033-2)."""
    counter_bytes = struct.pack(">I", counter)
    label_bytes = label.encode("utf-8")
    kdf_input = counter_bytes + label_bytes
    h = hmac.new(master_key, kdf_input, hashlib.sha256)
    session_key = h.digest()[:key_len]
    return session_key


def verify_response_mac(session_key: bytes, encrypted_data: bytes, 
                       received_mac: bytes, status_word: bytes) -> bool:
    """Verify response APDU using AES-CMAC authentication."""
    auth_data = encrypted_data + status_word
    cipher = AES.new(session_key, AES.MODE_CMAC)
    cipher.update(auth_data)
    full_mac = cipher.digest()
    expected_mac = full_mac[:8]
    return hmac.compare_digest(expected_mac, received_mac)


if __name__ == "__main__":
    master_key = bytes.fromhex("0102030405060708090a0b0c0d0e0f10")
    
    for counter in range(1, 4):
        enc_key = derive_session_key(master_key, counter, "ENC", key_len=16)
        mac_key = derive_session_key(master_key, counter, "MAC", key_len=16)
        
        print(f"Counter {counter}: ENC={enc_key.hex().upper()}")
        
        encrypted_response = bytes.fromhex("a4b2c3d4e5f6a7b8")
        received_mac = bytes.fromhex("1f2e3d4c5b6a7980")
        status_word = bytes([0x90, 0x00])
        
        is_valid = verify_response_mac(mac_key, encrypted_response, 
                                       received_mac, status_word)
        print(f"  MAC Valid: {is_valid}")
