from django.shortcuts import render, redirect, HttpResponseRedirect
from django.contrib.auth import login, authenticate
from asosiy.forms import *
from asosiy.models import *
from django.db.models import Q


def home(request):
    text = ''
    if request.GET.get('text'):
        text = request.GET.get('text')
    texnikalar = CategoryModel.objects.filter(Q(name__icontains=text))
    context = {
        "texnikalar": texnikalar
    }
    return render(request, "index.html", context)


def texnikaga_qoshish(request, category_id):
    category = CategoryModel.objects.get(id=category_id)
    try:
        texnika = TexnikaModel.objects.get(category=category, owner=request.user, completed=False)
        texnika.count += 1
        texnika.save()
    except:
        tex = TexnikaModel.objects.create(
            owner=request.user,
            category=category
        )
        tex.save()
    return redirect('home')

def texnikani_korish(request):
    texnikalar = TexnikaModel.objects.filter(owner=request.user, completed=False)
    context = {
        "karzinkalar": texnikalar
    }
    return render(request, "karzinka.html", context)

def register(request):
    form = RegisterForm
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request, user)
            return redirect('texnikani_korish')

    context = {
        "form": form
    }
    return render(request, "form.html", context)

def login_user(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
        context = {
            'form': form
        }
        return render(request, "form.html", context)

def delete_texnika(request, texnika_id):
    texnika = TexnikaModel.objects.get(id=texnika_id)
    texnika.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

def add_order(request):
    form = OrderForm()
    texnikalar = TexnikaModel.objects.filter(owner=request.user, completed=False)
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            address = form.cleaned_data['address']
            phone = form.cleaned_data['phone']
            qabul_qiluvchi = form.cleaned_data['qabul_qiluvchi']
            for texnika in texnikalar:
                order = OrderModel.objects.create(
                    owner=request.user,
                    address=address,
                    phone=phone,
                    qabul_qiluvchi=qabul_qiluvchi,
                    texnika=texnika
                )
                order.save()

                texnika.completed=True
                texnika.save()
            return redirect('texnikani_korish')
    context = {
        "form": form
     }
    return render(request, 'form.html', context)
