from paddleocr import PaddleOCR
ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False)


result = ocr.predict(
    input=r"C:\Users\paul\Downloads\sample-for-OCR-operation.png")


for res in result:
    res.print()
   