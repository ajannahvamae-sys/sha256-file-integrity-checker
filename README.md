## Laboratory Results

### 1. SHA-256 Hash Generation

Successfully generated a SHA-256 hash using Python 
and verified it against the Linux sha256sum command.

![Original Hash](screenshots/01-original-hash.png)

### 2. File Integrity Verification

Verified that the original file matched the stored 
SHA-256 baseline.

![Integrity Verified](screenshots/02-integrity-verified.png)

### 3. File Modification Detection

Modified the sample file and confirmed that the tool 
detected a mismatch between the original and current hashes.

![Modification Detected](screenshots/03-modification-detected.png)

### 4. Automated Testing

Executed automated unit tests to evaluate the 
functionality of the integrity checker.

![Automated Tests](screenshots/04-automated-tests.png)
