# JNUverse · 暨南大学番禺校区
**v0.1 · 2024 规划示意白模**  |  Blender 5.2 + Unreal Engine 5.7

![番禺校区规划体块预览](Panyu.png)

个人建模练习，与学校官方无关。以公开图纸推算空间关系，包含规划建筑。场景为平地，未核验竣工现状，不能用于导航或工程测量。

## 运行
- Windows 下将本仓库与 UE_5.7 放在同级目录，安装 UE C++ 构建工具，双击 Play.cmd。首次启动自动编译。修改 C++ 后运行 Build.cmd。
- 使用运行时生成的几何体，编辑器打开空白 Entry 地图属正常情况，进入游戏后加载 Data/scene.txt。尚未打包。
- 1 俯瞰，2 到 4 切换到桥面、湖岸和北部宿舍区。WASD 移动，鼠标转向，Shift 加速，F 飞行或落地，Q 降低，E 升高。水面是可行走的占位平面。
- 运行 python layout.py 重算 Data/campus.json，再运行 blender -b --factory-startup -P generate.py 重建 Panyu.blend、Panyu.png 和 Data/scene.txt。也可以直接执行第二步读取已有 JSON。生成会覆盖同名输出，请把手工编辑另存。

## 数据依据
- [广州市规划和自然资源局 2024 年 8772 号公示](https://ghzyj.gz.gov.cn/attachment/7/7638/7638834/9772735.pdf) 的 2048×1448 预览图，手工简化勾绘。按 210 m 约 137 px 换算，原点 (1250,730)。JSON 和 Blender 为东 X、北 Y、高 Z，单位米。UE 交换水平轴并换算到厘米。未作地理配准。
- [2024 年 4639 号公示](https://ghzyj.gz.gov.cn/attachment/7/7666/7666333/9876252.pdf) 标注 T6、T7 主体 16 层 59.9 m、侧翼 14 层 52.5 m。橙色表示采用该高度，平面仍为近似。白色体块高度估算，体块数不等于楼栋数。道路宽度、桥面、球场与配色为示意。
- 后续核对 [校区地图](https://www.jnu.edu.cn/2569/list.htm)、[T9](https://ghzyj.gz.gov.cn/attachment/7/7642/7642327/9783925.pdf) 和 [教学科研 A 组团](https://ghzyj.gz.gov.cn/attachment/7/7719/7719582/9974655.pdf)。尚未引入 OSM、实景摄影和地形高程。

