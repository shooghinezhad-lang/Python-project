# modules and global variabes
from abc import ABC,abstractmethod
import string
import random


# create password generator abstract class
class PasswordGeneratorAbstract(ABC):
    @abstractmethod
    def generate_password(self, lenght=8):
        pass



# create numeric password generator
class NumeicPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.digits
    def generate_password(self, lenght=8):
        return "".join(str(random.choice(self.letters)) for _ in range (lenght))



# create letters password generator
class LetterPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters
    def generate_password(self, lenght=8):
        return "".join(str(random.choice(self.letters)) for _ in range (lenght))



# create mic=xed password generator
class MixedPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters + string.digits
    def generate_password(self, lenght=8):
        return "".join(str(random.choice(self.letters)) for _ in range (lenght))

# run the application
generator = MixedPasswordGenerator()
print(generator.generate_password(19))