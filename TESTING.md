# Lab Procedure and Testing

## 1. Setup

Extract the project ZIP into a convenient folder on Kali Linux. Open a terminal in the extracted project directory and run:

```bash
python3 --version
ls -la
cat test-file.txt
```

## 2. Create the trusted baseline

```bash
python3 integrity_checker.py hash test-file.txt
sha256sum test-file.txt
python3 integrity_checker.py baseline test-file.txt
cat test-file.txt.sha256
```

The digest displayed by the Python tool should match the first field of the Linux sha256sum output. The baseline command stores the original digest and refuses to overwrite an existing baseline.

Screenshot: `01-original-hash.png`.

## 3. Verify the unchanged file

```bash
python3 integrity_checker.py verify test-file.txt
```

Expected: PASS and two matching hashes.

Screenshot: `02-integrity-verified.png`.

## 4. Simulate a modification

```bash
echo "Modified content" >> test-file.txt
cat test-file.txt
python3 integrity_checker.py verify test-file.txt
```

Expected: FAIL and two different hashes. This is the intended outcome, not a program failure.

Screenshot: `03-modification-detected.png`.

## 5. Automated testing

```bash
python3 -m unittest -v test_integrity_checker
```

Expected: seven tests and OK. These tests use temporary files and do not modify your sample.

Screenshot: `04-automated-tests.png`.

## 6. Restore the sample

After collecting evidence, restore the original contents:

```bash
printf 'This is a sample file for integrity testing.\n' > test-file.txt
python3 integrity_checker.py verify test-file.txt
```

Expected: PASS again. Keep the original baseline locally. For an intentional new experiment with a different trusted file, select a new filename.

## 7. Document and publish

- Review all screenshots and remove personal or sensitive information before publishing.
- Create a public GitHub repository named `sha256-file-integrity-checker`. Leave Add README off.
- Upload the extracted project files, not the ZIP archive.
- Upload your screenshots in a directory named `screenshots`.
- Add your observed test outcomes to README.md and optionally embed screenshots using Markdown image links.
- Do not upload private files, production hashes, generated baseline files, or credentials.
- Verify the README renders and the Python files can be viewed.

## Screenshot checklist

| Evidence | Expected observation |
|---|---|
| 01-original-hash.png | Python SHA-256 matches sha256sum |
| 02-integrity-verified.png | PASS, matching digests |
| 03-modification-detected.png | FAIL, different digests |
| 04-automated-tests.png | Seven successful tests |

The file name extensions should match the screenshots you actually capture.
