from abc import ABC, abstractmethod

class BaseConverter(ABC):
    @abstractmethod
    def convert(self, input_path, output_path, output_format):
        """
        Reads from input_path, converts, saves to output_path.
        Returns output_path or raises Exception.
        """
        pass