from enum import Enum

class Gender(str, Enum):
    male = "male"
    female = "female"
    non_binary = "non_binary"
    prefer_not_to_say = "prefer_not_to_say"
    other = "other"

class ColorStatus(Enum):
    WARNING = "\033[93m"
    ERROR = "\033[91m"
    ACTION = "\033[0;32;40m"
    DEFAULT = "\033[0m"
    REQUEST = "\033[0;36;40m"

class LogStatus(Enum):
    WARNING = "Warning"
    ERROR = "Error"
    ACTION = "Action"
    REQUEST = "Request"
    DEFAULT = ""

    @classmethod
    def selectColorStatus(cls, log_status) -> str:
        return {
            cls.WARNING: ColorStatus.WARNING.value,
            cls.ERROR: ColorStatus.ERROR.value,
            cls.ACTION: ColorStatus.ACTION.value,
            cls.REQUEST: ColorStatus.REQUEST.value,
        }.get(log_status, ColorStatus.DEFAULT.value)
