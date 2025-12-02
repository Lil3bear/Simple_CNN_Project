import torch
import torchvision
import torchvision.transforms as transforms
from models.simple_cnn import SimpleCNN


def test_model():
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])

    testset = torchvision.datasets.CIFAR10(root='./data', train=False,
                                           download=True, transform=transform)
    testloader = torch.utils.data.DataLoader(testset, batch_size=64,
                                             shuffle=False)

    net = SimpleCNN()
    net.load_state_dict(torch.load('checkpoint.pth'))
    net.eval()

    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, labels in testloader:
            outputs = net(inputs)
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    print(f'✅ 测试集准确率：{100 * correct / total:.2f}%')
import torch
import torchvision
import torchvision.transforms as transforms
from models.simple_cnn import SimpleCNN

def test_model():
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])

    testset = torchvision.datasets.CIFAR10(root='./data', train=False,
                                           download=True, transform=transform)
    testloader = torch.utils.data.DataLoader(testset, batch_size=64,
                                             shuffle=False)

    net = SimpleCNN()
    net.load_state_dict(torch.load('checkpoint.pth'))
    net.eval()

    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, labels in testloader:
            outputs = net(inputs)
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    print(f'✅ 测试集准确率：{100 * correct / total:.2f}%')
