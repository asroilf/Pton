from app import Pton

app = Pton()

@app.route("/home")
def home(request, response):
    response.text = "Hi from HomePage"

@app.route("/home2")
def second_home(request, response):
    response.text = "Hi from second HomePage"

@app.route('/about')
def about(request, response):
    response.text = "Hi from AboutPage"


@app.route("/home/{name}")
def home(request, response, name):
    response.text = f"Hi {name} from HomePage"
