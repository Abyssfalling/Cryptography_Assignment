#!/usr/bin/env python3
"""
Differential and Linear Attack Implementation
Analyze hash function differential properties and linear relationships
"""

import random
import time
import sys
import os
from typing import Tuple, List, Dict

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from implementations.hash_functions import HashFunction, get_hash_function

class DifferentialAttack:
    """Differential Attack Class"""
    
    def __init__(self, hash_func: HashFunction, max_attempts: int = 100000):
        self.hash_func = hash_func
        self.max_attempts = max_attempts
        self.attempts_made = 0
        self.start_time = None
        self.end_time = None
    
    def _truncate_hash(self, hash_bytes: bytes, bits: int) -> bytes:
        """Truncate hash value to specified bits"""
        return hash_bytes[:bits // 8]
    
    def _generate_differential_pair(self, base_message: bytes, diff_pattern: bytes) -> Tuple[bytes, bytes]:
        """Generate a pair of messages with specific difference"""
        if len(base_message) != len(diff_pattern):
            # Pad or truncate to match lengths
            if len(base_message) < len(diff_pattern):
                base_message = base_message.ljust(len(diff_pattern), b'\x00')
            else:
                diff_pattern = diff_pattern.ljust(len(base_message), b'\x00')
        
        # XOR the base message with the difference pattern
        modified_message = bytes(a ^ b for a, b in zip(base_message, diff_pattern))
        return base_message, modified_message
    
    def _analyze_differential_characteristics(self, bits: int) -> Dict:
        """Analyze differential characteristics of the hash function"""
        characteristics = {
            'bit_flips': {},
            'byte_changes': {},
            'pattern_changes': {}
        }
        
        # Test single bit flips
        for bit_pos in range(min(8, bits)):
            for byte_pos in range(16):
                base_message = bytes([random.randint(0, 255) for _ in range(16)])
                diff_pattern = bytes([0] * 16)
                diff_pattern = diff_pattern[:byte_pos] + bytes([1 << bit_pos]) + diff_pattern[byte_pos + 1:]
                
                msg1, msg2 = self._generate_differential_pair(base_message, diff_pattern)
                
                hash1 = self._truncate_hash(self.hash_func.hash(msg1), bits)
                hash2 = self._truncate_hash(self.hash_func.hash(msg2), bits)
                
                # Count bit differences in output
                bit_diffs = sum(bin(a ^ b).count('1') for a, b in zip(hash1, hash2))
                characteristics['bit_flips'][(byte_pos, bit_pos)] = bit_diffs
        
        return characteristics
    
    def find_differential_collision(self, bits: int) -> Tuple[bool, int, Tuple[bytes, bytes, bytes], float]:
        """Find collision using differential analysis"""
        self.start_time = time.time()
        
        print(f"Starting differential attack - Target: {bits}-bit hash")
        
        # Analyze differential characteristics
        characteristics = self._analyze_differential_characteristics(bits)
        
        # Find patterns that might lead to collisions
        collision_patterns = []
        for (byte_pos, bit_pos), bit_diffs in characteristics['bit_flips'].items():
            if bit_diffs == 0:  # No difference in output
                collision_patterns.append((byte_pos, bit_pos))
        
        if not collision_patterns:
            # Try random differential patterns
            for attempt in range(self.max_attempts):
                if attempt % 10000 == 0 and attempt > 0:
                    elapsed = time.time() - self.start_time
                    print(f"Attempts: {attempt}, Time elapsed: {elapsed:.2f}s")
                
                # Generate random differential pattern
                diff_pattern = bytes([random.randint(0, 255) for _ in range(16)])
                base_message = bytes([random.randint(0, 255) for _ in range(16)])
                
                msg1, msg2 = self._generate_differential_pair(base_message, diff_pattern)
                
                hash1 = self._truncate_hash(self.hash_func.hash(msg1), bits)
                hash2 = self._truncate_hash(self.hash_func.hash(msg2), bits)
                
                if hash1 == hash2:
                    self.end_time = time.time()
                    self.attempts_made = attempt + 1
                    elapsed = self.end_time - self.start_time
                    return True, attempt + 1, (msg1, msg2, hash1), elapsed
        
        # Try collision patterns
        for pattern in collision_patterns:
            for attempt in range(min(1000, self.max_attempts)):
                byte_pos, bit_pos = pattern
                base_message = bytes([random.randint(0, 255) for _ in range(16)])
                diff_pattern = bytes([0] * 16)
                diff_pattern = diff_pattern[:byte_pos] + bytes([1 << bit_pos]) + diff_pattern[byte_pos + 1:]
                
                msg1, msg2 = self._generate_differential_pair(base_message, diff_pattern)
                
                hash1 = self._truncate_hash(self.hash_func.hash(msg1), bits)
                hash2 = self._truncate_hash(self.hash_func.hash(msg2), bits)
                
                if hash1 == hash2:
                    self.end_time = time.time()
                    self.attempts_made = attempt + 1
                    elapsed = self.end_time - self.start_time
                    return True, attempt + 1, (msg1, msg2, hash1), elapsed
        
        # No collision found
        self.end_time = time.time()
        self.attempts_made = self.max_attempts
        elapsed = self.end_time - self.start_time
        return False, self.max_attempts, (None, None, None), elapsed

class LinearAttack:
    """Linear Attack Class"""
    
    def __init__(self, hash_func: HashFunction, max_attempts: int = 100000):
        self.hash_func = hash_func
        self.max_attempts = max_attempts
        self.attempts_made = 0
        self.start_time = None
        self.end_time = None
    
    def _truncate_hash(self, hash_bytes: bytes, bits: int) -> bytes:
        """Truncate hash value to specified bits"""
        return hash_bytes[:bits // 8]
    
    def _find_linear_relationships(self, bits: int) -> List[Tuple[int, int]]:
        """Find linear relationships in the hash function"""
        relationships = []
        
        # Test for linear relationships between input and output bits
        for input_bit in range(8):  # Test first byte
            for output_bit in range(min(8, bits)):
                correlation = 0
                test_count = 1000
                
                for _ in range(test_count):
                    # Generate random message
                    message = bytes([random.randint(0, 255) for _ in range(16)])
                    
                    # Flip input bit
                    modified_message = bytearray(message)
                    modified_message[0] ^= (1 << input_bit)
                    modified_message = bytes(modified_message)
                    
                    # Calculate hashes
                    hash1 = self._truncate_hash(self.hash_func.hash(message), bits)
                    hash2 = self._truncate_hash(self.hash_func.hash(modified_message), bits)
                    
                    # Check if output bit also flipped
                    if len(hash1) > 0 and len(hash2) > 0:
                        bit1 = (hash1[0] >> output_bit) & 1
                        bit2 = (hash2[0] >> output_bit) & 1
                        if bit1 != bit2:
                            correlation += 1
                
                # If correlation is high, it's a linear relationship
                if correlation > test_count * 0.7:  # 70% correlation threshold
                    relationships.append((input_bit, output_bit))
        
        return relationships
    
    def find_linear_collision(self, bits: int) -> Tuple[bool, int, Tuple[bytes, bytes, bytes], float]:
        """Find collision using linear analysis"""
        self.start_time = time.time()
        
        print(f"Starting linear attack - Target: {bits}-bit hash")
        
        # Find linear relationships
        relationships = self._find_linear_relationships(bits)
        
        if relationships:
            print(f"Found {len(relationships)} linear relationships")
            
            # Use linear relationships to find collisions
            for relationship in relationships:
                input_bit, output_bit = relationship
                
                for attempt in range(min(1000, self.max_attempts)):
                    if attempt % 1000 == 0 and attempt > 0:
                        elapsed = time.time() - self.start_time
                        print(f"Attempts: {attempt}, Time elapsed: {elapsed:.2f}s")
                    
                    # Generate base message
                    message1 = bytes([random.randint(0, 255) for _ in range(16)])
                    
                    # Create message2 based on linear relationship
                    message2 = bytearray(message1)
                    message2[0] ^= (1 << input_bit)
                    message2 = bytes(message2)
                    
                    # Calculate hashes
                    hash1 = self._truncate_hash(self.hash_func.hash(message1), bits)
                    hash2 = self._truncate_hash(self.hash_func.hash(message2), bits)
                    
                    if hash1 == hash2:
                        self.end_time = time.time()
                        self.attempts_made = attempt + 1
                        elapsed = self.end_time - self.start_time
                        return True, attempt + 1, (message1, message2, hash1), elapsed
        
        # Try random linear combinations
        for attempt in range(self.max_attempts):
            if attempt % 10000 == 0 and attempt > 0:
                elapsed = time.time() - self.start_time
                print(f"Attempts: {attempt}, Time elapsed: {elapsed:.2f}s")
            
            # Generate two messages with linear relationship
            message1 = bytes([random.randint(0, 255) for _ in range(16)])
            
            # Create linear combination
            message2 = bytearray(message1)
            for i in range(len(message2)):
                message2[i] = (message2[i] + random.randint(1, 255)) % 256
            message2 = bytes(message2)
            
            # Calculate hashes
            hash1 = self._truncate_hash(self.hash_func.hash(message1), bits)
            hash2 = self._truncate_hash(self.hash_func.hash(message2), bits)
            
            if hash1 == hash2:
                self.end_time = time.time()
                self.attempts_made = attempt + 1
                elapsed = self.end_time - self.start_time
                return True, attempt + 1, (message1, message2, hash1), elapsed
        
        # No collision found
        self.end_time = time.time()
        self.attempts_made = self.max_attempts
        elapsed = self.end_time - self.start_time
        return False, self.max_attempts, (None, None, None), elapsed

def test_differential_linear_attacks():
    """Test differential and linear attacks"""
    print("Testing Differential and Linear Attacks")
    print("="*50)
    
    md5 = get_hash_function("MD5")
    
    # Test differential attack
    print("\nDifferential Attack:")
    diff_attack = DifferentialAttack(md5, 10000)
    result = diff_attack.find_differential_collision(8)
    if result[0]:
        print(f"  ✓ Collision found! Attempts: {result[1]}, Time: {result[3]:.3f}s")
    else:
        print(f"  ✗ No collision found")
    
    # Test linear attack
    print("\nLinear Attack:")
    linear_attack = LinearAttack(md5, 10000)
    result = linear_attack.find_linear_collision(8)
    if result[0]:
        print(f"  ✓ Collision found! Attempts: {result[1]}, Time: {result[3]:.3f}s")
    else:
        print(f"  ✗ No collision found")

if __name__ == "__main__":
    test_differential_linear_attacks()

