from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from products.forms import*
from products.models import *
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def home_view(request):
    response=render(request,'home.html')
    return response

def addproduct_view(request):
    if request.method=='POST':
        form=ProductForm(request.POST)
        if form. is_valid(): #if validation is correct then this block execute
            form.save()
            res=redirect('productlist')
            return res
        else:# if invalid → re-render productlist with errors and modal open
            products = ProductModel.objects.all()
            return render(
                request,
                "product/product_list.html",
                {"qs": products, "form": form, "show_modal": True},
            )
         
    return redirect("productlist")


def editproduct_view(request, pk):
    """
    Handle Edit Product form submission.
    If validation fails, re-render productlist page with modal open.
    """
    product = get_object_or_404(ProductModel, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('productlist')
        else:
            # Validation failed → re-render productlist with edit modal open
            products = ProductModel.objects.all()
            product_forms = []
            for p in products:
                if p.id == product.id:
                    # Keep the invalid form for this product
                    product_forms.append((p, form))
                else:
                    product_forms.append((p, ProductForm(instance=p)))

            return render(request, 'product/productlist.html', {
                'product_forms': product_forms,
                'add_form': ProductForm(),  # reset Add form
                'qs': products,
                'show_edit_modal': product.id,  # auto-open this modal
                'show_modal': False,
            })

    return redirect('productlist')

def deleteproduct(request,p_id):
    product=ProductModel.objects.get(id=p_id)
    if request.method=='POST':
        product.delete()
        res=redirect('productlist')
        return res
    
    form=ProductForm(instance=product)
    return render(request,'product/deleteproduct.html')
    
@login_required
def productlist_view(request):
    products = ProductModel.objects.all()
    add_form = ProductForm()
    show_add_modal = False

    # Handle Add Product submission
    if request.method == 'POST' and 'add_product' in request.POST:
        add_form = ProductForm(request.POST)
        if add_form.is_valid():
            add_form.save()
            return redirect('productlist')
        else:
            show_add_modal = True  # show Add Product modal with errors

    # Prepare forms for Edit modals
    product_forms = [(p, ProductForm(instance=p)) for p in products]

    return render(request, 'product/product_list.html', {
        'product_forms': product_forms,
        'add_form': add_form,
        'show_modal': show_add_modal,
        'show_edit_modal': None
    })
