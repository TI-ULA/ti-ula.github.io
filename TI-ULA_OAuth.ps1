$clientId = "REPLACE_WITH_CLIENT_ID"
$redirectUri = "https://ti-ula.github.io/oauth/callback"
Start-Process "https://github.com/login/oauth/authorize?client_id=$clientId&redirect_uri=$redirectUri"