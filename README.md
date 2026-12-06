# 地图摄影月历

一个可随 Git 仓库分发的 Codex 项目技能。用自己的照片、器材信息和拍摄点附近的地理线稿制作竖版月历，输出裁切尺寸预览和四边 3 mm 出血的送印 JPG。

在 Codex 中打开仓库，要求「用 photo-map-calendar 把这张照片做成 2027 年 12 月的月历，同时输出送印版」。也可以将 [.agents/skills/photo-map-calendar](.agents/skills/photo-map-calendar/SKILL.md) 所在的技能目录复制到其他项目的同一位置。

## 成品预览

| 6 月 · 三峰神社 | 9 月 · 东京涩谷 | 12 月 · 成都天府商务区 |
| :---: | :---: | :---: |
| [![六月月历，雾中石像](docs/previews/june.webp)](docs/previews/june.webp) | [![九月月历，涩谷街头的红色跑车](docs/previews/september.webp)](docs/previews/september.webp) | [![十二月月历，天空下的塔吊与蓝色路牌](docs/previews/december.webp)](docs/previews/december.webp) |

点击单张可放大查看。留意右下角逐渐淡入纸色的地图，以及每个月从照片中选取的周末数字颜色。

## 手动渲染

安装 Python 3.9 或更新版本，在仓库根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python .agents/skills/photo-map-calendar/scripts/render.py private/month.json
```

先创建 private 目录，将 [示例配置](example.json) 复制为 private/month.json。把处理好的照片和无地名线稿放在配置旁，替换示例值。示例中的地点、坐标和器材值仅演示格式。所有输入和输出路径均以配置文件为基准。省略 print_output 即只导出裁切版。DNG 解码、EXIF 核对、地理线稿准备和选色由技能工作流程完成，渲染器接收准备好的素材。

Windows 默认使用 Times New Roman 和宋体。其他平台请设置环境变量 CALENDAR_SERIF_FONT 和 CALENDAR_CJK_FONT，指向本机有权使用的衬线字体文件，中文字体须包含大写月份。替换字体后请检查字宽。

## 印刷尺寸

裁切版为 900 × 1800 px，300 dpi 对应 76.2 × 152.4 mm。送印版为 972 × 1872 px，四边各镜像延展 36 px（约 3.05 mm）。按原尺寸交付，裁切线位于送印图向内 36 px 处。成品字号与星期排布见技能说明。

仓库附带缩小的成品预览。个人原片、真实坐标配置及送印文件请放在 private/ 或 outputs/ 下。
