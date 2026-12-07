# Day 31 - Why this matters for AI automation: validating configuration values
class APIConfig:
    def __init__(self, timeout, retries):
        self.timeout = timeout
        self.retries = retries

    @property
    def timeout(self):
        return self.__timeout

    @timeout.setter
    def timeout(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("timeout must be a positive number")
        self.__timeout = value

    @property
    def retries(self):
        return self.__retries

    @retries.setter
    def retries(self, value):
        if not isinstance(value, int) or not 0 <= value <= 10:
            raise ValueError("retries must be an integer from 0 to 10")
        self.__retries = value

    @property
    def max_wait(self):                  # read-only computed property (no setter)
        return self.timeout * (self.retries + 1)


cfg = APIConfig(timeout=30, retries=3)
print("timeout:", cfg.timeout, "| retries:", cfg.retries, "| max wait:", cfg.max_wait)

for attr, value in (("timeout", -5), ("retries", 50), ("retries", "three")):
    try:
        setattr(cfg, attr, value)
    except ValueError as e:
        print(f"Rejected {attr}={value!r}: {e}")

try:
    cfg.max_wait = 5                     # no setter -> read-only
except AttributeError as e:
    print("AttributeError:", e)
