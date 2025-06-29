import webbrowser

client_id = "REPLACE_WITH_CLIENT_ID"
redirect_uri = "https://ti-ula.github.io/oauth/callback"
url = f"https://github.com/login/oauth/authorize?client_id={client_id}&redirect_uri={redirect_uri}"
webbrowser.open(url)