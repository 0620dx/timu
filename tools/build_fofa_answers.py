# -*- coding: utf-8 -*-
"""生成 FOFA 参赛包 pkg-08e82c8d 的答卷与逐题说明。"""
import json, re, sys
sys.path.insert(0, r"E:\workbuddy2\2026-12-07-15-08-30")

PKG = "pkg-08e82c8d"
NA = "该需求不能直接转换为FOFA搜索语句"

A = {}
def put(qid, query, reason):
    A[qid] = (query, reason)

put("M001-S009", 'ip="20.247.40.92"', "单 IP 精确匹配用 ip=")
put("M002-S004", 'ip="124.255.254.0/24"', "ip 字段原生支持 CIDR 网段")
put("M003-S002", 'domain="zendesk.com"', "「主域」= domain（含其下所有子域）")
put("M004-S003", 'host="www.amazon.com"', "「网站名」= host（URL/Host 维度）")
put("M005-S004", 'domain="vpn"', "domain 为包含匹配，直接给关键词即可")
put("M006-S002", 'country="GB"', "国家用两位编码，英国=GB")
put("M007-S007", 'country="KR" && region="Gangwon-do"', "国家+行政区两级定位")
put("M008-S009", 'country="DE" && region="Bavaria" && city="Munich"', "国/州/市三级；München 在 FOFA 数据中为 Munich")
put("M009-S008", 'asn="4134"', "AS 号直接给数字，不带 AS 前缀")
put("M010-S009", 'country="NL" && cloud_name="Amazon"', "EC2/S3/Beanstalk 统一落到云厂商维度 cloud_name")
put("M011-S005", 'region="Hebei" && cloud_name="Huawei"', "「河北」是 region 而非 city；华为云=Huawei")
put("M012-S009", 'port="3000"', "合法端口，直接端口匹配")
put("M013-S003", '(title="Jenkins" || body="jenkins") && country!="CN" && after="2026-08-01"', "「更新时间之后」= after，非 cert 时间")
put("M014-S002", 'country="CN" && port="53"', "DNS 服务落在 53 端口")
put("M015-S001", NA, "问句是产品能力咨询，不是检索需求，无可执行 Query")
put("M016-S006", 'protocol="ssh" && port="22022"', "应用层协议+端口双约束")
put("M017-S001", 'base_protocol="tcp"', "「TCP 协议」是传输层，必须用 base_protocol 而非 protocol")
put("M018-S006", 'protocol="snmp"', "不限端口，只用协议字段")
put("M019-S010", 'protocol="memcached" && country="US"', "协议名小写；「地域」= country")
put("M020-S005", 'protocol="ftp" && base_protocol="tcp"', "「真正跑在 TCP 上」= 应用层 ftp 且传输层 tcp")
put("M021-S010", 'protocol="ssh" && banner="OpenSSH_10.4"', "「返回的信息」= banner（协议原始响应）")
put("M022-S007", 'country="JP" && app="HIKVISION"', "海康威视指纹名 HIKVISION")
put("M023-S002", r'host=~"^[a-z0-9]\.[a-z0-9]\.163\.com$"', "「恰好两级、每级一个字符」只能正则，=~ 为正则运算符")
put("M024-S005", 'version="10.0.0"', "不限定产品即只用 version 字段")
put("M025-S010", 'category="中间件"', "「连接应用与基础服务的中间层软件」= 中间件，走 product 分类字段")
put("M026-S002", 'body="NoSuchUpload"', "「网页正文」= body")
put("M027-S008", 'header="Content-Security-Policy-Report-Only"', "「响应信息中的头」= header")
put("M028-S011", 'status_code="308" && type="subdomain"', "「网站类资产」= type=subdomain")
put("M029-S010", 'banner="SSH-2.0-OpenSSH_6.1"', "「响应信息」= banner")
put("M030-S003", 'header="Set-Cookie: PHPSESSID"', "头字段按原文「名: 值」形式匹配")
put("M031-S009", 'js_name="jquery.min.js"', "「引用某 js 文件」有专用字段 js_name")
put("M032-S010", 'country="NL" && city="Amsterdam" && port="554" && banner="200 OK"', "「200 OK 是服务返回的文本」，故走 banner 而非 status_code")
put("M033-S003", 'cert.issuer="GlobalSign" && cert.is_valid=true', "「签发组织」= cert.issuer；「没过期」= cert.is_valid=true")
put("M034-S007", 'cert.subject.cn="apple.com" && domain!="apple.com"', "持有者名称= cert.subject.cn；「域名不是」= domain!=")
put("M035-S010", 'cert="TrustAsia"', "「证书全文」= cert 整体匹配")
put("M036-S007", 'cert.subject.org="Alibaba"', "「持有者组织名称」= cert.subject.org")
put("M037-S008", 'domain="sohu.com" && banner!="" && banner!="apache"', "「Banner 有内容」= banner!=\"\"，再排除关键词")
put("M038-S009", 'cert="adobe.com"', "「证书里有该根域名」用 cert 整体匹配覆盖全部证书字段")
put("M039-S001", 'cert.subject.cn="qq.com"', "「持有者名称根域」= cert.subject.cn")
put("M040-S011", 'cert="godaddy" && domain!="godaddy.com"', "证书包含 + 根域名排除")
put("M041-S001", 'cert="google.com" && is_honeypot=false && is_fraud=false', "「蜜罐/欺诈都不要」= 两个标记位显式 false")
put("M042-S003", 'cert="example.com"', "持有者或证书任一命中，cert 整体匹配天然覆盖裸域与子域")
put("M043-S004", 'tls.version="TLS 1.0" && cert.is_valid=true', "TLS 版本字段取值带空格：\"TLS 1.0\"")
put("M044-S007", 'jarm="21d21d00021d21d00021d21d21d21dce319294781f0e12867fd06896a000ea" && status_code="307" && header="Content-Length: 0"', "JARM 用 jarm 字段；响应头用 header 原文")
put("M045-S001", 'os="linux"', "操作系统识别字段 os")
put("M046-S013", 'country="CN" && is_domain=false && type="subdomain"', "「没有绑定域名」= is_domain=false")
put("M047-S011", 'cert.is_match=false', "FOFA 无跨字段比较，语义落到「证书与访问域名不匹配」")
put("M048-S001", 'country="CA" && cert.is_match=false', "加拿大=CA；证书与域名不匹配= cert.is_match=false")
put("M049-S010", 'country="TR" && tls.ja3s="f4febc55ea12b31ae17cfb7e614afda8"', "JA3S 服务端指纹= tls.ja3s")
put("M050-S004", 'org="Inc"', "「网络组织名称」= org，包含匹配")
put("M051-S001", 'country="US" && org="OVH SAS" && port="2087" && title=="WHM 登录"', "「标题完整为」用完全匹配 ==")
put("M052-S002", 'host=".io" && app="WordPress"', "「.io 域名下」用 host 后缀包含")
put("M053-S009", 'city="Xiamen" && port="80" && status_code="200"', "厦门=Xiamen")
put("M054-S009", 'country="GB" && cloud_name="DigitalOcean" && body="/api/show"', "英国=GB；疑似接口路径走 body")
put("M055-S003", 'country="CN" && header="Set-Cookie" && body="/admin"', "响应头与正文分别用 header/body")
put("M056-S008", 'domain="baidu.com" && (body="Login" || body="admin" || body="Dashboard" || body="管理" || header="Set-Cookie")', "四正文关键词 + 一头字段，整体 OR 必须加括号")
put("M057-S012", 'ip="13.0.0.0/8" && status_code="200" && (body="Welcome" || body="Sign in" || body="Dashboard")', "A 段网段 + 状态码 + 三选一正文")
put("M058-S012", 'country="DE" && (host="amazonaws.com" || domain="amazonaws.com" || cname_domain="amazonaws.com" || cert="amazonaws.com")', "「五处任一处」：host/domain/cname_domain/cert（cert 已含证书域名）")
put("M059-S006", 'port="143" && cert="1" && (cert="TAK" || cert="ATAK" || cert="WinTAK" || cert="Squad" || cert="CoT")', "序列号在证书原文中以十进制形式存在，用 cert 匹配")
put("M060-S010", 'ip="113.247.228.0/24" && (port="80" || port="443" || port="8080" || port="8443")', "网段 + 四端口任一")
put("M061-S005", '(title="Sign in" || title="Login") && port="80" && is_ipv6=false', "「不是 IPv6」= is_ipv6=false")
put("M062-S010", 'country="NZ" && (port="80" || port="443") && is_cloud=true', "「使用了云服务商」= is_cloud=true，比列举 cloud_name 更贴合原意")
put("M063-S001", '(banner="IIS" && banner="1.") || header="IIS"', "「同时包含」= 同一字段 AND 两次出现")
put("M064-S004", 'country="JP" && is_domain=true && port="443" && status_code="200" && cert.is_valid=true && (title="大学" || title="学部" || title="研究" || body="入学案内" || body="学生")', "标题三选一或正文二选一，整体需括号")
put("M065-S004", 'domain="baidu.com" && (title="系统" || title="平台" || title="登录" || title="管理" || title="API" || host="api.baidu.com" || host="admin.baidu.com" || host="dev.baidu.com" || host="test.baidu.com" || host="uat.baidu.com" || host="pre.baidu.com")', "标题五选一或子域名六选一")
put("M066-S006", 'category="邮件系统" && title="Mail" && country!="US"', "「被归为邮件系统」= 产品分类字段")
put("M067-S008", 'country="CN" && region!="Hong Kong" && region!="Macau" && region!="Taiwan" && port="8888"', "中国大陆 = 排除港澳台三个行政区")
put("M068-S005", 'body="Jenkins" && title!="Jenkins"', "正文命中而标题排除")
put("M069-S001", 'region="Taiwan" && asn="20940" && port="443" && tls.version="TLS 1.3" && cert.issuer!="Let\'s Encrypt" && cert.issuer!="ZeroSSL"', "地区+ASN+端口+TLS + 两个 issuer 排除")
put("M070-S003", 'app="HFS" && status_code="200" && title=="HFS /" && country!="JP" && cloud_name!="Amazon"', "日本以外 + 亚马逊云排除 + 标题完全匹配")
put("M071-S006", 'country="CN" && region!="Hong Kong" && region!="Macau" && region!="Taiwan" && app="Grafana"', "不含港澳台的中国 Grafana")
put("M072-S008", 'host=".edu.ar" && (port="80" || port="443") && server!="nginx" && app!="WAF"', "域名后缀 + 端口 + 两类排除")
put("M073-S003", 'ip="1.1.1.1" && is_domain=true', "「已绑定域名的记录」= is_domain=true")
put("M074-S008", 'cert="aliyun.com" && cert.is_valid=true && is_domain=false', "证书含根域 + 有效 + 未绑定域名")
put("M075-S006", 'country="CN" && is_domain=true && header="x-qiniu-zone" && domain!="qiniudn.com"', "七牛响应头 + 主域排除")
put("M076-S004", r'title="" && status_code="200" && fid!="" && icon_hash!="" && host="admin" && (host=~"\.cn$" || host=~"[^.]{4}\.com$")', "空标题用 title=\"\"；两种根域形态用正则")
put("M077-S009", r'''body="class=\"container\""''', "网页源码原样文本，双引号需转义保留")
put("M078-S009", r'''body="\"exception\": \"Symfony\Component\ErrorHandler\Error\FatalError\""''', "保留双引号与单反斜杠的 JSON 异常片段")
put("M079-S006", 'ip="40.88.0.0/16"', "「整个 B 段」= /16")
put("M080-S006", '(ip="47.96.0.1" || ip="47.96.0.2" || ip="47.96.0.3" || ip="47.96.0.4" || ip="47.96.0.5") && (port="80" || port="443")', "闭区间仅 5 个 IP，FOFA 无区间语法，逐 IP 穷举最准确")
put("M081-S011", 'app="Grafana" && ((header_hash!="" && body_hash!="") || (header_hash!="" && icon_hash!="") || (header_hash!="" && fid!="") || (body_hash!="" && icon_hash!="") || (body_hash!="" && fid!="") || (icon_hash!="" && fid!=""))', "「至少两项有值」需穷举 6 种两两组合")
put("M082-S001", '((domain="kuaihuoyun.com" || domain="wlhyos.cn" || domain="wlhyos.com" || domain="56ctms.com" || domain="xiaokuaikeji.com" || domain="zhihuiwuliu.org.cn") || (cert="kuaihuoyun.com" || cert="wlhyos.cn" || cert="wlhyos.com" || cert="56ctms.com" || cert="xiaokuaikeji.com" || cert="zhihuiwuliu.org.cn")) && cert.is_match=true && cert.is_valid=true && cert.not_after>="2024-01-01 00:00:00" && cert.not_after<="2026-08-30 18:17:49"', "主域或证书任一命中 + 证书匹配且有效 + 过期时间闭区间")
put("M083-S008", 'header="Server: nginx" && title="Welcome"', "Shodan 的 Server 落在响应头，title 对应 title")
put("M084-S004", 'title="Grafana" && body="JavaScript"', "intitle→title，intext→body")
put("M085-S001", 'body="login" && (domain="bet" || domain="casino" || domain="kasino")', "HTML 包含→body；域名三选一")
put("M086-S006", 'domain="google" && domain!="google.com" && title=""', "domain.suffix!google.com→domain!=；web.title 空→title=\"\"")
put("M087-S009", 'header="Server: Tengine" || header="x-cache: MISS"', "Censys 的 key/value 对应到 FOFA 响应头原文，多条件为 OR")
put("M088-S004", 'country="HK" && server=="Apache" && asn!="4134"', "修正全角引号并纠正香港写法；精确 server 用 ==")
put("M089-S010", 'app="HFS" && (port="80" || (port="8080" && status_code="200"))', "修正全角引号与｜；80 全要，8080 需 200")
put("M090-S008", 'header="6aa522a3-493" && header="Content-Length: 1171" && header="Accept-Ranges" && header="Cache-Control" && header="Content-Type" && header="Last-Modified" && header="Server" && header="Vary"', "Etag/Content-Length 保留值，其余仅要求头名存在；不限定状态码")
put("M091-S009", NA, "端口 1000000 越界（>65535），非法值")
put("M092-S007", NA, "1.2.3.4.5 是非法 IPv4 字面量")
put("M093-S004", NA, "同字段同时等于与不等于 US，逻辑恒假")
put("M094-S004", NA, "「最安全」无可操作定义，无法映射到任何字段")
put("M095-S010", NA, "容器内存使用率需主机运行时权限，FOFA 无此数据维度")
put("M096-S001", '(body="Jenkins-Agent-Protocols" || body="Jenkins-Version" || body="Jenkins-Session" || body="Remoting-Minimum-Version" || banner="Jenkins-Agent-Protocols" || banner="Jenkins-Version" || banner="Jenkins-Session" || banner="Remoting-Minimum-Version")', "官方文档示例中产品名(Jenkins)或 Remoting 开头的字段共 4 个；正文或响应原文任一命中")
put("M097-S001", 'icon_hash="-1493334710" && host!="octodex.github.com"', "取 favicon.ico 做 base64+mmh3 得图标哈希，再排除本站")
put("M098-S001", 'host="msp.gov.cn" && is_fraud=true', "仿冒手法是把官方域名嵌进他人域名，故用 host 包含 + 仿冒标记")
put("M099-S001", 'app="Apache" && version="2.4.49"', "CVE-2021-41773 对应 Apache HTTP Server 2.4.49")
put("M100-S001", 'cert.issuer.cn="ZeroSSL ECC DV SSL CA 2" && cert="132577581667764526475870473477991557894"', "序列号需去冒号转十进制后再匹配证书原文")

