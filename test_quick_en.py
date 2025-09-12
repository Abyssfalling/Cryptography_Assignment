#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Basic Function Test
"""

import sys
import os

# Add project root directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.symmetric.aes_en import AESEncryption
from src.symmetric.des import DESEncryption
from src.asymmetric.rsa import RSAEncryption
from src.hash.hash_functions import HashFunctions
from src.rng.random_generators import SecureRandomGenerator, RandomnessTests

class TestAES(unittest.TestCase):
    """AES encryption test"""
    
    def setUp(self):
        self.aes = AESEncryption(256)
    
    def test_ecb_encryption(self):
        """Test ECB mode encryption and decryption"""
        plaintext = "Hello, World!"
        ciphertext, key = self.aes.encrypt_ecb(plaintext)
        decrypted = self.aes.decrypt_ecb(ciphertext, key)
        self.assertEqual(decrypted, plaintext)
    
    def test_cbc_encryption(self):
        """Test CBC mode encryption and decryption"""
        plaintext = "Hello, World!"
        ciphertext, key, iv = self.aes.encrypt_cbc(plaintext)
        decrypted = self.aes.decrypt_cbc(ciphertext, key, iv)
        self.assertEqual(decrypted, plaintext)

class TestDES(unittest.TestCase):
    """DES encryption test"""
    
    def setUp(self):
        self.des = DESEncryption(use_3des=False)
    
    def test_ecb_encryption(self):
        """Test DES ECB mode encryption and decryption"""
        plaintext = "Hello, World!"
        ciphertext, key = self.des.encrypt_ecb(plaintext)
        decrypted = self.des.decrypt_ecb(ciphertext, key)
        self.assertEqual(decrypted, plaintext)

class TestRSA(unittest.TestCase):
    """RSA encryption test"""
    
    def setUp(self):
        self.rsa = RSAEncryption(2048)
        self.private_key, self.public_key = self.rsa.generate_keypair()
    
    def test_encryption_decryption(self):
        """Test RSA encryption and decryption"""
        plaintext = "Hello, World!"
        ciphertext = self.rsa.encrypt_oaep(plaintext, self.public_key)
        decrypted = self.rsa.decrypt_oaep(ciphertext, self.private_key)
        self.assertEqual(decrypted, plaintext)
    
    def test_digital_signature(self):
        """Test RSA digital signature"""
        message = "Hello, World!"
        signature = self.rsa.sign(message, self.private_key, 'sha256')
        is_valid = self.rsa.verify(message, signature, self.public_key, 'sha256')
        self.assertTrue(is_valid)

class TestHashFunctions(unittest.TestCase):
    """Hash function test"""
    
    def setUp(self):
        self.hash_func = HashFunctions()
    
    def test_sha256_hash(self):
        """Test SHA-256 hash"""
        data = "Hello, World!"
        hash_value = self.hash_func.hash_data(data, 'sha256')
        self.assertEqual(len(hash_value), 64)  # SHA-256 outputs 64 hex characters
    
    def test_md5_hash(self):
        """Test MD5 hash"""
        data = "Hello, World!"
        hash_value = self.hash_func.hash_data(data, 'md5')
        self.assertEqual(len(hash_value), 32)  # MD5 outputs 32 hex characters

class TestRandomGenerator(unittest.TestCase):
    """Random number generator test"""
    
    def setUp(self):
        self.rng = SecureRandomGenerator()
        self.tester = RandomnessTests()
    
    def test_secure_random_generation(self):
        """Test cryptographically secure random number generation"""
        random_data = self.rng.generate_secure_random(1024)
        self.assertEqual(len(random_data), 1024)
    
    def test_entropy_estimation(self):
        """Test entropy estimation"""
        random_data = self.rng.generate_secure_random(1024)
        entropy_result = self.tester.entropy_estimation(random_data)
        self.assertGreater(entropy_result['entropy'], 7.0)  # Should be close to 8.0

def test_aes():
    """Test AES encryption"""
    print("🔐 Testing AES encryption...")
    try:
        from src.symmetric.aes_en import AESEncryption
        aes = AESEncryption(256)
        plaintext = "Hello, AES!"
        ciphertext, key, iv = aes.encrypt_cbc(plaintext)
        decrypted = aes.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext
        print("✅ AES test passed")
        return True
    except Exception as e:
        print(f"❌ AES test failed: {e}")
        return False

def test_des():
    """Test DES encryption"""
    print("🔐 Testing DES encryption...")
    try:
        from src.symmetric.des import DESEncryption
        des = DESEncryption(use_3des=False)
        plaintext = "Hello, DES!"
        ciphertext, key, iv = des.encrypt_cbc(plaintext)
        decrypted = des.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext
        print("✅ DES test passed")
        return True
    except Exception as e:
        print(f"❌ DES test failed: {e}")
        return False

def test_rsa():
    """Test RSA encryption"""
    print("🔐 Testing RSA encryption...")
    try:
        from src.asymmetric.rsa import RSAEncryption
        rsa = RSAEncryption(2048)
        private_key, public_key = rsa.generate_keypair()
        plaintext = "Hello, RSA!"
        ciphertext = rsa.encrypt_oaep(plaintext, public_key)
        decrypted = rsa.decrypt_oaep(ciphertext, private_key)
        assert decrypted == plaintext
        print("✅ RSA test passed")
        return True
    except Exception as e:
        print(f"❌ RSA test failed: {e}")
        return False

def test_hash():
    """Test hash functions"""
    print("🔐 Testing hash functions...")
    try:
        from src.hash.hash_functions import HashFunctions
        hash_func = HashFunctions()
        data = "Hello, Hash!"
        hash_value = hash_func.hash_data(data, 'sha256')
        assert len(hash_value) == 64
        print("✅ Hash function test passed")
        return True
    except Exception as e:
        print(f"❌ Hash function test failed: {e}")
        return False

def test_rng():
    """Test random number generator"""
    print("🔐 Testing random number generator...")
    try:
        from src.rng.random_generators import SecureRandomGenerator
        rng = SecureRandomGenerator()
        rng.collect_system_entropy()
        random_data = rng.generate_secure_random(32)
        assert len(random_data) == 32
        print("✅ Random number generator test passed")
        return True
    except Exception as e:
        print(f"❌ Random number generator test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🔐 Cryptography Assignment Quick Test")
    print("=" * 40)
    
    tests = [test_aes, test_rsa, test_hash, test_rng]
    passed = 0
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Test results: {passed}/{len(tests)} passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! Program is running normally.")
    else:
        print("⚠️ Some tests failed, please check related modules.")

if __name__ == "__main__":
    main()
