from app import Pton
from middleware import Middleware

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

def new_handler(req, resp):
    resp.text = "From new handler"

new_home = app.add_path("/home1/self-route", new_handler)

@app.route("/template")
def tempalte(req, resp):
    resp.body = app.template(
        "home.html",
        context={"name": "John", "last_name": "Doe"}
    )

def on_exception(req, resp, exc):
    resp.text = str(exc)

app.add_exception_handler(on_exception)

@app.route("/exception")
def exception_throwing_handler(req, resp):
    raise AttributeError("exception here")

class MiddlewareCls(Middleware):

    def process_request(self, request):
        print("The middleware initiated", request.url)

    def process_response(self, req, res):
        print("The response initiated", req.url)

app.add_middleware(MiddlewareCls)

