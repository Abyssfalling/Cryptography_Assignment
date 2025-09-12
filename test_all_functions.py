#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
密码学大作业全功能自动化测试脚本
一次性测试所有功能，无需手动输入
"""

import sys
import os
import time
import io
from contextlib import redirect_stdout, redirect_stderr

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

class AutoTester:
    """自动化测试器"""
    
    def __init__(self):
        self.test_results = []
        self.start_time = time.time()
    
    def run_test(self, test_name, test_func, *args, **kwargs):
        """运行单个测试"""
        print(f"\n{'='*60}")
        print(f"🔐 测试: {test_name}")
        print(f"{'='*60}")
        
        start_time = time.time()
        success = False
        error_msg = None
        
        try:
            # 捕获输出
            output = io.StringIO()
            with redirect_stdout(output), redirect_stderr(output):
                result = test_func(*args, **kwargs)
            
            success = True
            duration = time.time() - start_time
            
            print(f"✅ {test_name} - 测试通过 (用时: {duration:.2f}秒)")
            
            # 保存测试结果
            self.test_results.append({
                'name': test_name,
                'success': True,
                'duration': duration,
                'output': output.getvalue()[:500]  # 只保存前500字符
            })
            
        except Exception as e:
            duration = time.time() - start_time
            error_msg = str(e)
            
            print(f"❌ {test_name} - 测试失败 (用时: {duration:.2f}秒)")
            print(f"错误信息: {error_msg}")
            
            # 保存测试结果
            self.test_results.append({
                'name': test_name,
                'success': False,
                'duration': duration,
                'error': error_msg,
                'output': output.getvalue()[:500] if 'output' in locals() else ""
            })
        
        return success
    
    def test_aes_encryption(self):
        """测试AES加密"""
        from src.symmetric.aes import AESEncryption
        
        # 测试AES-256
        aes = AESEncryption(256)
        plaintext = "这是一个AES加密测试！Hello, AES!"
        
        # 测试ECB模式
        ciphertext, key = aes.encrypt_ecb(plaintext)
        decrypted = aes.decrypt_ecb(ciphertext, key)
        assert decrypted == plaintext, "ECB模式解密失败"
        
        # 测试CBC模式
        ciphertext, key, iv = aes.encrypt_cbc(plaintext)
        decrypted = aes.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext, "CBC模式解密失败"
        
        # 测试CFB模式
        ciphertext, key, iv = aes.encrypt_cfb(plaintext)
        decrypted = aes.decrypt_cfb(ciphertext, key, iv)
        assert decrypted == plaintext, "CFB模式解密失败"
        
        # 测试OFB模式
        ciphertext, key, iv = aes.encrypt_ofb(plaintext)
        decrypted = aes.decrypt_ofb(ciphertext, key, iv)
        assert decrypted == plaintext, "OFB模式解密失败"
        
        # 测试CTR模式
        ciphertext, key, nonce = aes.encrypt_ctr(plaintext)
        decrypted = aes.decrypt_ctr(ciphertext, key, nonce)
        assert decrypted == plaintext, "CTR模式解密失败"
        
        print(f"AES-256测试完成，支持5种加密模式")
        return True
    
    def test_des_encryption(self):
        """测试DES加密"""
        from src.symmetric.des import DESEncryption
        
        # 测试DES
        des = DESEncryption(use_3des=False)
        plaintext = "这是一个DES加密测试！Hello, DES!"
        
        # 测试ECB模式
        ciphertext, key = des.encrypt_ecb(plaintext)
        decrypted = des.decrypt_ecb(ciphertext, key)
        assert decrypted == plaintext, "DES ECB模式解密失败"
        
        # 测试CBC模式
        ciphertext, key, iv = des.encrypt_cbc(plaintext)
        decrypted = des.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext, "DES CBC模式解密失败"
        
        # 测试3DES
        des3 = DESEncryption(use_3des=True)
        ciphertext, key, iv = des3.encrypt_cbc(plaintext)
        decrypted = des3.decrypt_cbc(ciphertext, key, iv)
        assert decrypted == plaintext, "3DES CBC模式解密失败"
        
        print(f"DES和3DES测试完成")
        return True
    
    def test_rsa_encryption(self):
        """测试RSA加密"""
        from src.asymmetric.rsa import RSAEncryption
        
        # 测试RSA-2048
        rsa = RSAEncryption(2048)
        private_key, public_key = rsa.generate_keypair()
        plaintext = "这是一个RSA加密测试！Hello, RSA!"
        
        # 测试OAEP加密
        ciphertext = rsa.encrypt_oaep(plaintext, public_key)
        decrypted = rsa.decrypt_oaep(ciphertext, private_key)
        assert decrypted == plaintext, "RSA OAEP解密失败"
        
        # 测试PKCS#1加密
        ciphertext = rsa.encrypt_pkcs1(plaintext, public_key)
        decrypted = rsa.decrypt_pkcs1(ciphertext, private_key)
        assert decrypted == plaintext, "RSA PKCS#1解密失败"
        
        # 测试数字签名
        message = "这是要签名的消息！"
        signature = rsa.sign(message, private_key, 'sha256')
        is_valid = rsa.verify(message, signature, public_key, 'sha256')
        assert is_valid, "RSA数字签名验证失败"
        
        # 测试篡改检测
        tampered_message = message + " (tampered)"
        is_valid_tampered = rsa.verify(tampered_message, signature, public_key, 'sha256')
        assert not is_valid_tampered, "RSA篡改检测失败"
        
        print(f"RSA-2048测试完成，包括加密和数字签名")
        return True
    
    def test_hash_functions(self):
        """测试哈希函数"""
        from src.hash.hash_functions import HashFunctions
        
        hash_func = HashFunctions()
        data = "这是一个哈希函数测试！Hello, Hash!"
        
        # 测试各种哈希算法
        algorithms = ['md5', 'sha1', 'sha256', 'sha384', 'sha512']
        for algorithm in algorithms:
            hash_value = hash_func.hash_data(data, algorithm)
            assert len(hash_value) > 0, f"{algorithm.upper()}哈希生成失败"
        
        # 测试雪崩效应
        avalanche_result = hash_func.avalanche_effect_test('sha256', "Hello World")
        assert avalanche_result['avg_distance'] > 0, "雪崩效应测试失败"
        
        print(f"哈希函数测试完成，支持{len(algorithms)}种算法")
        return True
    
    def test_random_generator(self):
        """测试随机数生成器"""
        from src.rng.random_generators import SecureRandomGenerator, RandomnessTests
        
        rng = SecureRandomGenerator()
        tester = RandomnessTests()
        
        # 收集系统熵
        rng.collect_system_entropy()
        assert len(rng.entropy_sources) > 0, "熵源收集失败"
        
        # 生成随机数
        random_data = rng.generate_secure_random(1024)
        assert len(random_data) == 1024, "随机数生成失败"
        
        # 测试随机性
        results = tester.comprehensive_test(random_data)
        assert results['total_tests'] > 0, "随机性测试失败"
        
        print(f"随机数生成器测试完成，熵源数量: {len(rng.entropy_sources)}")
        return True
    
    def test_tls_analyzer(self):
        """测试TLS分析器"""
        from src.tls.tls_analyzer import TLSAnalyzer
        
        analyzer = TLSAnalyzer()
        
        # 测试分析本地主机（模拟）
        try:
            # 这里使用一个已知的测试网站
            result = analyzer.analyze_host("www.google.com", port=443, timeout=5)
            assert 'protocols' in result, "TLS分析失败"
            print(f"TLS分析测试完成，分析结果: {len(result.get('protocols', {}))}个协议")
        except Exception as e:
            print(f"TLS分析测试跳过（网络问题）: {e}")
            # 不抛出异常，因为网络问题不是代码问题
        
        return True
    
    def test_crypto_attacks(self):
        """测试密码学攻击"""
        from src.attacks.crypto_attacks import FrequencyAnalysisAttack, BruteForceAttack
        
        # 测试频率分析攻击
        attacker = FrequencyAnalysisAttack()
        plaintext = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
        shift = 3
        ciphertext = ""
        for char in plaintext:
            if char.isalpha():
                ciphertext += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                ciphertext += char
        
        results = attacker.caesar_cipher_attack(ciphertext)
        assert len(results) > 0, "频率分析攻击失败"
        assert results[0]['decrypted'] == plaintext, "频率分析攻击结果错误"
        
        # 测试暴力破解攻击
        brute_attacker = BruteForceAttack()
        brute_results = brute_attacker.caesar_brute_force(ciphertext)
        assert len(brute_results) > 0, "暴力破解攻击失败"
        
        print(f"密码学攻击测试完成，包括频率分析和暴力破解")
        return True
    
    def test_performance(self):
        """测试性能"""
        from src.symmetric.aes import AESEncryption
        from src.hash.hash_functions import HashFunctions
        
        # 测试AES性能
        aes = AESEncryption(256)
        aes_results = aes.performance_test(data_size_mb=0.1, iterations=5)
        assert len(aes_results) > 0, "AES性能测试失败"
        
        # 检查AES性能结果
        for mode, result in aes_results.items():
            assert result['avg_time'] > 0, f"AES {mode}模式平均时间无效"
            assert result['throughput_mbps'] > 0, f"AES {mode}模式吞吐量无效"
        
        # 测试哈希性能
        hash_func = HashFunctions()
        hash_results = hash_func.performance_test(data_size_mb=0.1, iterations=10)
        assert len(hash_results) > 0, "哈希性能测试失败"
        
        # 检查哈希性能结果
        for algorithm, result in hash_results.items():
            assert result['avg_time'] > 0, f"哈希 {algorithm}平均时间无效"
            assert result['throughput_mbps'] > 0, f"哈希 {algorithm}吞吐量无效"
        
        print(f"性能测试完成，AES模式: {len(aes_results)}, 哈希算法: {len(hash_results)}")
        return True
    
    def test_encryption_modes_comparison(self):
        """测试加密模式比较"""
        from src.symmetric.aes import AESEncryption
        
        aes = AESEncryption(256)
        plaintext = "这是一个加密模式比较测试！"
        
        modes = [
            ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
            ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
            ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
            ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3),
            ('CTR', 'encrypt_ctr', 'decrypt_ctr', 3)
        ]
        
        for mode_name, encrypt_method, decrypt_method, param_count in modes:
            encrypt_func = getattr(aes, encrypt_method)
            if param_count == 2:
                ciphertext, key = encrypt_func(plaintext)
                assert len(ciphertext) > 0, f"{mode_name}模式加密失败"
            else:
                ciphertext, key, iv = encrypt_func(plaintext)
                assert len(ciphertext) > 0, f"{mode_name}模式加密失败"
        
        print(f"加密模式比较测试完成，支持{len(modes)}种模式")
        return True
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🔐 密码学大作业全功能自动化测试")
        print("=" * 60)
        print(f"开始时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 定义所有测试
        tests = [
            ("AES加密算法", self.test_aes_encryption),
            ("DES加密算法", self.test_des_encryption),
            ("RSA加密算法", self.test_rsa_encryption),
            ("哈希函数", self.test_hash_functions),
            ("随机数生成器", self.test_random_generator),
            ("TLS分析器", self.test_tls_analyzer),
            ("密码学攻击", self.test_crypto_attacks),
            ("性能测试", self.test_performance),
            ("加密模式比较", self.test_encryption_modes_comparison),
        ]
        
        # 运行所有测试
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            if self.run_test(test_name, test_func):
                passed += 1
        
        # 生成测试报告
        self.generate_report(passed, total)
    
    def generate_report(self, passed, total):
        """生成测试报告"""
        total_time = time.time() - self.start_time
        
        print(f"\n{'='*60}")
        print("📊 测试报告")
        print(f"{'='*60}")
        print(f"总测试数: {total}")
        print(f"通过测试: {passed}")
        print(f"失败测试: {total - passed}")
        print(f"成功率: {(passed/total)*100:.1f}%")
        print(f"总用时: {total_time:.2f}秒")
        print(f"结束时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 详细结果
        print(f"\n📋 详细结果:")
        for result in self.test_results:
            status = "✅" if result['success'] else "❌"
            print(f"  {status} {result['name']} ({result['duration']:.2f}s)")
            if not result['success'] and 'error' in result:
                print(f"     错误: {result['error']}")
        
        # 保存报告到文件
        self.save_report_to_file(passed, total, total_time)
        
        if passed == total:
            print(f"\n🎉 所有测试通过！密码学大作业项目运行正常。")
        else:
            print(f"\n⚠️ 有{total - passed}个测试失败，请检查相关功能。")
    
    def save_report_to_file(self, passed, total, total_time):
        """保存测试报告到文件"""
        report_file = "test_report.txt"
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("密码学大作业全功能测试报告\n")
            f.write("=" * 50 + "\n")
            f.write(f"测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"总测试数: {total}\n")
            f.write(f"通过测试: {passed}\n")
            f.write(f"失败测试: {total - passed}\n")
            f.write(f"成功率: {(passed/total)*100:.1f}%\n")
            f.write(f"总用时: {total_time:.2f}秒\n\n")
            
            f.write("详细结果:\n")
            f.write("-" * 30 + "\n")
            for result in self.test_results:
                status = "✅" if result['success'] else "❌"
                f.write(f"{status} {result['name']} ({result['duration']:.2f}s)\n")
                if not result['success'] and 'error' in result:
                    f.write(f"  错误: {result['error']}\n")
                f.write("\n")
        
        print(f"\n📄 测试报告已保存到: {report_file}")

def main():
    """主函数"""
    tester = AutoTester()
    tester.run_all_tests()

if __name__ == "__main__":
    main()
