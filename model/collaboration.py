from dataclasses import dataclass
from model.author import Author

@dataclass
class Collaboration:
    a1 : Author
    a2 : Author
    p : int

    def __hash__(self):
        return hash(self.a1)
    def __str__(self):
        return f"{self.a1.name}, {self.a2.name}, number of collaborations: {self.p}"
