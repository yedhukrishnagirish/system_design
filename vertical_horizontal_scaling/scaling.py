demand = 70
rps_per_vcpu = 10

def compare(label, servers, vcpus):

    capacity = servers * vcpus * rps_per_vcpu

    backlog = max(0, demand - capacity)

    print(f"{label}: {capacity} RPS")
    print(f"Queue growth: {backlog} requests/sec")


compare("Original", 1, 2)
compare("Vertical", 1, 8)
compare("Horizontal", 4, 2)

print("\nIf one server fails:")

compare("Vertical", 0, 8)
compare("Horizontal", 3, 2)