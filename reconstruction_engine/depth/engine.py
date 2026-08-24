from pathlib import Path

import numpy as np
import torch
from PIL import Image
from transformers import (
    AutoImageProcessor,
    AutoModelForDepthEstimation,
)

from .base import DepthEngine


MODEL_ID = "depth-anything/Depth-Anything-V2-Small-hf"


class DepthAnythingEngine(DepthEngine):

    def __init__(self, device: str = "cpu"):
        self.device = torch.device(device)

        print(f"Loading depth model: {MODEL_ID}")
        print(f"Device: {self.device}")

        self.processor = AutoImageProcessor.from_pretrained(
            MODEL_ID
        )

        self.model = AutoModelForDepthEstimation.from_pretrained(
            MODEL_ID
        )

        self.model.to(self.device)
        self.model.eval()

    def predict(
        self,
        image_path: Path
    ) -> np.ndarray:

        image = Image.open(image_path).convert("RGB")

        inputs = self.processor(
            images=image,
            return_tensors="pt"
        )

        inputs = {
            key: value.to(self.device)
            for key, value in inputs.items()
        }

        with torch.no_grad():
            outputs = self.model(**inputs)

        predicted_depth = outputs.predicted_depth

        prediction = torch.nn.functional.interpolate(
            predicted_depth.unsqueeze(1),
            size=(image.height, image.width),
            mode="bicubic",
            align_corners=False,
        )

        depth = prediction.squeeze().cpu().numpy()

        depth = np.nan_to_num(
            depth,
            nan=0.0,
            posinf=0.0,
            neginf=0.0
        )

        depth_min = depth.min()
        depth_max = depth.max()

        if depth_max > depth_min:
            depth = (
                depth - depth_min
            ) / (
                depth_max - depth_min
            )

        return depth.astype(np.float32)