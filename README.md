# SHA-256 File Integrity Checker

A beginner-friendly cybersecurity utility that calculates a SHA-256 digest for a local file, records a trusted baseline, and detects changes by comparing the current digest with the baseline.

## Objectives

- Understand cryptographic hashing and the integrity component of the CIA triad.
- Use Python to read files and compute SHA-256 hashes.
- Establish a reference hash and identify changes to a file.
- Test and document security-related program behavior.

## Tools and technologies

- Kali Linux (intended lab environment)
- Python 3 (standard library: hashlib, pathlib, argparse, re)
- Linux terminal and sha256sum
- Git and GitHub

No third-party Python packages are required.

## How it works

1. Read the original file as bytes and compute its SHA-256 digest.
2. Save the digest in a separate baseline file.
3. Calculate the current digest when the file is checked.
4. Compare the digests and report PASS for a match or FAIL for a mismatch.

The baseline cannot be overwritten by the baseline command. Keep reference hashes in trusted storage; a digest alone cannot authenticate a file if an attacker can also modify the reference hash.

## Usage

From the project directory:

```bash
python3 integrity_checker.py hash test-file.txt
python3 integrity_checker.py baseline test-file.txt
python3 integrity_checker.py verify test-file.txt
```

To simulate a change to the sample:

```bash
echo "Modified content" >> test-file.txt
python3 integrity_checker.py verify test-file.txt
```

Only modify the disposable sample file for this exercise. Do not regenerate the baseline between the two verification attempts.

## Testing

Run automated tests:

```bash
python3 -m unittest -v test_integrity_checker
```

| Scenario | Expected result |
|---|---|
| Original file matches baseline | PASS (exit 0) |
| File contents change | FAIL (exit 1) |
| Baseline is missing or invalid | ERROR (exit 2) |
| Existing baseline would be overwritten | ERROR (exit 2) |

See [TESTING.md](TESTING.md) for the repeatable lab procedure and screenshot checklist.

## Lab evidence

After completing your personal Kali Linux run, upload these screenshots in a `screenshots/` directory:

- `01-original-hash.png`: original digest and baseline creation
- `02-integrity-verified.png`: unchanged file verification
- `03-modification-detected.png`: changed file verification
- `04-automated-tests.png`: Python unit test results

Personal lab evidence and observations are to be added after performing the exercises. The expected results above are not a claim that the operator has completed them.

## Security considerations

- SHA-256 is hashing, not encryption.
- A mismatch establishes that the bytes differ from the trusted reference, not whether a change was malicious.
- This educational tool checks one file at a time; it is not a full file integrity monitoring system.
- A protected, independently trusted baseline is essential for reliable verification.

## Skills demonstrated

Python programming, cryptographic hashing, file integrity verification, Linux command-line usage, and security testing.

## Disclaimer

Designed for educational testing on personally owned or authorized files.
