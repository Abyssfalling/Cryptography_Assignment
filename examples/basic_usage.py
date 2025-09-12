#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
密码学大作业基本使用示例
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.symmetric.aes import AESEncryption
from src.asymmetric.rsa import RSAEncryption
from src.hash.hash_functions import HashFunctions
from src.rng.random_generators import SecureRandomGenerator

def aes_example():
    """AES加密示例"""
    print("=== AES 加密示例 ===")
    
    # 创建AES-256加密器
    aes = AESEncryption(256)
    
    # 要加密的数据
    plaintext = "这是一个AES加密测试！Hello, AES!"
    print(f"原始数据: {plaintext}")
    
    # CBC模式加密
    ciphertext, key, iv = aes.encrypt_cbc(plaintext)
    print(f"密钥长度: {len(key) * 8} 位")
    print(f"IV长度: {len(iv) * 8} 位")
    print(f"密文长度: {len(ciphertext)} 字节")
    print(f"密文 (hex): {ciphertext.hex()[:32]}...")
    
    # 解密
    decrypted = aes.decrypt_cbc(ciphertext, key, iv)
    print(f"解密结果: {decrypted}")
    print(f"解密正确: {decrypted == plaintext}")
    print()

def rsa_example():
    """RSA加密示例"""
    print("=== RSA 加密示例 ===")
    
    # 创建RSA-2048加密器
    rsa = RSAEncryption(2048)
    
    # 生成密钥对
    print("正在生成RSA密钥对...")
    private_key, public_key = rsa.generate_keypair()
    print("✅ 密钥对生成完成")
    
    # 要加密的数据
    plaintext = "这是一个RSA加密测试！Hello, RSA!"
    print(f"原始数据: {plaintext}")
    
    # 加密
    ciphertext = rsa.encrypt_oaep(plaintext, public_key)
    print(f"密文长度: {len(ciphertext)} 字节")
    print(f"密文 (hex): {ciphertext.hex()[:32]}...")
    
    # 解密
    decrypted = rsa.decrypt_oaep(ciphertext, private_key)
    print(f"解密结果: {decrypted}")
    print(f"解密正确: {decrypted == plaintext}")
    
    # 数字签名
    message = "这是要签名的消息！"
    print(f"\n签名消息: {message}")
    
    signature = rsa.sign(message, private_key, 'sha256')
    print(f"签名长度: {len(signature)} 字节")
    print(f"签名 (hex): {signature.hex()[:32]}...")
    
    # 验证签名
    is_valid = rsa.verify(message, signature, public_key, 'sha256')
    print(f"签名验证: {'✅ 有效' if is_valid else '❌ 无效'}")
    print()

def hash_example():
    """哈希函数示例"""
    print("=== 哈希函数示例 ===")
    
    hash_func = HashFunctions()
    
    # 要哈希的数据
    data = "这是一个哈希测试！Hello, Hash!"
    print(f"原始数据: {data}")
    
    # 计算不同算法的哈希值
    algorithms = ['md5', 'sha1', 'sha256', 'sha384', 'sha512']
    
    for algorithm in algorithms:
        hash_value = hash_func.hash_data(data, algorithm)
        print(f"{algorithm.upper():<8}: {hash_value}")
    
    print()

def random_generator_example():
    """随机数生成器示例"""
    print("=== 随机数生成器示例 ===")
    
    rng = SecureRandomGenerator()
    
    # 收集系统熵
    print("正在收集系统熵...")
    rng.collect_system_entropy()
    print(f"收集的熵源数量: {len(rng.entropy_sources)}")
    
    for source in rng.entropy_sources:
        print(f"  {source['name']}: {len(source['data'])} 字节")
    
    # 生成随机数
    print("\n生成随机数...")
    random_data = rng.generate_secure_random(32)
    print(f"随机数长度: {len(random_data)} 字节")
    print(f"随机数 (hex): {random_data.hex()}")
    
    # 生成密码学安全随机数
    crypto_random = rng.generate_cryptographically_secure_random(32)
    print(f"加密库随机数 (hex): {crypto_random.hex()}")
    print()

def performance_comparison():
    """性能对比示例"""
    print("=== 性能对比示例 ===")
    
    # AES性能测试
    aes = AESEncryption(256)
    print("AES性能测试...")
    aes_results = aes.performance_test(data_size_mb=0.01, iterations=10)
    
    print("AES性能结果:")
    print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for mode, result in aes_results.items():
        print(f"{mode:<8} {result['avg_time']:<15.6f} {result['throughput_mbps']:<15.2f}")
    
    print()
    
    # 哈希函数性能测试
    hash_func = HashFunctions()
    print("哈希函数性能测试...")
    hash_results = hash_func.performance_test(data_size_mb=0.01, iterations=100)
    
    print("哈希函数性能结果:")
    print(f"{'算法':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for algorithm, result in hash_results.items():
        print(f"{algorithm.upper():<8} {result['avg_time']:<15.6f} {result['throughput_mbps']:<15.2f}")
    
    print()

def main():
    """主函数"""
    print("🔐 密码学大作业基本使用示例")
    print("=" * 50)
    print()
    
    try:
        # 运行各种示例
        aes_example()
        rsa_example()
        hash_example()
        random_generator_example()
        performance_comparison()
        
        print("✅ 所有示例运行完成！")
        
    except Exception as e:
        print(f"❌ 运行示例时出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
