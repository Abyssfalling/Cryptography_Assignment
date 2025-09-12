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
        ECB 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选，如果未提供则使用生成的密钥)
        
        Returns:
            tuple: (密文, 密钥)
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
        ECB 模式解密
        
        Args:
            ciphertext: 密文
            key: 密钥
        
        Returns:
            str: 解密后的明文
        """
        cipher = AES.new(key, AES.MODE_ECB)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext.decode('utf-8')
    
    def encrypt_cbc(self, plaintext, key=None, iv=None):
        """
        CBC 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选)
            iv: 初始化向量 (可选)
        
        Returns:
            tuple: (密文, 密钥, IV)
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
        CBC 模式解密
        
        Args:
            ciphertext: 密文
            key: 密钥
            iv: 初始化向量
        
        Returns:
            str: 解密后的明文
        """
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext.decode('utf-8')
    
    def encrypt_cfb(self, plaintext, key=None, iv=None):
        """
        CFB 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选)
            iv: 初始化向量 (可选)
        
        Returns:
            tuple: (密文, 密钥, IV)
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
        CFB 模式解密
        
        Args:
            ciphertext: 密文
            key: 密钥
            iv: 初始化向量
        
        Returns:
            str: 解密后的明文
        """
        cipher = AES.new(key, AES.MODE_CFB, iv)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def encrypt_ofb(self, plaintext, key=None, iv=None):
        """
        OFB 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选)
            iv: 初始化向量 (可选)
        
        Returns:
            tuple: (密文, 密钥, IV)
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
        OFB 模式解密
        
        Args:
            ciphertext: 密文
            key: 密钥
            iv: 初始化向量
        
        Returns:
            str: 解密后的明文
        """
        cipher = AES.new(key, AES.MODE_OFB, iv)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def encrypt_ctr(self, plaintext, key=None, nonce=None):
        """
        CTR 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选)
            nonce: 随机数 (可选)
        
        Returns:
            tuple: (密文, 密钥, nonce)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if nonce is None:
            nonce = get_random_bytes(8)  # CTR 模式使用 8 字节 nonce
        
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext, key, nonce
    
    def decrypt_ctr(self, ciphertext, key, nonce):
        """
        CTR 模式解密
        
        Args:
            ciphertext: 密文
            key: 密钥
            nonce: 随机数
        
        Returns:
            str: 解密后的明文
        """
        cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def performance_test(self, data_size_mb=1, iterations=100):
        """
        性能测试
        
        Args:
            data_size_mb: 测试数据大小 (MB)
            iterations: 测试迭代次数
        
        Returns:
            dict: 性能测试结果
        """
        # 生成测试数据
        test_data = os.urandom(int(data_size_mb * 1024 * 1024))
        test_data_str = test_data.decode('latin-1')  # 转换为字符串
        
        results = {}
        modes = ['ECB', 'CBC', 'CFB', 'OFB', 'CTR']
        
        for mode in modes:
            encrypt_func = getattr(self, f'encrypt_{mode.lower()}')
            decrypt_func = getattr(self, f'decrypt_{mode.lower()}')
            
            # 预热
            if mode == 'ECB':
                ciphertext, key = encrypt_func(test_data_str[:1000])
                decrypt_func(ciphertext, key)
            else:
                ciphertext, key, iv = encrypt_func(test_data_str[:1000])
                if mode == 'CTR':
                    decrypt_func(ciphertext, key, iv)
                else:
                    decrypt_func(ciphertext, key, iv)
            
            # 性能测试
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
                'throughput_mbps': (data_size_mb * 2) / avg_time  # 加密+解密
            }
        
        return results

def demo():
    """AES 演示函数"""
    print("🔐 AES 加密算法演示")
    print("=" * 40)
    
    # 创建 AES-256 加密器
    aes = AESEncryption(256)
    
    # 测试数据
    plaintext = "这是一个AES加密测试！Hello, AES Encryption!"
    print(f"原始明文: {plaintext}")
    print()
    
    # 测试不同加密模式
    modes = [
        ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
        ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
        ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
        ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3),
        ('CTR', 'encrypt_ctr', 'decrypt_ctr', 3)
    ]
    
    for mode_name, encrypt_method, decrypt_method, param_count in modes:
        print(f"--- {mode_name} 模式 ---")
        
        # 加密
        encrypt_func = getattr(aes, encrypt_method)
        if param_count == 2:
            ciphertext, key = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:64]}...")
            
            # 解密
            decrypt_func = getattr(aes, decrypt_method)
            decrypted = decrypt_func(ciphertext, key)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        else:
            ciphertext, key, iv = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"IV/Nonce长度: {len(iv) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:64]}...")
            
            # 解密
            decrypt_func = getattr(aes, decrypt_method)
            decrypted = decrypt_func(ciphertext, key, iv)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        
        print()
    
    # 性能测试
    print("--- 性能测试 ---")
    print("正在运行性能测试...")
    results = aes.performance_test(data_size_mb=0.1, iterations=10)
    
    print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for mode, result in results.items():
        print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")

if __name__ == "__main__":
    demo()
