#!/usr/bin/env python3
"""
Optimized Birthday Attack Implementation
Improved success rate and efficiency with multiple strategies
"""

import random
import time
import hashlib
from typing import Tuple, List, Dict, Optional
from collections import defaultdict
import math
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from implementations.hash_functions import HashFunction, get_hash_function, get_reduced_hash

class OptimizedBirthdayAttack:
    """Optimized Birthday Attack Class"""
    
    def __init__(self, hash_func: HashFunction, max_attempts: int = 1000000):
        self.hash_func = hash_func
        self.max_attempts = max_attempts
        self.collision_count = 0
        self.attempts_made = 0
        self.start_time = None
        self.end_time = None
        
    def _generate_random_message(self, length: int = 16) -> bytes:
        """Generate random message"""
        return bytes([random.randint(0, 255) for _ in range(length)])
    
    def _generate_sequential_message(self, length: int = 16) -> bytes:
        """Generate sequential message"""
        return bytes([i % 256 for i in range(length)])
    
    def _generate_pattern_message(self, length: int = 16) -> bytes:
        """Generate pattern-based message"""
        pattern = [0xAA, 0x55, 0x33, 0xCC]
        return bytes([pattern[i % len(pattern)] for i in range(length)])
    
    def _generate_differential_message(self, length: int = 16) -> bytes:
        """Generate differential message"""
        base = random.randint(0, 255)
        return bytes([(base + i) % 256 for i in range(length)])
    
    def _truncate_hash(self, hash_bytes: bytes, bits: int) -> bytes:
        """Truncate hash value to specified bits"""
        return hash_bytes[:bits // 8]
    
    def find_collision_enhanced(self, bits: int = None) -> Tuple[bytes, bytes, bytes, int]:
        """
        Enhanced Birthday Attack
        Using multiple optimization strategies
        """
        if bits is None:
            bits = self.hash_func.output_bits
        
        hash_table = {}
        self.start_time = time.time()
        
        print(f"Starting enhanced birthday attack - Target: {bits}-bit hash")
        print(f"Expected attempts: ~{int(2**(bits/2))}")
        
        # Use multiple message generation strategies
        strategies = [
            self._generate_random_message,
            lambda: self._generate_sequential_message(),
            lambda: self._generate_pattern_message(),
            lambda: self._generate_differential_message()
        ]
        
        strategy_index = 0
        
        for attempt in range(self.max_attempts):
            if attempt % 5000 == 0 and attempt > 0:
                elapsed = time.time() - self.start_time
                print(f"Attempts: {attempt}, Time elapsed: {elapsed:.2f}s")
            
            # Rotate through different message generation strategies
            if attempt % 1000 == 0:
                strategy_index = (strategy_index + 1) % len(strategies)
            
            # Generate message
            message = strategies[strategy_index]()
            
            # Calculate hash value
            if bits == self.hash_func.output_bits:
                hash_value = self.hash_func.hash(message)
            else:
                full_hash = self.hash_func.hash(message)
                hash_value = self._truncate_hash(full_hash, bits)
            
            # Check for collision
            if hash_value in hash_table:
                self.end_time = time.time()
                self.attempts_made = attempt + 1
                self.collision_count += 1
                
                collision_message = hash_table[hash_value]
                return message, collision_message, hash_value, attempt + 1
            
            hash_table[hash_value] = message
        
        # No collision found
        self.end_time = time.time()
        self.attempts_made = self.max_attempts
        return None, None, None, self.max_attempts
    
    def find_collision_parallel(self, bits: int = None, num_threads: int = 4) -> Tuple[bytes, bytes, bytes, int]:
        """
        Parallel Birthday Attack
        Using multi-threading to improve efficiency
        """
        import threading
        import queue
        
        if bits is None:
            bits = self.hash_func.output_bits
        
        # Shared data structures
        hash_table = {}
        hash_table_lock = threading.Lock()
        result_queue = queue.Queue()
        
        self.start_time = time.time()
        print(f"Starting parallel birthday attack - Target: {bits}-bit hash, Threads: {num_threads}")
        
        # Shared data structures
        hash_table = {}
        hash_table_lock = threading.Lock()
        result_queue = queue.Queue()
        
        def worker_thread(thread_id: int, local_table: dict):
            """Worker thread function"""
            for attempt in range(thread_id, self.max_attempts, num_threads):
                # Check if result already found
                if not result_queue.empty():
                    return
                
                # Generate message
                message = self._generate_random_message()
                
                # Calculate hash
                if bits == self.hash_func.output_bits:
                    hash_value = self.hash_func.hash(message)
                else:
                    full_hash = self.hash_func.hash(message)
                    hash_value = self._truncate_hash(full_hash, bits)
                
                # Check local collision
                if hash_value in local_table:
                    result_queue.put((message, local_table[hash_value], hash_value, attempt + 1))
                    return
                
                # Check global collision
                with hash_table_lock:
                    if hash_value in hash_table:
                        result_queue.put((message, hash_table[hash_value], hash_value, attempt + 1))
                        return
                    hash_table[hash_value] = message
                
                local_table[hash_value] = message
        
        # Start worker threads
        threads = []
        for i in range(num_threads):
            local_table = {}
            thread = threading.Thread(target=worker_thread, args=(i, local_table))
            threads.append(thread)
            thread.start()
        
        # Wait for result or timeout
        timeout = 30  # 30 second timeout
        start_wait = time.time()
        
        while result_queue.empty() and (time.time() - start_wait) < timeout:
            time.sleep(0.1)
        
        # Stop all threads
        for thread in threads:
            thread.join(timeout=1)
        
        if not result_queue.empty():
            result = result_queue.get()
            self.end_time = time.time()
            self.attempts_made = result[3]
            self.collision_count += 1
            return result
        
        # No collision found
        self.end_time = time.time()
        self.attempts_made = self.max_attempts
        return None, None, None, self.max_attempts
    
    def find_collision_adaptive(self, bits: int = None) -> Tuple[bytes, bytes, bytes, int]:
        """
        Adaptive Birthday Attack
        Automatically adjust strategy based on bit size
        """
        if bits is None:
            bits = self.hash_func.output_bits
        
        self.start_time = time.time()
        print(f"Starting adaptive birthday attack - Target: {bits}-bit hash")
        
        # Choose strategy based on bit size
        if bits <= 8:
            return self.find_collision_enhanced(bits)
        elif bits <= 16:
            return self.find_collision_parallel(bits, 2)
        else:
            return self.find_collision_enhanced(bits)
    
    def run_attack_series(self, bits_list: List[int], max_attempts: int = 100000) -> List[Dict]:
        """Run a series of attack tests"""
        results = []
        
        for bits in bits_list:
            print(f"\n{'='*50}")
            print(f"Testing {self.hash_func.name}-{bits}-bit hash")
            print(f"{'='*50}")
            
            # Try different attack methods
            methods = [
                ("Enhanced Method", self.find_collision_enhanced),
                ("Parallel Method", lambda b: self.find_collision_parallel(b, 2)),
                ("Adaptive Method", self.find_collision_adaptive)
            ]
            
            for method_name, method_func in methods:
                print(f"\n{method_name}:")
                try:
                    start_time = time.time()
                    result = method_func(bits)
                    elapsed = time.time() - start_time
                    
                    if result and result[0] is not None:
                        success, attempts, collision, _ = result
                        if isinstance(attempts, (int, float)) and elapsed > 0:
                            efficiency = float(attempts) / elapsed
                        else:
                            efficiency = 0
                        
                        print(f"  ✓ Collision found! Attempts: {attempts}, Time: {elapsed:.3f}s, Efficiency: {efficiency:.0f} ops/s")
                        
                        results.append({
                            'bits': bits,
                            'method': method_name,
                            'success': True,
                            'attempts': attempts,
                            'time': elapsed,
                            'efficiency': efficiency
                        })
                        break  # Found collision, stop
                    else:
                        print(f"  ✗ No collision found")
                        results.append({
                            'bits': bits,
                            'method': method_name,
                            'success': False,
                            'attempts': 0,
                            'time': elapsed,
                            'efficiency': 0
                        })
                except Exception as e:
                    print(f"  ✗ Error: {e}")
                    results.append({
                        'bits': bits,
                        'method': method_name,
                        'success': False,
                        'attempts': 0,
                        'time': 0,
                        'efficiency': 0,
                        'error': str(e)
                    })
        
        return results

def test_optimized_birthday_attack():
    """Test optimized birthday attack"""
    print("Testing Optimized Birthday Attack")
    print("="*50)
    
    md5 = get_hash_function("MD5")
    attack = OptimizedBirthdayAttack(md5, 50000)
    
    # Test different bit sizes
    test_bits = [8, 12, 16]
    results = attack.run_attack_series(test_bits)
    
    # Analyze results
    print("\nResults Analysis:")
    print("-" * 50)
    for result in results:
        if result['success']:
            print(f"{result['bits']}-bit hash - {result['method']}: Success, {result['attempts']} attempts, {result['efficiency']:.0f} ops/s")
        else:
            print(f"{result['bits']}-bit hash - {result['method']}: Failed")

if __name__ == "__main__":
    test_optimized_birthday_attack()
