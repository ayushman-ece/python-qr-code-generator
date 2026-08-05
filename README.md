# 📱 Python QR Code Generator

A simple Python project that generates a QR code from text or any other data using the **qrcode** library.

This beginner-friendly project demonstrates how QR codes can be created and saved as image files using Python.

## 🚀 Features

- Generate QR codes using Python
- Convert text into a QR code
- Save the generated QR code as a PNG image
- Simple and beginner-friendly code
- Easy to customize with your own text, URL, or other data

## 📁 Project Structure

```text
python-qr-code-generator/
│
├── main.py
├── qrcode.png
└── README.md
```

## 🛠️ Requirements

- Python 3.x
- qrcode library
- Pillow

Install the required package using:

```bash
pip install qrcode[pil]
```

## 💻 Code

```python
import qrcode

data = "Code with Toushif"

qr = qrcode.make(data)

qr.save("qrcode.png")

print("QR code created successfully")
```

## ▶️ How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or another code editor.
3. Install the required library:

```bash
pip install qrcode[pil]
```

4. Run the Python program:

```bash
python main.py
```

5. After running the program, a new file named `qrcode.png` will be generated.

## 📌 Example

Input:

```text
Code with Toushif
```

Output:

```text
qrcode.png
```

The generated image contains a QR code representing the provided text.

## 🔧 Customization

You can generate a QR code for any text or URL by changing:

```python
data = "Code with Toushif"
```

For example:

```python
data = "https://github.com/"
```

## 🧰 Technologies Used

- Python
- qrcode
- Pillow

## 🎯 Purpose

This project was created to practice Python and learn how external Python libraries can be used to generate QR codes and image files.

## 📄 License

This project is open-source and available for educational purposes.