# ---------- 读取模板顺序 ----------
from tencent_docx import Document
tpl = Document(r"E:\timu\答案模板.docx")
qdoc = Document(r"E:\timu\题目.docx")
tpl_ids = re.findall(r'"题号":\s*"([^"]+)"', "\n".join(p.text for p in tpl.paragraphs))
q_map = dict(zip(*[iter(re.findall(r'"题号":\s*"([^"]+)"|"自然语言输入":\s*"([^"]*)"', "\n".join(p.text for p in qdoc.paragraphs)))]*1)) if False else None

raw = "\n".join(p.text for p in qdoc.paragraphs)
pairs = re.findall(r'\{\s*"题号":\s*"([^"]+)",\s*"自然语言输入":\s*"(.*?)"\s*,?\s*\}', raw, re.S)
qtext = {k: v.replace("\n", " ") for k, v in pairs}
print("题干解析条数:", len(qtext))

missing = [x for x in tpl_ids if x not in A]
extra = [x for x in A if x not in tpl_ids]
print("模板题号数:", len(tpl_ids), "答案数:", len(A))
print("缺题:", missing)
print("多余:", extra)
assert not missing and not extra

answers = [{"题号": qid, "查询语句": A[qid][0]} for qid in tpl_ids]
out = {"选手名称": "", "参赛包编号": PKG, "答案": answers}
with open(r"E:\timu\答案.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

# ---------- 逐题说明 ----------
lines = ["# FOFA 参赛包答卷逐题说明", "",
         f"- 参赛包编号：`{PKG}`",
         f"- 题量：{len(tpl_ids)} 题（与 答案模板.json 题号完全一致）",
         f"- 判为「不可转换」：{sum(1 for v in A.values() if v[0]==NA)} 题",
         "- 本文件仅供自检复盘，**不提交**；提交文件是 `答案.json`", ""]
for qid in tpl_ids:
    query, reason = A[qid]
    lines.append(f"## {qid}")
    lines.append(f"- 需求：{qtext.get(qid,'')}")
    lines.append(f"- 查询：`{query}`")
    lines.append(f"- 判据：{reason}")
    lines.append("")
with open(r"E:\timu\答案-逐题说明.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("已生成 答案.json / 答案-逐题说明.md")
