from torchvision import datasets, transforms

# 把数据下到本地 data 文件夹；download=True 会自动从官方镜像拉取
train = datasets.MNIST(
    root="/Users/zhangaobo/Desktop/python/pytorch/速通版/mnist/data",
    train=True,
    download=True,
    transform=transforms.ToTensor(),
)
test = datasets.MNIST(
    root="/Users/zhangaobo/Desktop/python/pytorch/速通版/mnist/data",
    train=False,
    download=True,
    transform=transforms.ToTensor(),
)
print("训练集：", len(train), "张")
print("测试集：", len(test), "张")
