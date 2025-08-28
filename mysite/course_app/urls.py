from .views import (UserProfile, CategoryListAPIView, CategoryDetailAPIView,
                    SubCategoryListSerializer, CourseListAPIView,
                    CourseDetailAPIView,
                    SubCategoryDetailSerializer,
                    LessonViewSet, AssignmentViewSet,
                    ExamViewSet, QuestionsViewSet,
                    OptionViewSet, CertificateViewSet,
                    CommentViewSet, CartViewSet, CartItemViewSet, UserProfileViewSet, SubCategoryListAPIView,
                    SubCategoryDetailAPIView, CourseListAPIView)
from django.urls import path, include
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'lesson', LessonViewSet)
router.register(r'assignment', AssignmentViewSet)
router.register(r'exam', ExamViewSet)
router.register(r'questions', QuestionsViewSet)
router.register(r'option', OptionViewSet)
router.register(r'certificate', CertificateViewSet)
router.register(r'comment', CommentViewSet)
router.register(r'cart', CartViewSet)
router.register(r'cart_item', CartItemViewSet)



urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryDetailAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('sub_category/', SubCategoryListAPIView.as_view(), name='sub_category_list'),
    path('sub_category/<int:pk>', SubCategoryDetailAPIView.as_view(), name='sub_category_detail'),
    path('course/', CourseListAPIView.as_view(), name='course_list'),
    path('course/<int:pk>/', CategoryDetailAPIView.as_view(), name='course_detail'),
]