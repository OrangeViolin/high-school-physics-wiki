# 常用软件端口参考

> 为每个 Wiki 项目选择本地调试端口时，应避开以下已知端口，防止冲突。

---

## 系统 / 网络基础

| 端口 | 服务 |
|------|------|
| 7 | Echo |
| 13 | Daytime |
| 19 | Chargen |
| 20, 21 | FTP |
| 22 | SSH / SFTP |
| 23 | Telnet |
| 25 | SMTP |
| 37 | Time |
| 43 | WHOIS |
| 53 | DNS |
| 67, 68 | DHCP |
| 69 | TFTP |
| 79 | Finger |
| 80 | HTTP |
| 88 | Kerberos |
| 110 | POP3 |
| 111 | RPC / portmapper |
| 119 | NNTP |
| 123 | NTP |
| 135 | MS RPC |
| 137–139 | NetBIOS |
| 143 | IMAP |
| 161, 162 | SNMP |
| 179 | BGP |
| 194 | IRC |
| 389 | LDAP |
| 443 | HTTPS |
| 445 | SMB / CIFS |
| 465 | SMTPS |
| 500 | IKE / IPSec |
| 514 | Syslog |
| 515 | LPD 打印 |
| 520 | RIP |
| 587 | SMTP 提交 |
| 631 | CUPS 打印 |
| 636 | LDAPS |
| 873 | rsync |
| 902 | VMware ESXi |
| 989, 990 | FTPS |
| 993 | IMAPS |
| 995 | POP3S |

## 数据库

| 端口 | 服务 |
|------|------|
| 1433 | Microsoft SQL Server |
| 1434 | SQL Server Browser |
| 1521 | Oracle DB |
| 1583 | IBM DB2 |
| 3306 | MySQL / MariaDB |
| 3351 | Pervasive SQL |
| 5432 | PostgreSQL |
| 5433 | PostgreSQL 备用 |
| 5984 | CouchDB |
| 6379 | Redis |
| 6380 | Redis TLS |
| 7000 | Cassandra 内部通信 |
| 7001 | Cassandra TLS |
| 7199 | Cassandra JMX |
| 7474 | Neo4j HTTP |
| 7687 | Neo4j Bolt |
| 8086 | InfluxDB HTTP |
| 8088 | InfluxDB RPC |
| 8123 | ClickHouse HTTP |
| 8529 | ArangoDB |
| 9000 | ClickHouse TCP |
| 9042 | Cassandra CQL |
| 9160 | Cassandra Thrift |
| 9200 | Elasticsearch HTTP |
| 9300 | Elasticsearch 集群 |
| 9600 | Logstash |
| 10000 | Webmin |
| 19530 | Milvus gRPC |
| 19121 | Milvus HTTP |
| 27017 | MongoDB |
| 27018 | MongoDB shard |
| 27019 | MongoDB config |
| 28015 | RethinkDB |
| 28016 | RethinkDB 管理 |
| 29017 | MongoDB 备用 |
| 54321 | EnterpriseDB |

## 缓存

| 端口 | 服务 |
|------|------|
| 6379 | Redis |
| 6380 | Redis TLS |
| 11211 | Memcached |
| 11212 | Memcached 备用 |

## 消息队列 / 流处理

| 端口 | 服务 |
|------|------|
| 1883 | MQTT |
| 4222 | NATS |
| 5671 | RabbitMQ AMQPS |
| 5672 | RabbitMQ AMQP |
| 6650 | Apache Pulsar |
| 8161 | ActiveMQ 管理界面 |
| 9092 | Kafka broker |
| 9093 | Kafka TLS |
| 9094 | Kafka SASL |
| 9644 | Redpanda admin |
| 15672 | RabbitMQ 管理界面 |
| 61613 | ActiveMQ STOMP |
| 61614 | ActiveMQ STOMP TLS |
| 61616 | ActiveMQ OpenWire |

## Web 框架 / 开发服务器

| 端口 | 服务 |
|------|------|
| 1313 | Hugo |
| 2368 | Ghost CMS |
| 3000 | Next.js / React / Rails / Grafana |
| 3001 | Create React App 备用 |
| 3003 | Strapi |
| 4000 | Jekyll / Gatsby / Phoenix |
| 4200 | Angular CLI |
| 4321 | Astro |
| 4567 | Sinatra |
| 5000 | Flask / Python SimpleHTTP |
| 5001 | Flask 备用 |
| 5173 | Vite |
| 5174 | Vite 备用 |
| 6006 | Storybook |
| 7777 | 通用占位 |
| 8000 | Django / Python http.server |
| 8001 | Django 备用 |
| 8008 | HTTP 备用 |
| 8080 | Tomcat / 通用备用 |
| 8081 | 通用备用 |
| 8082 | 通用备用 |
| 8083 | 通用备用 |
| 8084 | 通用备用 |
| 8085 | 通用备用 |
| 8090 | Confluence / 通用 |
| 8443 | HTTPS 备用 |
| 8888 | Jupyter Notebook / JupyterLab |
| 8889 | Jupyter 备用 |
| 9000 | SonarQube / PHP-FPM |
| 9999 | 通用测试 |
| 10000 | Webmin |

