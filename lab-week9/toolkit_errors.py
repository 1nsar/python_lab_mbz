# this is task #3 - custom exceptions file 

class DataToolkitError(Exception):
    pass

class InputError(DataToolkitError):
    def __init__(self, message, source_path=None, offending_value=None):
        super().__init__(message)
        self.source_path = source_path
        self.offending_value = offending_value

    def __str__(self):
        msg = super().__str__()
        if self.source_path:
            msg += f"\n  -> Location: {self.source_path}"
        if self.offending_value is not None:
            msg += f"\n  -> Problematic Value: {repr(self.offending_value)}"
        return msg

class FileFormatError(InputError):
    pass

class ConfigError(DataToolkitError):
    def __init__(self, message, option_name, invalid_value):
        full_message = f"{message}: option='{option_name}', value='{invalid_value}'"
        super().__init__(full_message)
        self.option_name = option_name
        self.invalid_value = invalid_value

class ComputeError(DataToolkitError):
    def __init__(self, message, operation_name=None):
        super().__init__(message)
        self.operation_name = operation_name

    def __str__(self):
        msg = super().__str__()
        if self.operation_name:
            msg += f" (Operation: {self.operation_name})"
        return msg
