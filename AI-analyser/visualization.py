import matplotlib.pyplot as plt

def plot_distribution(df):
    plt.hist(df["Similarity"], bins=5)
    plt.title("Similarity Score Distribution")
    plt.xlabel("Similarity")
    plt.ylabel("Frequency")
    plt.show()