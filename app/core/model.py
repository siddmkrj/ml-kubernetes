from transformers import pipeline

class AutocompleteModel:
    def __init__(self):
        self.pipeline = pipeline(
            task="fill-mask",
            model="bert-base-uncased"
        )

    def predict(self, text: str):
        return self.pipeline(text)


model = AutocompleteModel()
