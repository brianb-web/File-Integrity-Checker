import sys
import hmac
import hashlib
from pathlib import Path

# Configuration
HMAC_KEY = b"CSIT567_SECRET_KEY"
HASH_FUNCTION = hashlib.sha256


# HMAC Utility
def generate_hmac(file_bytes: bytes) -> str:
    h = hmac.new(HMAC_KEY, file_bytes, HASH_FUNCTION)
    return h.hexdigest()


# File Hashing Logic
    # Generate
def hash_single_file(file_path: Path, output_dir: Path):
    with open(file_path, "rb") as f:
        file_data = f.read()

    hmac_hash = generate_hmac(file_data)

    hash_file = output_dir / (file_path.name + ".hash")
    with open(hash_file, "w") as hf:
        hf.write(hmac_hash)

    print(f"Generated hash for {file_path.name}")


    # Verify
def verify_single_file(file_path: Path, hash_dir: Path):
    hash_file = hash_dir / (file_path.name + ".hash")

    if not hash_file.exists():
        print(f"{file_path.name} NOT HASHED")
        return

    with open(file_path, "rb") as f:
        current_hash = generate_hmac(f.read())

    with open(hash_file, "r") as hf:
        stored_hash = hf.read().strip()

    if current_hash == stored_hash:
        print(f"{file_path.name} IS UNCHANGED")
    else:
        print(f"{file_path.name} WAS MODIFIED")


# Mode Handlers
    # Generate Mode
def generate_mode(input_path, output_dir):
    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if input_path.is_file():
        hash_single_file(input_path, output_dir)

    elif input_path.is_dir():
        for file in input_path.iterdir():
            if file.is_file():
                hash_single_file(file, output_dir)

    else:
        print("Input path does not exist.")
        sys.exit(1)

    # Verify Mode
def verify_mode(input_path, hash_dir):
    input_path = Path(input_path)
    hash_dir = Path(hash_dir)

    if not hash_dir.is_dir():
        print("Hash directory does not exist.")
        sys.exit(1)

    if input_path.is_file():
        verify_single_file(input_path, hash_dir)

    elif input_path.is_dir():
        for file in input_path.iterdir():
            if file.is_file():
                verify_single_file(file, hash_dir)

    else:
        print("Input path does not exist.")
        sys.exit(1)


# Main
def main():
    if len(sys.argv) != 4:
        print("Usage:")
        print("  python fileIntegrityPJ.py generate <file_or_directory> <hash_directory>")
        print("  python fileIntegrityPJ.py verify   <file_or_directory> <hash_directory>")
        sys.exit(1)

    mode = sys.argv[1].lower()
    input_path = sys.argv[2]
    hash_dir = sys.argv[3]

    if mode == "generate":
        generate_mode(input_path, hash_dir)
    elif mode == "verify":
        verify_mode(input_path, hash_dir)
    else:
        print("Invalid mode. Use 'generate' or 'verify'.")
        sys.exit(1)


if __name__ == "__main__":
    main()
