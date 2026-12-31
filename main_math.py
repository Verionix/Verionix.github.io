import requests
form_data = {
  "n_1",
  "n_2"
}
url_html = "https://github.com/Verionix/Verionix.github.io/blob/main/index.html"
url_php = "https://github.com/Verionix/Verionix.github.io/blob/main/server.php"
request_html = request.post(url_html, data = form_data)
print(request_html.content())

                                              
