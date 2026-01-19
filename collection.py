from collections import defaultdict

items = [
    '147_jpeg.rf.b1ec07be2fdb297dc8c56e95a8f33caa.jpg', 
    'anthracnose-0184_jpg.rf.ac8fbf64be3b65bbf7d44c64b8c4fdcf.jpg', 
    'cotton mealy bug', 
    'anthracnose-0196_jpg.rf.cc128f5849abd0ed4d5fc986e56d8ded.jpg',
    'Wheat black rust',
    '289_jpeg.rf.5ee1cb84fc9c0bbfef5683932c9690e3.jpg'
]

dataset = defaultdict(list)

current_label = None
for item in items:
    if item.lower().endswith(('.jpg', '.jpeg', '.png')):
        if current_label:
            dataset[current_label].append(item)
    else:
        current_label = item

for label, files in dataset.items():
    print(f"{label}: {files}")
