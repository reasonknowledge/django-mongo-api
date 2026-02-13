from mongoengine import Document, StringField, EmailField, DateField

class Student(Document):
    nom = StringField(max_length=255, null=True, blank=True)
    prenom = StringField(max_length=255, null=True, blank=True)
    email = EmailField(required=True, unique=True)
    filiere = StringField(max_length=255, null=True, blank=True)
    annee = DateField(null=True, blank=True)
    password = StringField(required=True)

    def __str__(self):
        return f"{self.prenom or ''} {self.nom or ''} ({self.email or 'pas d\'email'})"
