import importlib.util
from pathlib import Path
from threading import Lock


class NextWordGeneratorService:
    def __init__(self, generator_script_path: Path):
        self.generator_script_path = generator_script_path
        self.generator_module = None
        self.model = None
        self.lock = Lock()

    @property
    def is_loaded(self):
        return self.generator_module is not None and self.model is not None

    def load(self):
        if not self.generator_script_path.exists():
            raise FileNotFoundError(f"Generator script not found: {self.generator_script_path}")

        spec = importlib.util.spec_from_file_location("next_word_generator_module", self.generator_script_path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Unable to import generator script: {self.generator_script_path}")

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        self.generator_module = module
        self.model = module.create_model()

    def predict(self, prompt: str, num_words: int, max_new_tokens: int, temperature: float, top_k: int):
        if not self.is_loaded:
            raise RuntimeError("Next word model is not loaded.")

        with self.lock:
            return self.generator_module.predict_next_words(
                prompt=prompt,
                model=self.model,
                num_words=num_words,
                max_new_tokens=max_new_tokens,
                temperature=temperature,
                top_k=top_k,
            )
