from django.shortcuts import render, redirect
from django.conf import settings
from .models import Post
import requests

def login(request):
    # Redirect to auth server's /o/authorize/
    auth_url = f"http://127.0.0.1:8001/o/authorize/"
    redirect_uri = settings.SITE_BASE_URL + "/callback/"
    params = {
        "response_type": "code",
        "client_id": settings.OAUTH2_CLIENT_ID,
        "redirect_uri": redirect_uri,
        "scope": "read write",
        "state": "random_state_string",  # can generate dynamically
    }
    from urllib.parse import urlencode
    return redirect(auth_url + "?" + urlencode(params))


def callback(request):
    # Auth server redirects here with ?code=...
    code = request.GET.get("code")
    if not code:
        return render(request, "blog/login.html", {"error": "No code returned"})

    # Exchange code for access token
    token_url = settings.OAUTH2_TOKEN_URL
    redirect_uri = settings.SITE_BASE_URL + "/callback/"
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
        "client_id": settings.OAUTH2_CLIENT_ID,
        "client_secret": settings.OAUTH2_CLIENT_SECRET,
    }
    resp = requests.post(token_url, data=data)
    if resp.status_code != 200:
        return render(request, "blog/login.html", {"error": "Token exchange failed"})

    token_data = resp.json()
    request.session["access_token"] = token_data["access_token"]
    return redirect("post-list")
    

def post_list(request):
    token = request.session.get("access_token")
    if not token:
        return redirect("login")

    # Example: show posts (could call your API with token if using DRF API)
    posts = Post.objects.all()
    return render(request, "blog/post_list.html", {"posts": posts})
