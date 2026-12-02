# Vienna Career Radar MVP

免费起步，无 API 密钥。当前自动采集是实验性链接发现器，不是完整招聘 API。4 个来源配置，其他机构为人工入口。UNjobs 是第三方，必须再核对官方公告。IIASA 包括 Laxenburg。不会绕过 robots.txt、登录或反爬限制；读取 robots.txt 失败时跳过。网站结构改变可能导致零结果。旧线索保留，不因抓取失败而删除，也不会自动认定仍开放。没有自动通知或 AI 资格判定；标题关键词仅用于排序。历史记录来自之前网页，未重新核实。

## 部署
1. GitHub 新建公开空仓库 `vienna-career-radar`。不要上传私人简历或密钥。
2. 解压本包，将内容（包括隐藏目录 `.github`）提交到仓库根目录。可用 GitHub Desktop 或 git；网页上传时确认 workflow 文件存在。
3. Settings → Pages → Deploy from a branch → main → /docs → Save。
4. Actions → Update radar → Run workflow。若未启用 Actions，先启用。若 push 被拒绝，检查仓库 Actions 写权限及分支保护。
5. 查看 Actions 日志及网页采集状态。每日 UTC 06:17 自动尝试，可能延迟；公开仓库长期无活动时定时任务可能被停用。
6. 本地预览：在项目目录执行 `python -m http.server 8000 --directory docs`，打开 http://localhost:8000 。

## 扩展
编辑 sources.json，每个来源必须验证链接结构、robots.txt 和条款。require_vienna 为 true 时标题或 URL 必须含驻地字样。动态页面可能需要合法 API 或其他适配器。当前没有逐站联网验收。部署后先手动运行并核查每个来源。所有未知资格均须人工阅读公告。
