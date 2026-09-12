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


@app.route("/class-handler")
class Booking:

    def get(self, request, response):
        response.text = "Hi! This message is from Class handler's GET request!"

    def post(self, request, response):
        response.text = "Hi! This message is from Class handler's POST request!"

    def put(self, request, response):
        response.text = "Hi! You are seeing this message from PUT request body!"
