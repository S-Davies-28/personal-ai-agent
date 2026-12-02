import psutil

def get_ram_info():
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1000 ** 3), 2),
        "available_gb": round(memory.available / (1000 ** 3), 2),
        "used_percent": memory.percent
    }