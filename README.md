# Dan Zhu — personal academic website

单文件静态网站（`index.html`），可直接部署到 GitHub Pages。

## 文件
- `index.html` — 整个网站。论文排序：一作/共同一作/通讯的排最前，其次 featured、已发表、年份新的。研究方向、技术节点、论文分别在 `DIRS` / `TECHS` / `PAPERS` 三个列表里，改那里即可，框架图和论文卡片自动生成。
- `photo.jpg` — 头像；`framework.png` — 框架图中心插图。
- `figs/` — 论文配图。在论文里写 `img:"figs/文件名.png"`；多张图或视频写成列表 `img:["figs/a.mp4","figs/b.jpg"]`，会并排同时显示（最多建议 3 张），视频自动静音循环播放。支持 png / jpg / gif / mp4。
- `make_qr.py` — 生成名片用的高清二维码（SVG + PNG）。
- 自我介绍：在 `index.html` 里搜索 "Your introduction goes here" 替换，并删掉 `placeholder` 这个 class。

## 部署到 GitHub Pages
1. 注册 GitHub 账号，新建一个仓库，名字必须是 `<你的用户名>.github.io`，设为 Public。
2. 把本文件夹里的文件上传到仓库根目录（网页上 "Add file → Upload files" 即可）。
3. 几分钟后访问 `https://<你的用户名>.github.io`。

## 绑定自己的域名（可选，推荐）
1. 在 Cloudflare Registrar 或 Porkbun 买域名。
2. GitHub 仓库 → Settings → Pages → Custom domain 填入域名，勾选 Enforce HTTPS。
3. 在域名商处添加 DNS：`CNAME www → <用户名>.github.io`，以及根域名的 4 条 A 记录
   （185.199.108.153 / 109.153 / 110.153 / 111.153）。

## 名片二维码
```
pip install segno
python make_qr.py https://你的最终网址
```
网站页面底部的二维码会自动指向当前网址，无需手动更新。

## 身份自动切换
页面会在 2027-01-18 自动把头衔从 "NUS Research Fellow / Incoming SCUT" 切换为 "SCUT Associate Professor"，不用手动改。
