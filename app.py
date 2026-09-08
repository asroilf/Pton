from webob import Request, Response
from parse import parse
import inspect

class Pton:

    def __init__(self):
        self.routes=dict()


    def __call__(self, environ, start_response):
        """
            environ -- a dictionary that contains env variables. It is mandatory parameter by CGI standard so that servers can pass requred env vars.
                Ex: REQUEST_METHOD, SCRIPT_NAME...

            start_response() -- a callable passed on to the application. It is needed to begin HTTP response.
        """
        request = Request(environ)

        response = self.handle_request(request)
        return response(environ, start_response)

    def handle_request(self, request: Request):
        response = Response()

        handler, kwargs = self.find_handler(request)

        if handler is not None:

            if inspect.isclass(handler):
                """
                1. identify the method type
                2. call the method
                3. exception on not found
                """
                handler_function = getattr(handler, request.method, None)   # getattr -- used to reteive object's 
            else:
                handler(request, response, **kwargs)
        else:
            self.default_response(response)

        return response

    def find_handler(self, request: Request):

        for path, handler in self.routes.items():
            params = parse(path, request.path)      # Extracts the specific {var} value out of coming request.path
            if params:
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
