def remove_fourth_character(word: str) -> str:
    pre = word[:3]
    post = word[4:]
    return pre + post

# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
