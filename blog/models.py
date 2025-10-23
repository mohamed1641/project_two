from django.db import models
from django.core.exceptions import ValidationError
from PIL import Image
from django.contrib.auth.models import User as user
from django.utils import timezone
from django.urls import reverse

def validate_image_dimensions(image): # دالة التحقق من أبعاد الصورة فى admin لو الصورة صغيرة هيرفع خطأ
    min_width  = 1000
    min_height = 500
    try:
        img = Image.open(image)
        width, height = img.size
    except Exception:
        raise ValidationError("الملف مش صورة صالحة.")
    finally:
       
        try:
            image.seek(0)
        except Exception:
            pass

    if width < min_width or height < min_height:
        raise ValidationError(
            f"مطلوب مقاس على الأقل {min_width}x{min_height} بيكسل. المقاس الحالي: {width}x{height}."
        )

class pagebase(models.Model): # 1) الموديل الأساسي اللي هنورث منه
    title       = models.CharField(max_length=150)
    sub_title   = models.CharField(max_length=250)
    bg_image    = models.ImageField(
        upload_to='images/%y%m%d',
        validators=[validate_image_dimensions],  
    )
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True  # 2) عشان الموديل ده مش هيكون ليه جدول في الداتا بيز   
    def __str__(self):
        return self.title
   



class homepage(pagebase):
    pass

class aboutpage(pagebase):
    description = models.TextField()

class contactpage(pagebase):
    description = models.TextField()


class post(models.Model):
    class Status(models.TextChoices):
        DRAFT     = ('DF', 'Draft')
        PUBLISHED = ('PB', 'Published')
    title       = models.CharField(max_length=250)
    slug        = models.SlugField(max_length=250 , unique=True ,db_index=True)
    author      = models.ForeignKey(user, on_delete=models.CASCADE)#خاص بالمؤلف
    body = models.TextField()#خاص بمحتوى البوست
    bg_image    = models.ImageField(upload_to='images/%y%m%d/posts_bg_images')#خاص بخلفية البوست
    post_image  = models.ImageField(upload_to='images/%y%m%d/posts_images')#خاص بصورة داخل البوست
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    publish   = models.DateTimeField(default=timezone.now)#وقت النشر
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.DRAFT)#حالة البوست
    class Meta:
        ordering = ['-publish'] #ترتيب البوستات من الاحدث للاقدم
        indexes = [models.Index(fields=['-publish']),] #انديكس على حقل النشر لتحسين الاد

    def __str__(self):
        return self.title
    


    def get_absolute_url(self):
        return reverse("blog_post", args=[
            self.publish.year,
            self.publish.month,
            self.publish.day,
            self.slug
        ])


class Comment(models.Model):
    post        = models.ForeignKey(post, on_delete=models.CASCADE, related_name='comments')#المنشور اللي بيتعلق عليه التعليق
    name        = models.CharField(max_length=80)#اسم الشخص اللي هيعلق
    email       = models.EmailField()#ايميل الشخص اللي هيعلق
    body        = models.TextField()#محتوى التعليق
    created_at  = models.DateTimeField(auto_now_add=True)#وقت انشاء التعليق
    updated_at  = models.DateTimeField(auto_now=True)#وقت تحديث التعليق
    active      = models.BooleanField(default=False)#لو عايز تحذف تعليق من غير ما تمسحه من الداتا بيز

class Meta:
    ordering = ['-created_at'] #ترتيب التعليقات من الاقدم للاحدث
    indexes = [
      models.Index(fields=['-created_at'])] #انديكس على حقل انشاء التعليق لتحسين الاداء
def __str__(self):
    return f"Comment by {self.name} on  post {self.post}"