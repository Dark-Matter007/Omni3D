from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class ReconstructionEngine(ABC):

    @abstractmethod
    def reconstruct(
        self,
        input_path: Path,
        output_dir: Path,
        options: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Convert image/video input into a 3D asset.

        Every reconstruction provider used by Omni3D
        must implement this interface.
        """
        raise NotImplementedError