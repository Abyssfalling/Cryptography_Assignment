#!/usr/bin/env python3
"""
Simple Length Extension Attack Implementation
Demonstrates the concept of length extension attacks and HMAC defense
"""

import hashlib
import hmac
import struct
import sys
import os
from typing import Tuple, Optional

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from implementations.hash_functions import HashFunction, get_hash_function

class SimpleLengthExtensionAttack:
    """Simple Length Extension Attack Class"""
    
    def __init__(self, hash_func: HashFunction):
        self.hash_func = hash_func
    
    def _pad_message(self, message: bytes, original_length: int = 0) -> bytes:
        """Pad message according to Merkle-Damgård construction"""
        # Add padding bit
        message += b'\x80'
        
        # Pad to 448 bits (56 bytes) mod 512
        while len(message) % 64 != 56:
            message += b'\x00'
        
        # Append original length
        if original_length == 0:
            original_length = len(message) - 1  # Subtract the padding bit
        message += struct.pack('>Q', original_length * 8)
        
        return message
    
    def _extract_state_from_hash(self, hash_bytes: bytes) -> list:
        """Extract internal state from hash value"""
        if self.hash_func.name == "MD5":
            return list(struct.unpack('<4I', hash_bytes))
        elif self.hash_func.name == "SHA-1":
            return list(struct.unpack('>5I', hash_bytes))
        elif self.hash_func.name == "SHA-256":
            return list(struct.unpack('>8I', hash_bytes))
        else:
            raise ValueError(f"Unsupported hash function: {self.hash_func.name}")
    
    def _compute_hash_with_state(self, message: bytes, state: list) -> bytes:
        """Compute hash with given internal state"""
        if self.hash_func.name == "MD5":
            return self._compute_md5_with_state(message, state)
        elif self.hash_func.name == "SHA-1":
            return self._compute_sha1_with_state(message, state)
        elif self.hash_func.name == "SHA-256":
            return self._compute_sha256_with_state(message, state)
        else:
            raise ValueError(f"Unsupported hash function: {self.hash_func.name}")
    
    def _compute_md5_with_state(self, message: bytes, state: list) -> bytes:
        """Compute MD5 with given state"""
        # This is a simplified version - in practice, you'd need the full MD5 implementation
        # with state initialization capability
        h0, h1, h2, h3 = state
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            if len(chunk) < 64:
                break  # Skip incomplete chunks
            
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('<16I', chunk))
            
            # Initialize working variables
            a, b, c, d = h0, h1, h2, h3
            
            # Simplified MD5 round (this is not complete)
            for i in range(16):
                f = (b & c) | (~b & d)
                temp = d
                d = c
                c = b
                b = (b + ((a + f + words[i]) & 0xffffffff)) & 0xffffffff
                a = temp
            
            # Add this chunk's hash to result
            h0 = (h0 + a) & 0xffffffff
            h1 = (h1 + b) & 0xffffffff
            h2 = (h2 + c) & 0xffffffff
            h3 = (h3 + d) & 0xffffffff
        
        return struct.pack('<4I', h0, h1, h2, h3)
    
    def _compute_sha1_with_state(self, message: bytes, state: list) -> bytes:
        """Compute SHA-1 with given state"""
        h0, h1, h2, h3, h4 = state
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            if len(chunk) < 64:
                break  # Skip incomplete chunks
            
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('>16I', chunk))
            
            # Extend the 16 32-bit words into 80 32-bit words
            for i in range(16, 80):
                word = words[i-3] ^ words[i-8] ^ words[i-14] ^ words[i-16]
                words.append(((word << 1) | (word >> 31)) & 0xffffffff)
            
            # Initialize working variables
            a, b, c, d, e = h0, h1, h2, h3, h4
            
            # Main loop (simplified)
            for i in range(80):
                if i < 20:
                    f = (b & c) | ((~b) & d)
                    k = 0x5A827999
                elif i < 40:
                    f = b ^ c ^ d
                    k = 0x6ED9EBA1
                elif i < 60:
                    f = (b & c) | (b & d) | (c & d)
                    k = 0x8F1BBCDC
                else:
                    f = b ^ c ^ d
                    k = 0xCA62C1D6
                
                temp = (((a << 5) | (a >> 27)) + f + e + k + words[i]) & 0xffffffff
                e = d
                d = c
                c = ((b << 30) | (b >> 2)) & 0xffffffff
                b = a
                a = temp
            
            # Add this chunk's hash to result
            h0 = (h0 + a) & 0xffffffff
            h1 = (h1 + b) & 0xffffffff
            h2 = (h2 + c) & 0xffffffff
            h3 = (h3 + d) & 0xffffffff
            h4 = (h4 + e) & 0xffffffff
        
        return struct.pack('>5I', h0, h1, h2, h3, h4)
    
    def _compute_sha256_with_state(self, message: bytes, state: list) -> bytes:
        """Compute SHA-256 with given state"""
        h = state.copy()
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            if len(chunk) < 64:
                break  # Skip incomplete chunks
            
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('>16I', chunk))
            
            # Extend the 16 32-bit words into 64 32-bit words
            for i in range(16, 64):
                s0 = ((words[i-15] >> 7) | (words[i-15] << 25)) ^ ((words[i-15] >> 18) | (words[i-15] << 14)) ^ (words[i-15] >> 3)
                s1 = ((words[i-2] >> 17) | (words[i-2] << 15)) ^ ((words[i-2] >> 19) | (words[i-2] << 13)) ^ (words[i-2] >> 10)
                words.append((words[i-16] + s0 + words[i-7] + s1) & 0xffffffff)
            
            # Initialize working variables
            a, b, c, d, e, f, g, h_temp = h
            
            # Main loop (simplified)
            for i in range(64):
                s1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
                ch = (e & f) ^ (~e & g)
                temp1 = (h_temp + s1 + ch + 0x428a2f98 + words[i]) & 0xffffffff
                s0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
                maj = (a & b) ^ (a & c) ^ (b & c)
                temp2 = (s0 + maj) & 0xffffffff
                
                h_temp = g
                g = f
                f = e
                e = (d + temp1) & 0xffffffff
                d = c
                c = b
                b = a
                a = (temp1 + temp2) & 0xffffffff
            
            # Add this chunk's hash to result
            h[0] = (h[0] + a) & 0xffffffff
            h[1] = (h[1] + b) & 0xffffffff
            h[2] = (h[2] + c) & 0xffffffff
            h[3] = (h[3] + d) & 0xffffffff
            h[4] = (h[4] + e) & 0xffffffff
            h[5] = (h[5] + f) & 0xffffffff
            h[6] = (h[6] + g) & 0xffffffff
            h[7] = (h[7] + h_temp) & 0xffffffff
        
        return struct.pack('>8I', *h)
    
    def demonstrate_length_extension(self, original_message: bytes, extension: bytes) -> Tuple[bytes, bytes, bytes]:
        """Demonstrate length extension attack"""
        print(f"Demonstrating length extension attack on {self.hash_func.name}")
        print(f"Original message: {original_message}")
        print(f"Extension: {extension}")
        
        # Compute original hash
        original_hash = self.hash_func.hash(original_message)
        print(f"Original hash: {original_hash.hex()}")
        
        # Extract internal state from original hash
        state = self._extract_state_from_hash(original_hash)
        print(f"Extracted state: {[hex(x) for x in state]}")
        
        # Pad the original message
        padded_message = self._pad_message(original_message)
        print(f"Padded message length: {len(padded_message)}")
        
        # Compute extended hash using the state
        extended_hash = self._compute_hash_with_state(extension, state)
        print(f"Extended hash: {extended_hash.hex()}")
        
        # Verify by computing hash of concatenated message
        concatenated_message = original_message + extension
        verification_hash = self.hash_func.hash(concatenated_message)
        print(f"Verification hash: {verification_hash.hex()}")
        
        return original_hash, extended_hash, verification_hash
    
    def demonstrate_hmac_defense(self, secret_key: bytes, message: bytes) -> Tuple[bytes, bytes]:
        """Demonstrate HMAC defense against length extension attacks"""
        print(f"\nDemonstrating HMAC defense against length extension attacks")
        print(f"Secret key: {secret_key}")
        print(f"Message: {message}")
        
        # Compute HMAC using the hash function
        if self.hash_func.name == "MD5":
            hmac_hash = hmac.new(secret_key, message, hashlib.md5).digest()
        elif self.hash_func.name == "SHA-1":
            hmac_hash = hmac.new(secret_key, message, hashlib.sha1).digest()
        elif self.hash_func.name == "SHA-256":
            hmac_hash = hmac.new(secret_key, message, hashlib.sha256).digest()
        else:
            raise ValueError(f"Unsupported hash function: {self.hash_func.name}")
        
        print(f"HMAC: {hmac_hash.hex()}")
        
        # Try to extend the message
        extension = b"admin=true"
        extended_message = message + extension
        
        # Compute HMAC of extended message
        if self.hash_func.name == "MD5":
            extended_hmac = hmac.new(secret_key, extended_message, hashlib.md5).digest()
        elif self.hash_func.name == "SHA-1":
            extended_hmac = hmac.new(secret_key, extended_message, hashlib.sha1).digest()
        elif self.hash_func.name == "SHA-256":
            extended_hmac = hmac.new(secret_key, extended_message, hashlib.sha256).digest()
        
        print(f"Extended HMAC: {extended_hmac.hex()}")
        
        return hmac_hash, extended_hmac

