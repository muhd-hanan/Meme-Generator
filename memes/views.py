from django.shortcuts import render
import requests
import random
from django.http import JsonResponse


# Create your views here.
def index(request):

    return render(request, 'index.html')




def get_random_meme(request):
    response = requests.get("https://api.imgflip.com/get_memes")
    if response.status_code == 200:
        memes = response.json().get('data', {}).get('memes', [])
        if memes:
            meme = random.choice(memes)
            return JsonResponse({'url': meme['url'], 'name': meme['name']})
    return JsonResponse({'error': 'Failed to fetch meme'}, status=500)