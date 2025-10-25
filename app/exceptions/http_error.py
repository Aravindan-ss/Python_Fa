from fastapi import HTTPException
from starlette.status import HTTP_400_BAD_REQUEST, HTTP_500_INTERNAL_SERVER_ERROR

class HttpErrorException(HTTPException):
    """
    Custom HTTP error exception for consistent error responses.
    Example usage:
        raise HttpErrorException(status_code=404, detail="Item not found.")
    """

    def __init__(self, status_code: int = HTTP_400_BAD_REQUEST, detail: str = "An error occurred."):
        super().__init__(status_code=status_code, detail=detail)


def BadRequest(detail: str = "Bad request"):
    return HttpErrorException(status_code=HTTP_400_BAD_REQUEST, detail=detail)


def InternalServerError(detail: str = "Internal server error"):
    return HttpErrorException(status_code=HTTP_500_INTERNAL_SERVER_ERROR, detail=detail)
