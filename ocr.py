import os
from paddleocr import PaddleOCR, draw_ocr
from config import img_directory, ocr_directory

ocr = PaddleOCR(use_angle_cls=True, lang="ch")

def get_area(box):
    x1, y1 = box[0]
    x2, y2 = box[2]
    return (x2 - x1) * (y2 - y1)    


def process_ocr(img_dir = img_directory, ocr_dir = ocr_directory):
    img_files = os.listdir(img_dir)
    for img in img_files:
        img_path = os.path.join(img_dir, img)
        txt_path = os.path.join(ocr_dir, img[:-4] + '.txt')
        result = ocr.ocr(img_path)[0]
        with open(txt_path, 'w', encoding='utf-8') as f:
            if result is None:
                continue
            for line in result:
                if (line[1][1] < 0.8 or get_area(line[0]) < 1500 or line[1][0].isdigit()):
                    continue
                f.write(line[1][0] + '\n')
        print(f'OCR finished: {img}')


def draw_result(img_path):
    from PIL import Image
    result = ocr.ocr(img_path)[0]
    image = Image.open(img_path).convert('RGB')
    boxes = [line[0] for line in result]
    txts = [line[1][0] for line in result]
    scores = [line[1][1] for line in result]
    im_show = draw_ocr(image, boxes, txts, scores)
    im_show = Image.fromarray(im_show)
    im_show.save('result.png')


if __name__ == '__main__':
    process_ocr()
