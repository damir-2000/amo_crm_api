from abc import ABC, abstractmethod
from time import sleep
from typing import Any, Literal

from niquests import Response, exceptions, models, request

from ..exceptions import (
    AccountBlockedError,
    AuthenticationError,
    DoesNotExist,
    LimitExceededError,
    ValidationError,
)


class BaseAuth(ABC):
    def __init__(self, subdomain: str) -> None:
        self._subdomain = subdomain
        self._api_v = "/api/v4"
        self._url = f"https://{self._subdomain}.amocrm.ru"

    def request(
        self,
        method: Literal["GET", "OPTIONS", "HEAD", "POST", "PUT", "PATCH", "DELETE"],
        path: str = "",
        url: str | None = None,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        json: dict[str, Any] | list[Any] | None = None,
        # tried: int = 0,
    ) -> Response:
        request_url = url + path if url else self._url + self._api_v + path
        sleep(0.1)
        try:
            response = request(
                method=method,
                url=request_url,
                params=params,
                data=data,
                json=json,
                auth=self._auth,
                timeout=10,
                retries=5,
            )
        except exceptions.ReadTimeout as exc:
            raise exceptions.ReadTimeout() from exc

        if response.status_code == 404:
            raise DoesNotExist()

        elif response.status_code == 401:
            raise AuthenticationError()

        elif response.status_code == 400:
            raise ValidationError(response.json())

        elif response.status_code == 403:
            raise AccountBlockedError()

        elif response.status_code == 429:
            raise LimitExceededError()
        return response

    @abstractmethod
    def _auth(self, r: models.PreparedRequest) -> models.PreparedRequest:
        raise NotImplementedError
