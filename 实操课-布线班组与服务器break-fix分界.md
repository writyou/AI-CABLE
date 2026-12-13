# 附录短课：布线班组与服务器 break-fix 的分界

*Appendix Lesson: The Boundary Between Cabling Crews and Server Break-Fix*

> © 2026 SHENGDONG WU，保留所有权利。未经书面授权禁止转载、传播。详见 LICENSE.md。
>
> 本课为脱敏通用口径：不含具体客户、项目与机型信息；具体机型以厂家文档与派单方工单指令为准。
>
> *A sanitized, generic lesson: no customer, project or model specifics. For a specific model, the vendor documentation and the ticket govern.*

![图39 布线与服务器 break-fix 的分界](布线培训配图/39-布线与break-fix分界.png)

## 中文

- **一句话分界**：布线干的是线缆与连接，break-fix 干的是整机故障的定位与换件。两者在同一机房、同一机柜前工作，但工具、证据和责任完全不同，不要用布线的习惯干 break-fix，也不要反过来。
- **定位靠日志，不靠万用表**：服务器故障先看 BMC 带外管理日志（iDRAC/iLO 类）、诊断灯与 POST 代码，再决定换哪个件。万用表在 break-fix 里只是辅助（供电通断、CMOS 电池电压等确认）；它在低压布线里是主力，在服务器里不是——拿万用表逐点量主板，既慢又容易误判。
- **换件不修件**：现场技术员的动作是按工单换 FRU（现场可更换单元：电源、风扇、硬盘、内存、主板等整件），换完验证故障消失、记录新旧件序列号。坏件不做板级维修：保内由厂家按 SLA 寄新件、坏件走 RMA 寄回；保外按工单口径处理。拆开坏件自己修，既超范围又可能毁掉保修。
- **启动不了的排查顺序（通用版）**：先确认供电与电源灯 → 看诊断灯/POST 代码卡在哪一步 → 进 BMC 看事件日志与传感器 → 最小化配置（拔外设、减内存条）隔离 → 按日志指向换件验证。每一步留记录：代码、日志截图、换了什么、结果如何——没有记录的换件，等于没换。
- **与布线的接口**：换件前后要动到的跳线、光模块，先拍照记端口位置，恢复后逐口核对标签；MPO 是多芯阵列头（一头多芯、靠极性与针脚对齐）、LC 是双芯小头（收发一对），两者不可互插、清洁工具也不可互代（详见光纤课）。服务器侧排障不动布线侧的极性与标签体系，发现标签与实际不符先登记上报、不擅自改标。
- **提醒**：本节是分界与通用顺序，不替代任何厂商的维修手册与工单指令；具体机型以厂家文档和派单方流程为准。

## English

- **The one-line split**: Cabling owns the cable and the connection; break-fix owns fault isolation and part replacement on the whole machine. Both work in the same hall, in front of the same rack, but the tools, the evidence and the responsibility are completely different — do not do break-fix with cabling habits, or the reverse.
- **Isolate by logs, not by multimeter**: Start from the BMC out-of-band management log (iDRAC/iLO class), diagnostic LEDs and POST codes, then decide which part to swap. In break-fix the multimeter is only a supporting check (power continuity, CMOS battery voltage); it is a primary tool in low-voltage cabling, not inside a server — probing a motherboard point by point is slow and invites misdiagnosis.
- **Swap parts, do not repair them**: The field action is replacing the FRU (field-replaceable unit — power supply, fan, drive, memory, system board) named by the ticket, verifying the fault clears, and recording old and new serial numbers. Failed parts get no board-level repair on site: under warranty the vendor ships the replacement under SLA and the failed part goes back through RMA; out of warranty, follow the ticket. Opening a failed part to fix it yourself is out of scope and can void the warranty.
- **No-boot sequence (generic)**: Confirm power and power LEDs → read where the diagnostic LEDs/POST code stop → check BMC event log and sensors → isolate with a minimal configuration (remove peripherals, reduce memory) → swap the part the evidence points to and verify. Record every step — codes, log captures, what was swapped, the result. An unrecorded swap did not happen.
- **The interface with cabling**: Before touching any patch cord or optic for a swap, photograph the port positions; after restoring, verify label by label. MPO is a multi-fiber array connector (many fibers in one ferrule, aligned by polarity and guide pins); LC is a duplex small-form connector (one transmit/receive pair). They do not mate with each other and their cleaning tools are not interchangeable (see the fiber lessons). Server-side troubleshooting never changes the cabling side's polarity or labeling scheme; if a label disagrees with reality, log and report it — do not relabel on your own.
- **Caution**: This section gives the boundary and a generic sequence; it does not replace any vendor's service manual or the dispatching party's ticket instructions. For a specific model, the vendor documentation and the ticket govern.
