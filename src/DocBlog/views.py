from django.http.response import HttpResponse
from django.shortcuts import render
from datetime import datetime

def index(request):

    date = datetime.now()

    return render(request, 'DocBlog/index.html', context={"date": date})

    #print(date)
    #print(type(date))
    #return render(request, 'index.html', context= {"prenom" : "Michel"})

    #return HttpResponse("<h1>Hello, world!</h1>") sans page dans templates
