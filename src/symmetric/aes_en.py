#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AES (Advanced Encryption Standard) Implementation
Supports AES-128, AES-192, AES-256
"""

import os
import time
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

class AESEncryption:
    """AES encryption class"""
    
    def __init__(self, key_size=256):
        """
        Initialize AES encryptor
        
        Args:
            key_size: Key length (128, 192, 256)
        """
        if key_size not in [128, 192, 256]:
            raise ValueError("Key size must be 128, 192, or 256 bits")
        
        self.key_size = key_size
        self.key = None
        self.iv = None
    
    def generate_key(self):
        """Generate random key"""
        self.key = get_random_bytes(self.key_size // 8)
        return self.key
    
    def generate_iv(self):
        """Generate random initialization vector"""
        self.iv = get_random_bytes(16)  # AES block size is 16 bytes
        return self.iv
    
    def encrypt_ecb(self, plaintext, key=None):
        """
        ECB mode encryption
        
        Args:
            plaintext: Plaintext (string or bytes)
            key: Key (optional, if not provided will use generated key)
        
        Returns:
            tuple: (ciphertext, key)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        cipher = AES.new(key, AES.MODE_ECB)
        padded_plaintext = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded_plaintext)
        
        return ciphertext, key
    
    def decrypt_ecb(self, ciphertext, key):
        """
        ECB mode decryption
        
        Args:
            ciphertext: Ciphertext
            key: Key
        
        Returns:
            str: Decrypted plaintext
        """
        cipher = AES.new(key, AES.MODE_ECB)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext.decode('utf-8')
    
    def encrypt_cbc(self, plaintext, key=None, iv=None):
        """
        CBC mode encryption
        
        Args:
            plaintext: Plaintext (string or bytes)
            key: Key (optional)
            iv: Initialization vector (optional)
        
        Returns:
            tuple: (ciphertext, key, IV)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if iv is None:
            iv = self.generate_iv()
        
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_plaintext = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded_plaintext)
        
        return ciphertext, key, iv
    
    def decrypt_cbc(self, ciphertext, key, iv):
        """
        CBC mode decryption
        
        Args:
            ciphertext: Ciphertext
            key: Key
            iv: Initialization vector
        
        Returns:
            str: Decrypted plaintext
        """
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext.decode('utf-8')
    
    def encrypt_cfb(self, plaintext, key=None, iv=None):
        """
        CFB mode encryption
        
        Args:
            plaintext: Plaintext (string or bytes)
            key: Key (optional)
            iv: Initialization vector (optional)
        
        Returns:
            tuple: (ciphertext, key, IV)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if iv is None:
            iv = self.generate_iv()
        
        cipher = AES.new(key, AES.MODE_CFB, iv)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext, key, iv
    
    def decrypt_cfb(self, ciphertext, key, iv):
        """
        CFB mode decryption
        
        Args:
            ciphertext: Ciphertext
            key: Key
            iv: Initialization vector
        
        Returns:
            str: Decrypted plaintext
        """
        cipher = AES.new(key, AES.MODE_CFB, iv)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def encrypt_ofb(self, plaintext, key=None, iv=None):
        """
        OFB mode encryption
        
        Args:
            plaintext: Plaintext (string or bytes)
            key: Key (optional)
            iv: Initialization vector (optional)
        
        Returns:
            tuple: (ciphertext, key, IV)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if iv is None:
            iv = self.generate_iv()
        
        cipher = AES.new(key, AES.MODE_OFB, iv)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext, key, iv
    
    def decrypt_ofb(self, ciphertext, key, iv):
        """
        OFB mode decryption
        
        Args:
            ciphertext: Ciphertext
            key: Key
            iv: Initialization vector
        
        Returns:
            str: Decrypted plaintext
        """
        cipher = AES.new(key, AES.MODE_OFB, iv)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def encrypt_ctr(self, plaintext, key=None, nonce=None):
        """
        CTR mode encryption
        
        Args:
            plaintext: Plaintext (string or bytes)
            key: Key (optional)
            nonce: Random number (optional)
        
        Returns:
            tuple: (ciphertext, key, nonce)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if nonce is None:
            nonce = get_random_bytes(8)  # CTR mode uses 8-byte nonce
        
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext, key, nonce
    
    def decrypt_ctr(self, ciphertext, key, nonce):
        """
        CTR mode decryption
        
        Args:
            ciphertext: Ciphertext
            key: Key
            nonce: Random number
        
        Returns:
            str: Decrypted plaintext
        """
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def performance_test(self, data_size_mb=1, iterations=100):
        """
        Performance test
        
        Args:
            data_size_mb: Test data size (MB)
            iterations: Number of test iterations
        
        Returns:
            dict: Performance test results
        """
        # Generate test data
        test_data = os.urandom(int(data_size_mb * 1024 * 1024))
        test_data_str = test_data.decode('latin-1')  # Convert to string
        
        results = {}
        modes = ['ECB', 'CBC', 'CFB', 'OFB', 'CTR']
        
        for mode in modes:
            encrypt_func = getattr(self, f'encrypt_{mode.lower()}')
            decrypt_func = getattr(self, f'decrypt_{mode.lower()}')
            
            # Warm up
            if mode == 'ECB':
                ciphertext, key = encrypt_func(test_data_str[:1000])
                decrypt_func(ciphertext, key)
            else:
                ciphertext, key, iv = encrypt_func(test_data_str[:1000])
                if mode == 'CTR':
                    decrypt_func(ciphertext, key, iv)
                else:
                    decrypt_func(ciphertext, key, iv)
            
            # Performance test
            start_time = time.time()
            
            for _ in range(iterations):
                if mode == 'ECB':
                    ciphertext, key = encrypt_func(test_data_str)
                    decrypt_func(ciphertext, key)
                else:
                    ciphertext, key, iv = encrypt_func(test_data_str)
                    if mode == 'CTR':
                        decrypt_func(ciphertext, key, iv)
                    else:
                        decrypt_func(ciphertext, key, iv)
            
            end_time = time.time()
            total_time = end_time - start_time
            avg_time = total_time / iterations
            
            results[mode] = {
                'total_time': total_time,
                'avg_time': avg_time,
                'throughput_mbps': (data_size_mb * 2) / avg_time  # Encryption + decryption
            }
        
        return results

