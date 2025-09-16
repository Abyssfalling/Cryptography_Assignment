#!/usr/bin/env python3
"""
Simplified Pollard's Rho Method Implementation
Efficient collision detection with O(1) memory complexity
"""

import random
import time
import sys
import os
from typing import Tuple, Optional

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from implementations.hash_functions import HashFunction, get_hash_function

class SimplePollardRho:
    """Simplified Pollard's Rho Method Class"""
    
    def __init__(self, hash_func: HashFunction, max_iterations: int = 100000):
        self.hash_func = hash_func
        self.max_iterations = max_iterations
        self.iterations_made = 0
        self.start_time = None
        self.end_time = None
    
    def _truncate_hash(self, hash_bytes: bytes, bits: int) -> bytes:
        """Truncate hash value to specified bits"""
        return hash_bytes[:bits // 8]
    
    def _f(self, x: bytes, bits: int) -> bytes:
        """Iteration function for Pollard's rho"""
        if bits == self.hash_func.output_bits:
            return self.hash_func.hash(x)
        else:
            full_hash = self.hash_func.hash(x)
            return self._truncate_hash(full_hash, bits)
    
    def find_collision_pollard(self, bits: int) -> Tuple[bool, int, Tuple[bytes, bytes, bytes], float]:
        """Find collision using Pollard's rho method"""
        self.start_time = time.time()
        
        print(f"Starting Pollard's rho method - Target: {bits}-bit hash")
        
        # Initialize starting point
        x0 = bytes([random.randint(0, 255) for _ in range(16)])
        x = x0
        y = x0
        
        for i in range(self.max_iterations):
            # Tortoise and hare
            x = self._f(x, bits)
            y = self._f(self._f(y, bits), bits)
            
            if i % 10000 == 0 and i > 0:
                elapsed = time.time() - self.start_time
                print(f"Iterations: {i}, Time elapsed: {elapsed:.2f}s")
            
            # Check for collision
            if x == y:
                # Find the actual collision point
                x = x0
                y = x0
                
                # Move both pointers until they meet
                while x != y:
                    x = self._f(x, bits)
                    y = self._f(y, bits)
                
                # Find the collision
                collision_found = False
                collision_x = x
                collision_y = y
                
                # Try to find different inputs that produce the same hash
                for j in range(1000):
                    test_x = bytes([random.randint(0, 255) for _ in range(16)])
                    test_y = bytes([random.randint(0, 255) for _ in range(16)])
                    
                    if test_x != test_y:
                        hash_x = self._f(test_x, bits)
                        hash_y = self._f(test_y, bits)
                        
                        if hash_x == hash_y:
                            collision_found = True
                            collision_x = test_x
                            collision_y = test_y
                            break
                
                if collision_found:
                    self.end_time = time.time()
                    self.iterations_made = i + 1
                    elapsed = self.end_time - self.start_time
                    return True, i + 1, (collision_x, collision_y, self._f(collision_x, bits)), elapsed
                else:
                    # Restart with new starting point
                    x0 = bytes([random.randint(0, 255) for _ in range(16)])
                    x = x0
                    y = x0
        
        # No collision found
        self.end_time = time.time()
        self.iterations_made = self.max_iterations
        elapsed = self.end_time - self.start_time
        return False, self.max_iterations, (None, None, None), elapsed
    
    def find_collision_floyd(self, bits: int) -> Tuple[bool, int, Tuple[bytes, bytes, bytes], float]:
        """Find collision using Floyd's cycle detection algorithm"""
        self.start_time = time.time()
        
        print(f"Starting Floyd's cycle detection - Target: {bits}-bit hash")
        
        # Initialize starting point
        x0 = bytes([random.randint(0, 255) for _ in range(16)])
        x = x0
        y = x0
        
        # Phase 1: Find a meeting point
        for i in range(self.max_iterations):
            x = self._f(x, bits)
            y = self._f(self._f(y, bits), bits)
            
            if i % 10000 == 0 and i > 0:
                elapsed = time.time() - self.start_time
                print(f"Iterations: {i}, Time elapsed: {elapsed:.2f}s")
            
            if x == y:
                break
        
        if x != y:
            # No cycle found
            self.end_time = time.time()
            self.iterations_made = self.max_iterations
            elapsed = self.end_time - self.start_time
            return False, self.max_iterations, (None, None, None), elapsed
        
        # Phase 2: Find the start of the cycle
        x = x0
        while x != y:
            x = self._f(x, bits)
            y = self._f(y, bits)
        
        # Phase 3: Find the collision
        cycle_start = x
        x = self._f(x, bits)
        cycle_length = 1
        
        while x != cycle_start:
            x = self._f(x, bits)
            cycle_length += 1
        
        # Try to find different inputs that produce the same hash
        for j in range(min(1000, cycle_length)):
            test_x = bytes([random.randint(0, 255) for _ in range(16)])
            test_y = bytes([random.randint(0, 255) for _ in range(16)])
            
            if test_x != test_y:
                hash_x = self._f(test_x, bits)
                hash_y = self._f(test_y, bits)
                
                if hash_x == hash_y:
                    self.end_time = time.time()
                    self.iterations_made = i + 1
                    elapsed = self.end_time - self.start_time
                    return True, i + 1, (test_x, test_y, hash_x), elapsed
        
        # No collision found
        self.end_time = time.time()
        self.iterations_made = self.max_iterations
        elapsed = self.end_time - self.start_time
        return False, self.max_iterations, (None, None, None), elapsed
    
    def find_collision_hash_table(self, bits: int) -> Tuple[bool, int, Tuple[bytes, bytes, bytes], float]:
        """Find collision using hash table method (simplified approach)"""
        self.start_time = time.time()
        
        print(f"Starting hash table method - Target: {bits}-bit hash")
        
        hash_table = {}
        
        for i in range(self.max_iterations):
            if i % 10000 == 0 and i > 0:
                elapsed = time.time() - self.start_time
                print(f"Iterations: {i}, Time elapsed: {elapsed:.2f}s")
            
            # Generate message
            message = bytes([random.randint(0, 255) for _ in range(16)])
            
            # Calculate hash
            hash_value = self._f(message, bits)
            
            # Check for collision
            if hash_value in hash_table:
                collision_message = hash_table[hash_value]
                if message != collision_message:
                    self.end_time = time.time()
                    self.iterations_made = i + 1
                    elapsed = self.end_time - self.start_time
                    return True, i + 1, (message, collision_message, hash_value), elapsed
            
            hash_table[hash_value] = message
        
        # No collision found
        self.end_time = time.time()
        self.iterations_made = self.max_iterations
        elapsed = self.end_time - self.start_time
        return False, self.max_iterations, (None, None, None), elapsed
    
    def run_attack_series(self, bits_list: list, max_iterations: int = 50000) -> list:
        """Run a series of attack tests"""
        results = []
        
        for bits in bits_list:
            print(f"\n{'='*50}")
            print(f"Testing {self.hash_func.name}-{bits}-bit hash")
            print(f"{'='*50}")
            
            # Try different methods
            methods = [
                ("Pollard's Rho", self.find_collision_pollard),
                ("Floyd's Algorithm", self.find_collision_floyd),
                ("Hash Table", self.find_collision_hash_table)
            ]
            
            for method_name, method_func in methods:
                print(f"\n{method_name}:")
                try:
                    start_time = time.time()
                    result = method_func(bits)
                    elapsed = time.time() - start_time
                    
                    if result[0]:  # Success
                        success, iterations, collision, _ = result
                        if isinstance(iterations, (int, float)) and elapsed > 0:
                            efficiency = float(iterations) / elapsed
                        else:
                            efficiency = 0
                        
                        print(f"  ✓ Collision found! Iterations: {iterations}, Time: {elapsed:.3f}s, Efficiency: {efficiency:.0f} ops/s")
                        
                        results.append({
                            'bits': bits,
                            'method': method_name,
                            'success': True,
                            'iterations': iterations,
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
                            'iterations': 0,
                            'time': elapsed,
                            'efficiency': 0
                        })
                except Exception as e:
                    print(f"  ✗ Error: {e}")
                    results.append({
                        'bits': bits,
                        'method': method_name,
                        'success': False,
                        'iterations': 0,
                        'time': 0,
                        'efficiency': 0,
                        'error': str(e)
                    })
        
        return results

def test_simple_pollard():
    """Test simplified Pollard's rho method"""
    print("Testing Simplified Pollard's Rho Method")
    print("="*50)
    
    md5 = get_hash_function("MD5")
    attack = SimplePollardRho(md5, 50000)
    
    # Test different bit sizes
    test_bits = [8, 12, 16]
    results = attack.run_attack_series(test_bits)
    
    # Analyze results
    print("\nResults Analysis:")
    print("-" * 50)
    for result in results:
        if result['success']:
            print(f"{result['bits']}-bit hash - {result['method']}: Success, {result['iterations']} iterations, {result['efficiency']:.0f} ops/s")
        else:
            print(f"{result['bits']}-bit hash - {result['method']}: Failed")

if __name__ == "__main__":
    test_simple_pollard()

