import sys
from PIL import Image
from torchvision import transforms
import torch

model = torch.jit.load("model/traced_model.pt")
model.eval()

preprocess = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor()
])


def predict(image_path):
    image = Image.open(image_path).convert("RGB")
    input_tensor = preprocess(image).unsqueeze(0)
    with torch.no_grad():
        output = model(input_tensor)
        topk_values, topk_indices = torch.topk(output, k=3, dim=1)
        print(f"🧠 Predicted top 3 class IDs: {topk_indices.squeeze().tolist()}")


if __name__ == "__main__":
    predict(sys.argv[1])
