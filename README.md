# TypeWords 德语学习版

这个版本使用 TypeWords 原版单词和文章练习界面，配有 Schritte plus Neu A1.1、A1.2 共 14 课的自编德中练习。

[打开德语练习网站](https://zongluoxie-ux.github.io/typewords/)

## 修改一课

1. 编辑 [course/lessons.json](course/lessons.json)，找到对应课的词汇 `words`、逐句对照的对话 `articles` 或语法填空 `grammar`。
2. 在 GitHub 网页提交此文件后，GitHub Actions 会自动生成练习数据并更新网站。
3. 本地开发时，在项目目录运行 `python3 course/rebuild.py`，更新词库、目录和补充练习页。
4. 将课程数据和生成的改动一起提交到 Git。

Mac 首次启动需要 npm 和网络。双击「启动 TypeWords.command」即可运行。个人教材页和提取文本保存在本机离线包的 `public/schritte/private/`，Git 会忽略这个目录。换电脑后可从自己的离线包复制这个目录，恢复原书阅读。

上游项目为 [zyronon/TypeWords](https://github.com/zyronon/TypeWords)，基线为 `1bcc2a2c0a169b37bea26b73f5a46a91d803558f`。项目许可见 [LICENSE](LICENSE)。
