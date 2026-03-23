# App潜在数据共享行为智能挖掘

## Intelligent mining of App potential data sharing behavior

**上海交通大学—密码分析与大数据安全实验室（负责人：邱卫东教授）**

## 简介

移动应用软件成为人们日常生活的重要组成部分，但同时也带来了数据隐私安全风险。一些App将用户数据通过后台分享给第三方，或者从第三方获得用户数据，进行精准的个性化推荐。由于这种数据共享渠道的隐蔽性，在当前监管体系下难以被有效追踪。针对这一问题，本研究设计实现了一种自动化检测App之间潜在数据共享行为的智能挖掘方案。我们构建了基于自动化测试的检测框架，通过模拟用户行为，利用关键词注入用户偏好数据，然后收集个性化推荐界面截图。我们引入基于人工智能模型的信息提取和关联性分析技术，利用OCR模型、多模态视觉大模型和大语言模型，完成了对App截图中的文本信息和图像内容的智能提取和理解，实现对关键词和图像内容描述之间的关联性判断。我们构建了App数据共享行为的网络结构，为App数据共享行为的自动化检测提供了新的解决方案。

## 文件结构

- `main.py`: 程序入口，任务调度
- `inject.py`: 目标数据注入
- `detect.py`: 个性化推荐页面收集
- `ocr.py`: 光学字符识别
- `iu.py`: 图像内容理解
- `check_ocr.py`: 关键词搜索匹配
- `find_relation.py`: 语义关联性判断
- `check_relation.py`: 语义关联性结果写入
- `assess_relation.py`: 检测结果评估验证
- `datastat.py`: 检测结果数据统计
- `draw.py`: 绘制数据共享网络图

## 引用

如果该项目对您的研究有帮助，请考虑引用：

```BibTex
BibTex
@misc{liu2026intelligent,
  author       = {Fanjia Liu and Yuxin Chen and Yangde Wang and Peng Tang and Weidong Qiu},
  title        = {Intelligent mining of App potential data sharing behavior},
  howpublished = {\url{https://github.com/Suvanka/AppDS},
  year         = {2026},
  note         = {GitHub repository}
}

GB/T 7714
刘凡嘉, 陈裕鑫, 王杨德, 唐鹏, 邱卫东. App潜在数据共享行为智能挖掘[EB/OL]. GitHub, 2026[2026-03-20]. https://github.com/Suvanka/AppDS.
```
