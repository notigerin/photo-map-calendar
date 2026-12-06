# 地图摄影月历

一个可随 Git 仓库分发的 Codex 项目技能。用自己的照片、器材信息和拍摄点附近的地理线稿制作竖版月历，输出裁切尺寸预览和四边 3 mm 出血的送印 JPG。

第一次使用？有 Codex 可以直接用中文描述想做的月历，见[用 Codex 做第一张](#用-codex-做第一张)。也可以在自己的电脑上[用 Python 手动制作](#用-python-手动制作)。

## 成品预览

| 6 月 · 三峰神社 | 9 月 · 东京涩谷 | 12 月 · 成都天府商务区 |
| :---: | :---: | :---: |
| [![六月月历，雾中石像](docs/previews/june.webp)](docs/previews/june.webp) | [![九月月历，涩谷街头的红色跑车](docs/previews/september.webp)](docs/previews/september.webp) | [![十二月月历，天空下的塔吊与蓝色路牌](docs/previews/december.webp)](docs/previews/december.webp) |

点击单张可放大查看。留意右下角逐渐淡入纸色的地图，以及每个月从照片中选取的周末数字颜色。

## 先下载项目

在 GitHub 仓库首页点击 **Code → Download ZIP**，下载后解压。打开能看到 `README.md`、`example.json` 和 `requirements.txt` 的那一层文件夹，下文称为「项目目录」。在里面新建一个叫 `private` 的文件夹，用来放自己的照片和输出。熟悉 Git 的用户也可以直接克隆仓库。

## 用 Codex 做第一张

1. 在 Codex 桌面端打开本地项目，选择刚才解压的**项目目录**，然后在这个项目里新建对话。月历技能已经放在仓库的 `.agents/skills/photo-map-calendar/` 下。如果尚未安装 Codex，可以先看[官方入门指南](https://developers.openai.com/codex/quickstart/)。
2. 把原片放进 `private`。可以给 DNG，或保留了拍摄信息的 JPG。准备好要做的**年份、月份**和**拍摄地点**。原片有 GPS 时可以直接用；也可以给经纬度、地图链接或街道地址。
3. 复制下面这段话，把文件名、年月和地点换成自己的。收到成品后先打开预览，检查主体是否完整、地图是否对准拍摄地点，再决定是否送印。

> 请用 $photo-map-calendar，把 private/my-photo.dng 做成 2027 年 12 月的竖版月历。拍摄地在成都天府商务区、天府大悦城附近，优先使用原片 GPS；如果只能按地址估算，请告诉我。保留画面上方的天空和下方的路牌，配色从照片里选。请读取实际器材参数，准备附近的无地名街区线稿，最后把预览图和四边 3 mm 出血的送印图都放进 private。

有现成的地图线稿时，把它也放进 `private`，在消息里写上文件名即可。想改构图，可以直接在同一对话说「十二月这张的路牌被裁掉了，保留下方的箭头，再给我一张预览」。想在另一个项目复用时，把整个 `.agents/skills/photo-map-calendar/` 复制到新项目的同一位置。[项目技能说明](.agents/skills/photo-map-calendar/SKILL.md)

## 用 Python 手动制作

这条路径在本机运行。你负责准备照片、地图和拍摄参数，脚本负责裁切、排版和导出。先安装 Python 3.9 或更新版本。[Python 下载](https://www.python.org/downloads/)

### 1. 准备三个文件

| 放进 `private/` 的文件 | 怎样准备 |
| --- | --- |
| `photo.jpg` | 选一张自己的照片。DNG 先用平时的修图软件按正确方向导出 JPG，尽量保留足够分辨率。 |
| `line-map.png` | 在可导出线稿的地图工具中定位拍摄点，关闭地名和图标，保留街道、步道或地形线。用浅底深线导出，按 583∶564 左右取景，让拍摄点落在地图右半部。按图源要求保留署名。 |
| `month.json` | 把项目目录里的 `example.json` 复制进来，改名为 `month.json`，再用文本编辑器打开。 |

### 2. 填写这一张的内容

在 [example.json](example.json) 的副本上修改，保留双引号、逗号和字段名。数字直接填，文字写在双引号里。

| 字段 | 填写方法 |
| --- | --- |
| `year`、`month` | 如 `2027` 和 `12`。星期和周末颜色会自动排好。 |
| `brand`、`model`、`lens_model`、`exposure` | 从原片信息面板抄下品牌、机型、镜头全名和实际曝光参数。曝光格式如 `43 mm   f/2   1/80 s   ISO 125`。未知项留空字符串 `""`。 |
| `location`、`longitude`、`latitude` | 地点按英文「区或县、市、国」填写。经度填 `longitude`，纬度填 `latitude`，西经和南纬用负数。地图图片需与这里的坐标相符。 |
| `accent`、`dark` | 从照片选一款强调色和一款深色，如 `#867542`、`#131d24`。第一次试做可以沿用示例配色。 |
| `photo`、`map_image`、`output`、`print_output` | 素材按上面的文件名放好即可沿用默认值。所有路径都从 `month.json` 所在目录算起。做下个月时更换输出文件名，避免覆盖。 |

### 3. 运行并查看结果

在**项目目录**打开终端。Windows 可以在文件资源管理器的地址栏输入 `powershell` 并回车，再逐行运行：

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .agents/skills/photo-map-calendar/scripts/render.py private/month.json
```

macOS 或 Linux 在终端进入项目目录后运行下面的命令。请先把两条字体路径换成本机实际存在的字体文件；中文字体需包含「壹、贰、叁」等月份用字。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export CALENDAR_SERIF_FONT="/你的字体目录/西文衬线字体.ttf"
export CALENDAR_CJK_FONT="/你的字体目录/中文宋体.ttc"
.venv/bin/python .agents/skills/photo-map-calendar/scripts/render.py private/month.json
```

按示例配置运行后，打开 **`private/calendar.jpg`** 看效果，**`private/calendar-bleed.jpg`** 是送印文件。只改配置时，重新运行最后一行即可。

**主体被裁掉？** 修改 `focus_x` 或 `focus_y`，数值在 0 到 1 之间，默认 0.5 居中。横向裁切时，减小 `focus_x` 能多保留左侧；纵向裁切时，增大 `focus_y` 能多保留下方。

**提示找不到文件或字体？** 找不到 `requirements.txt` 时，检查终端是否开在项目目录；找不到照片或地图时，检查 `private` 内文件名和扩展名。Windows 默认使用 Times New Roman 和宋体。若缺少宋体，可在当前 PowerShell 中设置 `$env:CALENDAR_CJK_FONT = "C:\实际路径\中文字体.ttc"` 再运行；西文字体同理，变量名为 `CALENDAR_SERIF_FONT`。

## 印刷尺寸

裁切版为 900 × 1800 px，300 dpi 对应 76.2 × 152.4 mm。送印版为 972 × 1872 px，四边各镜像延展 36 px（约 3.05 mm）。按原尺寸交付，裁切线位于送印图向内 36 px 处。成品字号与星期排布见技能说明。

仓库附带缩小的成品预览。个人原片、真实坐标配置及送印文件请放在 private/ 或 outputs/ 下。
