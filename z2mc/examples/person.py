class Person:
    def __init__(self, first_name, family_name):
        self.first_name = first_name
        self.family_name = family_name

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return (self.first_name, self.family_name) == (
            other.first_name,
            other.family_name,
        )

    def __hash__(self):
        return hash((self.first_name, self.family_name))

    def __repr__(self):
        return f"Person({self.first_name!r}, {self.family_name!r})"
