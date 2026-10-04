import pytest
from app import Pton
from configtest import app, test_client

def test_basic_route_adding(app):

    @app.route("/home")
    def home(req, resp):
        resp.text = "hi from home test"

def test_duplicate_route_exception(app):

    @app.route("/home")
    def home(req, resp):
        resp.text = "hi from home test"

    with pytest.raises(AssertionError):
        @app.route("/home")
        def home2(req, resp):
            resp.text = "hi from home test2"

def test_request_from_client(app, test_client):

    @app.route("/home")
    def home(req, resp):
        resp.text = "hi from home test"

    response = test_client.get("http://testserver/home")

    assert response.text == 'hi from home test'


def test_parametrized_request(test_client, app):
    @app.route("/home/{name}")
    def greeting(req, resp, name):
        resp.text=f"hi from home, {name}"

    assert test_client.get("http://testserver/home/asroilf").text == "hi from home, asroilf"
    assert test_client.get("http://testserver/home/Mjona").text == "hi from home, Mjona"

def test_404_default(test_client, app):
    response = test_client.get("http://testserver/homesdf")

    assert response.text == "Not Found!"
    assert response.status_code==404


def test_class_based_request(app, test_client):
    @app.route("/books")
    class Booking:

        def get(self, request, response):
            response.text = "Hi! This message is from Class handler's GET request!"

        def post(self, request, response):
            response.text = "Hi! This message is from Class handler's POST request!"

        def put(self, request, response):
            response.text = "Hi! You are seeing this message from PUT request body!"

    assert test_client.get("http://testserver/books").text == "Hi! This message is from Class handler's GET request!"
    assert test_client.post("http://testserver/books").text == "Hi! This message is from Class handler's POST request!"
    assert test_client.put("http://testserver/books").status_code == 200

def test_class_based_request_not_allowed(app, test_client):
    @app.route("/books")
    class Booking:

        def get(self, request, response):
            response.text = "Hi! This message is from Class handler's GET request!"

    assert test_client.delete("http://testserver/books").status_code == 405

def test_alternative_route_adding(app, test_client):

    def blogs(req, res):
        res.text = "Vacancy page!"

    path = app.add_path("/jobs", blogs)

    assert path is not None
    assert test_client.get("http://testserver/jobs").text == "Vacancy page!"


def test_template(app, test_client):
    @app.route("/template")
    def tempalte(req, resp):
        resp.body = app.template(
            "home.html",
            context={"name": "John", "last_name": "Doe"}
        )

    response = test_client.get("http://testserver/template")
    assert "Title" in response.text
    assert "Body" in response.text
    assert "text/html" in response.headers['Content-Type']

def test_custom_exception_handler(app, test_client):
    def on_exception(req, resp, exc):
        resp.text = "exceptionn"

    app.add_exception_handler(on_exception)
    @app.route("/exception-test")
    def exception_handler(req, resp):
        raise AttributeError("exceptionn")

    resp = test_client.get("http://testserver/exception-test")

    assert resp.text == "exceptionn"

def test_non_existing_static_file(app, test_client):

    assert test_client.get("http://testserver/404static.css").status_code == 404

def test_serving_static_files(app, test_client):
    response = test_client.get("http://testserver/text.css")
    print(response.text)

    assert response.text == "body { background-color: red; }\n"
    assert response.status_code == 200
