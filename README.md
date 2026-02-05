Advanced Message Filter (Python)
A lightweight, robust message filtering system designed to detect and censor prohibited content. Unlike basic string-matching algorithms, this version uses Regular Expressions (Regex) and Normalization to catch attempts to bypass filters.

🚀 How It Works
The algorithm processes incoming text through a multi-stage pipeline:

Normalization: The script handles "Leetspeak" (e.g., converting 5p4m to spam) to identify hidden words.

Boundary Detection: Uses regex word boundaries (\b) to ensure it only filters specific words, preventing the "Scunthorpe Problem" (where innocent words like "classic" might be censored if "ass" is banned).

Case-Insensitive Masking: Dynamically replaces detected words with a * mask of equivalent length while preserving the rest of the sentence structure.

✨ Key Functionalities
Case Insensitivity: Automatically detects SPAM, Spam, and sPaM.

Whole-Word Matching: Intelligent filtering that distinguishes between a banned word and a substring within a valid word.

Leetspeak Decoding: Maps common character substitutions (like @ for a or 3 for e) back to the alphabet for checking.

Regex Integration: Utilizes Python’s re module for high-performance pattern matching🛠️ Installation & Usage
1.Clone the repo:

Bash
git clone https://github.com/yourusername/advanced-message-filter.git

2. Run the script:

Bash
python filter.py
📋 Example
Input: Don't send that 5p4m in this chat, I h4te it!

Banned Words: ["spam", "hate"]

Output: Don't send that **** in this chat, I **** it!
