from time import time


class CachedValue[T]:

    def __init__(self, value: T | None, ttl: float | int | None = None):
        self._value: T | None = value
        self._current_time = time()
        self.ttl = ttl

    def _is_expired(self) -> bool:
        if self.ttl == 0:
            return False

        if self.ttl and self.age > self.ttl:
            return True

        return False

    @property
    def age(self) -> float:
        return time() - self._current_time

    @property
    def value(self) -> T:
        if self._is_expired():
            self._value = None
            return self._value
        return self._value

    @value.setter
    def value(self, value: T | None):
        self._value = value
        self._current_time = time()
