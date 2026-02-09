from django.http import HttpRequest,HttpResponse

def oqituvchismi(request:HttpRequest):
    return HttpResponse("<h1>Nargiza Kubayeva</h1>")

def qaysifanoqituvchisi(request:HttpRequest):
    return HttpResponse("<h1>Ingliz-Tili</h1>")

def telefonnomeri(reqeust:HttpRequest):
    return HttpResponse("<h1>+998902027646</h1>")

def index(request:HttpRequest):
    return HttpResponse("<h1>Salom Iltimos Oqituvchi Haqida Malumot Olishni Xoxlasangiz Web Brauzerg Yozing Nma Xoxlshiz</h1>")