import csv
import re

vocab = []

with open("./raw/2000-most-common-dutch.csv") as file:
    reader = csv.reader(file)
    for row in reader:
        if row: # Exclude empty rows
            if row[0][-1].isnumeric(): # Exclude headings
                if " van " not in row[0]: # Exclude paging
                    match = re.search(r"^(\D+) \d+$", row[0])
                    if match:
                        vocab.append(match.group(1))

test_sample = vocab[:20]

with open("./cleaned/2000-words-dutch.csv", "w") as file: 
    writer = csv.writer(file)
    for word in vocab: 
        writer.writerow([word])
        
with open("./cleaned/test-sample.csv", "w") as file: 
    writer = csv.writer(file)
    for word in test_sample: 
        writer.writerow([word])

