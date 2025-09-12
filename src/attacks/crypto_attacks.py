#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
密码学攻击演示
包括频率分析、暴力破解、侧信道攻击等
"""

import time
import string
import random
import math
from collections import Counter, defaultdict
import statistics

class FrequencyAnalysisAttack:
    """频率分析攻击"""
    
    def __init__(self):
        """初始化频率分析攻击器"""
        # 英文字母频率表 (基于大量文本统计)
        self.english_frequencies = {
            'E': 12.02, 'T': 9.10, 'A': 8.12, 'O': 7.68, 'I': 6.97,
            'N': 6.95, 'S': 6.28, 'H': 6.09, 'R': 5.99, 'D': 4.25,
            'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36,
            'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.29,
            'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10,
            'Z': 0.07
        }
        
        # 中文汉字频率表 (简化版)
        self.chinese_frequencies = {
            '的': 3.5, '一': 1.8, '是': 1.6, '在': 1.4, '不': 1.3,
            '了': 1.2, '有': 1.1, '和': 1.0, '人': 0.9, '这': 0.8,
            '中': 0.7, '大': 0.6, '为': 0.5, '上': 0.4, '个': 0.3
        }
    
    def caesar_cipher_attack(self, ciphertext):
        """
        凯撒密码攻击
        
        Args:
            ciphertext: 密文
        
        Returns:
            list: 可能的解密结果 (按可能性排序)
        """
        print("正在对凯撒密码进行频率分析攻击...")
        
        results = []
        ciphertext_upper = ciphertext.upper()
        
        # 计算密文字母频率
        letter_counts = Counter(c for c in ciphertext_upper if c.isalpha())
        total_letters = sum(letter_counts.values())
        
        if total_letters == 0:
            return results
        
        cipher_frequencies = {letter: count / total_letters * 100 
                             for letter, count in letter_counts.items()}
        
        # 尝试所有可能的位移
        for shift in range(26):
            score = 0
            decrypted = ""
            
            for char in ciphertext_upper:
                if char.isalpha():
                    # 解密字符
                    decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                    decrypted += decrypted_char
                    
                    # 计算频率匹配分数
                    if decrypted_char in self.english_frequencies:
                        score += self.english_frequencies[decrypted_char]
                else:
                    decrypted += char
            
            results.append({
                'shift': shift,
                'decrypted': decrypted,
                'score': score
            })
        
        # 按分数排序
        results.sort(key=lambda x: x['score'], reverse=True)
        return results
    
    def substitution_cipher_attack(self, ciphertext, max_attempts=1000):
        """
        替换密码攻击 (简化版)
        
        Args:
            ciphertext: 密文
            max_attempts: 最大尝试次数
        
        Returns:
            list: 可能的解密结果
        """
        print("正在对替换密码进行频率分析攻击...")
        
        ciphertext_upper = ciphertext.upper()
        
        # 计算密文字母频率
        letter_counts = Counter(c for c in ciphertext_upper if c.isalpha())
        total_letters = sum(letter_counts.values())
        
        if total_letters == 0:
            return []
        
        cipher_frequencies = {letter: count / total_letters * 100 
                             for letter, count in letter_counts.items()}
        
        # 按频率排序密文字母
        cipher_letters = sorted(cipher_frequencies.keys(), 
                               key=lambda x: cipher_frequencies[x], reverse=True)
        
        # 按频率排序英文字母
        english_letters = sorted(self.english_frequencies.keys(), 
                                key=lambda x: self.english_frequencies[x], reverse=True)
        
        # 创建初始映射
        substitution_map = {}
        for i, cipher_letter in enumerate(cipher_letters):
            if i < len(english_letters):
                substitution_map[cipher_letter] = english_letters[i]
        
        # 解密
        decrypted = ""
        for char in ciphertext_upper:
            if char.isalpha() and char in substitution_map:
                decrypted += substitution_map[char]
            else:
                decrypted += char
        
        return [{
            'decrypted': decrypted,
            'substitution_map': substitution_map,
            'method': 'frequency_analysis'
        }]

class BruteForceAttack:
    """暴力破解攻击"""
    
    def __init__(self):
        """初始化暴力破解攻击器"""
        pass
    
    def caesar_brute_force(self, ciphertext, max_shift=25):
        """
        凯撒密码暴力破解
        
        Args:
            ciphertext: 密文
            max_shift: 最大位移值
        
        Returns:
            list: 所有可能的解密结果
        """
        print(f"正在对凯撒密码进行暴力破解 (位移 0-{max_shift})...")
        
        results = []
        ciphertext_upper = ciphertext.upper()
        
        for shift in range(max_shift + 1):
            decrypted = ""
            for char in ciphertext_upper:
                if char.isalpha():
                    decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                    decrypted += decrypted_char
                else:
                    decrypted += char
            
            results.append({
                'shift': shift,
                'decrypted': decrypted
            })
        
        return results
    
    def simple_password_brute_force(self, target_hash, charset, max_length, hash_algorithm='md5'):
        """
        简单密码暴力破解
        
        Args:
            target_hash: 目标哈希值
            charset: 字符集
            max_length: 最大密码长度
            hash_algorithm: 哈希算法
        
        Returns:
            str: 找到的密码或None
        """
        print(f"正在对密码进行暴力破解...")
        print(f"目标哈希: {target_hash}")
        print(f"字符集: {charset}")
        print(f"最大长度: {max_length}")
        
        import hashlib
        
        start_time = time.time()
        attempts = 0
        
        for length in range(1, max_length + 1):
            for password in self._generate_passwords(charset, length):
                attempts += 1
                
                # 计算哈希
                if hash_algorithm == 'md5':
                    hash_value = hashlib.md5(password.encode()).hexdigest()
                elif hash_algorithm == 'sha1':
                    hash_value = hashlib.sha1(password.encode()).hexdigest()
                elif hash_algorithm == 'sha256':
                    hash_value = hashlib.sha256(password.encode()).hexdigest()
                else:
                    raise ValueError(f"不支持的哈希算法: {hash_algorithm}")
                
                if hash_value == target_hash:
                    end_time = time.time()
                    print(f"✅ 找到密码: {password}")
                    print(f"尝试次数: {attempts:,}")
                    print(f"用时: {end_time - start_time:.2f} 秒")
                    return password
                
                if attempts % 10000 == 0:
                    print(f"已尝试 {attempts:,} 个密码...")
        
        end_time = time.time()
        print(f"❌ 未找到密码")
        print(f"尝试次数: {attempts:,}")
        print(f"用时: {end_time - start_time:.2f} 秒")
        return None
    
    def _generate_passwords(self, charset, length):
        """生成指定长度的密码组合"""
        if length == 1:
            for char in charset:
                yield char
        else:
            for char in charset:
                for password in self._generate_passwords(charset, length - 1):
                    yield char + password

class SideChannelAttack:
    """侧信道攻击"""
    
    def __init__(self):
        """初始化侧信道攻击器"""
        pass
    
    def timing_attack_simulation(self, target_function, secret_data, guess_range, iterations=100):
        """
        时间攻击模拟
        
        Args:
            target_function: 目标函数 (接受一个参数)
            secret_data: 秘密数据
            guess_range: 猜测范围
            iterations: 每个猜测的迭代次数
        
        Returns:
            dict: 攻击结果
        """
        print("正在模拟时间攻击...")
        
        timing_results = {}
        
        for guess in guess_range:
            times = []
            
            for _ in range(iterations):
                start_time = time.perf_counter()
                target_function(guess)
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            avg_time = statistics.mean(times)
            timing_results[guess] = avg_time
        
        # 找到最可能的猜测 (执行时间最接近秘密数据的)
        secret_time = statistics.mean([time.perf_counter() - time.perf_counter() 
                                     for _ in range(iterations) if target_function(secret_data)])
        
        best_guess = min(timing_results.keys(), 
                        key=lambda x: abs(timing_results[x] - secret_time))
        
        return {
            'timing_results': timing_results,
            'secret_data': secret_data,
            'best_guess': best_guess,
            'success': best_guess == secret_data
        }
    
    def power_analysis_simulation(self, operations, secret_key):
        """
        功耗分析模拟
        
        Args:
            operations: 操作列表
            secret_key: 秘密密钥
        
        Returns:
            dict: 分析结果
        """
        print("正在模拟功耗分析攻击...")
        
        # 模拟不同操作的功耗
        power_consumption = {}
        
        for operation in operations:
            # 模拟功耗 (基于操作复杂度和密钥位)
            base_power = len(operation) * 10
            
            # 密钥位影响功耗
            key_bits = bin(secret_key).count('1')
            power_variation = key_bits * 2
            
            # 添加随机噪声
            noise = random.uniform(-5, 5)
            
            power_consumption[operation] = base_power + power_variation + noise
        
        # 分析功耗模式
        avg_power = statistics.mean(power_consumption.values())
        power_variance = statistics.variance(power_consumption.values())
        
        # 尝试从功耗推断密钥
        high_power_ops = [op for op, power in power_consumption.items() 
                         if power > avg_power + power_variance]
        
        return {
            'power_consumption': power_consumption,
            'average_power': avg_power,
            'power_variance': power_variance,
            'high_power_operations': high_power_ops,
            'secret_key': secret_key
        }

class CryptanalyticAttacks:
    """密码分析攻击"""
    
    def __init__(self):
        """初始化密码分析攻击器"""
        pass
    
    def differential_cryptanalysis_simulation(self, plaintext_pairs, ciphertext_pairs):
        """
        差分密码分析模拟
        
        Args:
            plaintext_pairs: 明文对列表
            ciphertext_pairs: 密文对列表
        
        Returns:
            dict: 分析结果
        """
        print("正在模拟差分密码分析...")
        
        # 计算差分
        plaintext_diffs = []
        ciphertext_diffs = []
        
        for i in range(len(plaintext_pairs)):
            p1, p2 = plaintext_pairs[i]
            c1, c2 = ciphertext_pairs[i]
            
            # 计算异或差分
            plaintext_diff = p1 ^ p2
            ciphertext_diff = c1 ^ c2
            
            plaintext_diffs.append(plaintext_diff)
            ciphertext_diffs.append(ciphertext_diff)
        
        # 分析差分模式
        diff_frequency = Counter(plaintext_diffs)
        most_common_diff = diff_frequency.most_common(1)[0][0]
        
        # 计算差分概率
        total_pairs = len(plaintext_pairs)
        diff_probability = diff_frequency[most_common_diff] / total_pairs
        
        return {
            'plaintext_diffs': plaintext_diffs,
            'ciphertext_diffs': ciphertext_diffs,
            'most_common_diff': most_common_diff,
            'diff_probability': diff_probability,
            'total_pairs': total_pairs
        }
    
    def linear_cryptanalysis_simulation(self, plaintexts, ciphertexts):
        """
        线性密码分析模拟
        
        Args:
            plaintexts: 明文列表
            ciphertexts: 密文列表
        
        Returns:
            dict: 分析结果
        """
        print("正在模拟线性密码分析...")
        
        # 寻找线性近似
        best_approximation = None
        best_bias = 0
        
        # 尝试不同的线性组合
        for i in range(min(8, len(plaintexts[0]) if plaintexts else 0)):
            for j in range(min(8, len(ciphertexts[0]) if ciphertexts else 0)):
                # 计算线性近似
                matches = 0
                total = len(plaintexts)
                
                for k in range(total):
                    p = plaintexts[k]
                    c = ciphertexts[k]
                    
                    # 检查线性关系
                    if (p >> i) & 1 == (c >> j) & 1:
                        matches += 1
                
                bias = abs(matches / total - 0.5)
                
                if bias > best_bias:
                    best_bias = bias
                    best_approximation = (i, j)
        
        return {
            'best_approximation': best_approximation,
            'best_bias': best_bias,
            'total_samples': len(plaintexts)
        }

def demo():
    """密码学攻击演示"""
    print("🔐 密码学攻击演示")
    print("=" * 40)
    
    # 频率分析攻击演示
    print("\n--- 频率分析攻击 ---")
    freq_attacker = FrequencyAnalysisAttack()
    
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
    caesar_results = freq_attacker.caesar_cipher_attack(ciphertext)
    print(f"\n频率分析结果 (前3个最可能):")
    for i, result in enumerate(caesar_results[:3]):
        print(f"{i+1}. 位移{result['shift']}: {result['decrypted']} (分数: {result['score']:.2f})")
    
    # 暴力破解攻击演示
    print("\n--- 暴力破解攻击 ---")
    brute_attacker = BruteForceAttack()
    
    # 凯撒密码暴力破解
    caesar_brute_results = brute_attacker.caesar_brute_force(ciphertext)
    print(f"凯撒密码暴力破解结果 (前3个):")
    for i, result in enumerate(caesar_brute_results[:3]):
        print(f"{i+1}. 位移{result['shift']}: {result['decrypted']}")
    
    # 密码暴力破解
    target_password = "abc"
    import hashlib
    target_hash = hashlib.md5(target_password.encode()).hexdigest()
    print(f"\n目标密码: {target_password}")
    print(f"目标哈希: {target_hash}")
    
    found_password = brute_attacker.simple_password_brute_force(
        target_hash, 
        string.ascii_lowercase + string.digits, 
        3, 
        'md5'
    )
    
    # 侧信道攻击演示
    print("\n--- 侧信道攻击 ---")
    side_channel_attacker = SideChannelAttack()
    
    # 时间攻击模拟
    def vulnerable_function(guess):
        """模拟存在时间漏洞的函数"""
        secret = 42
        if guess == secret:
            time.sleep(0.01)  # 秘密匹配时延迟
        else:
            time.sleep(0.001)  # 普通延迟
        return guess == secret
    
    timing_results = side_channel_attacker.timing_attack_simulation(
        vulnerable_function, 42, range(30, 50), 50
    )
    
    print(f"时间攻击结果:")
    print(f"秘密数据: {timing_results['secret_data']}")
    print(f"最佳猜测: {timing_results['best_guess']}")
    print(f"攻击成功: {'✅' if timing_results['success'] else '❌'}")
    
    # 功耗分析模拟
    operations = ["ADD", "XOR", "SHIFT", "MULTIPLY"]
    secret_key = 0b10101010
    power_results = side_channel_attacker.power_analysis_simulation(operations, secret_key)
    
    print(f"\n功耗分析结果:")
    print(f"秘密密钥: {bin(secret_key)}")
    print(f"平均功耗: {power_results['average_power']:.2f}")
    print(f"高功耗操作: {power_results['high_power_operations']}")
    
    # 密码分析攻击演示
    print("\n--- 密码分析攻击 ---")
    crypto_attacker = CryptanalyticAttacks()
    
    # 差分密码分析
    plaintext_pairs = [(0x1234, 0x5678), (0x9ABC, 0xDEF0), (0x1111, 0x2222)]
    ciphertext_pairs = [(0xABCD, 0xEF01), (0x2345, 0x6789), (0x3333, 0x4444)]
    
    diff_results = crypto_attacker.differential_cryptanalysis_simulation(
        plaintext_pairs, ciphertext_pairs
    )
    
    print(f"差分密码分析结果:")
    print(f"最常见差分: 0x{diff_results['most_common_diff']:04X}")
    print(f"差分概率: {diff_results['diff_probability']:.2%}")
    
    # 线性密码分析
    plaintexts = [0x1234, 0x5678, 0x9ABC, 0xDEF0]
    ciphertexts = [0xABCD, 0xEF01, 0x2345, 0x6789]
    
    linear_results = crypto_attacker.linear_cryptanalysis_simulation(
        plaintexts, ciphertexts
    )
    
    print(f"\n线性密码分析结果:")
    print(f"最佳近似: {linear_results['best_approximation']}")
    print(f"最佳偏差: {linear_results['best_bias']:.4f}")

if __name__ == "__main__":
    demo()
