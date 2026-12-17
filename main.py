import os
import sys

CARD = "I wrote the code at 3 AM, my laptop witnessed the miracle, and the container build pleads the fifth."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + "entry.txt"
    
    content = CARD + "\n"
    
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("validation failed")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
