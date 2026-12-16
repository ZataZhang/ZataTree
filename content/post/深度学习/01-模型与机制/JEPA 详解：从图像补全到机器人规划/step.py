import copy
import torch
from torch import nn
from torch.nn import functional as F

torch.manual_seed(7)
B, N, D = 2, 16, 32
x = torch.randn(B, N, 3 * 8 * 8)  # 两张图，各 4×4 个 RGB patch
target = torch.tensor([5, 6, 9, 10])
visible = torch.tensor([i for i in range(N) if i not in target])
pos = torch.randn(1, N, D)  # 简化为固定的位置向量

def block():
    return nn.TransformerEncoderLayer(D, 4, 64, dropout=0, batch_first=True)

online = nn.Sequential(nn.Linear(x.size(-1), D), block())
teacher = copy.deepcopy(online).requires_grad_(False)
predictor = nn.Sequential(block(), nn.Linear(D, D))
mask = nn.Parameter(torch.zeros(1, 1, D))
params = [*online.parameters(), *predictor.parameters(), mask]
opt = torch.optim.AdamW(params, lr=1e-3)

def encode(net, data, ids):
    return net[1](net[0](data[:, ids]) + pos[:, ids])

def predict(data):
    context = encode(online, data, visible)
    queries = mask.expand(B, len(target), D) + pos[:, target]
    tokens = torch.cat([context, queries], dim=1)
    return predictor(tokens)[:, len(visible):]

with torch.no_grad():
    full = encode(teacher, x, torch.arange(N))
    y = F.layer_norm(full, (D,))[:, target]
    changed = x.clone()
    changed[:, target] = 0
    torch.testing.assert_close(predict(x), predict(changed))

pred = predict(x)
assert pred.shape == y.shape == (B, 4, D)
loss = F.smooth_l1_loss(pred, y)
opt.zero_grad()
loss.backward()
assert all(p.grad is None for p in teacher.parameters())
assert online[0].weight.grad.norm() > 0 and mask.grad.norm() > 0
opt.step()
with torch.no_grad():
    for t, s in zip(teacher.parameters(), online.parameters()):
        t.lerp_(s, 0.01)  # 0.99 * 旧教师 + 0.01 * 新学生
print(pred.shape, loss.item())
