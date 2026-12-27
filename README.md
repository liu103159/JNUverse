# JNUverse · 暨南大学番禺校区
**v0.2 · 双桥与校园中轴**  |  Blender 5.2 + Unreal Engine 5.7

![双桥望向校园中轴](Axis.png)

## 航拍画面对照

- [xin航拍 · 2023/08/12](https://www.bilibili.com/video/BV1bh4y1S7QT/?t=37) 的 00:37 可见两座带栏杆、花箱的桥和红色树形雕塑，远处有白色拱门。01:25 从反方向看清横向道路、分段草坪及两侧步道。取消了 v0.1 中广场上的误判楼块。
- [2023/07/01 航拍](https://www.bilibili.com/video/BV11h411A7Eg/) 开头是校外过街设施。校方资料可参看[时间里的暨大](https://zsb.jnu.edu.cn/2024/0911/c3563a820505/page.htm)和[115 周年宣传片](https://zsb.jnu.edu.cn/2022/0406/c3563a689007/page.htm)，本版未据这两部宣传片推断尺寸。
- [二期宿舍交付公告](https://jjc.jnu.edu.cn/2026/1027/c4802a865579/page.htm) 及配图用于区分建设年代、参考色调。航拍早于新宿舍交付。立面采用重复模块，未逐栋核验。红树、草坪艺术品及树木均为简化示意，未拷贝视频或照片。
- detail.py 按照画面近似生成栏杆、花箱、灯、树、广场铺装和楼体细节。Data/campus.json 只包含底图，完整几何在 Panyu.blend 和 Data/scene.txt。桥面与湖面仍接近同一高度，尚无桥下空间。UE 实机表现待核验。

![番禺校区规划体块预览](Panyu.png)

个人建模练习，与学校官方无关。以公开图纸推算空间关系，包含规划建筑。场景为平地，未核验竣工现状，不能用于导航或工程测量。

## 运行
- Windows 下将本仓库与 UE_5.7 放在同级目录，安装 UE C++ 构建工具，双击 Play.cmd。首次启动自动编译。修改 C++ 后运行 Build.cmd。
- 使用运行时生成的几何体，编辑器打开空白 Entry 地图属正常情况，进入游戏后加载 Data/scene.txt。尚未打包。
- 1 俯瞰，2 到 4 切换到桥面、湖岸和北部宿舍区。WASD 移动，鼠标转向，Shift 加速，F 飞行或落地，Q 降低，E 升高。水面是可行走的占位平面。
- 运行 python layout.py 重算 Data/campus.json，再运行 blender -b --factory-startup -P generate.py 重建 Panyu.blend、Panyu.png、Axis.png 和 Data/scene.txt。也可以直接执行第二步读取已有 JSON。生成会覆盖同名输出，请把手工编辑另存。

## 数据依据
- [广州市规划和自然资源局 2024 年 8772 号公示](https://ghzyj.gz.gov.cn/attachment/7/7638/7638834/9772735.pdf) 的 2048×1448 预览图，手工简化勾绘。按 210 m 约 137 px 换算，原点 (1250,730)。JSON 和 Blender 为东 X、北 Y、高 Z，单位米。UE 交换水平轴并换算到厘米。未作地理配准。
- [2024 年 4639 号公示](https://ghzyj.gz.gov.cn/attachment/7/7666/7666333/9876252.pdf) 标注 T6、T7 主体 16 层 59.9 m、侧翼 14 层 52.5 m。T6 和 T7 暖黄色墙面采用该高度，平面仍为近似。白色体块高度估算，体块数不等于楼栋数。道路宽度、桥面、球场与配色为示意。
- 后续核对 [校区地图](https://www.jnu.edu.cn/2569/list.htm)、[T9](https://ghzyj.gz.gov.cn/attachment/7/7642/7642327/9783925.pdf) 和 [教学科研 A 组团](https://ghzyj.gz.gov.cn/attachment/7/7719/7719582/9974655.pdf)。尚未引入 OSM、实景摄影和地形高程。

