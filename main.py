# =============== Libraries ===============

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import pip
    import json
    import cactus

# In case of libraries not being on system, this automatically installs them. Neat.

except ModuleNotFoundError:
    import subprocess
    import sys

    install("cactus-compute")

    import pip
    import json
    import cactus

# =============== Variables ===============

vision = cactus.Mirage()

# =============== Functions ===============

while True:
    user_input = input("Image path (type '/quit' to exit): ")
    if user_input == "/quit":
        exit()

    result = vision.describe(user_input)
    print(json.dumps(result, indent=6))
    with open("result.json", "w") as f:
        json.dump(result, f)
    f.close()
