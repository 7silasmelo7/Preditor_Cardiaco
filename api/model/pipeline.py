import joblib


class PipelineLoader:
    @staticmethod
    def carrega_pipeline(path: str):
        with open(path, "rb") as file:
            pipeline = joblib.load(file)
        return pipeline