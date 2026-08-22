from webob import Request, Response
class Pton:

    def __call__(self, environ, start_response):
        request = Request(environ)

        response = self.handle_request(request)

        return response(environ, start_response)

    def handle_request(self, request: Request):

        user_agent=request.environ.get("HTTP_USER_AGENT", "User Not Found")

        response = Response()
        response.text = f"User Agent {user_agent}"

        return response

