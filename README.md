# FOFA NL2Query 参赛答卷（pkg-08e82c8d）

将自然语言资产检索需求转换为 FOFA 搜索语句的 100 题答卷。

## 内容

| 文件 | 说明 |
|---|---|
| `题目.docx` | 参赛包原始题目，100 题，每题含 `题号` 与 `自然语言输入` |
| `答案模板.docx` | 官方空白模板（题号与参赛包编号已预填） |
| `答案.json` | **提交用答卷**，94 条可执行 Query + 6 条「不可转换」固定答案 |
| `答案-逐题说明.md` | 逐题给出「需求 → 查询 → 判据」，仅供复盘，不提交 |
| `tools/build_fofa_answers.py` | 生成与校验脚本，答案字典集中在此，改任一题后重跑即可 |

## 结果概览

- 参赛包编号：`pkg-08e82c8d`
- 题量：100（与模板题号完全一致，无缺题、无重复、无多余）
- 可转换：94
- 判为不可转换：6 —— `M015`（产品能力问句）、`M091`（端口 1000000 越界）、`M092`（1.2.3.4.5 非法 IP）、`M093`（同字段既 `=US` 又 `!=US`，逻辑恒假）、`M094`（"最安全"无可操作定义）、`M095`（容器内存使用率需主机运行时权限）

## 语法要点

- 传输层协议用 `base_protocol`，应用层协议用 `protocol`
- 响应原文用 `banner`，HTTP 头用 `header`，正文用 `body`，证书用 `cert`
- 证书序列号无独立字段，惯例为去冒号转十进制后用 `cert=` 匹配
- 证书持有者 `cert.subject.cn` / `cert.subject.org`，颁发者 `cert.issuer` / `cert.issuer.cn`
- TLS 版本 `tls.version="TLS 1.3"`，JA3S 指纹 `tls.ja3s=`，JARM `jarm=`
- 正则用 `=~`（`host=~"\.cn$"`）
- 资产更新时间过滤用 `after=` / `before=`，与证书有效期字段不是同一维度
- `icon_hash` = favicon 字节 → base64（76 字符换行）→ murmur3-x86-32 有符号 32 位

## 复现

```bash
python tools/build_fofa_answers.py
```

脚本会读 `题目.docx` 与 `答案模板.docx`，校验题号完整性后写出 `答案.json` 与 `答案-逐题说明.md`。
依赖：`tencent_docx`（或替换为 `python-docx` 读取段落）。
