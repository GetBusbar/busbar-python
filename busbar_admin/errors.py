"""Contains shared errors types that can be raised from API functions"""


class UnexpectedStatus(Exception):
    """Raised for undocumented status codes or unparseable error responses when raise_on_unexpected_status is True.

    A declared default response parser handles undocumented status codes when
    parsing succeeds. This exception is raised if no default parser is declared
    or if the default parser fails, or if parsing a documented error response
    fails. Operations whose success response has no body (HTTP 204) raise it
    for an unparseable non-success response whatever raise_on_unexpected_status
    says, because their None result means success.
    """

    def __init__(self, status_code: int, content: bytes):
        self.status_code = status_code
        self.content = content

        super().__init__(f"Unexpected status code: {status_code}")

    def __reduce__(self):
        return (self.__class__, (self.status_code, self.content))


__all__ = ["UnexpectedStatus"]
