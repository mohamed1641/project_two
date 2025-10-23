from django.contrib import admin
from .models import homepage , aboutpage, contactpage , post , Comment
admin.site.register(homepage)
admin.site.register(aboutpage)
admin.site.register(contactpage)


@admin.register(post)
class postAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug','author', 'created_at', 'status'] #عرض الحقول دي في صفحة الادمن و بيظهر لى المستخدم
    list_filter  = ['status', 'created_at', 'author','publish'] #اضافة فلتر على الحقول دي في صفحة الادمن
    search_fields = ['title', 'body'] #اضافة بحث على الحقول دي في
    prepopulated_fields = {'slug': ('title',)} #تعبئة حقل السلاج تلقائيا بناء على العنوان
    raw_id_fields = ['author'] #عرض المؤلف كحقل ادخال خام لتسريع 
    date_hierarchy = 'publish' #اضافة شريط زمني للتنقل بين التواريخ بناء على حقل النشر
    ordering = ['status', 'publish'] #ترتيب البوستات في صفحة الادمن بناء على الحالة و تاريخ النشر




@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name','post', 'email','created_at', 'active', 'body'] 
    list_filter  = ['active', 'created_at'] #اضافة فلتر على الحقول دي في صفحة الادمن
    search_fields = ['name', 'body', 'active'] #اضافة بحث على الحقول دي في
    