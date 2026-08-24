from abc import ABC, abstractmethod
from pathlib import Path

import numpy as np


class DepthEngine(ABC):

    @abstractmethod
    def predict(
        self,
        image_path: Path
    ) -> np.ndarray:
        """
        Generate a depth map from an input image.

        Returns:
            numpy.ndarray:
                2D depth map.
        """
        raise NotImplementedError