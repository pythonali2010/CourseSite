from django.db import models
from django.contrib.auth.models import AbstractUser
from multiselectfield import MultiSelectField


class UserProfile(AbstractUser):
    profile_picture = models.ImageField(upload_to='user_images', null=True, blank=True)
    bio = models.TextField()
    ROLE_CHOICES = (
    ('teacher', 'teacher'),
    ('student', 'student'),
    )
    role = models.CharField(choices=ROLE_CHOICES, default='student', max_length=16)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    sub_category = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return f'{self.category}, {self.sub_category}'


class Course(models.Model):
    course_name = models.CharField(max_length=64)
    course_image = models.ImageField(upload_to='course_images')
    course_video = models.FileField(upload_to='course_videos')
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sub_category = models.ManyToManyField(SubCategory, related_name='sub_category_course')
    LEVEL_CHOICES = (
    ('beginner', 'beginner'),
    ('middle', 'middle'),
    ('advanced', 'advanced'),
    )
    level = models.CharField(choices=LEVEL_CHOICES, max_length=16)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    LANGUAGE_CHOICES = (
    ('russian', 'russian'),
    ('english', 'english'),
    ('kyrgyz', 'kyrgyz'),
    ('german', 'german'),
    ('france', 'france')
    )
    language_course = models.CharField(choices=LANGUAGE_CHOICES, max_length=32)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name



class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lesson_course')
    title = models.CharField(max_length=64)
    video_lesson = models.FileField(upload_to='lesson_videos')
    docs_lesson = models.FileField(upload_to='lesson_docs')
    content = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.course}, {self.title}'


class Assignment(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    title = models.CharField(max_length=32)
    description = models.TextField()
    due_date = models.DateField()
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.lesson}, {self.title}'


class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    exam_name = models.CharField(max_length=32)
    duration = models.DurationField()

    def __str__(self):
        return f'{self.course}, {self.exam_name}'


class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    questions_title = models.CharField(max_length=50)
    passing_score = models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.exam}, {self.questions_title}'


class  Option(models.Model):
    question = models.ForeignKey(Questions, on_delete=models.CASCADE)
    option_title = models.CharField(max_length=32)
    answer = models.BooleanField()

    def __str__(self):
        return f'{self.question}, {self.option_title}'

class Certificate(models.Model):
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateField(auto_now_add=True)
    certificate_url = models.FileField(upload_to='certificates')

    def __str__(self):
        return f'{self.student}, {self.course}'


class Comment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    test = models.TextField()
    stars = models.ImageField(choices=[(i, str(i)) for i in range(1, 6)])
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.course}, {self.user}'


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def  __str__(self):
        return f'{self.user}'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.cart}, {self.course}'