import re

def filter_message(message, banned_words):
    # 1. Normalize the message for checking (Leetspeak decoder)
    # This replaces common symbols with their alphabet counterparts
    replacements = {'0': 'o', '1': 'i', '3': 'e', '4': 'a', '5': 's', '7': 't', '@': 'a', '$': 's'}
    
    # We create a normalized version to find the "intent" of the words
    normalized_message = message.lower()
    for char, replacement in replacements.items():
        normalized_message = normalized_message.replace(char, replacement)

    filtered_message = message

    for word in banned_words:
        # Use Regular Expressions (Regex) for advanced matching
        # \b ensures we only match whole words (so 'apple' isn't censored in 'pineapples')
        # flags=re.IGNORECASE makes it case-insensitive
        pattern = re.compile(rf'\b{re.escape(word)}\b', flags=re.IGNORECASE)
        
        # We search the normalized message but apply the mask to the original
        # For simplicity in this version, we match directly against the message:
        filtered_message = pattern.sub('*' * len(word), filtered_message)

    return filtered_message

def main():
    # Expanded list of banned words
    banned_words = ["profanity", "spam", "hate", "badword"]

    print("--- Advanced Message Filter ---")
    user_input = input("Enter your message: ")

    result = filter_message(user_input, banned_words)

    print(f"\nOriginal: {user_input}")
    print(f"Filtered: {result}")

if __name__ == "__main__":
    main()