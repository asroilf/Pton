
# Library Stack
    * webob - Imports Request, Response classes to wrap incoming request with Request object and turn the response to Response object. 
    * parse - accepts text and parses out the value that replaced {placeholder} from the original text: 
        `Hello {name}` -> parse.parse("Hello Anna", "Hello {name}) = <Result () {'name': 'Anna'}>
        it is used to extract parameter from dynamic urls: 'profile/{username}'
    * requests - used in creating a testable endpoint
    * jinja2 - Template server. Handles template requests, looks for designated template folder, renders context to the html, then send it as response
