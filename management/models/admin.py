from mongoengine import Document, EmailField, StringField

class Admin(Document):
    email = EmailField(required=True, unique=True)
    nom = StringField(required=True, max_length=255)
    role = StringField(default='admin', max_length=50)
    password = StringField(required=True)

    def __str__(self):
        return f"{self.nom} ({self.email})"
