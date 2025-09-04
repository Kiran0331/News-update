from django.shortcuts import render
import requests
from django.conf import settings
# Create your views here.

def home(request):
    api_key=settings.NEWS_API_KEY
    url = f"https://newsapi.org/v2/top-headlines?country=us&apikey={api_key}"

    response=requests.get(url)
    data=response.json()

    articles=data.get("articles",[])

    return render(request, "newsapp/home.html", {"articles":articles})
