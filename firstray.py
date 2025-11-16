import ray
from faker import Faker
# Initialize Ray
ray.init(num_gpus=0)
print("Ray sees", ray.available_resources()["CPU"], "logical CPUs")
@ray.remote
def square(x):
    return x * x

# Launch tasks in parallel
futures = [square.remote(i) for i in range(10)]
results = ray.get(futures)

print("Squares:", results)
faker = Faker()
fak_dict = faker.pydict()
ref = ray.put(fak_dict)
print("Faker dictionary stored in Ray object store:", ray.get(ref), ref)

@ray.remote
def process_faker_data(data):
    # Process the Faker data
    return {k: v.upper() for k, v in data.items()}

# Invoke the remote function
processed_ref = process_faker_data.remote(fak_dict)
print("Processed Faker dictionary:", ray.get(processed_ref))

@ray.remote
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1
        return self.count

    def get_count(self):
        return self.count

# Shutdown Ray
ray.shutdown()