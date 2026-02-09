from django.http import HttpResponse,HttpRequest


def index(request:HttpRequest):
    return HttpResponse("<h1>Salom Dunyo</h1>")

def about(request:HttpRequest):
    return HttpResponse("<h1 style='color:green;'>Bu Bizmiz</h1>")

def contact(request:HttpRequest):
    return HttpResponse("<h1>+998947740067 Telegram Murojat Uchun: @serif_12</h1>")