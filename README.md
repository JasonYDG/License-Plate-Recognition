# 🚗 Chinese License Plate Recognition System

An intelligent license plate recognition system based on MiniCPM-V-4.5, automatically monitoring folders and recognizing Chinese license plates with real-time CSV reporting.

## ✨ Features

- 🔍 **Real-time Monitoring** - Automatically detects new images in the input folder
- 🎯 **High Accuracy** - Powered by MiniCPM-V-4.5 multimodal AI model
- 🇨🇳 **Chinese Plates** - Supports all Chinese provincial license plates
- 📊 **CSV Reports** - Generates detailed recognition reports
- 🚙 **Multiple Types** - Blue plates (regular), Green plates (NEV), Yellow plates (commercial)
- 🖼️ **Multi-format** - Supports JPG, PNG, BMP, TIFF, WebP
- ⚡ **Batch Processing** - Process multiple images at once
- 🔄 **No Duplicates** - Prevents reprocessing the same files

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- CUDA-compatible GPU (recommended)
- At least 8GB RAM (16GB recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/chinese-license-plate-recognition.git
   cd chinese-license-plate-recognition
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   If you encounter dependency conflicts, run:
   ```bash
   python fix_dependencies.py
   ```

3. **Start monitoring**
   ```bash
   python license_plate_monitor.py
   ```

4. **Add images**
   - Place license plate images in the `input/` folder
   - Results will be automatically saved to `output/license_plates.csv`

## 📁 Project Structure

```
chinese-license-plate-recognition/
├── input/                    # Place your license plate images here
├── output/                   # Generated CSV reports
│   └── license_plates.csv   # Recognition results
├── license_plate_monitor.py  # Main monitoring program
├── batch_process.py         # Batch processing script
├── fix_dependencies.py      # Dependency fix utility
├── start_monitor.bat        # Windows startup script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🎯 Usage

### Real-time Monitoring Mode

```bash
python license_plate_monitor.py
```

The program will:
1. Monitor the `input/` folder for new images
2. Automatically recognize license plates using AI
3. Save results to `output/license_plates.csv`
4. Display real-time progress in the console

### Batch Processing Mode

```bash
python batch_process.py
```

Process all existing images in the `input/` folder at once.

## 📊 CSV Output Format

| Column | Description | Example |
|--------|-------------|---------|
| 序号 | Record ID | 1 |
| 文件名 | Image filename | car001.jpg |
| 车牌号码 | License plate number | 京A12345 |
| 车牌类型 | Plate type | 蓝牌 |
| 置信度 | Confidence level | 高 |
| 识别时间 | Recognition timestamp | 2025-09-03 12:30:45 |
| 文件大小(KB) | File size | 245.6 |
| 图片尺寸 | Image dimensions | 1920x1080 |
| 备注 | Notes | 自动识别 |

## 🎨 Supported License Plate Types

### 🔵 Blue Plates (Regular Vehicles)
- Format: `京A12345`
- Examples: 京A12345, 沪B67890, 粤C98765

### 🟢 Green Plates (New Energy Vehicles)
- Format: `京AD12345`
- Examples: 京AD12345, 沪AF67890, 粤AG98765

### 🟡 Yellow Plates (Commercial Vehicles)
- Format: `京A12345`
- Examples: 京A12345, 沪B67890, 粤C98765

## 🔧 Configuration

### Adjust Monitoring Interval
Edit `license_plate_monitor.py` line 200:
```python
time.sleep(2)  # Change to desired seconds
```

### Modify Recognition Accuracy
Edit `license_plate_monitor.py` line 85:
```python
temperature=0.1  # Lower = more accurate, Higher = more creative
```

## 🛠️ Troubleshooting

### Model Loading Issues
```bash
python fix_dependencies.py
```

### Low Recognition Accuracy
- Ensure high image quality
- License plate should be clearly visible
- Avoid strong reflections or shadows
- Front-facing angle works best

### CSV Encoding Issues
- Open with UTF-8 encoding in Excel
- Use text editors like VS Code or Notepad++

## 📈 Performance Tips

1. **Image Quality**: Use high-resolution images for better results
2. **Lighting**: Avoid strong reflections and shadows
3. **Angle**: Front-facing shots work best
4. **File Naming**: Use meaningful filenames for easier management
5. **GPU**: Enable CUDA for faster processing

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [MiniCPM-V-4.5](https://huggingface.co/openbmb/MiniCPM-V-4_5) - The powerful multimodal AI model
- [Transformers](https://github.com/huggingface/transformers) - Hugging Face Transformers library
- [PyTorch](https://pytorch.org/) - Deep learning framework

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/chinese-license-plate-recognition/issues) page
2. Create a new issue with detailed information
3. Include error messages and system information

## 🌟 Star History

If this project helps you, please consider giving it a star! ⭐

---

**Made with ❤️ for the Chinese automotive community**