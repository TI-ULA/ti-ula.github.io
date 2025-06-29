import webbrowser

client_id = "Ov23li0VT0cftraYJEaO"
redirect_uri = "https://ti-ula.github.io/oauth/callback"
url = f"https://github.com/login/oauth/authorize?client_id={client_id}&redirect_uri={redirect_uri}"
webbrowser.open(url)