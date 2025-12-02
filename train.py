import csv
import os
import torch
import torchvision
import torchvision.transforms as transforms
import torch.nn as nn
import torch.optim as optim
from models.simple_cnn import SimpleCNN
from utils.plot_utils import plot_loss

def train_model(save_csv: bool = True, verbose: bool = False, save_per_batch: bool = False):
    print("✅ train_model() 已启动")
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])

    trainset = torchvision.datasets.CIFAR10(root='./data', train=True,
                                            download=True, transform=transform)
    trainloader = torch.utils.data.DataLoader(trainset, batch_size=64,
                                            shuffle=True)

    net = SimpleCNN()
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.SGD(net.parameters(), lr=0.001, momentum=0.9)

    losses = []
    per_batch_losses = []
    for epoch in range(5):
        running_loss = 0.0
        for inputs, labels in trainloader:
            optimizer.zero_grad()
            outputs = net(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
            if save_per_batch:
                per_batch_losses.append({
                    "epoch": epoch + 1,
                    "batch_loss": loss.item()
                })
            if verbose:
                print(f"Epoch {epoch+1}, batch loss: {loss.item():.4f}")
        avg_loss = running_loss / len(trainloader)
        losses.append(avg_loss)
        print(f'Epoch {epoch+1}, Loss: {avg_loss:.4f}')

    torch.save(net.state_dict(), 'checkpoint.pth')
    print("✅ 模型已保存为 checkpoint.pth")
    plot_loss(losses)
    # Save per-epoch losses to CSV for analysis
    if save_csv:
        csv_path = os.path.join(os.getcwd(), "losses.csv")
        try:
            with open(csv_path, mode="w", newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["epoch", "loss"])
                for i, l in enumerate(losses, start=1):
                    writer.writerow([i, l])
            print(f"📄 已保存每个 epoch 的 loss 到: {csv_path}")
        except Exception as e:
            print(f"⚠️ 无法保存 losses.csv: {e}")
    if save_per_batch and per_batch_losses:
        batch_csv = os.path.join(os.getcwd(), "losses_per_batch.csv")
        try:
            with open(batch_csv, mode="w", newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["epoch", "batch_loss"])
                for entry in per_batch_losses:
                    writer.writerow([entry["epoch"], entry["batch_loss"]])
            print(f"📄 已保存每个 batch 的 loss 到: {batch_csv}")
        except Exception as e:
            print(f"⚠️ 无法保存 losses_per_batch.csv: {e}")
