# Screenshot Guide for Cryptography Assignment Report

This guide provides detailed instructions for capturing the required screenshots for your project report.

## Required Screenshots (16 total)

### 📸 Screenshot 1: AES Encryption Demonstration
**Location**: Run `python main.py` → Select "1. Symmetric Encryption" → Select "1. AES Encryption/Decryption"
**What to capture**: The complete AES demo output showing all 5 encryption modes (ECB, CBC, CFB, OFB, CTR) with their results
**Key elements to include**:
- Original plaintext
- All 5 encryption modes with their outputs
- Key lengths and ciphertext lengths
- Decryption verification results
- Performance test results table

### 📸 Screenshot 2: DES vs AES Performance Comparison
**Location**: Run `python main.py` → Select "1. Symmetric Encryption" → Select "4. Performance Testing"
**What to capture**: The performance comparison table showing DES and AES throughput
**Key elements to include**:
- Performance test results for both DES and AES
- Throughput comparison in MB/s
- Mode-by-mode performance breakdown

### 📸 Screenshot 3: RSA Key Generation and Encryption
**Location**: Run `python main.py` → Select "2. Asymmetric Encryption" → Select "1. RSA Encryption/Decryption"
**What to capture**: RSA demo showing key generation, encryption, and decryption
**Key elements to include**:
- Key generation process
- Key information (length, public/private key details)
- Encryption/decryption demonstration
- Digital signature creation and verification
- Performance test results

### 📸 Screenshot 4: Hash Function Avalanche Effect Analysis
**Location**: Run `python main.py` → Select "3. Hash Functions" → Select "3. Hash Collision Detection"
**What to capture**: Avalanche effect test results
**Key elements to include**:
- Original message
- Modified messages with single bit changes
- Hash outputs for each modification
- Hamming distance calculations
- Average and ideal distance comparisons

### 📸 Screenshot 5: Randomness Test Results
**Location**: Run `python main.py` → Select "4. Random Number Generator" → Select "3. Randomness Testing"
**What to capture**: Comprehensive randomness test results
**Key elements to include**:
- Different types of random number generators tested
- Test results for each generator type
- Pass/fail status for each test
- Overall assessment results

### 📸 Screenshot 6: TLS Security Analysis Report
**Location**: Run `python main.py` → Select "5. TLS Security Analysis" → Select "1. SSL/TLS Version Detection"
**What to capture**: TLS analysis results for a website
**Key elements to include**:
- Target website analysis
- Supported protocol versions
- Security status indicators
- Vulnerability findings (if any)

### 📸 Screenshot 7: Frequency Analysis Attack Demonstration
**Location**: Run `python main.py` → Select "6. Cryptographic Attacks" → Select "1. Frequency Analysis Attack"
**What to capture**: Frequency analysis attack on Caesar cipher
**Key elements to include**:
- Original plaintext and ciphertext
- Attack results showing top 3 most likely decryptions
- Score calculations for each attempt

### 📸 Screenshot 8: Brute Force Attack Progress
**Location**: Run `python main.py` → Select "6. Cryptographic Attacks" → Select "2. Brute Force Attack Demo"
**What to capture**: Brute force attack execution
**Key elements to include**:
- Target password and hash
- Attack progress and timing
- Success/failure result

### 📸 Screenshot 9: AES Performance Test Results Chart
**Location**: Run `python main.py` → Select "1. Symmetric Encryption" → Select "4. Performance Testing"
**What to capture**: Detailed AES performance results
**Key elements to include**:
- Performance table with all modes
- Average time and throughput columns
- Clear formatting and values

### 📸 Screenshot 10: RSA Performance Comparison
**Location**: Run `python main.py` → Select "2. Asymmetric Encryption" → Select "1. RSA Encryption/Decryption"
**What to capture**: RSA performance test results
**Key elements to include**:
- Performance test results table
- Different operation types (encryption, decryption, signing, verification)
- Timing and throughput data

### 📸 Screenshot 11: Complete Test Suite Execution
**Location**: Run `python test_quick_en.py`
**What to capture**: Full test suite execution results
**Key elements to include**:
- All test cases execution
- Pass/fail status for each test
- Final summary with success rate
- Execution time