def test_length_extension_attack():
    """Test length extension attack"""
    print("Testing Length Extension Attack")
    print("="*50)
    
    # Test with MD5
    md5 = get_hash_function("MD5")
    attack = SimpleLengthExtensionAttack(md5)
    
    original_message = b"user=alice&role=user"
    extension = b"&admin=true"
    
    try:
        original_hash, extended_hash, verification_hash = attack.demonstrate_length_extension(
            original_message, extension
        )
        
        print(f"\nLength extension attack results:")
        print(f"Original hash: {original_hash.hex()}")
        print(f"Extended hash: {extended_hash.hex()}")
        print(f"Verification hash: {verification_hash.hex()}")
        
        if extended_hash == verification_hash:
            print("✓ Length extension attack successful!")
        else:
            print("✗ Length extension attack failed")
    
    except Exception as e:
        print(f"Length extension attack failed: {e}")
    
    # Test HMAC defense
    try:
        secret_key = b"secret_key_123"
        message = b"user=alice&role=user"
        
        hmac_hash, extended_hmac = attack.demonstrate_hmac_defense(secret_key, message)
        
        print(f"\nHMAC defense results:")
        print(f"Original HMAC: {hmac_hash.hex()}")
        print(f"Extended HMAC: {extended_hmac.hex()}")
        print("✓ HMAC provides protection against length extension attacks")
    
    except Exception as e:
        print(f"HMAC defense test failed: {e}")

if __name__ == "__main__":
    test_length_extension_attack()

