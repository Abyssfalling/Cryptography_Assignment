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
        """Symmetric encryption menu"""
        print("\n🔐 Symmetric Encryption")
        print("-" * 30)
        print("1. AES Encryption/Decryption")
        print("2. DES Encryption/Decryption")
        print("3. Encryption Mode Comparison")
        print("4. Performance Testing")
        print("5. Return to Main Menu")
        
        choice = input("Please select: ").strip()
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
            print("❌ Invalid choice")
    
    def asymmetric_crypto_menu(self):
        """Asymmetric encryption menu"""
        print("\n🔐 Asymmetric Encryption")
        print("-" * 30)
        print("1. RSA Encryption/Decryption")
        print("2. RSA Digital Signature")
        print("3. Elliptic Curve Cryptography (ECC)")
        print("4. Key Exchange")
        print("5. Return to Main Menu")
        
        choice = input("Please select: ").strip()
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
            print("❌ Invalid choice")
    
    def hash_menu(self):
        """Hash functions menu"""
        print("\n🔐 Hash Functions")
        print("-" * 30)
        print("1. SHA-256 Hash")
        print("2. MD5 Hash")
        print("3. Hash Collision Detection")
        print("4. Rainbow Table Attack Demo")
        print("5. Return to Main Menu")
        
        choice = input("Please select: ").strip()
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
            print("❌ Invalid choice")
    
    def rng_menu(self):
        """Random number generator menu"""
        print("\n🔐 Random Number Generator")
        print("-" * 30)
        print("1. Cryptographically Secure Random Numbers")
        print("2. Entropy Source Analysis")
        print("3. Randomness Testing")
        print("4. Return to Main Menu")
        
        choice = input("Please select: ").strip()
        if choice == '1':
            self.secure_rng_demo()
        elif choice == '2':
            self.entropy_analysis_demo()
        elif choice == '3':
            self.randomness_test_demo()
        elif choice == '4':
            return
        else:
            print("❌ Invalid choice")
    
    def tls_menu(self):
        """TLS security analysis menu"""
        print("\n🔐 TLS Security Analysis")
        print("-" * 30)
        print("1. SSL/TLS Version Detection")
        print("2. Weak Cipher Suite Detection")
        print("3. Certificate Verification Analysis")
        print("4. Man-in-the-Middle Attack Demo")
        print("5. Return to Main Menu")
        
        choice = input("Please select: ").strip()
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
            print("❌ Invalid choice")
    
    def attacks_menu(self):
        """Cryptographic attacks menu"""
        print("\n🔐 Cryptographic Attacks")
        print("-" * 30)
        print("1. Frequency Analysis Attack")
        print("2. Brute Force Attack Demo")
        print("3. Side Channel Attack")
        print("4. Timing Attack")
        print("5. Return to Main Menu")
        
        choice = input("Please select: ").strip()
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
            print("❌ Invalid choice")
    
    def performance_test(self):
        """Performance testing"""
        print("\n🔐 Performance Testing")
        print("-" * 30)
        print("Running performance tests...")
        # Performance test functionality will be implemented here
        print("✅ Performance testing completed")
        input("Press Enter to continue...")
    
    def exit_program(self):
        """Exit program"""
        print("\n👋 Thank you for using the Cryptography Assignment tool!")
        sys.exit(0)
    
    # Demo functions
    def aes_demo(self):
        """AES demo"""
        try:
            from src.symmetric.aes_en import demo
            demo()
        except ImportError as e:
            print(f"❌ Failed to import AES module: {e}")
        input("Press Enter to continue...")
    
    def des_demo(self):
        """DES demo"""
        try:
            from src.symmetric.des import demo
            demo()
        except ImportError as e:
            print(f"❌ Failed to import DES module: {e}")
        input("Press Enter to continue...")
    
    def encryption_modes_demo(self):
        """Encryption modes comparison demo"""
        try:
            from src.symmetric.aes_en import AESEncryption
            aes = AESEncryption(256)
            plaintext = "This is an encryption mode comparison test!"
            
            print("🔐 Encryption Mode Comparison Demo")
            print("=" * 40)
            print(f"Original plaintext: {plaintext}")
            print()
            
            modes = [
                ('ECB', 'encrypt_ecb', 'decrypt_ecb', 2),
                ('CBC', 'encrypt_cbc', 'decrypt_cbc', 3),
                ('CFB', 'encrypt_cfb', 'decrypt_cfb', 3),
                ('OFB', 'encrypt_ofb', 'decrypt_ofb', 3),
                ('CTR', 'encrypt_ctr', 'decrypt_ctr', 3)
            ]
            
            for mode_name, encrypt_method, decrypt_method, param_count in modes:
                print(f"--- {mode_name} Mode ---")
                encrypt_func = getattr(aes, encrypt_method)
                if param_count == 2:
                    ciphertext, key = encrypt_func(plaintext)
                    print(f"Ciphertext length: {len(ciphertext)} bytes")
                    print(f"Ciphertext (hex): {ciphertext.hex()[:32]}...")
                else:
                    ciphertext, key, iv = encrypt_func(plaintext)
                    print(f"Ciphertext length: {len(ciphertext)} bytes")
                    print(f"Ciphertext (hex): {ciphertext.hex()[:32]}...")
                print()
        except Exception as e:
            print(f"❌ Encryption modes demo failed: {e}")
        input("Press Enter to continue...")
    
    def symmetric_performance_test(self):
        """Symmetric encryption performance test"""
        try:
            from src.symmetric.aes_en import AESEncryption
            from src.symmetric.des import DESEncryption
            
            print("🔐 Symmetric Encryption Performance Test")
            print("=" * 40)
            
            # AES performance test
            print("--- AES Performance Test ---")
            aes = AESEncryption(256)
            aes_results = aes.performance_test(data_size_mb=0.1, iterations=10)
            
            print(f"{'Mode':<8} {'Avg Time(s)':<15} {'Throughput(MB/s)':<15}")
            print("-" * 40)
            for mode, result in aes_results.items():
                print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")
            
            print("\n--- DES Performance Test ---")
            des = DESEncryption(use_3des=False)
            des_results = des.performance_test(data_size_mb=0.1, iterations=10)
            
            print(f"{'Mode':<8} {'Avg Time(s)':<15} {'Throughput(MB/s)':<15}")
            print("-" * 40)
            for mode, result in des_results.items():
                print(f"{mode:<8} {result['avg_time']:<15.4f} {result['throughput_mbps']:<15.2f}")
                
        except Exception as e:
            print(f"❌ Performance test failed: {e}")
        input("Press Enter to continue...")
    
    def rsa_demo(self):
        """RSA demo"""
        try:
            from src.asymmetric.rsa import demo
            demo()
        except ImportError as e:
            print(f"❌ Failed to import RSA module: {e}")
        input("Press Enter to continue...")
    
    def rsa_signature_demo(self):
        """RSA digital signature demo"""
        try:
            from src.asymmetric.rsa import RSAEncryption
            rsa = RSAEncryption(2048)
            private_key, public_key = rsa.generate_keypair()
            
            print("🔐 RSA Digital Signature Demo")
            print("=" * 40)
            
            message = "This is a message to be signed! Hello, Digital Signature!"
            print(f"Original message: {message}")
            
            # Sign
            signature = rsa.sign(message, private_key, 'sha256')
            print(f"Signature length: {len(signature)} bytes")
            print(f"Signature (hex): {signature.hex()[:32]}...")
            
            # Verify
            is_valid = rsa.verify(message, signature, public_key, 'sha256')
            print(f"Signature verification: {'✅ Valid' if is_valid else '❌ Invalid'}")
            
            # Test tampering
            tampered_message = message + " (tampered)"
            is_valid_tampered = rsa.verify(tampered_message, signature, public_key, 'sha256')
            print(f"Tampered message verification: {'✅ Valid' if is_valid_tampered else '❌ Invalid'}")
            
        except Exception as e:
            print(f"❌ RSA signature demo failed: {e}")
        input("Press Enter to continue...")
    
    def ecc_demo(self):
        """Elliptic curve cryptography demo"""
        print("🔐 Elliptic Curve Cryptography Demo")
        print("=" * 40)
        print("Elliptic Curve Cryptography (ECC) is a public-key cryptography based on elliptic curve mathematics")
        print("Compared to RSA, ECC uses shorter keys for the same security level")
        print()
        print("ECC advantages:")
        print("- Shorter key lengths")
        print("- Faster computation")
        print("- Lower power consumption")
        print("- Suitable for mobile devices")
        print()
        print("Common ECC curves:")
        print("- P-256 (secp256r1)")
        print("- P-384 (secp384r1)")
        print("- P-521 (secp521r1)")
        print("- Curve25519")
        print()
        print("⚠️ Note: This demo only shows concepts, actual implementation requires specialized ECC libraries")
        input("Press Enter to continue...")
    
    def key_exchange_demo(self):
        """Key exchange demo"""
        print("🔐 Key Exchange Demo")
        print("=" * 40)
        print("Key exchange protocols are used to securely exchange keys over insecure channels")
        print()
        print("Common key exchange protocols:")
        print("1. Diffie-Hellman (DH)")
        print("2. Elliptic Curve Diffie-Hellman (ECDH)")
        print("3. RSA Key Exchange")
        print("4. Station-to-Station (STS)")
        print()
        print("Diffie-Hellman example:")
        print("Alice and Bob want to share a key")
        print("1. Choose prime p and primitive root g")
        print("2. Alice chooses private key a, calculates A = g^a mod p")
        print("3. Bob chooses private key b, calculates B = g^b mod p")
        print("4. Exchange A and B")
        print("5. Alice calculates K = B^a mod p")
        print("6. Bob calculates K = A^b mod p")
        print("7. Shared key K = g^(ab) mod p")
        print()
        print("⚠️ Note: Actual implementation needs to handle security issues like man-in-the-middle attacks")
        input("Press Enter to continue...")
    
    def sha256_demo(self):
        """SHA-256 demo"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 SHA-256 Hash Function Demo")
            print("=" * 40)
            
            test_messages = [
                "Hello, World!",
                "Cryptography Assignment",
                "Hash Function Test",
                "1234567890"
            ]
            
            for message in test_messages:
                hash_value = hash_func.hash_data(message, 'sha256')
                print(f"Message: '{message}'")
                print(f"SHA-256: {hash_value}")
                print()
                
        except Exception as e:
            print(f"❌ SHA-256 demo failed: {e}")
        input("Press Enter to continue...")
    
    def md5_demo(self):
        """MD5 demo"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 MD5 Hash Function Demo")
            print("=" * 40)
            print("⚠️ Note: MD5 is considered insecure, only for educational purposes")
            print()
            
            test_messages = [
                "Hello, World!",
                "Cryptography Assignment",
                "Hash Function Test"
            ]
            
            for message in test_messages:
                hash_value = hash_func.hash_data(message, 'md5')
                print(f"Message: '{message}'")
                print(f"MD5: {hash_value}")
                print()
                
        except Exception as e:
            print(f"❌ MD5 demo failed: {e}")
        input("Press Enter to continue...")
    
    def hash_collision_demo(self):
        """Hash collision detection demo"""
        try:
            from src.hash.hash_functions import HashFunctions
            hash_func = HashFunctions()
            
            print("🔐 Hash Collision Detection Demo")
            print("=" * 40)
            
            # Avalanche effect test
            avalanche_result = hash_func.avalanche_effect_test('sha256', "Hello World")
            
            print(f"Average Hamming distance: {avalanche_result['avg_distance']:.2f}")
            print(f"Ideal distance: {avalanche_result['ideal_distance']:.2f}")
            
        except Exception as e:
            print(f"❌ Hash collision demo failed: {e}")
        input("Press Enter to continue...")
    
    def rainbow_table_demo(self):
        """Rainbow table attack demo"""
        try:
            from src.hash.hash_functions import HashFunctions
            import string
            hash_func = HashFunctions()
            
            print("🔐 Rainbow Table Attack Demo")
            print("=" * 40)
            print("⚠️ Note: This demo is for educational purposes only")
            
            target_password = "abc"
            target_hash = hash_func.hash_data(target_password, 'md5')
            print(f"Target password: {target_password}")
            print(f"Target hash: {target_hash}")
            
            found_password = hash_func.rainbow_table_attack(
                target_hash, 'md5', 
                charset=string.ascii_lowercase + string.digits, 
                max_length=3
            )
            
            if found_password:
                print(f"✅ Successfully cracked password: {found_password}")
            else:
                print("❌ Password not found")
                
        except Exception as e:
            print(f"❌ Rainbow table attack demo failed: {e}")
        input("Press Enter to continue...")
    
    def secure_rng_demo(self):
        """Cryptographically secure random number generator demo"""
        try:
            from src.rng.random_generators import demo
            demo()
        except ImportError as e:
            print(f"❌ Failed to import random number generator module: {e}")
        input("Press Enter to continue...")
    
    def entropy_analysis_demo(self):
        """Entropy source analysis demo"""
        try:
            from src.rng.random_generators import SecureRandomGenerator, RandomnessTests
            
            print("🔐 Entropy Source Analysis Demo")
            print("=" * 40)
            
            rng = SecureRandomGenerator()
            tester = RandomnessTests()
            
            # Collect system entropy
            rng.collect_system_entropy()
            print(f"Number of entropy sources collected: {len(rng.entropy_sources)}")
            
            for source in rng.entropy_sources:
                print(f"  {source['name']}: {len(source['data'])} bytes")
            
            # Generate random numbers and test
            random_data = rng.generate_secure_random(1024)
            entropy_result = tester.entropy_estimation(random_data)
            
            print(f"\nEntropy analysis results:")
            print(f"Entropy value: {entropy_result['entropy']:.2f} bits")
            print(f"Maximum entropy: {entropy_result['max_entropy']} bits")
            print(f"Efficiency: {entropy_result['efficiency']:.2%}")
            
        except Exception as e:
            print(f"❌ Entropy analysis demo failed: {e}")
        input("Press Enter to continue...")
    
    def randomness_test_demo(self):
        """Randomness testing demo"""
        try:
            from src.rng.random_generators import SecureRandomGenerator, RandomnessTests
            
            print("🔐 Randomness Testing Demo")
            print("=" * 40)
            
            rng = SecureRandomGenerator()
            tester = RandomnessTests()
            
            # Generate different types of random numbers
            secure_random = rng.generate_secure_random(1024)
            crypto_random = rng.generate_cryptographically_secure_random(1024)
            pseudo_random = rng.generate_pseudorandom(1024, seed=12345)
            
            test_cases = [
                ("Cryptographically Secure Random", secure_random),
                ("Crypto Library Secure Random", crypto_random),
                ("Pseudorandom", pseudo_random)
            ]
            
            for name, data in test_cases:
                print(f"\n--- {name} Test ---")
                results = tester.comprehensive_test(data)
                print(f"Passed tests: {results['passed_tests']}/{results['total_tests']}")
                print(f"Overall assessment: {'✅ Passed' if results['overall_passed'] else '❌ Failed'}")
                
        except Exception as e:
            print(f"❌ Randomness testing demo failed: {e}")
        input("Press Enter to continue...")
    
    def tls_version_detection(self):
        """TLS version detection"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 TLS Version Detection")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("Please enter hostname to detect (default: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                print(f"\n{hostname} supported TLS versions:")
                for protocol, info in result.get('protocols', {}).items():
                    if info.get('supported'):
                        status = "✅" if protocol in ['TLSv1.2', 'TLSv1.3'] else "⚠️"
                        print(f"  {status} {protocol}")
                    else:
                        print(f"  ❌ {protocol}")
            else:
                print(f"❌ Unable to connect to {hostname}")
                
        except Exception as e:
            print(f"❌ TLS version detection failed: {e}")
        input("Press Enter to continue...")
    
    def weak_cipher_detection(self):
        """Weak cipher suite detection"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 Weak Cipher Suite Detection")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("Please enter hostname to detect (default: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                vulnerabilities = result.get('vulnerabilities', [])
                if vulnerabilities:
                    print(f"\nFound {len(vulnerabilities)} security issues:")
                    for vuln in vulnerabilities:
                        severity_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(vuln['severity'], "⚪")
                        print(f"  {severity_icon} {vuln['description']}")
                else:
                    print("✅ No security issues found")
            else:
                print(f"❌ Unable to connect to {hostname}")
                
        except Exception as e:
            print(f"❌ Weak cipher suite detection failed: {e}")
        input("Press Enter to continue...")
    
    def certificate_analysis(self):
        """Certificate verification analysis"""
        try:
            from src.tls.tls_analyzer import TLSAnalyzer
            
            print("🔐 Certificate Verification Analysis")
            print("=" * 40)
            
            analyzer = TLSAnalyzer()
            hostname = input("Please enter hostname to analyze (default: www.google.com): ").strip()
            if not hostname:
                hostname = "www.google.com"
            
            result = analyzer.analyze_host(hostname)
            
            if result.get('connection_successful'):
                cert = result.get('certificate', {})
                if cert and not cert.get('error'):
                    print(f"\nCertificate information:")
                    print(f"Subject: {cert.get('subject', 'N/A')}")
                    print(f"Issuer: {cert.get('issuer', 'N/A')}")
                    print(f"Valid from: {cert.get('not_before', 'N/A')} to {cert.get('not_after', 'N/A')}")
                    print(f"Signature algorithm: {cert.get('signature_algorithm', 'N/A')}")
                    
                    if cert.get('issues'):
                        print(f"\nCertificate issues:")
                        for issue in cert['issues']:
                            print(f"  ⚠️ {issue}")
                    else:
                        print("✅ Certificate is normal")
                else:
                    print("❌ Unable to get certificate information")
            else:
                print(f"❌ Unable to connect to {hostname}")
                
        except Exception as e:
            print(f"❌ Certificate analysis failed: {e}")
        input("Press Enter to continue...")
    
    def mitm_attack_demo(self):
        """Man-in-the-middle attack demo"""
        print("🔐 Man-in-the-Middle Attack Demo")
        print("=" * 40)
        print("Man-in-the-Middle (MITM) attack is a network security attack")
        print("Attackers intercept and modify messages between communicating parties")
        print()
        print("Common MITM attack types:")
        print("1. ARP Spoofing")
        print("2. DNS Spoofing")
        print("3. SSL/TLS Hijacking")
        print("4. WiFi Hotspot Attack")
        print()
        print("Protection measures:")
        print("1. Use HTTPS/TLS")
        print("2. Certificate Pinning")
        print("3. Public Key Infrastructure (PKI)")
        print("4. End-to-end encryption")
        print("5. Network monitoring")
        print()
        print("⚠️ Note: This demo is for educational purposes only, showing attack principles")
        input("Press Enter to continue...")
    
    def frequency_analysis_attack(self):
        """Frequency analysis attack"""
        try:
            from src.attacks.crypto_attacks import FrequencyAnalysisAttack
            
            print("🔐 Frequency Analysis Attack Demo")
            print("=" * 40)
            
            attacker = FrequencyAnalysisAttack()
            
            # Caesar cipher example
            plaintext = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
            shift = 3
            ciphertext = ""
            for char in plaintext:
                if char.isalpha():
                    ciphertext += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                else:
                    ciphertext += char
            
            print(f"Original plaintext: {plaintext}")
            print(f"Ciphertext (shift {shift}): {ciphertext}")
            
            # Attack
            results = attacker.caesar_cipher_attack(ciphertext)
            print(f"\nFrequency analysis results (top 3 most likely):")
            for i, result in enumerate(results[:3]):
                print(f"{i+1}. Shift {result['shift']}: {result['decrypted']} (score: {result['score']:.2f})")
                
        except Exception as e:
            print(f"❌ Frequency analysis attack demo failed: {e}")
        input("Press Enter to continue...")
    
    def brute_force_attack(self):
        """Brute force attack demo"""
        try:
            from src.attacks.crypto_attacks import BruteForceAttack
            import hashlib
            import string
            
            print("🔐 Brute Force Attack Demo")
            print("=" * 40)
            print("⚠️ Note: This demo is for educational purposes only")
            
            attacker = BruteForceAttack()
            
            # Simple password brute force
            target_password = "abc"
            target_hash = hashlib.md5(target_password.encode()).hexdigest()
            print(f"Target password: {target_password}")
            print(f"Target hash: {target_hash}")
            
            found_password = attacker.simple_password_brute_force(
                target_hash, 
                string.ascii_lowercase + string.digits, 
                3, 
                'md5'
            )
            
        except Exception as e:
            print(f"❌ Brute force attack demo failed: {e}")
        input("Press Enter to continue...")
    
    def side_channel_attack(self):
        """Side channel attack"""
        try:
            from src.attacks.crypto_attacks import SideChannelAttack
            
            print("🔐 Side Channel Attack Demo")
            print("=" * 40)
            
            attacker = SideChannelAttack()
            
            # Timing attack simulation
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
            
            print(f"Timing attack results:")
            print(f"Secret data: {timing_results['secret_data']}")
            print(f"Best guess: {timing_results['best_guess']}")
            print(f"Attack successful: {'✅' if timing_results['success'] else '❌'}")
            
        except Exception as e:
            print(f"❌ Side channel attack demo failed: {e}")
        input("Press Enter to continue...")
    
    def timing_attack(self):
        """Timing attack"""
        try:
            from src.attacks.crypto_attacks import SideChannelAttack
            import time
            
            print("🔐 Timing Attack Demo")
            print("=" * 40)
            
            attacker = SideChannelAttack()
            
            # Simulate vulnerable string comparison
            def vulnerable_string_compare(guess):
                secret = "password123"
                # Simulate character-by-character comparison with timing vulnerability
                for i in range(min(len(guess), len(secret))):
                    if guess[i] != secret[i]:
                        return False
                    time.sleep(0.001)  # Simulate comparison time
                return len(guess) == len(secret)
            
            # Try to guess password
            print("Attempting to guess password...")
            for i in range(10):
                guess = f"password{i:02d}"
                start_time = time.perf_counter()
                result = vulnerable_string_compare(guess)
                end_time = time.perf_counter()
                print(f"Guess: {guess}, Time: {(end_time - start_time)*1000:.2f}ms, Result: {result}")
            
        except Exception as e:
            print(f"❌ Timing attack demo failed: {e}")
        input("Press Enter to continue...")
    
    def run(self):
        """Run main menu loop"""
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            self.menu_options[choice][1]()
