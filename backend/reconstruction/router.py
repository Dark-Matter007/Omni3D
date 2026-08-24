from .cloud import CloudReconstructionEngine


class ReconstructionRouter:

    def __init__(self):
        self.cloud = CloudReconstructionEngine()

    def get_engine(self, mode: str = "cloud"):

        if mode == "cloud":
            return self.cloud

        raise ValueError(
            f"Unsupported reconstruction mode: {mode}"
        )