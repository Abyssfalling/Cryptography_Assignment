#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
哈希函数实现
支持 SHA-256, MD5, SHA-1, SHA-384, SHA-512
"""

import hashlib
import time
import os
import random
import string
from collections import Counter

class HashFunctions:
    """哈希函数类"""
    
    def __init__(self):
        """初始化哈希函数类"""
        self.supported_algorithms = {
            'md5': hashlib.md5,
            'sha1': hashlib.sha1,
            'sha256': hashlib.sha256,
            'sha384': hashlib.sha384,
            'sha512': hashlib.sha512
        }
    
    def hash_data(self, data, algorithm='sha256'):
        """
        计算数据的哈希值
        
        Args:
            data: 要哈希的数据 (字符串或字节)
            algorithm: 哈希算法名称
        
        Returns:
            str: 十六进制哈希值
        """
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        hash_func = self.supported_algorithms[algorithm]()
        hash_func.update(data)
        return hash_func.hexdigest()
    
    def hash_file(self, file_path, algorithm='sha256', chunk_size=8192):
        """
        计算文件的哈希值
        
        Args:
            file_path: 文件路径
            algorithm: 哈希算法名称
            chunk_size: 读取块大小
        
        Returns:
            str: 十六进制哈希值
        """
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        hash_func = self.supported_algorithms[algorithm]()
        
        try:
            with open(file_path, 'rb') as f:
                while chunk := f.read(chunk_size):
                    hash_func.update(chunk)
            return hash_func.hexdigest()
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {file_path}")
    
    def find_collision(self, algorithm='md5', max_attempts=1000000):
        """
        寻找哈希碰撞 (仅用于教学目的)
        
        Args:
            algorithm: 哈希算法名称
            max_attempts: 最大尝试次数
        
        Returns:
            tuple: (消息1, 消息2, 哈希值) 或 None
        """
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        print(f"正在寻找 {algorithm.upper()} 碰撞...")
        print(f"最大尝试次数: {max_attempts:,}")
        
        hash_dict = {}
        
        for i in range(max_attempts):
            # 生成随机字符串
            message = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
            hash_value = self.hash_data(message, algorithm)
            
            if hash_value in hash_dict:
                print(f"✅ 找到碰撞！尝试次数: {i+1}")
                return hash_dict[hash_value], message, hash_value
            
            hash_dict[hash_value] = message
            
            if (i + 1) % 100000 == 0:
                print(f"已尝试 {i+1:,} 次...")
        
        print(f"❌ 在 {max_attempts:,} 次尝试中未找到碰撞")
        return None
    
    def birthday_attack(self, algorithm='md5', hash_length=None):
        """
        生日攻击演示
        
        Args:
            algorithm: 哈希算法名称
            hash_length: 哈希长度 (位)，如果为None则自动检测
        
        Returns:
            dict: 攻击结果
        """
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        # 计算理论碰撞概率
        if hash_length is None:
            hash_length = len(self.hash_data("test", algorithm)) * 4  # 十六进制转位
        
        # 生日悖论公式: 50% 概率需要 sqrt(π/2 * 2^n) 次尝试
        theoretical_attempts = int((3.14159 / 2 * (2 ** hash_length)) ** 0.5)
        
        print(f"--- {algorithm.upper()} 生日攻击 ---")
        print(f"哈希长度: {hash_length} 位")
        print(f"理论碰撞尝试次数: {theoretical_attempts:,}")
        print()
        
        # 实际攻击
        start_time = time.time()
        result = self.find_collision(algorithm, theoretical_attempts)
        end_time = time.time()
        
        if result:
            message1, message2, hash_value = result
            actual_attempts = len(hash_dict) if 'hash_dict' in locals() else 0
            
            return {
                'success': True,
                'message1': message1,
                'message2': message2,
                'hash_value': hash_value,
                'theoretical_attempts': theoretical_attempts,
                'actual_attempts': actual_attempts,
                'time_taken': end_time - start_time
            }
        else:
            return {
                'success': False,
                'theoretical_attempts': theoretical_attempts,
                'time_taken': end_time - start_time
            }
    
    def rainbow_table_attack(self, target_hash, algorithm='md5', charset=None, max_length=6):
        """
        彩虹表攻击演示 (简化版)
        
        Args:
            target_hash: 目标哈希值
            algorithm: 哈希算法名称
            charset: 字符集
            max_length: 最大密码长度
        
        Returns:
            str: 找到的明文或None
        """
        if algorithm not in self.supported_algorithms:
            raise ValueError(f"不支持的哈希算法: {algorithm}")
        
        if charset is None:
            charset = string.ascii_lowercase + string.digits
        
        print(f"--- 彩虹表攻击 ({algorithm.upper()}) ---")
        print(f"目标哈希: {target_hash}")
        print(f"字符集: {charset}")
        print(f"最大长度: {max_length}")
        print()
        
        # 生成所有可能的密码组合
        total_combinations = sum(len(charset) ** i for i in range(1, max_length + 1))
        print(f"总组合数: {total_combinations:,}")
        
        start_time = time.time()
        count = 0
        
        for length in range(1, max_length + 1):
            for password in self._generate_passwords(charset, length):
                count += 1
                hash_value = self.hash_data(password, algorithm)
                
                if hash_value == target_hash:
                    end_time = time.time()
                    print(f"✅ 找到密码: {password}")
                    print(f"尝试次数: {count:,}")
                    print(f"用时: {end_time - start_time:.2f} 秒")
                    return password
                
                if count % 10000 == 0:
                    print(f"已尝试 {count:,} 个密码...")
        
        end_time = time.time()
        print(f"❌ 未找到密码")
        print(f"尝试次数: {count:,}")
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
    
    def avalanche_effect_test(self, algorithm='sha256', original_message="Hello World"):
        """
        雪崩效应测试
        
        Args:
            algorithm: 哈希算法名称
            original_message: 原始消息
        
        Returns:
            dict: 测试结果
        """
        print(f"--- {algorithm.upper()} 雪崩效应测试 ---")
        print(f"原始消息: {original_message}")
        
        original_hash = self.hash_data(original_message, algorithm)
        print(f"原始哈希: {original_hash}")
        print()
        
        results = []
        
        # 测试单比特变化
        for i in range(len(original_message)):
            # 翻转第i个字符
            modified_message = list(original_message)
            modified_message[i] = chr(ord(modified_message[i]) ^ 1)
            modified_message = ''.join(modified_message)
            
            modified_hash = self.hash_data(modified_message, algorithm)
            
            # 计算汉明距离
            hamming_distance = self._hamming_distance(original_hash, modified_hash)
            
            results.append({
                'position': i,
                'modified_message': modified_message,
                'modified_hash': modified_hash,
                'hamming_distance': hamming_distance
            })
            
            print(f"位置 {i:2d}: {modified_message} -> {modified_hash[:16]}... (距离: {hamming_distance})")
        
        # 统计结果
        distances = [r['hamming_distance'] for r in results]
        avg_distance = sum(distances) / len(distances)
        min_distance = min(distances)
        max_distance = max(distances)
        
        print()
        print(f"平均汉明距离: {avg_distance:.2f}")
        print(f"最小汉明距离: {min_distance}")
        print(f"最大汉明距离: {max_distance}")
        print(f"理想距离: {len(original_hash) * 4 / 2}")  # 十六进制字符数 * 4 位 / 2
        
        return {
            'results': results,
            'avg_distance': avg_distance,
            'min_distance': min_distance,
            'max_distance': max_distance,
            'ideal_distance': len(original_hash) * 4 / 2
        }
    
    def _hamming_distance(self, hash1, hash2):
        """计算两个哈希值的汉明距离"""
        if len(hash1) != len(hash2):
            return -1
        
        distance = 0
        for c1, c2 in zip(hash1, hash2):
            # 将十六进制字符转换为二进制并计算汉明距离
            bin1 = bin(int(c1, 16))[2:].zfill(4)
            bin2 = bin(int(c2, 16))[2:].zfill(4)
            
            for b1, b2 in zip(bin1, bin2):
                if b1 != b2:
                    distance += 1
        
        return distance
    
    def performance_test(self, data_size_mb=1, iterations=1000):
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
        
        for algorithm in self.supported_algorithms:
            print(f"测试 {algorithm.upper()}...")
            
            start_time = time.time()
            for _ in range(iterations):
                self.hash_data(test_data_str, algorithm)
            end_time = time.time()
            
            total_time = end_time - start_time
            avg_time = total_time / iterations
            throughput_mbps = (data_size_mb * iterations) / total_time
            
            results[algorithm] = {
                'total_time': total_time,
                'avg_time': avg_time,
                'throughput_mbps': throughput_mbps
            }
        
        return results

def demo():
    """哈希函数演示"""
    print("🔐 哈希函数演示")
    print("=" * 40)
    
    hash_func = HashFunctions()
    
    # 基本哈希测试
    print("--- 基本哈希测试 ---")
    test_messages = [
        "Hello, World!",
        "密码学大作业",
        "Cryptography Assignment",
        "1234567890",
        ""
    ]
    
    algorithms = ['md5', 'sha1', 'sha256', 'sha384', 'sha512']
    
    for message in test_messages:
        print(f"\n消息: '{message}'")
        for algorithm in algorithms:
            hash_value = hash_func.hash_data(message, algorithm)
            print(f"{algorithm.upper():<8}: {hash_value}")
    
    print("\n" + "=" * 40)
    
    # 雪崩效应测试
    print("\n--- 雪崩效应测试 ---")
    avalanche_result = hash_func.avalanche_effect_test('sha256', "Hello World")
    
    print("\n" + "=" * 40)
    
    # 性能测试
    print("\n--- 性能测试 ---")
    print("正在运行性能测试...")
    perf_results = hash_func.performance_test(data_size_mb=0.1, iterations=100)
    
    print(f"{'算法':<8} {'平均时间(秒)':<15} {'吞吐量(MB/s)':<15}")
    print("-" * 40)
    for algorithm, result in perf_results.items():
        print(f"{algorithm.upper():<8} {result['avg_time']:<15.6f} {result['throughput_mbps']:<15.2f}")
    
    print("\n" + "=" * 40)
    
    # 碰撞攻击演示 (仅用于教学)
    print("\n--- 碰撞攻击演示 (仅用于教学) ---")
    print("⚠️  注意: 以下演示仅用于教学目的，展示哈希函数的安全性")
    
    # MD5 碰撞攻击 (相对容易)
    collision_result = hash_func.birthday_attack('md5')
    if collision_result['success']:
        print(f"找到 MD5 碰撞:")
        print(f"消息1: {collision_result['message1']}")
        print(f"消息2: {collision_result['message2']}")
        print(f"相同哈希: {collision_result['hash_value']}")
    
    print("\n" + "=" * 40)
    
    # 彩虹表攻击演示
    print("\n--- 彩虹表攻击演示 ---")
    target_password = "abc123"
    target_hash = hash_func.hash_data(target_password, 'md5')
    print(f"目标密码: {target_password}")
    print(f"目标哈希: {target_hash}")
    
    found_password = hash_func.rainbow_table_attack(
        target_hash, 'md5', 
        charset=string.ascii_lowercase + string.digits, 
        max_length=6
    )
    
    if found_password:
        print(f"✅ 成功破解密码: {found_password}")
    else:
        print("❌ 未找到密码")

if __name__ == "__main__":
    demo()
