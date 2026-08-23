from .cart import Cart

def cart(request):
    return {'cart': Cart(request)}
'store.context_processors.cart',