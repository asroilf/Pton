from webob import Request, Response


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

        handler = self.find_handler(request)

        if handler is not None:
            handler(request, response)
        else:
            self.default_response(response)

        return response

    def find_handler(self, request: Request):

        for path, handler in self.routes.items():
            if path==request.path:
                return handler

        return None

    def default_response(self, response):
        response.status_code = 404
        response.text = "Not Found!"


    def route(self, path: str):
        """
            Needed to map route url to handler(functions)
        """
        def wrapper(handler):
            self.routes[path] = handler

            return handler

        return wrapper
