from app import Pton

app = Pton()

@app.route("/home")
def home(request, response):
    response.text = "Hi from HomePage"



@app.route('/about')
def about(request, response):
    response.text = "Hi from AboutPage"

