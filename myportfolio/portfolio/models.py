import uuid
from django.db import models
from django.urls import reverse
from django.core.validators import FileExtensionValidator
from ckeditor.fields import RichTextField


def project_image_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return f"projects/{filename}"


class Category(models.Model):
    """Категория проекта (Веб-разработка, Мобильные приложения и т.д.)"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Название")
    slug = models.SlugField(max_length=120, unique=True, verbose_name="URL-имя")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']

    def __str__(self):
        return self.name


class Project(models.Model):
    STATUS_CHOICES = [
        ('completed', 'Завершен'),
        ('in_progress', 'В процессе'),
        ('archived', 'В архиве'),
    ]

    title = models.CharField(max_length=200, verbose_name="Название")
    slug = models.SlugField(max_length=250, unique=True, verbose_name="URL-имя")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='projects',
        verbose_name="Категория"
    )
    image = models.ImageField(
        upload_to=project_image_path,
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])],
        verbose_name="Изображение",
        help_text="Загрузите квадратное изображение (рекомендуется 800x800)"
    )
    description = RichTextField(verbose_name="Описание")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed', verbose_name="Статус")
    technologies = models.TextField(blank=True, verbose_name="Технологии", help_text="Через запятую")
    completion_date = models.DateField(verbose_name="Дата завершения")
    project_url = models.URLField(blank=True, verbose_name="Ссылка на проект")
    github_url = models.URLField(blank=True, verbose_name="GitHub")

    is_published = models.BooleanField(default=False, verbose_name="Опубликован")
    position = models.PositiveIntegerField(default=0, verbose_name="Позиция сортировки")
    meta_description = models.CharField(max_length=160, blank=True, verbose_name="SEO описание")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создан")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлен")

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        ordering = ['position', '-completion_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'slug': self.slug})