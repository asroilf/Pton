from webob import Request, Response
from parse import parse
import inspect, os
import requests, wsgiadapter
from jinja2 import Environment, FileSystemLoader, select_autoescape
from whitenoise import WhiteNoise
from middleware import Middleware

class Pton:

    def __init__(self, template_dir="templates", static_dir="static"):
        self.routes=dict()

        self.template_env = Environment(
            loader=FileSystemLoader(os.path.abspath(template_dir)),
            autoescape=select_autoescape()
        )
        self.white_noise = WhiteNoise(self.wsgi_app, root=static_dir, prefix="/static")

        self.exception_handler = None

        self.middleware = Middleware(self)

    def __call__(self, environ, start_response):
        """
            environ -- a dictionary that contains env variables. It is mandatory parameter by CGI standard so that servers can pass requred env vars.
                Ex: REQUEST_METHOD, SCRIPT_NAME...

            start_response() -- a callable passed on to the application. It is needed to begin HTTP response.
        """
        path = environ['PATH_INFO']

        if path.startswith('/static'):
            return self.white_noise(environ, start_response)
        return self.middleware(environ, start_response)

    def add_middleware(self, middleware_cls):
        self.middleware.add(middleware_cls)

    def wsgi_app(self, environ, start_response):
        request = Request(environ)
        response = self.handle_request(request)
        return response(environ, start_response)

    def handle_request(self, request: Request):
        response = Response()

        handler, kwargs = self.find_handler(request)

        if handler is not None:

            if inspect.isclass(handler):            # identifies if the handler is a class or not
                method = request.method.lower()
                handler = getattr(handler(), method, None)   # getattr -- used to reteive object's 
                if handler is None:
                    response.status_code = 405
                    response.text = "Method Not Allowed!"
                    return response
            try:
                handler(request, response, **kwargs)
            except Exception as e:
                if self.exception_handler is not None:
                    self.exception_handler(request, response, e)
                else:
                    raise e
        else:
            self.default_response(response)

        return response

    def find_handler(self, request: Request):

        for path, handler in self.routes.items():
            params = parse(path, request.path)      # Extracts the specific {var} value out of coming request.path
            if params is not None:
                return handler, params.named        # passing on params along with handler

        return None, None

    def default_response(self, response):
        response.status_code = 404
        response.text = "Not Found!"


    def route(self, path: str):
        """
            Needed to map route url to handler(functions)
        """
        assert path not in self.routes, f"Dublicate Route, Please change the endpoint {path}"

        def wrapper(handler):
            self.routes[path] = handler

            return handler

        return wrapper

    def test_app(self):
        session = requests.Session()
        session.mount("http://testserver", wsgiadapter.WSGIAdapter(self))

        return session

    def add_path(self, path, handler):

        assert path not in self.routes, f"Dublicate Route, Please change the endpoint {path}"
        self.routes[path] = handler
        return path

    def template(self, html, context={}):

        return self.template_env.get_template(html).render(**context).encode()

    def add_exception_handler(self, exception):
        self.exception_handler = exception
