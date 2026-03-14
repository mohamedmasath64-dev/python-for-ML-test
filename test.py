import pandas as pd
import numpy as np
class networkanlysis:
    def __init__(self, filename):
        self.filename = filename
        self.data = []
    def read_file(self):
        with open(self.filename, "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) == 2:
                    self.data.append(int(parts[0]))
                    self.data.append(int(parts[1]))
    def mean(self):
        return np.mean(self.data)
    def minimum(self):
        return np.min(self.data)
    def maximum(self):
        return np.max(self.data)
    def std_dev(self):
        return np.std(self.data)  
    def summary(self):
        print("Mean:", self.mean())
        print("Minimum:", self.minimum())
        print("Maximum:", self.maximum())
        print("Standard Deviation:", self.std_dev())
youtube = networkanlysis("com-youtube.all.cmty(1).txt.gz")
youtube.read_file()
