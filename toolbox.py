import datetime
import random

class Toolbox:

    def get_current_time(self):
        return str(datetime.datetime.now())

    def generate_password(self, length):
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        return ''.join(random.choice(chars) for _ in range(length))

    def count_words(self, text):
        return len(text.split())