import random
import matplotlib.pyplot as plt

HIT_TIME = 1
MISS_PENALTY = 100

L1_HIT_TIME = 1
L2_HIT_TIME = 10
MEMORY_PENALTY = 100


class DirectMappedCache:
    def __init__(self, cache_size):
        self.cache_size = cache_size
        self.cache = [-1] * cache_size

        self.hits = 0
        self.misses = 0

    def access(self, address):
        index = address % self.cache_size

        if self.cache[index] == address:
            self.hits += 1
        else:
            self.misses += 1
            self.cache[index] = address

    def get_stats(self):
        total = self.hits + self.misses

        hit_rate = (self.hits / total) * 100 if total else 0
        miss_rate = (self.misses / total) * 100 if total else 0

        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "miss_rate": miss_rate
        }

class TwoWaySetAssociativeCache:

    def __init__(self, cache_size):

        self.num_sets = cache_size // 2

        self.cache = [
            [] for _ in range(self.num_sets)
        ]

        self.hits = 0
        self.misses = 0
    def access(self, address):

        set_index = address % self.num_sets

        cache_set = self.cache[set_index]

        if address in cache_set:

            self.hits += 1

            cache_set.remove(address)
            cache_set.append(address)

        else:

            self.misses += 1

            if len(cache_set) < 2:
                cache_set.append(address)

            else:
                cache_set.pop(0)
                cache_set.append(address)
    def get_stats(self):

        total = self.hits + self.misses

        hit_rate = (self.hits / total) * 100 if total else 0
        miss_rate = (self.misses / total) * 100 if total else 0
        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "miss_rate": miss_rate
        }

class TwoLevelCache:

    def __init__(self, l1_size=32, l2_size=128):

        self.l1 = DirectMappedCache(l1_size)

        self.l2 = TwoWaySetAssociativeCache(l2_size)

        self.l1_hits = 0
        self.l1_misses = 0

        self.l2_hits = 0
        self.l2_misses = 0
    def access(self, address):

        l1_index = address % self.l1.cache_size

        if self.l1.cache[l1_index] == address:

            self.l1_hits += 1
            return

        self.l1_misses += 1

        l2_set_index = address % self.l2.num_sets

        l2_set = self.l2.cache[l2_set_index]

        if address in l2_set:

            self.l2_hits += 1

            self.l1.cache[l1_index] = address

            return

        self.l2_misses += 1

        if len(l2_set) < 2:
            l2_set.append(address)
        else:
            l2_set.pop(0)
            l2_set.append(address)

        self.l1.cache[l1_index] = address
    def get_stats(self):
    
        total_accesses = (
            self.l1_hits +
            self.l1_misses
        )
    
        l1_hit_rate = (
            self.l1_hits /
            total_accesses * 100
            if total_accesses else 0
        )
    
        l2_accesses = (
            self.l2_hits +
            self.l2_misses
        )
    
        l2_hit_rate = (
            self.l2_hits /
            l2_accesses * 100
            if l2_accesses else 0
        )
    
        global_hit_rate = (
            (
                self.l1_hits +
                self.l2_hits
            )
            /
            total_accesses * 100
            if total_accesses else 0
        )
    
        l1_miss_rate = 1 - (l1_hit_rate / 100)
    
        l2_miss_rate = 1 - (l2_hit_rate / 100)
    
        amat = (
            L1_HIT_TIME
            + l1_miss_rate *
            (
                L2_HIT_TIME
                + l2_miss_rate *
                MEMORY_PENALTY
            )
        )
    
        return {
            "l1_hit_rate": l1_hit_rate,
            "l2_hit_rate": l2_hit_rate,
            "global_hit_rate": global_hit_rate,
            "amat": amat
        }
def run_two_level_test():

    cache = TwoLevelCache(
        l1_size=32,
        l2_size=128
    )

    addresses = generate_locality_workload()

    for address in addresses:
        cache.access(address)

    stats = cache.get_stats()

    print("\n=== TWO LEVEL CACHE ===")

    print(
        f"L1 Hit Rate: "
        f"{stats['l1_hit_rate']:.2f}%"
    )

    print(
        f"L2 Hit Rate: "
        f"{stats['l2_hit_rate']:.2f}%"
    )

    print(
        f"Global Hit Rate: "
        f"{stats['global_hit_rate']:.2f}%"
    )
    print(
        f"AMAT: "
        f"{stats['amat']:.2f} cycles"
    )
        
def generate_sequential_workload(size=5000):
    return [i % 32 for i in range(size)]

