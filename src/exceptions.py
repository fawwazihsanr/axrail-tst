from typing import Optional, Any

class FlightSearchError(Exception):

    def __init__(self, message: str, details: Optional[dict[str, Any]]=None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)

    def __str__(self) -> str:
        if self.details:
            return f'{self.message} - Details: {self.details}'
        return self.message

class InvalidInputError(FlightSearchError):
    pass

class FileOperationError(FlightSearchError):
    pass

class ValidationError(FlightSearchError):
    pass

class AlgorithmError(FlightSearchError):
    pass