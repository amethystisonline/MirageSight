# =============== Libraries ===============

# install library if missing
def install_library(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import pip
    import json
    import cactus
    import tkinter as tk

# In case of libraries not being on system, this automatically installs them. Neat.

except ModuleNotFoundError:
    import subprocess
    import sys

    install_library("cactus-compute")

    import pip
    import json
    import cactus

# =============== Variables ===============

# mirage model
mirage = cactus.Mirage()

# tk variables
root = tk.Tk(screenName="Mirage")
root.minsize(200, 200)
root.maxsize(500, 500)
root.geometry("300x300+50+50")

image_path_text=tk.StringVar()

def describe_image():
    print("Scanning...", image_path_text.get())

image_path_entry = tk.Entry(root, textvariable=image_path_text).pack()
button = tk.Button(root, text="Check image", width=25, command=describe_image).pack()


# =============== Functions ===============

while True:
    user_input = input("Image path (type '/quit' to exit): ")
    if user_input == "/quit":
        exit()

    result = mirage.describe(user_input)
    print(json.dumps(result, indent=6))
    with open("result.json", "w") as f:
        json.dump(result, f)
    f.close()

# run and display window
root.mainloop()
