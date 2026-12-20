
import inspect
import qiskit_ibm_runtime.fake_provider as fp
from qiskit.providers.backend import BackendV2

backend_classes = sorted(
    (name, cls)
    for name, cls in inspect.getmembers(fp, inspect.isclass)
    if name.startswith("Fake")
    and name != "FakeBackendV2"
    and cls.__module__.startswith("qiskit_ibm_runtime")
    and issubclass(cls, BackendV2)
    and not inspect.isabstract(cls)
)

print(
    f"{'Backend':<27} {'Qubits':>6} "
    f"{'Family':<12} {'HW Rev':<8} "
    f"{'Version':<12} {'Links':>6}"
)
print("-" * 80)

for name, cls in backend_classes:
    try:
        backend = cls()

        # Configuration metadata
        config = backend.configuration()
        processor = getattr(config, "processor_type", None)

        if not isinstance(processor, dict):
            processor = {}

        family = processor.get("family") or "N/A"
        revision = processor.get("revision") or "N/A"

        version = (
            getattr(backend, "backend_version", None)
            or getattr(config, "backend_version", None)
            or "N/A"
        )

        # Unique undirected qubit connections
        coupling = backend.coupling_map
        edges = (
            {tuple(sorted(edge)) for edge in coupling.get_edges()}
            if coupling is not None else set()
        )

        print(
            f"{name:<27} {backend.num_qubits:>6} "
            f"{family:<12} {revision:<8} "
            f"{version:<12} {len(edges):>6}"
        )

    except Exception as e:
        print(f"{name}: {type(e).__name__}: {e}")
