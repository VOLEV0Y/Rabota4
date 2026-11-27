from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class User(AbstractUser):
    username = models.CharField(
        'Логин',
        max_length=150,
        unique=True,
        validators=[RegexValidator(r'^[A-Za-z0-9]{6,}$', 'Только латинские буквы и цифры, минимум 6 символов')],
        error_messages={'unique': 'Такой логин уже занят'},
    )
    
    email = models.EmailField('E-mail', blank=True, null=True) 
    full_name = models.CharField('ФИО', max_length=255)
    birth_date = models.DateField('Дата рождения', null=True)
    phone = models.CharField(
        'Телефон',
        max_length=20,
        validators=[RegexValidator(r"^8 \(\d{3}\) \d{3}-\d{2}-\d{2}$", 'Телефон в формате 8 (999) 123-45-67')],
    )

    REQUIRED_FIELDS = [] 

    def __str__(self):
        return self.username


class Transport(models.Model):
    title = models.CharField('Вид транспорта', max_length=100)
    image = models.ImageField('Изображение', upload_to='courses/', blank=True)
    price = models.IntegerField('Цена, руб.')

    class Meta:
        verbose_name = 'Вид транспорта'
        verbose_name_plural = 'Виды транспорта'

    def __str__(self):
        return self.title


class Request(models.Model):
    STATUSES = [(0, 'Новая'), (1, 'Идет обучение'), (2, 'Обучение завершено')]
    PAYMENTS = [(0, 'Наличные'), (1, 'Перевод по номеру телефона')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    transport = models.ForeignKey(Transport, on_delete=models.CASCADE, verbose_name='Вид транспорта')
    start_date = models.DateField('Дата начала обучения')
    payment = models.IntegerField('Способ оплаты', choices=PAYMENTS)
    status = models.IntegerField('Статус', choices=STATUSES, default=0)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заявка №{self.pk} - {self.user.username}'


class Review(models.Model):
    request = models.OneToOneField(Request, on_delete=models.CASCADE, related_name='review')
    text = models.TextField('Отзыв')

    def __str__(self):
        return f'Отзыв к заявке №{self.request_id}'
