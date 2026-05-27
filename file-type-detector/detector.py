# Magic numbers database (hex signatures)
FILE_SIGNATURES = {
    "FFD8FF": "JPEG Image",
    "89504E47": "PNG Image",
    "25504446": "PDF Document",
    "504B0304": "ZIP Archive",
    "47494638": "GIF Image",
    "4D5A": "Windows Executable (EXE)"
}


def get_file_signature(file_path, num_bytes=8):
    with open(file_path, "rb") as f:
        file_start = f.read(num_bytes)
        return file_start.hex().upper()


def identify_file(file_path):
    signature = get_file_signature(file_path)

    for magic, filetype in FILE_SIGNATURES.items():
        if signature.startswith(magic):
            return filetype

    return "Unknown file type"


if __name__ == "__main__":
    file_path = input("Enter file path: ")

    try:
        result = identify_file(file_path)
        print(f"\nDetected File Type: {result}")
    except FileNotFoundError:
        print("❌ File not found")
import sys

if len(sys.argv) < 2:
    print("Usage: python3 detector.py <file_path>")
    sys.exit()

file_path = sys.argv[1]
print(f"Signature: {signature}")
print(f"Detected Type: {result}")