import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# 1. 读本地数据（已下好，不要重复下载）
train_data = datasets.MNIST(
    root="/Users/zhangaobo/Desktop/python/pytorch/速通版/mnist/data",
    train=True,
    download=False,
    transform=transforms.ToTensor(),)
loader = DataLoader(train_data, batch_size=64, shuffle=True)

# 2. 网络结构（predict.py 里要一模一样再写一遍，否则 load 报尺寸不匹配）
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(784, 10)

    def forward(self, x):
        x = x.view(x.size(0), -1)       # 摊平：(batch,1,28,28) → (batch,784)
        return self.fc(x)

model = Net()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

# 3. 训练 1 个 epoch（照抄即可，寒假再理解每行在干什么）
for images, labels in loader:
    out = model(images)
    loss = criterion(out, labels)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

# 4. 存参数
torch.save(model.state_dict(), "mnist.pth")
print("saved mnist.pth")
