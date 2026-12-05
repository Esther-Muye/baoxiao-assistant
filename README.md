报销小助手
装进 AI Agent 里的报销操作规程：把散落的发票、水单、行程单，整理成一份能直接上传 OA 的清单。
支持读取 SKILL.md 的 Agent（Claude Code、WorkBuddy、Codex 等）。
功能
- 业务招待费：识别餐饮发票，关联水单和照片，记录用餐人数与招待对象，按周期合计。
- 差旅费用：从出差申请读城市、日期、天数；无申请单时按客票和行程推定并标注「按票据推定」。机票、高铁票、酒店归入差旅凭证，不抵交通补贴。
- 交通补贴：<10 天 ¥800，≥10 天 ¥1,600，固定额度不按天累加。追踪加油/打车/停车/充电/地铁票，自动算差额。
- 命名归档：统一改成 日期-地点-金额-资料类型，凭证留在原目录，只改名不搬家。
- 生成清单：周期、招待费合计、差旅合计、补贴标准、票据合计、差额、待补项。
使用
git clone https://github.com/Esther-Muye/baoxiao-assistant.git reimbursement-assistant
放进 Agent 的 skills 目录（Claude Code: ~/.claude/skills/，WorkBuddy: ~/.workbuddy/skills/），然后说「帮我报销」。
规则
项目
规则
报销周期
上月 26 日 – 本月 25 日；滴滴票可往前推 3 个月
补贴档位
<10 天 ¥800，≥10 天 ¥1,600
高铁票
乘车日期-出发站-到达站-金额-高铁票.pdf
餐饮发票
开票日期-城市+商户简称-金额-发票.pdf
安全约束：改名不复制、改前先备份、重复件移入 重复件/ 不删除、识别不出就标 ⚠️ 待确认而不是猜、图片日期看水印（文件名时间戳是下载时间）、门店招牌 ≠ 开票主体。
结构
SKILL.md                 技能主体：触发条件、工作流、规则
agents/openai.yaml       OpenAI 侧界面描述
references/数据结构.md     字段、补贴规则、命名示例
scripts/rename_files.py  就地改名，拒绝覆盖同名文件
脚本可单独用：
python scripts/rename_files.py "/path/to/原始发票.pdf" 20260410 "武汉黄狮海湾" 165 发票
换公司怎么改
改 SKILL.md 的周期与补贴标准、references/数据结构.md 的规则表与命名示例，工作流和脚本可复用。
MIT License。
