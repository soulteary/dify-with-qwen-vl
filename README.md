# Dify with Qwen2 VL

> Enable AI to quickly use Qwen VL Model, simply! (5th/100th)

![](https://github.com/soulteary/100-apps-plus-AI/raw/main/preview.jpg)

- More "+AI" Cases: https://github.com/soulteary/100-apps-plus-AI

- Article: https://soulteary.com/2024/08/20/understanding-video-content-using-dify-and-ai-large-models-qwen-2-vl-72b.html

## Credits

- https://github.com/langgenius/dify

## 本地验证

使用 Python 3.13 在独立虚拟环境运行以下命令。

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

测试使用合成帧，不连接 Dify。实际运行 `index4.py` 时，请先在环境中设置 `DIFY_API_KEY`，并为示例服务配置可验证的 HTTPS 证书。
