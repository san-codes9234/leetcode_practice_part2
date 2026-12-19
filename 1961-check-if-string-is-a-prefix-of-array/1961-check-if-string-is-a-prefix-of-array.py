class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        built = ""
        for w in words:
            built += w
            if built == s:
                return True
            if len(built) >= len(s):
                return False
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna