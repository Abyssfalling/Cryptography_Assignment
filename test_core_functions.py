#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
密码学大作业核心功能快速测试脚本
专门测试核心功能，运行速度快
"""

import sys
import os
import time

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

def test_core_functions():
    """测试核心功能"""
    print("🔐 密码学大作业核心功能测试")
    print("=" * 50)
    
    start_time = time.time()
    test_count = 0
    passed_count = 0
    
    # 测试1: AES加密
    print("\n1. 测试AES加密...")
    try:
        from src.symmetric.aes import AESEncryption
        aes = AESEncryption(256)
        plaintext = "Hello, AES!"
        ciphertext, key, iv = aes.encrypt_cbc(plaintext)
        decrypted = aes.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext
        print("   ✅ AES-256 CBC模式测试通过")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ AES测试失败: {e}")
        test_count += 1
    
    # 测试2: DES加密
    print("\n2. 测试DES加密...")
    try:
        from src.symmetric.des import DESEncryption
        des = DESEncryption(use_3des=False)
        plaintext = "Hello, DES!"
        ciphertext, key, iv = des.encrypt_cbc(plaintext)
        decrypted = des.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext
        print("   ✅ DES CBC模式测试通过")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ DES测试失败: {e}")
        test_count += 1
    
    # 测试3: RSA加密
    print("\n3. 测试RSA加密...")
    try:
        from src.asymmetric.rsa import RSAEncryption
        rsa = RSAEncryption(2048)
        private_key, public_key = rsa.generate_keypair()
        plaintext = "Hello, RSA!"
        ciphertext = rsa.encrypt_oaep(plaintext, public_key)
        decrypted = rsa.decrypt_oaep(ciphertext, private_key)
        assert decrypted == plaintext
        print("   ✅ RSA-2048 OAEP模式测试通过")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ RSA测试失败: {e}")
        test_count += 1
    
    # 测试4: 哈希函数
    print("\n4. 测试哈希函数...")
    try:
        from src.hash.hash_functions import HashFunctions
        hash_func = HashFunctions()
        data = "Hello, Hash!"
        sha256_hash = hash_func.hash_data(data, 'sha256')
        md5_hash = hash_func.hash_data(data, 'md5')
        assert len(sha256_hash) == 64
        assert len(md5_hash) == 32
        print("   ✅ SHA-256和MD5测试通过")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ 哈希函数测试失败: {e}")
        test_count += 1
    
    # 测试5: 随机数生成器
    print("\n5. 测试随机数生成器...")
    try:
        from src.rng.random_generators import SecureRandomGenerator
        rng = SecureRandomGenerator()
        rng.collect_system_entropy()
        random_data = rng.generate_secure_random(32)
        assert len(random_data) == 32
        print(f"   ✅ 随机数生成器测试通过 (熵源: {len(rng.entropy_sources)})")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ 随机数生成器测试失败: {e}")
        test_count += 1
    
    # 测试6: 密码学攻击
    print("\n6. 测试密码学攻击...")
    try:
        from src.attacks.crypto_attacks import FrequencyAnalysisAttack
        attacker = FrequencyAnalysisAttack()
        plaintext = "HELLO WORLD"
        shift = 3
        ciphertext = ""
        for char in plaintext:
            if char.isalpha():
                ciphertext += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                ciphertext += char
        
        results = attacker.caesar_cipher_attack(ciphertext)
        assert len(results) > 0
        print("   ✅ 频率分析攻击测试通过")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ 密码学攻击测试失败: {e}")
        test_count += 1
    
    # 测试7: 性能测试
    print("\n7. 测试性能...")
    try:
        from src.symmetric.aes import AESEncryption
        aes = AESEncryption(256)
        results = aes.performance_test(data_size_mb=0.1, iterations=3)
        assert len(results) > 0
        print(f"   ✅ 性能测试通过 (模式数: {len(results)})")
        test_count += 1
        passed_count += 1
    except Exception as e:
        print(f"   ❌ 性能测试失败: {e}")
        test_count += 1
    
    # 生成测试报告
    total_time = time.time() - start_time
    success_rate = (passed_count / test_count) * 100 if test_count > 0 else 0
    
    print(f"\n{'='*50}")
    print("📊 测试报告")
    print(f"{'='*50}")
    print(f"总测试数: {test_count}")
    print(f"通过测试: {passed_count}")
    print(f"失败测试: {test_count - passed_count}")
    print(f"成功率: {success_rate:.1f}%")
    print(f"总用时: {total_time:.2f}秒")
    
    if passed_count == test_count:
        print(f"\n🎉 所有核心功能测试通过！")
        print("密码学大作业项目运行正常，可以开始使用。")
    else:
        print(f"\n⚠️ 有{test_count - passed_count}个测试失败。")
        print("请检查相关功能模块。")
    
    return passed_count == test_count

if __name__ == "__main__":
    test_core_functions()