def generate_random_workload(size=5000):
    return [random.randint(0, 255) for _ in range(size)]

def generate_locality_workload(size=5000):

    addresses = []

    for _ in range(size):
        if random.random() < 0.8:
            addresses.append(random.randint(0, 63))
        else:
            addresses.append(random.randint(64, 255))

    return addresses

def generate_strided_workload(size=5000):
    return [(i * 4) % 64 for i in range(size)]

workloads = {
    "Sequential": generate_sequential_workload(),
    "Random": generate_random_workload(),
    "Locality": generate_locality_workload(),
    "Strided": generate_strided_workload()
}

def run_cache_size_analysis():

    addresses = generate_locality_workload()

    cache_sizes = [8, 16, 32, 64, 128]

    direct_hit_rates = []
    associative_hit_rates = []

    direct_amats = []
    associative_amats = []

    for size in cache_sizes:

        direct_cache = DirectMappedCache(size)

        for address in addresses:
            direct_cache.access(address)

        direct_stats = direct_cache.get_stats()

        direct_hit_rates.append(
            direct_stats["hit_rate"]
        )

        direct_miss_rate = (
            direct_stats["miss_rate"] / 100
        )

        direct_amat = (
            HIT_TIME +
            direct_miss_rate * MISS_PENALTY
        )

        direct_amats.append(direct_amat)

        assoc_cache = TwoWaySetAssociativeCache(size)

        for address in addresses:
            assoc_cache.access(address)

        assoc_stats = assoc_cache.get_stats()

        associative_hit_rates.append(
            assoc_stats["hit_rate"]
        )

        assoc_miss_rate = (
            assoc_stats["miss_rate"] / 100
        )

        assoc_amat = (
            HIT_TIME +
            assoc_miss_rate * MISS_PENALTY
        )

        associative_amats.append(
            assoc_amat
        )

        print(f"\nCache Size: {size}")

        print(
            f"Direct-Mapped -> "
            f"Hit Rate: {direct_stats['hit_rate']:.2f}% | "
            f"AMAT: {direct_amat:.2f}"
        )

        print(
            f"2-Way Associative -> "
            f"Hit Rate: {assoc_stats['hit_rate']:.2f}% | "
            f"AMAT: {assoc_amat:.2f}"
        )

    plt.figure(figsize=(8,5))

    plt.plot(
        cache_sizes,
        direct_hit_rates,
        marker="o",
        label="Direct-Mapped"
    )

    plt.plot(
        cache_sizes,
        associative_hit_rates,
        marker="s",
        label="2-Way Set Associative"
    )

    plt.xlabel("Cache Size")
    plt.ylabel("Hit Rate (%)")
    plt.title("Cache Organization Comparison")
    plt.grid(True)
    plt.legend()

    plt.savefig("cache_comparison.png")

    plt.figure(figsize=(8,5))

    plt.plot(
        cache_sizes,
        direct_amats,
        marker="o",
        label="Direct-Mapped"
    )

    plt.plot(
        cache_sizes,
        associative_amats,
        marker="s",
        label="2-Way Set Associative"
    )

    plt.xlabel("Cache Size")
    plt.ylabel("AMAT (Cycles)")
    plt.title("Cache Size vs Average Memory Access Time")
    plt.grid(True)
    plt.legend()

    plt.savefig("amat_comparison.png")

def run_workload_analysis():

    cache_size = 64

    workloads = {
        "Sequential": generate_sequential_workload(),
        "Random": generate_random_workload(),
        "Locality": generate_locality_workload(),
        "Strided": generate_strided_workload()
    }

    print("\n=== WORKLOAD ANALYSIS ===")

    for workload_name, addresses in workloads.items():

        direct_cache = DirectMappedCache(cache_size)

        for address in addresses:
            direct_cache.access(address)

        direct_stats = direct_cache.get_stats()

        assoc_cache = TwoWaySetAssociativeCache(cache_size)

        for address in addresses:
            assoc_cache.access(address)

        assoc_stats = assoc_cache.get_stats()

        print(f"\n{workload_name}")
        print("-" * 30)

        print(
            f"Direct-Mapped Hit Rate: "
            f"{direct_stats['hit_rate']:.2f}%"
        )

        print(
            f"2-Way Hit Rate: "
            f"{assoc_stats['hit_rate']:.2f}%"
        )

if __name__ == "__main__":

    run_cache_size_analysis()

    run_workload_analysis()
    run_two_level_test()

    plt.show()