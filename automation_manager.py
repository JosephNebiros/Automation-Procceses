import os
import importlib.util

PROCESSES_DIR = "processes"

def list_processes():
    return [f[:-3] for f in os.listdir(PROCESSES_DIR) if f.endswith(".py")]

def load_process(process_name):
    path = os.path.join(PROCESSES_DIR, f"{process_name}.py")
    spec = importlib.util.spec_from_file_location(process_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run_process(process_name):
    module = load_process(process_name)
    if hasattr(module, "run"):
        module.run()
    else:
        print(f"{process_name} no tiene una función 'run'.")
