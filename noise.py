from qiskit_aer import AerSimulator
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

from qiskit_aer.noise import NoiseModel
from qiskit_ibm_runtime.fake_provider import FakeAuckland


backend = FakeAuckland()

#noise_model = NoiseModel.from_backend(backend)
#coupling_map = backend.coupling_map
#                   6                      17
#                   |                       |
# 0---- 1---- 4---- 7----10----12----15----18----21----23
#       |                       |                       |
#       2                      13                      24
#       |                       |                       |
#       3---- 5---- 8----11----14----16----19----22----25
#                   |                       |           |
#                   9                      20          26

qc = QuantumCircuit()