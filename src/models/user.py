from SFMshop.src.models.exceptions import ValidationError


class User:
    def __init__(self, name, email):
        self.name = name
        self._email=email
    def __str__(self):
        return f'Пользователь: {self.name}, email: {self._email}'

    def set_email(self,email):
        if '@' not in email:
            raise ValidationError('НЕВЕРНЫЙ формат email!')
        self._email = email

    def get_email(self):
        return f'Текущий email: {self._email}'


