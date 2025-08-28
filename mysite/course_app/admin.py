from django.contrib import admin
import nested_admin
from .models import *
from modeltranslation.admin import TranslationAdmin,  TranslationInlineModelAdmin


class SubCategoryInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = SubCategory
    extra = 1



@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    inlines = [SubCategoryInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


class AssignmentInline(nested_admin.NestedStackedInline, TranslationInlineModelAdmin):
    model = Assignment
    extra = 1


class LessonInline(nested_admin.NestedStackedInline, TranslationInlineModelAdmin):
    model = Lesson
    extra = 1
    inlines = [Assignment]


@admin.register(Course)
class CourseAdmin(TranslationAdmin, nested_admin.NestedModelAdmin):
    inlines = [LessonInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


class OptionInline(nested_admin.NestedStackedInline,TranslationInlineModelAdmin):
    model = Option
    extra = 1


class QuestionInline(nested_admin.NestedStackedInline, TranslationInlineModelAdmin):
    model = Questions
    extra = 1
    inlines = [OptionInline]


@admin.register(Exam,)
class ExamAdmin(TranslationAdmin, nested_admin.NestedModelAdmin):
    inlines = [QuestionInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(Comment)
admin.site.register(Certificate)
admin.site.register(Cart)
admin.site.register(CartItem)

