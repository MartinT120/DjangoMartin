from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProductForm
from .models import Category, Product


def product_list(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.select_related("category").order_by("category__name", "name")

    if q:
        products = products.filter(
            Q(name__icontains=q)
            | Q(description__icontains=q)
            | Q(category__name__icontains=q)
        )

    return render(
        request,
        "shop/product_list.html",
        {
            "products": products,
            "q": q,
            "categories": Category.objects.annotate(total=Count("products")).order_by("name"),
        },
    )


def product_detail(request, id):
    product = get_object_or_404(Product.objects.select_related("category"), id=id)
    related_products = (
        Product.objects.filter(category=product.category)
        .exclude(id=product.id)
        .order_by("name")[:3]
    )
    return render(
        request,
        "shop/product_detail.html",
        {
            "product": product,
            "related_products": related_products,
        },
    )


def category_products(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category).order_by("name")
    return render(
        request,
        "shop/category_products.html",
        {
            "category": category,
            "products": products,
        },
    )


def category_list(request):
    categories = Category.objects.annotate(total=Count("products")).order_by("name")
    return render(
        request,
        "shop/category_list.html",
        {"categories": categories},
    )


def product_add(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return redirect("product_detail", id=product.id)
    else:
        form = ProductForm()

    return render(
        request,
        "shop/product_form.html",
        {
            "form": form,
            "title": "Добавяне на нов хардуер",
            "submit_label": "Добави продукт",
        },
    )


def product_edit(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_detail", id=product.id)
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        "shop/product_form.html",
        {
            "form": form,
            "product": product,
            "title": f"Редакция: {product.name}",
            "submit_label": "Запази промените",
        },
    )


def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")

    return render(
        request,
        "shop/product_delete.html",
        {"product": product},
    )
