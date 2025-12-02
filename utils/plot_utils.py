import matplotlib.pyplot as plt


def plot_loss(losses):
    """Plot training loss curve.

    Args:
        losses (list[float]): Loss values per epoch.
    """
    plt.figure(figsize=(8, 5))
    plt.plot(losses, marker='o', color='blue')
    plt.title("Training Loss Curve")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
