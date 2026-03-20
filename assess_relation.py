import os
import random
from config import rel_directory

SAMPLE_SIZE = 300
rel_pro_dir = 'deprecated\detect_relation_processed'

def access_result():
    rel_files = os.listdir(rel_pro_dir)
    rel_non_zero = []
    for rel in rel_files:
        with open(os.path.join(rel_pro_dir, rel), 'r', encoding='utf-8') as f:
            if (f.read()[0] != '0'):
                rel_non_zero.append(rel)
    rel_files = random.sample(rel_non_zero, SAMPLE_SIZE)
    for rel in rel_files:
        with open(os.path.join(rel_pro_dir, rel), 'r', encoding='utf-8') as f:
            content = f.read()
            with open(os.path.join(rel_directory, rel), 'r', encoding='utf-8') as f:
                if (f.read()[0] == '0'):
                    with open('sample.txt', 'a', encoding='utf-8') as f:
                        f.write(f'{rel},\toutput: {content},\t groundtruth: 0\n')
                        

def calculate_indicators():
    '''
    TP:  ground truth: 1, prediction: 1 (SAMPLE_SIZE - FP)
    TN:  ground truth: 0, prediction: 0 (SAMPLE_SIZE - FN)
    FP:  ground truth: 0, prediction: 1 (in sample.txt)
    FN:  ground truth: 1, prediction: 0 (in sample.txt)
    '''
    FP = 0
    FN = 0
    with open('sample.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines:
            if ('output: 0' in line):
                FN += 1
            elif ('groundtruth: 0' in line):
                FP += 1
    TP = SAMPLE_SIZE - FP
    TN = SAMPLE_SIZE - FN
    print(f'TP: {TP}    TN: {TN}    FP: {FP}    FN: {FN}')
    accuracy = (TP + TN) / (TP + TN + FP + FN)
    precision = TP / (TP + FP)
    recall = TP / (TP + FN)
    f1 = 2 * precision * recall / (precision + recall)
    print(f'accuracy: {accuracy:.4f}\nprecision: {precision:.4f}\nrecall: {recall:.4f}\nf1 score: {f1:.4f}')


if __name__ == '__main__':
    calculate_indicators()
