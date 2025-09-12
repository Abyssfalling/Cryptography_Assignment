#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DES (Data Encryption Standard) 实现
支持 DES 和 3DES
"""

import os
import time
from Crypto.Cipher import DES, DES3
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

class DESEncryption:
    """DES 加密类"""
    
    def __init__(self, use_3des=False):
        """
        初始化 DES 加密器
        
        Args:
            use_3des: 是否使用 3DES
        """
        self.use_3des = use_3des
        self.key = None
        self.iv = None
    
    def generate_key(self):
        """生成随机密钥"""
        if self.use_3des:
            self.key = get_random_bytes(24)  # 3DES 需要 24 字节密钥
        else:
            self.key = get_random_bytes(8)   # DES 需要 8 字节密钥
        return self.key
    
    def generate_iv(self):
        """生成随机初始化向量"""
        self.iv = get_random_bytes(8)  # DES 块大小为 8 字节
        return self.iv
    
    def encrypt_ecb(self, plaintext, key=None):
        """
        ECB 模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            key: 密钥 (可选)
        
        Returns:
            tuple: (密文, 密钥)
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if key is None:
            key = self.generate_key()
        
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_ECB)
        else:
            cipher = DES.new(key, DES.MODE_ECB)
        
        padded_plaintext = pad(plaintext, DES.block_size)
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
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_ECB)
        else:
            cipher = DES.new(key, DES.MODE_ECB)
        
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, DES.block_size)
        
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
        
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_CBC, iv)
        else:
            cipher = DES.new(key, DES.MODE_CBC, iv)
        
        padded_plaintext = pad(plaintext, DES.block_size)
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
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_CBC, iv)
        else:
            cipher = DES.new(key, DES.MODE_CBC, iv)
        
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, DES.block_size)
        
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
        
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_CFB, iv)
        else:
            cipher = DES.new(key, DES.MODE_CFB, iv)
        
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
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_CFB, iv)
        else:
            cipher = DES.new(key, DES.MODE_CFB, iv)
        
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
        
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_OFB, iv)
        else:
            cipher = DES.new(key, DES.MODE_OFB, iv)
        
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
        if self.use_3des:
            cipher = DES3.new(key, DES3.MODE_OFB, iv)
        else:
            cipher = DES.new(key, DES.MODE_OFB, iv)
        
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
        test_data_str = test_data.decode('latin-1')
        
        results = {}
        modes = ['ECB', 'CBC', 'CFB', 'OFB']
        
        for mode in modes:
            encrypt_func = getattr(self, f'encrypt_{mode.lower()}')
            decrypt_func = getattr(self, f'decrypt_{mode.lower()}')
            
            # 预热
            if mode == 'ECB':
                ciphertext, key = encrypt_func(test_data_str[:1000])
                decrypt_func(ciphertext, key)
            else:
                ciphertext, key, iv = encrypt_func(test_data_str[:1000])
                decrypt_func(ciphertext, key, iv)
            
            # 性能测试
            start_time = time.time()
            
            for _ in range(iterations):
                if mode == 'ECB':
                    ciphertext, key = encrypt_func(test_data_str)
                    decrypt_func(ciphertext, key)
                else:
                    ciphertext, key, iv = encrypt_func(test_data_str)
                    decrypt_func(ciphertext, key, iv)
            
            end_time = time.time()
            total_time = end_time - start_time
            avg_time = total_time / iterations
            
            results[mode] = {
                'total_time': total_time,
                'avg_time': avg_time,
                'throughput_mbps': (data_size_mb * 2) / avg_time
            }
        
        return results

def demo():
    """DES 演示函数"""
    print("🔐 DES 加密算法演示")
    print("=" * 40)
    
    # 测试 DES
    print("--- DES 加密 ---")
    des = DESEncryption(use_3des=False)
    plaintext = "这是一个DES加密测试！Hello, DES!"
    print(f"原始明文: {plaintext}")
    print()
    
    # 测试不同加密模式
    modes = [
        ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
        ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
        ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
        ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3)
    ]
    
    for mode_name, encrypt_method, decrypt_method, param_count in modes:
        print(f"--- {mode_name} 模式 ---")
        
        encrypt_func = getattr(des, encrypt_method)
        if param_count == 2:
            ciphertext, key = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:32]}...")
            
            decrypt_func = getattr(des, decrypt_method)
            decrypted = decrypt_func(ciphertext, key)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        else:
            ciphertext, key, iv = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"IV长度: {len(iv) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:32]}...")
            
            decrypt_func = getattr(des, decrypt_method)
            decrypted = decrypt_func(ciphertext, key, iv)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        
        print()
    
    # 测试 3DES
    print("--- 3DES 加密 ---")
    des3 = DESEncryption(use_3des=True)
    print(f"原始明文: {plaintext}")
    print()
    
    for mode_name, encrypt_method, decrypt_method, param_count in modes:
        print(f"--- 3DES {mode_name} 模式 ---")
        
        encrypt_func = getattr(des3, encrypt_method)
        if param_count == 2:
            ciphertext, key = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:32]}...")
            
            decrypt_func = getattr(des3, decrypt_method)
            decrypted = decrypt_func(ciphertext, key)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        else:
            ciphertext, key, iv = encrypt_func(plaintext)
            print(f"密钥长度: {len(key) * 8} 位")
            print(f"IV长度: {len(iv) * 8} 位")
            print(f"密文长度: {len(ciphertext)} 字节")
            print(f"密文 (hex): {ciphertext.hex()[:32]}...")
            
            decrypt_func = getattr(des3, decrypt_method)
            decrypted = decrypt_func(ciphertext, key, iv)
            print(f"解密结果: {decrypted}")
            print(f"解密正确: {decrypted == plaintext}")
        
        print()
    
    # 性能测试
    print("--- 性能测试 ---")
    print("正在运行性能测试...")
    
    des_results = des.performance_test(data_size_mb=0.1, iterations=10)
    des3_results = des3.performance_test(data_size_mb=0.1, iterations=10)
    
    print("DES 性能:")
    print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for mode, result in des_results.items():
        print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")
    
    print("\n3DES 性能:")
    print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for mode, result in des3_results.items():
        print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")

if __name__ == "__main__":
    demo()
