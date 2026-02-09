from django.http import HttpRequest,HttpResponse

def loyiha(request:HttpRequest):
    return HttpResponse("<h1>Telefon Olib Sotish</h1>")

def investitsiya(request:HttpRequest):
    return HttpResponse("<h1>12000$</h1>")

def murojat(reqeust:HttpRequest):
    return HttpResponse("<h1>+998947740067</h1>")

def index(request:HttpRequest):
    return HttpResponse("<h1>Iltimos Business Sherik Bolishni Xoxlaangiz Tanishib Chqin va Murojat Ql8in menga</h1>")
