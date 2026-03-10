import os
import shutil
import re

source = "train"

stages = ["seedling","vegetative","flowering","maturity"]

for s in stages:
    os.makedirs(s, exist_ok=True)

for img in os.listdir(source):

    match = re.search(r'w(\d+)', img)

    if match:
        week = int(match.group(1))

        if week <= 3:
            dst = "seedling"
        elif week <= 7:
            dst = "vegetative"
        elif week <= 10:
            dst = "flowering"
        else:
            dst = "maturity"

        shutil.copy(os.path.join(source,img), os.path.join(dst,img))

print("Dataset sorted successfully.")