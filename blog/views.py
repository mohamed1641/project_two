from django.shortcuts import render , get_object_or_404

from blog.forms import CommentForm
from .models import homepage, aboutpage, contactpage , post as Post

def home(request):
    page = homepage.objects.all()[0]
    # posts = post.objects.all()
    posts = Post.objects.filter(status='PB').order_by('-publish')
    return render(request, 'blog/home.html', {'page': page , 'posts': posts})

def about(request):
    page = aboutpage.objects.all()[0]
    return render(request, 'blog/about.html', {'page': page})  
def contact(request):
    page = contactpage.objects.all()[0]
    return render(request, 'blog/contact.html', {'page': page})
def post_static(request):
    return render(request, 'blog/post_details.html', {'post': None})

def post_detail(request, year ,month ,day ,slug):  # ← غيرنا اسم الview
    obj = get_object_or_404(Post,
                               status=Post.Status.PUBLISHED,
                               publish__year=year,
                               publish__month=month,
                               publish__day=day,
                               slug=slug
                               )
    comments = obj.comments.filter(active=True)
    return render(request, 'blog/post_details.html', {'post':obj , 'comments':comments })



def post_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id, status=Post.Status.PUBLISHED)
    comments =None
    form =CommentForm(data=request.POST )
    if form.is_valid():
       comment = form.save(commit=False)
       comment.post = post
       comment.save()

    return render(request, 'blog/comment.html', {'comment': comment, 'form':form, 'post':post})

