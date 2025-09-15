import azure.functions as func

def main(req: func.HttpRequest) -> func.HttpResponse:
    try:
        a = int(req.params.get("a"))
        b = int(req.params.get("b"))
    except (TypeError, ValueError):
        return func.HttpResponse(
            "Please provide valid integers 'a' and 'b' as query parameters.",
            status_code=400
        )

    result = a + b
    return func.HttpResponse(f"The sum of {a} and {b} is: {result}", status_code=200)
