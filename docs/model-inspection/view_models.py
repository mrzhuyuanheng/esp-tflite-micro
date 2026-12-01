"""View extracted TFLite models in Netron. Stop all viewers with Ctrl+C."""
from pathlib import Path
import multiprocessing
import sys

ROOT = Path(__file__).resolve().parent
MODELS = ["hello_world_int8.tflite", "micro_speech_int8.tflite",
          "person_detection_int8.tflite", "audio_preprocessor_int8.tflite"]

def serve_model(name, port):
    sys.path.insert(0, str(ROOT / "python_deps"))
    import netron
    netron.start(str(ROOT / name), address=("127.0.0.1", port), browse=False)
    try:
        netron.wait()
    except KeyboardInterrupt:
        pass
    finally:
        netron.stop()

if __name__ == "__main__":
    processes = []
    try:
        for port, name in enumerate(MODELS, start=18080):
            process = multiprocessing.Process(target=serve_model, args=(name, port))
            process.start()
            processes.append(process)
        for process in processes:
            process.join()
    except KeyboardInterrupt:
        pass
    finally:
        for process in processes:
            if process.is_alive():
                process.terminate()
            process.join()
