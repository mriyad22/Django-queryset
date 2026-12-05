from uuid import uuid4

class RequestIdMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        
    def __call__(self, request):
        request_id = str(uuid4())
        request.request_id = request_id
        response = self.get_response(request)
        response['D-Request-ID'] = request_id
        
        return response