def demo():
    """AES demo function"""
    print("🔐 AES Encryption Algorithm Demo")
    print("=" * 40)
    
    # Create AES-256 encryptor
    aes = AESEncryption(256)
    
    # Test data
    plaintext = "This is an AES encryption test! Hello, AES Encryption!"
    print(f"Original plaintext: {plaintext}")
    print()
    
    # Test different encryption modes
    modes = [
        ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
        ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
        ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
        ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3),
        ('CTR', 'encrypt_ctr', 'decrypt_ctr', 3)
    ]
    
    for mode_name, encrypt_method, decrypt_method, param_count in modes:
        print(f"--- {mode_name} Mode ---")
        
        # Encryption
        encrypt_func = getattr(aes, encrypt_method)
        if param_count == 2:
            ciphertext, key = encrypt_func(plaintext)
            print(f"Key length: {len(key) * 8} bits")
            print(f"Ciphertext length: {len(ciphertext)} bytes")
            print(f"Ciphertext (hex): {ciphertext.hex()[:64]}...")
            
            # Decryption
            decrypt_func = getattr(aes, decrypt_method)
            decrypted = decrypt_func(ciphertext, key)
            print(f"Decrypted result: {decrypted}")
            print(f"Decryption correct: {decrypted == plaintext}")
        else:
            ciphertext, key, iv = encrypt_func(plaintext)
            print(f"Key length: {len(key) * 8} bits")
            print(f"IV/Nonce length: {len(iv) * 8} bits")
            print(f"Ciphertext length: {len(ciphertext)} bytes")
            print(f"Ciphertext (hex): {ciphertext.hex()[:64]}...")
            
            # Decryption
            decrypt_func = getattr(aes, decrypt_method)
            decrypted = decrypt_func(ciphertext, key, iv)
            print(f"Decrypted result: {decrypted}")
            print(f"Decryption correct: {decrypted == plaintext}")
        
        print()
    
    # Performance test
    print("--- Performance Test ---")
    print("Running performance test...")
    results = aes.performance_test(data_size_mb=0.1, iterations=10)
    
    print(f"{'Mode':<8} {'Avg Time(s)':<15} {'Throughput(MB/s)':<15}")
    print("-" * 40)
    for mode, result in results.items():
        print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")

if __name__ == "__main__":
    demo()
