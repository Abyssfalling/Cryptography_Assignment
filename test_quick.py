#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速测试脚本
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

def test_aes():
    """测试AES加密"""
    print("🔐 测试AES加密...")
    try:
        from src.symmetric.aes import AESEncryption
        aes = AESEncryption(256)
        plaintext = "Hello, AES!"
        ciphertext, key, iv = aes.encrypt_cbc(plaintext)
        decrypted = aes.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext
        print("✅ AES测试通过")
        return True
    except Exception as e:
        print(f"❌ AES测试失败: {e}")
        return False

def test_rsa():
    """测试RSA加密"""
    print("🔐 测试RSA加密...")
    try:
        from src.asymmetric.rsa import RSAEncryption
        rsa = RSAEncryption(2048)
        private_key, public_key = rsa.generate_keypair()
        plaintext = "Hello, RSA!"
        ciphertext = rsa.encrypt_oaep(plaintext, public_key)
        decrypted = rsa.decrypt_oaep(ciphertext, private_key)
        assert decrypted == plaintext
        print("✅ RSA测试通过")
        return True
    except Exception as e:
        print(f"❌ RSA测试失败: {e}")
        return False

def test_hash():
    """测试哈希函数"""
    print("🔐 测试哈希函数...")
    try:
        from src.hash.hash_functions import HashFunctions
        hash_func = HashFunctions()
        data = "Hello, Hash!"
        hash_value = hash_func.hash_data(data, 'sha256')
        assert len(hash_value) == 64
        print("✅ 哈希函数测试通过")
        return True
    except Exception as e:
        print(f"❌ 哈希函数测试失败: {e}")
        return False

def test_rng():
    """测试随机数生成器"""
    print("🔐 测试随机数生成器...")
    try:
        from src.rng.random_generators import SecureRandomGenerator
        rng = SecureRandomGenerator()
        rng.collect_system_entropy()
        random_data = rng.generate_secure_random(32)
        assert len(random_data) == 32
        print("✅ 随机数生成器测试通过")
        return True
    except Exception as e:
        print(f"❌ 随机数生成器测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🔐 密码学大作业快速测试")
    print("=" * 40)
    
    tests = [test_aes, test_rsa, test_hash, test_rng]
    passed = 0
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"测试结果: {passed}/{len(tests)} 通过")
    
    if passed == len(tests):
        print("🎉 所有测试通过！程序运行正常。")
    else:
        print("⚠️ 部分测试失败，请检查相关模块。")

if __name__ == "__main__":
    main()
