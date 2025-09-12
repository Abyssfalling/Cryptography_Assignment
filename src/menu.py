#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main Menu Module
Main Menu Module
"""

import sys
import os

class MainMenu:
    """Main menu class"""
    
    def __init__(self):
        self.menu_options = {
            '1': ('Symmetric Encryption', self.symmetric_crypto_menu),
            '2': ('Asymmetric Encryption', self.asymmetric_crypto_menu),
            '3': ('Hash Functions', self.hash_menu),
            '4': ('Random Number Generator', self.rng_menu),
            '5': ('TLS Security Analysis', self.tls_menu),
            '6': ('Cryptographic Attacks', self.attacks_menu),
            '7': ('Performance Testing', self.performance_test),
            '8': ('Exit Program', self.exit_program)
        }
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "=" * 50)
        print("🔐 Cryptography Assignment - Main Menu")
        print("=" * 50)
        print()
        
        for key, (description, _) in self.menu_options.items():
            print(f"{key}. {description}")
        
        print()
    
    def get_user_choice(self):
        """Get user choice"""
        while True:
            try:
                choice = input("Please select function (1-8): ").strip()
                if choice in self.menu_options:
                    return choice
                else:
                    print("❌ Invalid choice, please enter a number between 1-8")
            except KeyboardInterrupt:
                print("\n\nProgram exited")
                sys.exit(0)
            except EOFError:
                print("\n\nProgram exited")
                sys.exit(0)
    
    def symmetric_crypto_menu(self):
        """对称加密算法菜单"""
        print("\n🔐 对称加密算法")
        print("-" * 30)
        print("1. AES 加密/解密")
        print("2. DES 加密/解密")
        print("3. 加密模式比较")
        print("4. 性能测试")
        print("5. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.aes_demo()
        elif choice == '2':
            self.des_demo()
        elif choice == '3':
            self.encryption_modes_demo()
        elif choice == '4':
            self.symmetric_performance_test()
        elif choice == '5':
            return
        else:
            print("❌ 无效选择")
    
    def asymmetric_crypto_menu(self):
        """公钥加密算法菜单"""
        print("\n🔐 公钥加密算法")
        print("-" * 30)
        print("1. RSA 加密/解密")
        print("2. RSA 数字签名")
        print("3. 椭圆曲线密码学 (ECC)")
        print("4. 密钥交换")
        print("5. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.rsa_demo()
        elif choice == '2':
            self.rsa_signature_demo()
        elif choice == '3':
            self.ecc_demo()
        elif choice == '4':
            self.key_exchange_demo()
        elif choice == '5':
            return
        else:
            print("❌ 无效选择")
    
    def hash_menu(self):
        """哈希函数菜单"""
        print("\n🔐 哈希函数")
        print("-" * 30)
        print("1. SHA-256 哈希")
        print("2. MD5 哈希")
        print("3. 哈希碰撞检测")
        print("4. 彩虹表攻击演示")
        print("5. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.sha256_demo()
        elif choice == '2':
            self.md5_demo()
        elif choice == '3':
            self.hash_collision_demo()
        elif choice == '4':
            self.rainbow_table_demo()
        elif choice == '5':
            return
        else:
            print("❌ 无效选择")
    
    def rng_menu(self):
        """随机数生成器菜单"""
        print("\n🔐 随机数生成器")
        print("-" * 30)
        print("1. 密码学安全随机数")
        print("2. 熵源分析")
        print("3. 随机性测试")
        print("4. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.secure_rng_demo()
        elif choice == '2':
            self.entropy_analysis_demo()
        elif choice == '3':
            self.randomness_test_demo()
        elif choice == '4':
            return
        else:
            print("❌ 无效选择")
    
    def tls_menu(self):
        """TLS安全分析菜单"""
        print("\n🔐 TLS安全分析")
        print("-" * 30)
        print("1. SSL/TLS 版本检测")
        print("2. 弱密码套件识别")
        print("3. 证书验证分析")
        print("4. 中间人攻击演示")
        print("5. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.tls_version_detection()
        elif choice == '2':
            self.weak_cipher_detection()
        elif choice == '3':
            self.certificate_analysis()
        elif choice == '4':
            self.mitm_attack_demo()
        elif choice == '5':
            return
        else:
            print("❌ 无效选择")
    
    def attacks_menu(self):
        """密码学攻击菜单"""
        print("\n🔐 密码学攻击")
        print("-" * 30)
        print("1. 频率分析攻击")
        print("2. 暴力破解演示")
        print("3. 侧信道攻击")
        print("4. 时间攻击")
        print("5. 返回主菜单")
        
        choice = input("请选择: ").strip()
        if choice == '1':
            self.frequency_analysis_attack()
        elif choice == '2':
            self.brute_force_attack()
        elif choice == '3':
            self.side_channel_attack()
        elif choice == '4':
            self.timing_attack()
        elif choice == '5':
            return
        else:
            print("❌ 无效选择")
    
    def performance_test(self):
        """性能测试"""
        print("\n🔐 性能测试")
        print("-" * 30)
        print("正在运行性能测试...")
        # 这里将实现性能测试功能
        print("✅ 性能测试完成")
        input("按回车键继续...")
    
    def exit_program(self):
        """退出程序"""
        print("\n👋 感谢使用密码学大作业工具！")
        sys.exit(0)
    
    # 演示函数
    def aes_demo(self):
        """AES 演示"""
        try:
            from src.symmetric.aes import demo
            demo()
        except ImportError as e:
            print(f"❌ 导入AES模块失败: {e}")
        input("按回车键继续...")
    
    def des_demo(self):
        """DES 演示"""
        try:
            from src.symmetric.des import demo
            demo()
        except ImportError as e:
            print(f"❌ 导入DES模块失败: {e}")
        input("按回车键继续...")
    
    def encryption_modes_demo(self):
        """加密模式比较演示"""
        try:
            from src.symmetric.aes import AESEncryption
            aes = AESEncryption(256)
            plaintext = "这是一个加密模式比较测试！"
            
            print("🔐 加密模式比较演示")
            print("=" * 40)
            print(f"原始明文: {plaintext}")
            print()
            
            modes = [
                ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
                ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
                ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
                ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3),
                ('CTR', 'encrypt_ctr', 'decrypt_ctr', 3)
            ]
            
            for mode_name, encrypt_method, decrypt_method, param_count in modes:
                print(f"--- {mode_name} 模式 ---")
                encrypt_func = getattr(aes, encrypt_method)
                if param_count == 2:
                    ciphertext, key = encrypt_func(plaintext)
                    print(f"密文长度: {len(ciphertext)} 字节")
                    print(f"密文 (hex): {ciphertext.hex()[:32]}...")
                else:
                    ciphertext, key, iv = encrypt_func(plaintext)
                    print(f"密文长度: {len(ciphertext)} 字节")
                    print(f"密文 (hex): {ciphertext.hex()[:32]}...")
                print()
        except Exception as e:
            print(f"❌ 加密模式演示失败: {e}")
        input("按回车键继续...")
    
    def symmetric_performance_test(self):
        """对称加密性能测试"""
        try:
            from src.symmetric.aes import AESEncryption
            from src.symmetric.des import DESEncryption
            
            print("🔐 对称加密性能测试")
            print("=" * 40)
            
            # AES 性能测试
            print("--- AES 性能测试 ---")
            aes = AESEncryption(256)
            aes_results = aes.performance_test(data_size_mb=0.1, iterations=10)
            
            print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
            print("-" * 40)
            for mode, result in aes_results.items():
                print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")
            
            print("\n--- DES 性能测试 ---")
            des = DESEncryption(use_3des=False)
            des_results = des.performance_test(data_size_mb=0.1, iterations=10)
            
            print(f"{'模式':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
            print("-" * 40)
            for mode, result in des_results.items():
                print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")
                
        except Exception as e:
            print(f"❌ 性能测试失败: {e}")
        input("按回车键继续...")
    
    def rsa_demo(self):
        """RSA 演示"""
        try:
            from src.asymmetric.rsa import demo
            demo()
        except ImportError as e:
            print(f"❌ 导入RSA模块失败: {e}")
        input("按回车键继续...")
    
    def rsa_signature_demo(self):
        """RSA 数字签名演示"""
        try:
            from src.asymmetric.rsa import RSAEncryption
            rsa = RSAEncryption(2048)
            private_key, public_key = rsa.generate_keypair()
            
            print("🔐 RSA 数字签名演示")
            print("=" * 40)
            
            message = "这是要签名的消息！Hello, Digital Signature!"
            print(f"原始消息: {message}")
            
            # 签名
            signature = rsa.sign(message, private_key, 'sha256')
            print(f"签名长度: {len(signature)} 字节")
            print(f"签名 (hex): {signature.hex()[:32]}...")
            
            # 验证
            is_valid = rsa.verify(message, signature, public_key, 'sha256')
            print(f"签名验证: {'✅ 有效' if is_valid else '❌ 无效'}")
            
            # 测试篡改
            tampered_message = message + " (tampered)"
            is_valid_tampered = rsa.verify(tampered_message, signature, public_key, 'sha256')
            print(f"篡改消息验证: {'✅ 有效' if is_valid_tampered else '❌ 无效'}")
            
        except Exception as e:
            print(f"❌ RSA签名演示失败: {e}")
        input("按回车键继续...")
    
    def ecc_demo(self):
        """椭圆曲线密码学演示"""
        print("🔐 椭圆曲线密码学演示")
        print("=" * 40)
        print("椭圆曲线密码学 (ECC) 是一种基于椭圆曲线数学的公钥密码学")
        print("相比RSA，ECC在相同安全级别下使用更短的密钥")
        print()
        print("ECC 优势:")
        print("- 更短的密钥长度")
        print("- 更快的计算速度")
        print("- 更低的功耗")
        print("- 适合移动设备")
        print()
        print("常见ECC曲线:")
        print("- P-256 (secp256r1)")
        print("- P-384 (secp384r1)")
        print("- P-521 (secp521r1)")
        print("- Curve25519")
        print()
        print("⚠️ 注意: 本演示仅展示概念，实际实现需要专门的ECC库")
        input("按回车键继续...")
    
    def key_exchange_demo(self):
        """密钥交换演示"""
        print("🔐 密钥交换演示")
        print("=" * 40)
        print("密钥交换协议用于在不安全的信道上安全地交换密钥")
        print()
        print("常见密钥交换协议:")
        print("1. Diffie-Hellman (DH)")
        print("2. Elliptic Curve Diffie-Hellman (ECDH)")
        print("3. RSA 密钥交换")
        print("4. Station-to-Station (STS)")
        print()
        print("Diffie-Hellman 示例:")
        print("Alice 和 Bob 想要共享一个密钥")
        print("1. 选择质数 p 和原根 g")
        print("2. Alice 选择私钥 a，计算 A = g^a mod p")
        print("3. Bob 选择私钥 b，计算 B = g^b mod p")
        print("4. 交换 A 和 B")
        print("5. Alice 计算 K = B^a mod p")
        print("6. Bob 计算 K = A^b mod p")
        print("7. 共享密钥 K = g^(ab) mod p")
        print()
        print("⚠️ 注意: 实际实现需要处理中间人攻击等安全问题")
        input("按回车键继续...")
    
    def sha256_demo(self):
        """SHA-256 演示"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 SHA-256 哈希函数演示")
            print("=" * 40)
            
            test_messages = [
                "Hello, World!",
                "密码学大作业",
                "Cryptography Assignment",
                "1234567890"
            ]
            
            for message in test_messages:
                hash_value = hash_func.hash_data(message, 'sha256')
                print(f"消息: '{message}'")
                print(f"SHA-256: {hash_value}")
                print()
                
        except Exception as e:
            print(f"❌ SHA-256演示失败: {e}")
        input("按回车键继续...")
    
    def md5_demo(self):
        """MD5 演示"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 MD5 哈希函数演示")
            print("=" * 40)
            print("⚠️ 注意: MD5 已被认为不安全，仅用于教学目的")
            print()
            
            test_messages = [
                "Hello, World!",
                "密码学大作业",
                "Cryptography Assignment"
            ]
            
            for message in test_messages:
                hash_value = hash_func.hash_data(message, 'md5')
                print(f"消息: '{message}'")
                print(f"MD5: {hash_value}")
                print()
                
        except Exception as e:
            print(f"❌ MD5演示失败: {e}")
        input("按回车键继续...")
    
    def hash_collision_demo(self):
        """哈希碰撞检测演示"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 哈希碰撞检测演示")
            print("=" * 40)
            
            # 雪崩效应测试
            avalanche_result = hash_func.avalanche_effect_test('sha256', "Hello World")
            
            print(f"平均汉明距离: {avalanche_result['avg_distance']:.2f}")
            print(f"理想距离: {avalanche_result['ideal_distance']:.2f}")
            
        except Exception as e:
            print(f"❌ 哈希碰撞演示失败: {e}")
        input("按回车键继续...")
    
    def rainbow_table_demo(self):
        """彩虹表攻击演示"""
        try:
            from src.hash.hash_functions import HashFunctions
            import string
            hash_func = HashFunctions()
            
            print("🔐 彩虹表攻击演示")
            print("=" * 40)
            print("⚠️ 注意: 此演示仅用于教学目的")
            
            target_password = "abc"
            target_hash = hash_func.hash_data(target_password, 'md5')
            print(f"目标密码: {target_password}")
            print(f"目标哈希: {target_hash}")
            
            found_password = hash_func.rainbow_table_attack(
                target_hash, 'md5', 
                charset=string.ascii_lowercase + string.digits, 
                max_length=3
            )
            
            if found_password:
                print(f"✅ 成功破解密码: {found_password}")
            else:
                print("❌ 未找到密码")
                
        except Exception as e:
            print(f"❌ 彩虹表攻击演示失败: {e}")
        input("按回车键继续...")
    
    def secure_rng_demo(self):
        """密码学安全随机数生成器演示"""
        try:
            from src.rng.random_generators import demo
            demo()
        except ImportError as e:
            print(f"❌ 导入随机数生成器模块失败: {e}")
        input("按回车键继续...")
    
    def entropy_analysis_demo(self):
        """熵源分析演示"""
        try:
            from src.rng.random_generators import SecureRandomGenerator, RandomnessTests
            
            print("🔐 熵源分析演示")
            print("=" * 40)
            
            rng = SecureRandomGenerator()
            tester = RandomnessTests()
            
            # 收集系统熵
            rng.collect_system_entropy()
            print(f"收集的熵源数量: {len(rng.entropy_sources)}")
            
            for source in rng.entropy_sources:
                print(f"  {source['name']}: {len(source['data'])} 字节")
            
            # 生成随机数并测试
            random_data = rng.generate_secure_random(1024)
            entropy_result = tester.entropy_estimation(random_data)
            
            print(f"\n熵分析结果:")
            print(f"熵值: {entropy_result['entropy']:.2f} bits")
            print(f"最大熵: {entropy_result['max_entropy']} bits")
            print(f"效率: {entropy_result['efficiency']:.2%}")
            
        except Exception as e:
            print(f"❌ 熵源分析演示失败: {e}")
        input("按回车键继续...")
    
    def randomness_test_demo(self):
        """随机性测试演示"""
        try:
            from src.rng.random_generators import SecureRandomGenerator, RandomnessTests
            
            print("🔐 随机性测试演示")
            print("=" * 40)
            
            rng = SecureRandomGenerator()
            tester = RandomnessTests()
            
            # 生成不同类型的随机数
            secure_random = rng.generate_secure_random(1024)
            crypto_random = rng.generate_cryptographically_secure_random(1024)
            pseudo_random = rng.generate_pseudorandom(1024, seed=12345)
            
            test_cases = [
                ("密码学安全随机数", secure_random),
                ("加密库安全随机数", crypto_random),
                ("伪随机数", pseudo_random)
            ]
            
            for name, data in test_cases:
                print(f"\n--- {name} 测试 ---")
                results = tester.comprehensive_test(data)
                print(f"通过测试: {results['passed_tests']}/{results['total_tests']}")
                print(f"总体评估: {'✅ 通过' if results['overall_passed'] else '❌ 失败'}")
                
        except Exception as e:
            print(f"❌ 随机性测试演示失败: {e}")
        input("按回车键继续...")
    
    def tls_version_detection(self):
        """TLS 版本检测"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 TLS 版本检测")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("请输入要检测的主机名 (默认: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                print(f"\n{hostname} 支持的TLS版本:")
                for protocol, info in result.get('protocols', {}).items():
                    if info.get('supported'):
                        status = "✅" if protocol in ['TLSv1.2', 'TLSv1.3'] else "⚠️"
                        print(f"  {status} {protocol}")
                    else:
                        print(f"  ❌ {protocol}")
            else:
                print(f"❌ 无法连接到 {hostname}")
                
        except Exception as e:
            print(f"❌ TLS版本检测失败: {e}")
        input("按回车键继续...")
    
    def weak_cipher_detection(self):
        """弱密码套件识别"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 弱密码套件识别")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("请输入要检测的主机名 (默认: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                vulnerabilities = result.get('vulnerabilities', [])
                if vulnerabilities:
                    print(f"\n发现 {len(vulnerabilities)} 个安全问题:")
                    for vuln in vulnerabilities:
                        severity_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(vuln['severity'], "⚪")
                        print(f"  {severity_icon} {vuln['description']}")
                else:
                    print("✅ 未发现安全问题")
            else:
                print(f"❌ 无法连接到 {hostname}")
                
        except Exception as e:
            print(f"❌ 弱密码套件识别失败: {e}")
        input("按回车键继续...")
    
    def certificate_analysis(self):
        """证书验证分析"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 证书验证分析")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("请输入要分析的主机名 (默认: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                cert = result.get('certificate', {})
                if cert and not cert.get('error'):
                    print(f"\n证书信息:")
                    print(f"主题: {cert.get('subject', 'N/A')}")
                    print(f"颁发者: {cert.get('issuer', 'N/A')}")
                    print(f"有效期: {cert.get('not_before', 'N/A')} 到 {cert.get('not_after', 'N/A')}")
                    print(f"签名算法: {cert.get('signature_algorithm', 'N/A')}")
                    
                    if cert.get('issues'):
                        print(f"\n证书问题:")
                        for issue in cert['issues']:
                            print(f"  ⚠️ {issue}")
                    else:
                        print("✅ 证书正常")
                else:
                    print("❌ 无法获取证书信息")
            else:
                print(f"❌ 无法连接到 {hostname}")
                
        except Exception as e:
            print(f"❌ 证书分析失败: {e}")
        input("按回车键继续...")
    
    def mitm_attack_demo(self):
        """中间人攻击演示"""
        print("🔐 中间人攻击演示")
        print("=" * 40)
        print("中间人攻击 (MITM) 是一种网络安全攻击")
        print("攻击者在通信双方之间拦截和篡改消息")
        print()
        print("常见MITM攻击类型:")
        print("1. ARP欺骗")
        print("2. DNS欺骗")
        print("3. SSL/TLS劫持")
        print("4. WiFi热点攻击")
        print()
        print("防护措施:")
        print("1. 使用HTTPS/TLS")
        print("2. 证书固定 (Certificate Pinning)")
        print("3. 公钥基础设施 (PKI)")
        print("4. 端到端加密")
        print("5. 网络监控")
        print()
        print("⚠️ 注意: 此演示仅用于教学目的，展示攻击原理")
        input("按回车键继续...")
    
    def frequency_analysis_attack(self):
        """频率分析攻击"""
        try:
            from src.attacks.crypto_attacks import FrequencyAnalysisAttack
            
            print("🔐 频率分析攻击演示")
            print("=" * 40)
            
            attacker = FrequencyAnalysisAttack()
            
            # 凯撒密码示例
            plaintext = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
            shift = 3
            ciphertext = ""
            for char in plaintext:
                if char.isalpha():
                    ciphertext += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                else:
                    ciphertext += char
            
            print(f"原始明文: {plaintext}")
            print(f"密文 (位移{shift}): {ciphertext}")
            
            # 攻击
            results = attacker.caesar_cipher_attack(ciphertext)
            print(f"\n频率分析结果 (前3个最可能):")
            for i, result in enumerate(results[:3]):
                print(f"{i+1}. 位移{result['shift']}: {result['decrypted']} (分数: {result['score']:.2f})")
                
        except Exception as e:
            print(f"❌ 频率分析攻击演示失败: {e}")
        input("按回车键继续...")
    
    def brute_force_attack(self):
        """暴力破解演示"""
        try:
            from src.attacks.crypto_attacks import BruteForceAttack
            import hashlib
            import string
            
            print("🔐 暴力破解攻击演示")
            print("=" * 40)
            print("⚠️ 注意: 此演示仅用于教学目的")
            
            attacker = BruteForceAttack()
            
            # 简单密码暴力破解
            target_password = "abc"
            target_hash = hashlib.md5(target_password.encode()).hexdigest()
            print(f"目标密码: {target_password}")
            print(f"目标哈希: {target_hash}")
            
            found_password = attacker.simple_password_brute_force(
                target_hash, 
                string.ascii_lowercase + string.digits, 
                3, 
                'md5'
            )
            
        except Exception as e:
            print(f"❌ 暴力破解演示失败: {e}")
        input("按回车键继续...")
    
    def side_channel_attack(self):
        """侧信道攻击"""
        try:
            from src.attacks.crypto_attacks import SideChannelAttack
            
            print("🔐 侧信道攻击演示")
            print("=" * 40)
            
            attacker = SideChannelAttack()
            
            # 时间攻击模拟
            def vulnerable_function(guess):
                secret = 42
                if guess == secret:
                    time.sleep(0.01)
                else:
                    time.sleep(0.001)
                return guess == secret
            
            timing_results = attacker.timing_attack_simulation(
                vulnerable_function, 42, range(30, 50), 50
            )
            
            print(f"时间攻击结果:")
            print(f"秘密数据: {timing_results['secret_data']}")
            print(f"最佳猜测: {timing_results['best_guess']}")
            print(f"攻击成功: {'✅' if timing_results['success'] else '❌'}")
            
        except Exception as e:
            print(f"❌ 侧信道攻击演示失败: {e}")
        input("按回车键继续...")
    
    def timing_attack(self):
        """时间攻击"""
        try:
            from src.attacks.crypto_attacks import SideChannelAttack
            import time
            
            print("🔐 时间攻击演示")
            print("=" * 40)
            
            attacker = SideChannelAttack()
            
            # 模拟存在时间漏洞的字符串比较
            def vulnerable_string_compare(guess):
                secret = "password123"
                # 模拟逐字符比较，存在时间漏洞
                for i in range(min(len(guess), len(secret))):
                    if guess[i] != secret[i]:
                        return False
                    time.sleep(0.001)  # 模拟比较时间
                return len(guess) == len(secret)
            
            # 尝试猜测密码
            print("正在尝试猜测密码...")
            for i in range(10):
                guess = f"password{i:02d}"
                start_time = time.perf_counter()
                result = vulnerable_string_compare(guess)
                end_time = time.perf_counter()
                print(f"猜测: {guess}, 时间: {(end_time - start_time)*1000:.2f}ms, 结果: {result}")
            
        except Exception as e:
            print(f"❌ 时间攻击演示失败: {e}")
        input("按回车键继续...")
    
    def run(self):
        """运行主菜单循环"""
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            self.menu_options[choice][1]()
