"""Ejecutar desde la raíz con python -m scripts.medir_piloto y argumentos del piloto."""

from time import perf_counter


def main():
    start = perf_counter()
    import json
    from unittest.mock import patch

    import psutil

    from scripts import piloto_j31 as pilot

    process = psutil.Process()
    initialize = pilot.initialize
    timing = {}

    def timed_initialize(*args):
        initialize(*args)
        timing["ready"] = perf_counter()

    with patch.object(pilot, "initialize", timed_initialize):
        pilot.main()
    end = perf_counter()
    cpu = process.cpu_times()
    peak = getattr(process.memory_info(), "peak_wset", None)
    print(
        json.dumps(
            {
                "init_s": timing["ready"] - start,
                "execution_s": end - timing["ready"],
                "total_s": end - start,
                "user_s": cpu.user,
                "system_s": cpu.system,
                "peak_wset_MiB": peak / 2**20 if peak is not None else None,
            }
        )
    )


if __name__ == "__main__":
    main()
