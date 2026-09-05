from webob import Request, Response


class Pton:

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

        user_agent=request.environ.get("HTTP_USER_AGENT", "User Not Found")

        response = Response()
        response.text = f"Request Accepted!\nUser Agent {user_agent}"

        return response

