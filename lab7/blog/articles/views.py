from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib.auth.models import User
from .models import Article
from django.contrib.auth import authenticate, login

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if not request.user.is_anonymous:
        if request.method == "POST":
            form = {
                'text': request.POST["text"],
                'title': request.POST["title"]
            }
            if form["text"] and form["title"]:
                # проверка уникальности заголовка
                if Article.objects.filter(title=form["title"]).exists():
                    form['errors'] = "Статья с таким названием уже существует!"
                    return render(request, 'create_post.html', {'form': form})
                
                article = Article.objects.create(
                    text=form["text"],
                    title=form["title"],
                    author=request.user
                )
                return redirect('get_article', article_id=article.id)
            else:
                form['errors'] = "Не все поля заполнены"
                return render(request, 'create_post.html', {'form': form})
        else:
            return render(request, 'create_post.html', {})
    else:
        raise Http404
    
def register(request):
    if request.method == "POST":
        form = {
            'username': request.POST["username"],
            'password': request.POST["password"],
            'email': request.POST.get("email", "")
        }
        # проверка что поля не пустые
        if form["username"] and form["password"]:
            # проверка уникальности имени пользователя
            try:
                User.objects.get(username=form["username"])
                form['errors'] = "Пользователь с таким именем уже существует!"
                return render(request, 'register.html', {'form': form})
            except User.DoesNotExist:
                # создаём пользователя
                User.objects.create_user(
                    form["username"],
                    form["email"],
                    form["password"]
                )
                return redirect('archive')
        else:
            form['errors'] = "Не все поля заполнены"
            return render(request, 'register.html', {'form': form})
    else:
        return render(request, 'register.html', {})
    
def user_login(request):
    if request.method == "POST":
        form = {
            'username': request.POST["username"],
            'password': request.POST["password"]
        }
        # проверка что поля не пустые
        if form["username"] and form["password"]:
            # проверка логина и пароля
            user = authenticate(
                username=form["username"],
                password=form["password"]
            )
            if user is not None:
                # авторизуем пользователя
                login(request, user)
                return redirect('archive')
            else:
                form['errors'] = "Неверный логин или пароль!"
                return render(request, 'login.html', {'form': form})
        else:
            form['errors'] = "Не все поля заполнены"
            return render(request, 'login.html', {'form': form})
    else:
        return render(request, 'login.html', {})