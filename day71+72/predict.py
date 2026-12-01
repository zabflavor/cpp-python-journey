import torch
import torch.nn as nn
from PIL import Image
from torchvision import transforms

# 1. 网络结构：和 train_minimal.py 里的 Net 一模一样，一个字都不能差
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(784, 10)

    def forward(self, x):
        x = x.view(x.size(0), -1)       # 摊平：(batch,1,28,28) → (batch,784)
        return self.fc(x)

# 2. 加载训练好的参数（三件套：load → eval → no_grad）
model = Net()
model.load_state_dict(torch.load("mnist.pth", map_location="cpu"))
model.eval()

# 3. 读一张图片 → 转成模型能吃的形状
img = Image.open("test_digit.png").convert("L")   # 填空3：换成图片路径；L = 灰度
img = transforms.ToTensor()(img)            # PIL → Tensor，像素 0-255 变成 0-1
img = img.unsqueeze(0)                      # 补 batch 维：(1,28,28) → (1,1,28,28)

# 4. 推理：不算梯度，取 10 个分数里最大的那个
with torch.no_grad():
    out = model(img)                        # out 形状是 (1, 10)
    pred = out.argmax(dim=1).item()

print("预测数字：", pred)
