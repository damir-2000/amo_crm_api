import datetime
from typing import Self


class Filter:
    def __init__(self, name: str) -> None:
        self._name = name

    def _as_params(self) -> dict[str, str | int]:
        return {}


class SingleFilter(Filter):
    def __call__(self, value: str | int) -> Self:
        self._value = value
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {f"filter[{self._name}]": self._value}


class SingleListFilter(Filter):
    def __call__(self, value: str | int) -> Self:
        self._value = value
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {f"filter[{self._name}][]": self._value}


class MultiFilter(Filter):
    def __call__(self, values: list[str | int]) -> Self:
        self._values = values
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {
            f"filter[{self._name}][{index}]": value
            for index, value in enumerate(self._values)
        }


class RangeFilter(Filter):
    def __call__(self, value_from, value_to) -> Self:
        self._value_from = value_from
        self._value_to = value_to
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {
            f"filter[{self._name}][from]": self._value_from,
            f"filter[{self._name}][to]": self._value_to,
        }


class DateRangeFilter(RangeFilter):
    def __call__(
        self, value_from: datetime.datetime, value_to: datetime.datetime
    ) -> Self:
        self._value_from = int(value_from.timestamp())
        self._value_to = int(value_to.timestamp())
        return self


class EventsFiltersByPipelineAndStatus(Filter):
    def __call__(self, pipeline_id: int, status_id: int) -> Self:
        self._pipeline_id = pipeline_id
        self._status_id = status_id
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {
            "filter[value_before][leads_statuses][0][pipeline_id]": self._pipeline_id,
            "filter[value_before][leads_statuses][0][status_id]": self._status_id,
        }


class FiltersByPipelineAndStatus(Filter):
    def __call__(self, pipeline_id: int, status_id: int) -> Self:
        self._pipeline_id = pipeline_id
        self._status_id = status_id
        return self

    def _as_params(self) -> dict[str, str | int]:
        return {
            f"filter[{self._name}][0][pipeline_id]": self._pipeline_id,
            f"filter[{self._name}][0][status_id]": self._status_id,
        }
