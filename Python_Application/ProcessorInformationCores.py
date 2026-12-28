import psutil
import platform

print("processor : ",platform.processor)
print("Architecture : ",platform.machine)
print("Physical cores : ",psutil.cpu_count(logical = False))
print("Logicalcal cores : ",psutil.cpu_count(logical = True))