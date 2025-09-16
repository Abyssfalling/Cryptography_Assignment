#!/usr/bin/env python3
"""
Hash Function Implementations
Complete implementations of MD5, SHA-1, and SHA-256 from scratch
"""

import struct
import hashlib
from typing import Union, List

class HashFunction:
    """Base class for hash functions"""
    
    def __init__(self, name: str, output_bits: int):
        self.name = name
        self.output_bits = output_bits
    
    def hash(self, message: bytes) -> bytes:
        """Hash a message and return the result"""
        raise NotImplementedError
    
    def get_reduced_hash(self, message: bytes, bits: int) -> bytes:
        """Get a reduced-size hash by truncating"""
        full_hash = self.hash(message)
        return full_hash[:bits // 8]

class MD5Hash(HashFunction):
    """MD5 Hash Function Implementation"""
    
    def __init__(self):
        super().__init__("MD5", 128)
        
        # MD5 constants
        self.s = [
            7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
            5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
            4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
            6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21
        ]
        
        self.K = [
            0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
            0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
            0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
            0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
            0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
            0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
            0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
            0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
            0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
            0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
            0x289b7ec6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
            0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
            0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
            0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
            0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
            0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391
        ]
    
    def _left_rotate(self, value: int, amount: int) -> int:
        """Left rotate a 32-bit value"""
        return ((value << amount) | (value >> (32 - amount))) & 0xffffffff
    
    def _f(self, x: int, y: int, z: int) -> int:
        """F function for MD5"""
        return (x & y) | (~x & z)
    
    def _g(self, x: int, y: int, z: int) -> int:
        """G function for MD5"""
        return (x & z) | (y & ~z)
    
    def _h(self, x: int, y: int, z: int) -> int:
        """H function for MD5"""
        return x ^ y ^ z
    
    def _i(self, x: int, y: int, z: int) -> int:
        """I function for MD5"""
        return y ^ (x | ~z)
    
    def hash(self, message: bytes) -> bytes:
        """Compute MD5 hash of message"""
        # Initialize hash values
        h0 = 0x67452301
        h1 = 0xEFCDAB89
        h2 = 0x98BADCFE
        h3 = 0x10325476
        
        # Pre-processing
        original_length = len(message) * 8
        message += b'\x80'
        
        # Pad message to 448 bits (56 bytes) mod 512
        while len(message) % 64 != 56:
            message += b'\x00'
        
        # Append original length
        message += struct.pack('<Q', original_length)
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('<16I', chunk))
            
            # Initialize working variables
            a, b, c, d = h0, h1, h2, h3
            
            # Main loop
            for i in range(64):
                if i < 16:
                    f = self._f(b, c, d)
                    g = i
                elif i < 32:
                    f = self._g(b, c, d)
                    g = (5 * i + 1) % 16
                elif i < 48:
                    f = self._h(b, c, d)
                    g = (3 * i + 5) % 16
                else:
                    f = self._i(b, c, d)
                    g = (7 * i) % 16
                
                temp = d
                d = c
                c = b
                b = (b + self._left_rotate((a + f + self.K[i] + words[g]) & 0xffffffff, self.s[i])) & 0xffffffff
                a = temp
            
            # Add this chunk's hash to result
            h0 = (h0 + a) & 0xffffffff
            h1 = (h1 + b) & 0xffffffff
            h2 = (h2 + c) & 0xffffffff
            h3 = (h3 + d) & 0xffffffff
        
        # Produce final hash
        return struct.pack('<4I', h0, h1, h2, h3)

class SHA1Hash(HashFunction):
    """SHA-1 Hash Function Implementation"""
    
    def __init__(self):
        super().__init__("SHA-1", 160)
    
    def _left_rotate(self, value: int, amount: int) -> int:
        """Left rotate a 32-bit value"""
        return ((value << amount) | (value >> (32 - amount))) & 0xffffffff
    
    def hash(self, message: bytes) -> bytes:
        """Compute SHA-1 hash of message"""
        # Initialize hash values
        h0 = 0x67452301
        h1 = 0xEFCDAB89
        h2 = 0x98BADCFE
        h3 = 0x10325476
        h4 = 0xC3D2E1F0
        
        # Pre-processing
        original_length = len(message) * 8
        message += b'\x80'
        
        # Pad message to 448 bits (56 bytes) mod 512
        while len(message) % 64 != 56:
            message += b'\x00'
        
        # Append original length
        message += struct.pack('>Q', original_length)
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('>16I', chunk))
            
            # Extend the 16 32-bit words into 80 32-bit words
            for i in range(16, 80):
                word = words[i-3] ^ words[i-8] ^ words[i-14] ^ words[i-16]
                words.append(self._left_rotate(word, 1))
            
            # Initialize working variables
            a, b, c, d, e = h0, h1, h2, h3, h4
            
            # Main loop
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
                
                temp = (self._left_rotate(a, 5) + f + e + k + words[i]) & 0xffffffff
                e = d
                d = c
                c = self._left_rotate(b, 30)
                b = a
                a = temp
            
            # Add this chunk's hash to result
            h0 = (h0 + a) & 0xffffffff
            h1 = (h1 + b) & 0xffffffff
            h2 = (h2 + c) & 0xffffffff
            h3 = (h3 + d) & 0xffffffff
            h4 = (h4 + e) & 0xffffffff
        
        # Produce final hash
        return struct.pack('>5I', h0, h1, h2, h3, h4)

