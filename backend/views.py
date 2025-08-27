from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.utils.translation import gettext as _
from .models import *
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


def home(request):
    # Qidiruv funksiyasi
    query = request.GET.get('q', '')
    if query:
        narsalar = Narsalar.objects.filter(tavsifi__icontains=query, is_active=True, is_sotilgan=False)
        searching = True
    else:
        narsalar = Narsalar.objects.filter(is_active=True, is_sotilgan=False)
        searching = False

    caruselimg = Caruselimg.objects.all()

    return render(request, 'home.html', {
        'narsalar': narsalar,
        'query': query,
        'caruselimg': caruselimg,
        'searching': searching
    })

def detail(request, detail_id):
    narsalar = get_object_or_404(Narsalar, id = detail_id)    
    return render(request, 'detail.html', {'narsalar': narsalar})
    
def haftaliktavarlar(request):
    narsalar = Narsalar.objects.all()
    return render(request, 'haftaliktavarlar.html', {'narsalar': narsalar})

def savol(request):
    return render(request, 'savoljavob.html')

def sotuvchi_bolish(request):
    return render(request, 'sotuvchi_bolish.html')

@login_required
def rasmiylashtirish(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, "rasmiylashtirish.html", {"cart": cart})

def saralangan(request):
    narsalar = Narsalar.objects.all()
    return render(request, 'saralangan.html', {'narsalar': narsalar})


def katalog(request):
    return render(request, 'katalog.html')

def punkt(request):
    return render(request, 'punkt.html')

def maxfiylik_kelishuvi(request):
    return render(request, 'maxfiylikk.html')

from django.shortcuts import render
from .models import Narsalar

def narsalar_list(request, category):
    # Asosiy filtr - kategoriya
    narsalar = Narsalar.objects.filter(category=category)
    
    # Kategoriya nomini modeldagi tanlangan qiymat bo'yicha olish
    category_choices = dict(Narsalar.CATEGORY_CHOICES)
    category_display = category_choices.get(category, category)
    
    # Narx filtri
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if min_price:
        narsalar = narsalar.filter(skid_narhi__gte=min_price)
    if max_price:
        narsalar = narsalar.filter(skid_narhi__lte=max_price)
    
    # Original mahsulot filtri
    original = request.GET.get('original')
    if original:
        narsalar = narsalar.filter(original=True)
    
    return render(request, 'category.html', {
        'narsalar': narsalar,
        'category': category,
        'category_display': category_display,
        'min_price': min_price,
        'max_price': max_price,
        'original': original,
        'product_count': narsalar.count(),
    })



from django.conf import settings
from django.utils import translation
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def change_language(request):
    if request.method == 'POST':
        lang = request.POST.get('language', 'uz')
        translation.activate(lang)
        response = redirect(f'/{lang}/')
        response.set_cookie(settings.LANGUAGE_COOKIE_NAME, lang)
        return response
    

def page_not_found(request, exception):
    return render(request, '404.html', status=404)


@login_required
def savat(request):
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Umumiy narx va umumiy sonni hisoblash
    total_quantity = sum(item.quantity for item in cart.items.all())
    total_price = cart.total_price  

    context = {
        "cart": cart,
        "items": cart.items.all(),
        "total_quantity": total_quantity,
        "total_price": total_price,
    }
    return render(request, "savat.html", context)


@login_required
def cart_add(request, product_id):
    product = get_object_or_404(Narsalar, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
    item.save()

    return redirect("savat")   # doim savat sahifasiga qaytadi


@login_required
def cart_remove(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect("savat")

@require_POST
def update_cart_item(request, pk):
    try:
        item = CartItem.objects.get(pk=pk, cart__user=request.user)
        delta = int(request.POST.get("delta", 0))

        # yangi miqdor
        item.quantity = max(1, item.quantity + delta)
        item.save()

        # umumiy hisob
        cart = item.cart
        total_price = sum(ci.total_price for ci in cart.items.all())

        return JsonResponse({
            "success": True,
            "item_id": item.id,
            "item_qty": item.quantity,
            "item_total": item.total_price,
            "cart_total": total_price,
        })
    except CartItem.DoesNotExist:
        return JsonResponse({"success": False}, status=404)

