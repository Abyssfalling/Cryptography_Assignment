#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基本功能测试
"""

import unittest
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.symmetric.aes import AESEncryption
from src.symmetric.des import DESEncryption
from src.asymmetric.rsa import RSAEncryption
from src.hash.hash_functions import HashFunctions
from src.rng.random_generators import SecureRandomGenerator, RandomnessTests

class TestAES(unittest.TestCase):
    """AES加密测试"""
    
    def setUp(self):
        self.aes = AESEncryption(256)
    
    def test_ecb_encryption(self):
        """测试ECB模式加密解密"""
        plaintext = "Hello, World!"
        ciphertext, key = self.aes.encrypt_ecb(plaintext)
        decrypted = self.aes.decrypt_ecb(ciphertext, key)
        self.assertEqual(decrypted, plaintext)
    
    def test_cbc_encryption(self):
        """测试CBC模式加密解密"""
        plaintext = "Hello, World!"
        ciphertext, key, iv = self.aes.encrypt_cbc(plaintext)
        decrypted = self.aes.decrypt_cbc(ciphertext, key, iv)
        self.assertEqual(decrypted, plaintext)

class TestDES(unittest.TestCase):
    """DES加密测试"""
    
    def setUp(self):
        self.des = DESEncryption(use_3des=False)
    
    def test_ecb_encryption(self):
        """测试DES ECB模式加密解密"""
        plaintext = "Hello, World!"
        ciphertext, key = self.des.encrypt_ecb(plaintext)
        decrypted = self.des.decrypt_ecb(ciphertext, key)
        self.assertEqual(decrypted, plaintext)

class TestRSA(unittest.TestCase):
    """RSA加密测试"""
    
    def setUp(self):
        self.rsa = RSAEncryption(2048)
        self.private_key, self.public_key = self.rsa.generate_keypair()
    
    def test_encryption_decryption(self):
        """测试RSA加密解密"""
        plaintext = "Hello, World!"
        ciphertext = self.rsa.encrypt_oaep(plaintext, self.public_key)
        decrypted = self.rsa.decrypt_oaep(ciphertext, self.private_key)
        self.assertEqual(decrypted, plaintext)
    
    def test_digital_signature(self):
        """测试RSA数字签名"""
        message = "Hello, World!"
        signature = self.rsa.sign(message, self.private_key, 'sha256')
        is_valid = self.rsa.verify(message, signature, self.public_key, 'sha256')
        self.assertTrue(is_valid)

class TestHashFunctions(unittest.TestCase):
    """哈希函数测试"""
    
    def setUp(self):
        self.hash_func = HashFunctions()
    
    def test_sha256_hash(self):
        """测试SHA-256哈希"""
        data = "Hello, World!"
        hash_value = self.hash_func.hash_data(data, 'sha256')
        self.assertEqual(len(hash_value), 64)  # SHA-256输出64个十六进制字符
    
    def test_md5_hash(self):
        """测试MD5哈希"""
        data = "Hello, World!"
        hash_value = self.hash_func.hash_data(data, 'md5')
        self.assertEqual(len(hash_value), 32)  # MD5输出32个十六进制字符

class TestRandomGenerator(unittest.TestCase):
    """随机数生成器测试"""
    
    def setUp(self):
        self.rng = SecureRandomGenerator()
        self.tester = RandomnessTests()
    
    def test_secure_random_generation(self):
        """测试密码学安全随机数生成"""
        random_data = self.rng.generate_secure_random(1024)
        self.assertEqual(len(random_data), 1024)
    
    def test_entropy_estimation(self):
        """测试熵估计"""
        random_data = self.rng.generate_secure_random(1024)
        entropy_result = self.tester.entropy_estimation(random_data)
        self.assertGreater(entropy_result['entropy'], 7.0)  # 应该接近8.0

if __name__ == '__main__':
    # 运行测试
    unittest.main(verbosity=2)
