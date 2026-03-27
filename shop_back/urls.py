from django.contrib import admin
from django.urls import path
from products.views import product_list, category_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/products/', product_list),
    path('api/categories/', category_list),
]