### 📸 Screenshot 12: Installation Process
**Location**: Command line during setup
**What to capture**: Installation and dependency verification
**Key elements to include**:
- Conda environment creation
- pip install command execution
- Successful installation confirmation
- Dependency verification output

### 📸 Screenshot 13: Main Menu Interface
**Location**: Run `python main.py`
**What to capture**: Main menu interface
**Key elements to include**:
- Complete main menu display
- All 8 menu options
- Professional formatting
- Clear navigation structure

### 📸 Screenshot 14: Code Structure and Documentation
**Location**: IDE or file explorer
**What to capture**: Project structure and code documentation
**Key elements to include**:
- Project directory structure
- Key source files
- Code documentation examples
- Module organization

### 📸 Screenshot 15: Detailed Test Execution Logs
**Location**: Run `python test_all_functions.py`
**What to capture**: Comprehensive test execution
**Key elements to include**:
- Test execution progress
- Individual test results
- Error handling (if any)
- Final test report

### 📸 Screenshot 16: Performance Test Execution
**Location**: Run `python main.py` → Select "7. Performance Testing"
**What to capture**: Performance testing execution
**Key elements to include**:
- Performance test execution
- Real-time progress
- Results display
- Benchmarking output

## Screenshot Quality Guidelines

### Technical Requirements
- **Resolution**: Minimum 1920x1080, preferably 2560x1440
- **Format**: PNG or JPG
- **File Size**: Under 2MB per image
- **Naming**: Use descriptive names like "screenshot_01_aes_demo.png"

### Content Guidelines
- **Clarity**: Ensure all text is readable
- **Completeness**: Capture the entire relevant output
- **Context**: Include enough context to understand the screenshot
- **Professional**: Clean, well-formatted output

### Capturing Tips
1. **Use Full Screen**: Capture the entire terminal/application window
2. **Clear Output**: Ensure no overlapping windows or distractions
3. **Consistent Style**: Use the same terminal/application for all screenshots
4. **High Contrast**: Ensure good contrast between text and background
5. **Complete Information**: Make sure all relevant data is visible

## Screenshot Checklist

- [ ] Screenshot 1: AES Encryption Demonstration
- [ ] Screenshot 2: DES vs AES Performance Comparison
- [ ] Screenshot 3: RSA Key Generation and Encryption
- [ ] Screenshot 4: Hash Function Avalanche Effect Analysis
- [ ] Screenshot 5: Randomness Test Results
- [ ] Screenshot 6: TLS Security Analysis Report
- [ ] Screenshot 7: Frequency Analysis Attack Demonstration
- [ ] Screenshot 8: Brute Force Attack Progress
- [ ] Screenshot 9: AES Performance Test Results Chart
- [ ] Screenshot 10: RSA Performance Comparison
- [ ] Screenshot 11: Complete Test Suite Execution
- [ ] Screenshot 12: Installation Process
- [ ] Screenshot 13: Main Menu Interface
- [ ] Screenshot 14: Code Structure and Documentation
- [ ] Screenshot 15: Detailed Test Execution Logs
- [ ] Screenshot 16: Performance Test Execution

## File Organization

Create a `screenshots/` folder in your project directory and organize screenshots as follows:

```
screenshots/
├── 01_aes_demo.png
├── 02_des_aes_performance.png
├── 03_rsa_encryption.png
├── 04_hash_avalanche.png
├── 05_randomness_test.png
├── 06_tls_analysis.png
├── 07_frequency_analysis.png
├── 08_brute_force.png
├── 09_aes_performance_chart.png
├── 10_rsa_performance.png
├── 11_test_suite.png
├── 12_installation.png
├── 13_main_menu.png
├── 14_code_structure.png
├── 15_test_logs.png
└── 16_performance_execution.png
```

## Integration with Report

When inserting screenshots into your report:

1. **Placement**: Insert screenshots immediately after the relevant text
2. **Caption**: Add descriptive captions for each screenshot
3. **Reference**: Reference screenshots in the text using "Figure X" format
4. **Quality**: Ensure screenshots are high quality and readable
5. **Consistency**: Use consistent sizing and formatting

---

**Note**: This guide ensures that all required screenshots are captured systematically and professionally for your cryptography assignment report.
