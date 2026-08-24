from abc import ABC, abstractmethod
from pathlib import Path


class AI3DProvider(ABC):

    @abstractmethod
    def generate(
        self,
        image_path: Path,
        output_path: Path
    ) -> Path:
        pass