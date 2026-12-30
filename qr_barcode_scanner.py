"""QR / barcode scanner studied during UI/UX internship at
Genius Automation Technologies — the idea behind GAT360 ERP's
Scan Drawing feature.

Reads an image, detects barcodes/QR codes, draws a box around each
one and prints its data and type.
"""

import cv2
from pyzbar.pyzbar import decode


def barcode_reader(image_path: str) -> None:
    img = cv2.imread(image_path)
    detected_barcodes = decode(img)

    if not detected_barcodes:
        print("Barcode Not Detected or your barcode is blank/corrupted!")
    else:
        for barcode in detected_barcodes:
            (x, y, w, h) = barcode.rect
            cv2.rectangle(img, (x - 10, y - 10), (x + w + 10, y + h + 10), (255, 0, 0), 2)

            if barcode.data:
                print(barcode.data)
                print(barcode.type)

    cv2.imshow("Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    image = "Img.jpg"
    barcode_reader(image)
