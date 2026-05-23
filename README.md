-->> CSRNet Crowd Counting using PyTorch

A deep learning project for crowd density estimation and crowd counting using CSRNet and the ShanghaiTech dataset.

Project Overview

This project uses CSRNet (Congested Scene Recognition Network) to estimate the number of people in crowded scenes by generating density maps instead of detecting individual persons.

The model predicts a density heatmap where:

Sum of all pixel values ≈ Total crowd count

Features

- Crowd counting using CSRNet
- Density map generation
- ShanghaiTech dataset support
- Visualization of head annotations
- PyTorch implementation
- Training and inference scripts
- Crowd heatmap visualization

Technologies Used

- Python
- PyTorch
- OpenCV
- NumPy
- Matplotlib
- SciPy
- PIL

Dataset

This project uses the ShanghaiTech Crowd Counting Dataset.

Dataset structure:

dataset/
│
├── part_A_final/
│   ├── train_data/
│   └── test_data/
│
└── part_B_final/
    ├── train_data/
    └── test_data/

Project Structure

CSRNet_Project/
│
├── dataset/
├── models/
│   └── csrnet.py
│
├── utils/
│   ├── density_map.py
│   └── dataset.py
│
├── train.py
├── predict.py
├── testmat.py
├── requirements.txt
└── README.md

Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/CSRNet_Project.git
```

Move into project folder:

```bash
cd CSRNet_Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Required Libraries

```bash
pip install torch torchvision
pip install opencv-python
pip install scipy
pip install matplotlib
pip install pillow
pip install numpy
```
Training

Run:

```bash
python train.py
```
Prediction

Run:

```bash
python predict.py
```
Annotation Visualization

Run:
This displays:
- crowd image
- head annotations
- people count

Sample Workflow

Image
↓
Head Annotations
↓
Density Map Generation
↓
CSRNet Model
↓
Predicted Density Map
↓
Crowd Count

Future Improvements

- Real-time webcam crowd counting
- FastAPI deployment
- Streamlit web app
- Model optimization
- Custom dataset training

Applications

- Smart city surveillance
- Crowd monitoring
- Event management
- Public safety systems
- Traffic analysis

Author
Vijay B

## License

This project is for educational and research purposes.
