#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RSA 公钥加密算法实现
支持密钥生成、加密、解密、数字签名
"""

import os
import time
import hashlib
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP, PKCS1_v1_5
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes

class RSAEncryption:
    """RSA 加密类"""
    
    def __init__(self, key_size=2048):
        """
        初始化 RSA 加密器
        
        Args:
            key_size: 密钥长度 (1024, 2048, 3072, 4096)
        """
        if key_size not in [1024, 2048, 3072, 4096]:
            raise ValueError("密钥长度必须是 1024, 2048, 3072 或 4096 位")
        
        self.key_size = key_size
        self.private_key = None
        self.public_key = None
    
    def generate_keypair(self):
        """
        生成 RSA 密钥对
        
        Returns:
            tuple: (私钥, 公钥)
        """
        self.private_key = RSA.generate(self.key_size)
        self.public_key = self.private_key.publickey()
        return self.private_key, self.public_key
    
    def encrypt_oaep(self, plaintext, public_key=None):
        """
        OAEP 填充模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            public_key: 公钥 (可选)
        
        Returns:
            bytes: 密文
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if public_key is None:
            if self.public_key is None:
                raise ValueError("未提供公钥且未生成密钥对")
            public_key = self.public_key
        
        cipher = PKCS1_OAEP.new(public_key)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext
    
    def decrypt_oaep(self, ciphertext, private_key=None):
        """
        OAEP 填充模式解密
        
        Args:
            ciphertext: 密文
            private_key: 私钥 (可选)
        
        Returns:
            str: 解密后的明文
        """
        if private_key is None:
            if self.private_key is None:
                raise ValueError("未提供私钥且未生成密钥对")
            private_key = self.private_key
        
        cipher = PKCS1_OAEP.new(private_key)
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext.decode('utf-8')
    
    def encrypt_pkcs1(self, plaintext, public_key=None):
        """
        PKCS#1 v1.5 填充模式加密
        
        Args:
            plaintext: 明文 (字符串或字节)
            public_key: 公钥 (可选)
        
        Returns:
            bytes: 密文
        """
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        if public_key is None:
            if self.public_key is None:
                raise ValueError("未提供公钥且未生成密钥对")
            public_key = self.public_key
        
        cipher = PKCS1_v1_5.new(public_key)
        ciphertext = cipher.encrypt(plaintext)
        
        return ciphertext
    
    def decrypt_pkcs1(self, ciphertext, private_key=None):
        """
        PKCS#1 v1.5 填充模式解密
        
        Args:
            ciphertext: 密文
            private_key: 私钥 (可选)
        
        Returns:
            str: 解密后的明文
        """
        if private_key is None:
            if self.private_key is None:
                raise ValueError("未提供私钥且未生成密钥对")
            private_key = self.private_key
        
        cipher = PKCS1_v1_5.new(private_key)
        plaintext = cipher.decrypt(ciphertext, None)
        
        if plaintext is None:
            raise ValueError("解密失败")
        
        return plaintext.decode('utf-8')
    
    def sign(self, message, private_key=None, hash_algorithm='sha256'):
        """
        数字签名
        
        Args:
            message: 要签名的消息 (字符串或字节)
            private_key: 私钥 (可选)
            hash_algorithm: 哈希算法 ('sha1', 'sha256', 'sha384', 'sha512')
        
        Returns:
            bytes: 数字签名
        """
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        if private_key is None:
            if self.private_key is None:
                raise ValueError("未提供私钥且未生成密钥对")
            private_key = self.private_key
        
        # 计算消息哈希
        if hash_algorithm == 'sha1':
            message_hash = hashlib.sha1(message).digest()
        elif hash_algorithm == 'sha256':
            message_hash = hashlib.sha256(message).digest()
        elif hash_algorithm == 'sha384':
            message_hash = hashlib.sha384(message).digest()
        elif hash_algorithm == 'sha512':
            message_hash = hashlib.sha512(message).digest()
        else:
            raise ValueError("不支持的哈希算法")
        
        # 使用私钥签名
        signature = pow(int.from_bytes(message_hash, 'big'), 
                       private_key.d, private_key.n)
        
        # 转换为字节
        signature_bytes = signature.to_bytes((signature.bit_length() + 7) // 8, 'big')
        
        return signature_bytes
    
    def verify(self, message, signature, public_key=None, hash_algorithm='sha256'):
        """
        验证数字签名
        
        Args:
            message: 原始消息 (字符串或字节)
            signature: 数字签名
            public_key: 公钥 (可选)
            hash_algorithm: 哈希算法
        
        Returns:
            bool: 签名是否有效
        """
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        if public_key is None:
            if self.public_key is None:
                raise ValueError("未提供公钥且未生成密钥对")
            public_key = self.public_key
        
        try:
            # 计算消息哈希
            if hash_algorithm == 'sha1':
                message_hash = hashlib.sha1(message).digest()
            elif hash_algorithm == 'sha256':
                message_hash = hashlib.sha256(message).digest()
            elif hash_algorithm == 'sha384':
                message_hash = hashlib.sha384(message).digest()
            elif hash_algorithm == 'sha512':
                message_hash = hashlib.sha512(message).digest()
            else:
                raise ValueError("不支持的哈希算法")
            
            # 验证签名
            signature_int = int.from_bytes(signature, 'big')
            decrypted_hash = pow(signature_int, public_key.e, public_key.n)
            
            # 转换为字节并比较
            decrypted_hash_bytes = decrypted_hash.to_bytes(
                (decrypted_hash.bit_length() + 7) // 8, 'big')
            
            # 处理长度不匹配的情况
            if len(decrypted_hash_bytes) < len(message_hash):
                decrypted_hash_bytes = b'\x00' * (len(message_hash) - len(decrypted_hash_bytes)) + decrypted_hash_bytes
            elif len(decrypted_hash_bytes) > len(message_hash):
                decrypted_hash_bytes = decrypted_hash_bytes[-len(message_hash):]
            
            return decrypted_hash_bytes == message_hash
            
        except Exception:
            return False
    
    def get_key_info(self, key):
        """
        获取密钥信息
        
        Args:
            key: RSA 密钥
        
        Returns:
            dict: 密钥信息
        """
        if hasattr(key, 'n'):  # 私钥
            return {
                'type': 'private',
                'size': key.size_in_bits(),
                'n': hex(key.n),
                'e': hex(key.e),
                'd': hex(key.d),
                'p': hex(key.p),
                'q': hex(key.q)
            }
        else:  # 公钥
            return {
                'type': 'public',
                'size': key.size_in_bits(),
                'n': hex(key.n),
                'e': hex(key.e)
            }
    
    def performance_test(self, data_size_kb=1, iterations=100):
        """
        性能测试
        
        Args:
            data_size_kb: 测试数据大小 (KB)
            iterations: 测试迭代次数
        
        Returns:
            dict: 性能测试结果
        """
        # 生成测试数据 - RSA有明文长度限制，使用较小的数据
        max_plaintext_size = (self.key_size // 8) - 42  # OAEP填充需要42字节
        test_data_size = min(data_size_kb * 1024, max_plaintext_size)
        test_data = os.urandom(test_data_size)
        test_data_str = test_data.decode('latin-1')
        
        # 生成密钥对
        private_key, public_key = self.generate_keypair()
        
        results = {}
        
        # 测试加密性能
        start_time = time.time()
        for _ in range(iterations):
            ciphertext = self.encrypt_oaep(test_data_str, public_key)
        end_time = time.time()
        
        results['encryption'] = {
            'total_time': end_time - start_time,
            'avg_time': (end_time - start_time) / iterations,
            'throughput_kbps': (data_size_kb * iterations) / (end_time - start_time)
        }
        
        # 测试解密性能
        start_time = time.time()
        for _ in range(iterations):
            plaintext = self.decrypt_oaep(ciphertext, private_key)
        end_time = time.time()
        
        results['decryption'] = {
            'total_time': end_time - start_time,
            'avg_time': (end_time - start_time) / iterations,
            'throughput_kbps': (data_size_kb * iterations) / (end_time - start_time)
        }
        
        # 测试签名性能
        start_time = time.time()
        for _ in range(iterations):
            signature = self.sign(test_data_str, private_key)
        end_time = time.time()
        
        results['signing'] = {
            'total_time': end_time - start_time,
            'avg_time': (end_time - start_time) / iterations,
            'throughput_kbps': (data_size_kb * iterations) / (end_time - start_time)
        }
        
        # 测试验证性能
        start_time = time.time()
        for _ in range(iterations):
            is_valid = self.verify(test_data_str, signature, public_key)
        end_time = time.time()
        
        results['verification'] = {
            'total_time': end_time - start_time,
            'avg_time': (end_time - start_time) / iterations,
            'throughput_kbps': (data_size_kb * iterations) / (end_time - start_time)
        }
        
        return results

def demo():
    """RSA 演示函数"""
    print("🔐 RSA 公钥加密算法演示")
    print("=" * 40)
    
    # 创建 RSA-2048 加密器
    rsa = RSAEncryption(2048)
    
    # 生成密钥对
    print("正在生成 RSA-2048 密钥对...")
    private_key, public_key = rsa.generate_keypair()
    print("✅ 密钥对生成完成")
    print()
    
    # 显示密钥信息
    print("--- 密钥信息 ---")
    key_info = rsa.get_key_info(private_key)
    print(f"密钥类型: {key_info['type']}")
    print(f"密钥长度: {key_info['size']} 位")
    print(f"模数 n: {key_info['n'][:64]}...")
    print(f"公钥指数 e: {key_info['e']}")
    print(f"私钥指数 d: {key_info['d'][:64]}...")
    print()
    
    # 测试数据
    plaintext = "这是一个RSA加密测试！Hello, RSA Encryption!"
    print(f"原始明文: {plaintext}")
    print()
    
    # 测试 OAEP 加密
    print("--- OAEP 填充模式 ---")
    ciphertext_oaep = rsa.encrypt_oaep(plaintext, public_key)
    print(f"密文长度: {len(ciphertext_oaep)} 字节")
    print(f"密文 (hex): {ciphertext_oaep.hex()[:64]}...")
    
    decrypted_oaep = rsa.decrypt_oaep(ciphertext_oaep, private_key)
    print(f"解密结果: {decrypted_oaep}")
    print(f"解密正确: {decrypted_oaep == plaintext}")
    print()
    
    # 测试 PKCS#1 v1.5 加密
    print("--- PKCS#1 v1.5 填充模式 ---")
    ciphertext_pkcs1 = rsa.encrypt_pkcs1(plaintext, public_key)
    print(f"密文长度: {len(ciphertext_pkcs1)} 字节")
    print(f"密文 (hex): {ciphertext_pkcs1.hex()[:64]}...")
    
    decrypted_pkcs1 = rsa.decrypt_pkcs1(ciphertext_pkcs1, private_key)
    print(f"解密结果: {decrypted_pkcs1}")
    print(f"解密正确: {decrypted_pkcs1 == plaintext}")
    print()
    
    # 测试数字签名
    print("--- 数字签名 ---")
    message = "这是要签名的消息！Hello, Digital Signature!"
    print(f"原始消息: {message}")
    
    signature = rsa.sign(message, private_key, 'sha256')
    print(f"签名长度: {len(signature)} 字节")
    print(f"签名 (hex): {signature.hex()[:64]}...")
    
    is_valid = rsa.verify(message, signature, public_key, 'sha256')
    print(f"签名验证: {'✅ 有效' if is_valid else '❌ 无效'}")
    
    # 测试篡改消息
    tampered_message = message + " (tampered)"
    is_valid_tampered = rsa.verify(tampered_message, signature, public_key, 'sha256')
    print(f"篡改消息验证: {'✅ 有效' if is_valid_tampered else '❌ 无效'}")
    print()
    
    # 性能测试
    print("--- 性能测试 ---")
    print("正在运行性能测试...")
    results = rsa.performance_test(data_size_kb=1, iterations=50)
    
    print(f"{'操作':<12} {'平均时间(秒)':<15} {'吞吐量(KB/s)':<15}")
    print("-" * 45)
    for operation, result in results.items():
        print(f"{operation:<12} {result['avg_time']:<15.6f} {result['throughput_kbps']:<15.2f}")

if __name__ == "__main__":
    demo()
