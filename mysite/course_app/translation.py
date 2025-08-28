from .models import (Category, SubCategory,
                     Course, Lesson,  Assignment,
                     Exam, Questions, Option)
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('sub_category',)


@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name','description', 'language_course')


@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('title', 'content')


@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('exam_name',)


@register(Questions)
class QuestionsTranslationOptions(TranslationOptions):
    fields = ('questions_title',)


@register(Option)
class OptionTranslationOptions(TranslationOptions):
    fields = ('option_title',)