## 数据科学 / AI 工具

| 端口 | 服务 |
|------|------|
| 6006 | TensorBoard |
| 6007 | TensorBoard 备用 |
| 7860 | Gradio |
| 7861 | Gradio 备用 |
| 8080 | Ollama API（默认） |
| 8265 | Ray Dashboard |
| 8501 | Streamlit |
| 8502 | Streamlit 备用 |
| 8888 | Jupyter Notebook |
| 11434 | Ollama |

## 版本控制 / DevOps

| 端口 | 服务 |
|------|------|
| 2222 | GitLab SSH |
| 3000 | Gitea |
| 8080 | Jenkins |
| 8085 | Confluence |
| 8090 | Confluence |
| 8443 | Jenkins HTTPS |
| 9000 | SonarQube |
| 9418 | Git daemon |
| 10080 | GitLab HTTP（旧） |

## 容器 / 编排

| 端口 | 服务 |
|------|------|
| 179 | Calico BGP |
| 2375 | Docker daemon（无 TLS） |
| 2376 | Docker daemon（TLS） |
| 2377 | Docker Swarm |
| 2379 | etcd client |
| 2380 | etcd peer |
| 4789 | VXLAN overlay |
| 5000 | Docker Registry |
| 6443 | Kubernetes API Server |
| 7946 | Docker Swarm gossip |
| 8472 | Flannel VXLAN |
| 10250 | Kubernetes kubelet API |
| 10251 | Kubernetes scheduler |
| 10252 | Kubernetes controller |
| 10255 | Kubernetes kubelet 只读 |
| 30000–32767 | Kubernetes NodePort 范围 |

## 监控 / 可观测性

| 端口 | 服务 |
|------|------|
| 2003, 2004 | Graphite |
| 3000 | Grafana |
| 4317 | OpenTelemetry gRPC |
| 4318 | OpenTelemetry HTTP |
| 8125 | StatsD |
| 9090 | Prometheus |
| 9091 | Prometheus Pushgateway |
| 9093 | Alertmanager |
| 9100 | Prometheus node exporter |
| 9103 | Prometheus Collectd exporter |
| 9104 | Prometheus MySQL exporter |
| 9115 | Prometheus blackbox exporter |
| 9411 | Zipkin |
| 9999 | Netdata 旧版 |
| 14268 | Jaeger collector |
| 14250 | Jaeger gRPC |
| 16686 | Jaeger UI |
| 19999 | Netdata |
| 55680, 55681 | OpenTelemetry 旧版 |

## 代理 / VPN / 安全

| 端口 | 服务 |
|------|------|
| 1080 | SOCKS5 代理 |
| 1194 | OpenVPN UDP |
| 1723 | PPTP VPN |
| 3128 | Squid 代理 |
| 4444 | Metasploit / 通用 shell |
| 7890 | Clash HTTP 代理 |
| 7891 | Clash SOCKS 代理 |
| 8118 | Privoxy |
| 8388 | Shadowsocks |
| 8443 | HTTPS 代理 |
| 8888 | 通用代理 |
| 9050 | Tor SOCKS |
| 9051 | Tor control |
| 51820 | WireGuard |

## 远程桌面 / 协作

| 端口 | 服务 |
|------|------|
| 3389 | RDP（Windows 远程桌面） |
| 5900 | VNC |
| 5901, 5902 | VNC display 1/2 |
| 6817 | Slurm |
| 8080 | noVNC |

## 大数据 / Hadoop 生态

| 端口 | 服务 |
|------|------|
| 2181 | ZooKeeper client |
| 2888, 3888 | ZooKeeper quorum |
| 8020 | Hadoop HDFS RPC |
| 8030, 8031 | YARN ResourceManager |
| 8032 | YARN ResourceManager |
| 8088 | YARN ResourceManager UI |
| 8188 | YARN Timeline UI |
| 9083 | Hive Metastore |
| 10000 | HiveServer2 |
| 10002 | HiveServer2 HTTP |
| 16000, 16010 | HBase Master |
| 16020, 16030 | HBase RegionServer |
| 18080 | Spark History Server |
| 50010, 50020 | HDFS DataNode |
| 50070 | Hadoop NameNode UI |
| 50075 | HDFS DataNode UI |
| 50090 | HDFS SecondaryNameNode |