class SHA256Hash(HashFunction):
    """SHA-256 Hash Function Implementation"""
    
    def __init__(self):
        super().__init__("SHA-256", 256)
        
        # SHA-256 constants
        self.k = [
            0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
            0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
            0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
            0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
            0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
            0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
            0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
            0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
        ]
    
    def _right_rotate(self, value: int, amount: int) -> int:
        """Right rotate a 32-bit value"""
        return ((value >> amount) | (value << (32 - amount))) & 0xffffffff
    
    def _ch(self, x: int, y: int, z: int) -> int:
        """Ch function for SHA-256"""
        return (x & y) ^ (~x & z)
    
    def _maj(self, x: int, y: int, z: int) -> int:
        """Maj function for SHA-256"""
        return (x & y) ^ (x & z) ^ (y & z)
    
    def _sigma0(self, x: int) -> int:
        """Sigma0 function for SHA-256"""
        return self._right_rotate(x, 2) ^ self._right_rotate(x, 13) ^ self._right_rotate(x, 22)
    
    def _sigma1(self, x: int) -> int:
        """Sigma1 function for SHA-256"""
        return self._right_rotate(x, 6) ^ self._right_rotate(x, 11) ^ self._right_rotate(x, 25)
    
    def _gamma0(self, x: int) -> int:
        """Gamma0 function for SHA-256"""
        return self._right_rotate(x, 7) ^ self._right_rotate(x, 18) ^ (x >> 3)
    
    def _gamma1(self, x: int) -> int:
        """Gamma1 function for SHA-256"""
        return self._right_rotate(x, 17) ^ self._right_rotate(x, 19) ^ (x >> 10)
    
    def hash(self, message: bytes) -> bytes:
        """Compute SHA-256 hash of message"""
        # Initialize hash values
        h = [
            0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
        ]
        
        # Pre-processing
        original_length = len(message) * 8
        message += b'\x80'
        
        # Pad message to 448 bits (56 bytes) mod 512
        while len(message) % 64 != 56:
            message += b'\x00'
        
        # Append original length
        message += struct.pack('>Q', original_length)
        
        # Process message in 512-bit chunks
        for chunk in [message[i:i+64] for i in range(0, len(message), 64)]:
            # Break chunk into 16 32-bit words
            words = list(struct.unpack('>16I', chunk))
            
            # Extend the 16 32-bit words into 64 32-bit words
            for i in range(16, 64):
                s0 = self._gamma0(words[i-15])
                s1 = self._gamma1(words[i-2])
                words.append((words[i-16] + s0 + words[i-7] + s1) & 0xffffffff)
            
            # Initialize working variables
            a, b, c, d, e, f, g, h_temp = h
            
            # Main loop
            for i in range(64):
                s1 = self._sigma1(e)
                ch = self._ch(e, f, g)
                temp1 = (h_temp + s1 + ch + self.k[i] + words[i]) & 0xffffffff
                s0 = self._sigma0(a)
                maj = self._maj(a, b, c)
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
        
        # Produce final hash
        return struct.pack('>8I', *h)

def get_hash_function(name: str) -> HashFunction:
    """Factory function to get hash function instances"""
    hash_functions = {
        "MD5": MD5Hash,
        "SHA-1": SHA1Hash,
        "SHA-256": SHA256Hash
    }
    
    if name not in hash_functions:
        raise ValueError(f"Unknown hash function: {name}")
    
    return hash_functions[name]()

def get_reduced_hash(hash_func: HashFunction, message: bytes, bits: int) -> bytes:
    """Get a reduced-size hash by truncating"""
    return hash_func.get_reduced_hash(message, bits)

# Test the implementations
if __name__ == "__main__":
    # Test with known values
    test_message = b"Hello, World!"
    
    # Test MD5
    md5 = get_hash_function("MD5")
    md5_hash = md5.hash(test_message)
    print(f"MD5: {md5_hash.hex()}")
    
    # Test SHA-1
    sha1 = get_hash_function("SHA-1")
    sha1_hash = sha1.hash(test_message)
    print(f"SHA-1: {sha1_hash.hex()}")
    
    # Test SHA-256
    sha256 = get_hash_function("SHA-256")
    sha256_hash = sha256.hash(test_message)
    print(f"SHA-256: {sha256_hash.hex()}")
    
    # Test reduced hashes
    print(f"MD5-8: {get_reduced_hash(md5, test_message, 8).hex()}")
    print(f"SHA-1-12: {get_reduced_hash(sha1, test_message, 12).hex()}")
    print(f"SHA-256-16: {get_reduced_hash(sha256, test_message, 16).hex()}")

