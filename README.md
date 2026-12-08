#  AI Vision Projects | مشاريع الرؤية الحاسوبية

أربعة مشاريع تشرح مفهوم **الرؤية بالذكاء الاصطناعي (Computer Vision)** باستخدام Python وOpenCV وMediaPipe.

Four beginner-friendly computer vision projects built with Python, OpenCV and MediaPipe.

---

##  المشاريع | Projects

| # | المشروع | الوصف | الملف |
|---|---------|-------|-------|
| 1 | Finger Counting | عدّ الأصابع المرفوعة أمام الكاميرا باستخدام MediaPipe Hands | [`finger_counting.py`](finger_counting/finger_counting.py) |
| 2 | People Detection | اكتشاف الوجوه وعدّ الأشخاص في الكاميرا باستخدام MediaPipe | [`face_detection.py`](people_detection/face_detection.py) |
| 3 | Object Recognition | التعرف على الأشياء (80 فئة) بنموذج SSD MobileNet V3 المدرَّب على COCO | [`object_recognition.py`](object_recognition/object_recognition.py) |
| 4 | Color Detection | اكتشاف لون النقطة التي في منتصف الكاميرا عبر فضاء HSV | [`color_detection.py`](color_detection/color_detection.py) |

##  التقنيات | Tech Stack

- Python 3.8 – 3.11
- [OpenCV](https://opencv.org/)
- [MediaPipe](https://developers.google.com/mediapipe)
- NumPy

##  التثبيت | Installation

```bash
git clone https://github.com/b-Ibrahem-07/ai-vision-projects.git
cd ai-vision-projects
pip install -r requirements.txt
```

## التشغيل | Usage

```bash
# 1) عدّ الأصابع
python finger_counting/finger_counting.py

# 2) اكتشاف الأشخاص (الوجوه)
python people_detection/face_detection.py

# 3) التعرف على الأشياء - كاميرا
python object_recognition/object_recognition.py
#    أو على صورة
python object_recognition/object_recognition.py person.png

# 4) اكتشاف اللون
python color_detection/color_detection.py
```

- اضغط **ESC** للخروج من نافذة الكاميرا.
- إذا لم تعمل الكاميرا، غيّر قيمة `CAMERA_INDEX` في أعلى الملف من `0` إلى `1`.

##  هيكل المشروع | Structure

```
├── finger_counting/
│   └── finger_counting.py
├── people_detection/
│   └── face_detection.py
├── object_recognition/
│   ├── object_recognition.py
│   └── models/            # SSD MobileNet V3 + coco.names
├── color_detection/
│   └── color_detection.py
├── requirements.txt
├── LICENSE
└── README.md
```

##  ملاحظات | Notes

- عدّ الإبهام يعمل بشكل أفضل مع اليد اليمنى وباطن الكف مواجه للكاميرا.
- دقة اكتشاف اللون تتأثر بالإضاءة.

##  الترخيص | License

MIT License — راجع ملف [LICENSE](LICENSE).
