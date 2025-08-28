from rest_framework import serializers
from .models import (UserProfile, Category, SubCategory,
                     Course, Lesson, Assignment, Exam,
                     Questions,Option, Certificate,
                     Comment, Cart, CartItem)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileAuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fiellds = ['first_name', 'last_name']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id, category_name']


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = '__all__'


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategoryListSerializer(many=True, read_only=True)

    class Meta:
        model = SubCategory
        fields = '__all__'


class CategoryDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategoryListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name, subcategory']


class CourseListSerializer(serializers.ModelSerializer):
    create_by = UserProfileAuthorSerializer()

    class Meta:
        model = Course
        fields = ['id, course_name, course_image, price, level, create_by']


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id, title, video_lesson, docs_lesson, content']


class CourseDetailSerializer(serializers.ModelSerializer):
    create_by = UserProfileAuthorSerializer()
    category = CategoryListSerializer()
    sub_category = SubCategoryListSerializer()
    created_at = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    updated_at = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    Lesson_course = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ['course_name, course_image, course_video, description, category, sub_category,'
                  ' level, price, language_course, created_by, '
                  'created_at, updated_at, lesson_course ']


class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'


class ExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = '__all__'


class QuestionsSerializer(serializers.ModelSerializer):
        class Meta:
            model = Questions
            fields = '__all__'


class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = '__all__'


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'

