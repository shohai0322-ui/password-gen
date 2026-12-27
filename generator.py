import random

chars = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%"
password = "".join(random.choice(chars) for i in range(12))
print(password)