## 云服务本地端口 / 模拟器

| 端口 | 服务 |
|------|------|
| 4566 | LocalStack（AWS 本地模拟） |
| 4569 | LocalStack SQS |
| 5000 | AWS ECR 本地 |
| 8080 | GCP 本地模拟 |
| 8443 | GCP local SSL |
| 9324 | ElasticMQ（SQS 模拟） |
| 9325 | ElasticMQ UI |
| 10000 | Azurite Blob |
| 10001 | Azurite Queue |
| 10002 | Azurite Table |

## 邮件服务

| 端口 | 服务 |
|------|------|
| 25 | SMTP |
| 465 | SMTPS |
| 587 | SMTP 提交 |
| 1025 | MailHog SMTP（本地测试） |
| 8025 | MailHog Web UI |
| 1080 | MailDev Web UI |

## 其他常见工具

| 端口 | 服务 |
|------|------|
| 80, 8080 | Nginx / Apache |
| 1434 | Varnish |
| 2049 | NFS |
| 3306 | MaxScale |
| 4040 | Spark UI |
| 4041, 4042 | Spark 备用 |
| 5044 | Logstash Beats input |
| 5601 | Kibana |
| 6000–6063 | X11 |
| 6443 | Traefik dashboard |
| 7000 | Zookeeper 备用 |
| 8080 | Traefik HTTP |
| 8300–8302 | Consul RPC / LAN / WAN |
| 8400 | Consul RPC |
| 8500 | Consul HTTP |
| 8600 | Consul DNS |
| 9000 | Portainer |
| 9443 | Portainer HTTPS |

---

## 已分配给 memex 各 Wiki 项目

| 端口 | Wiki 项目 | 理由 |
|------|-----------|------|
| 1080 | shuihu | 《水浒传》一百单八将 → 108 |
| 1084 | tongjian | 《资治通鉴》成书于 1084 年 |
| 1425 | liangjing | 《两京十五日》故事背景洪熙元年（1425） |
| 1453 | three-body | 《三体》第三卷《死神永生》故事起始年份 |
| 1592 | xiyou | 《西游记》世德堂本（最早完整刊本）刊行年份 |
| 1628 | lingao | 《临高启明》故事始于崇祯元年（1628） |
| 1763 | honglou | 曹雪芹卒于 1763 年（壬午本/脂砚斋本传世） |
| 1924 | munger | 查理·芒格生于 1924 年 |
| 1934 | security-analysis-wiki | 格雷厄姆《证券分析》1934 年首版 |
| 1956 | ai-history | 1956 年达特茅斯会议（AI 元年） |
| 1965 | buffett | 巴菲特 1965 年接管 Berkshire Hathaway |
| 1997 | ggs | 《枪炮、病菌与钢铁》出版年 |
| 2001 | story | 《故事》（Robert McKee）周铁东译中文版出版年 2001 |
| 2019 | death-stranding | Death Stranding 2019 年发售 |
| 2020 | aima | AIMA 第四版出版年 |
| 4242 | hitchhiker | 42（生命、宇宙及一切的终极答案）× 101 = 4242 |
| 5247 | shiji-kb | "我爱史记"谐音（5-2-4-7） |
| 5500 | research-report | 秦皇岛港 Q5500 动力煤基准热值（5500 大卡/千克），中国动力煤价格风向标 |
| 7200 | investor | 72 法则：投资翻倍年限 = 72 / 利率 |
| 7272 | touzizhijian | 投资 72 法则的重复（与 investor 的 7200 同源） |
| 7777 | shengjing | 圣数 7 四连 |
| 8220 | sanguo | 公元 220 年汉献帝禅位、曹丕称帝（魏代汉） |
| 8330 | shanhaijing | 暂无特殊含义（占位，未来可能调整） |

> 每次新建 Wiki 确认端口后，由 **memex 维护者**在此表格追加记录。
> **子 wiki 不可直接写入本文件**（CONSTITUTION §0.5 / 项目 CLAUDE.md 禁令）。
> 新 wiki 端口登记走 `/rfc` 流程，见 BIRTH.spec.md Phase 1-A。

---

*本文档由 `$MEMEX_ROOT/BIRTH.example.md` Phase 1 端口建议步骤引用。*
