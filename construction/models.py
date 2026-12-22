from django.db import models

class Client(models.Model):
    name = models.CharField('Имя или организация', max_length=200)
    client_type = models.CharField('Тип клиента', max_length=20, choices=[('individual', 'Физическое лицо'), ('company', 'Юридическое лицо')])
    phone = models.CharField('Телефон', max_length=30)

    def __str__(self):
        return self.name

class Project(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='projects')
    name = models.CharField('Название', max_length=200)
    object_type = models.CharField('Тип объекта', max_length=20, choices=[('cottage', 'Коттедж'), ('townhouse', 'Таунхаус'), ('building', 'Многоэтажное здание')])
    address = models.CharField('Адрес', max_length=250)
    cost = models.DecimalField('Стоимость', max_digits=14, decimal_places=2)
    status = models.CharField('Статус', max_length=20, choices=[('planned', 'Запланирован'), ('active', 'В работе'), ('done', 'Завершён')], default='planned')

    def __str__(self):
        return self.name

class Work(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='works')
    name = models.CharField('Название работы', max_length=200)
    cost = models.DecimalField('Стоимость', max_digits=14, decimal_places=2)
    status = models.CharField('Статус', max_length=20, choices=Project._meta.get_field('status').choices, default='planned')

    def __str__(self):
        return self.name
