# Exercise 1: File Content Complexity
from pathlib import Path

def analyze_complexity():
    print("--- Exercise 1: Analyze and Compare Complexity ---")
    docs_path = Path.home() / "Documents" / "Activity_5_Files"
    txt_files = list(docs_path.glob("*.txt"))
    
    print(f"{'Filename':<25} | {'Lines':<6} | {'Words':<6} | {'Chars':<6} | {'Density'}")
    print("-" * 70)

    for file in txt_files:
        content = file.read_text()
        lines = len(content.splitlines())
        words = len(content.split())
        chars = len(content)
        density = round(words / lines, 2) if lines > 0 else 0
        
        print(f"{file.name:<25} | {lines:<6} | {words:<6} | {chars:<6} | {density}")

analyze_complexity()

# Exercise 2: Word Frequency Analyzer
from pathlib import Path
import string

def word_frequency():
    print("\n--- Exercise 2: Word Frequency Analyzer ---")
    docs_path = Path.home() / "Documents" / "Activity_5_Files"
    # Analyzing the intro file we created earlier
    file_path = docs_path / "intro_2025-3388.txt"
    
    if file_path.exists():
        text = file_path.read_text().lower()
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        words = text.split()
        
        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1
            
        print(f"Word counts for {file_path.name}:")
        for word, count in sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"{word}: {count}")

word_frequency()

# Exercise 3: Smart File Backup System
import shutil
from pathlib import Path
from datetime import datetime

def smart_backup():
    print("\n--- Exercise 3: Smart File Backup System ---")
    source_dir = Path.home() / "Documents" / "Activity_5_Files"
    backup_dir = source_dir / "backups"
    backup_dir.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    for file in source_dir.glob("*.txt"):
        backup_name = f"{file.stem}_{timestamp}{file.suffix}"
        shutil.copy(file, backup_dir / backup_name)
        print(f"Backed up: {file.name} -> {backup_name}")

smart_backup()

analyze_complexity()
def word_frequency():
smart_backup()