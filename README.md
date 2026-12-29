# Breeze 在线语音（astrbot_plugin_breeze_online_tts）

把 AstrBot 的短文字回复整条转成语音（复用 ElevenLabs 兼容接口，走 Breeze 在线版，不占显卡）。念之前会去掉 markdown、链接、CQ 码和表情符号；太长的回复、合成失败、平台发不出语音时保留文字。

## 安装

放进 `data/plugins/` 后重启 AstrBot，作为 TTS 提供商在「语音」里选中它即可。

## 配置（提供商配置里）

| 键 | 默认 | 说明 |
| --- | --- | --- |
| `credentials_file` | 空 | 放一行 Breeze 密钥的文本文件路径 |
| `api_base` | `https://api.breeze.blue/v1` | 只接受官方 Breeze / breezeblue HTTPS 的 `/v1` 地址 |
| `model` | `breeze-tts-2` | 模型 |
| `elevenlabs-tts-voice-id` | `voc_u3nxkd5578wc` | 音色 |
| `elevenlabs-tts-output-format` | `mp3_24000_128` | 输出格式 |
| `timeout` | `45` | 单次合成超时（秒） |
| `breeze_online_whole_reply` | `true` | 整条短回复换成语音；关掉则仅保留别的 TTS 链路 |
| `breeze_online_reply_probability` | `0.33` | 没明确要语音时，发语音的基础概率 |
| `breeze_online_probability_step` | `0.05` | 连续发文字后，每轮增加的发语音概率（封顶 0.9） |
| `breeze_online_max_chars` | `120` | 超过这个字数直接保留文字（1-300） |
| `proxy` | 空 | 透传给上游 |

主人明确说「用语音说 / 念给我听 / 别打字了」时绕过掷骰子直接合成；说「还是打字吧 / 别发语音」时不会发语音。

## 行为说明

- 每个会话（`unified_msg_origin`）单独记「连续没发语音的次数」：每发一条文字 +1，真的发了语音或主人明确要语音就清零。
- 合成前先 `speech_text()` 整理：去 CQ 码、代码块、图片、链接、URL、markdown 结构符、emoji；换行压成逗号；超长在最后 24 字内找标点截断。
- 合成后用 ffmpeg 在尾部补 0.8 秒静音（QQ 转 amr/silk 容易吃掉尾巴），最多等 20 秒；补静音失败或超时就用原始音频。
- 失败日志只记异常类型 / 返回码 / stderr 长度，不打印请求体、密钥或回复正文。

## 自测（纯标准库，不需要 AstrBot）

```powershell
python -X utf8 test_breeze.py
```

## 已知限制

- 微信官方 bot / wecom 平台发不出语音，直接保留文字。
- 不自动重试计费请求；失败就保留文字。
- 需要本机有 `ffmpeg` 在 PATH 里。

## 变更记录

- 0.2.1：`breeze_online_probability_step` 概率递增（借鉴 talking_fish）；`_pad_tail` 加 20 秒超时、日志只记返回码和 stderr 长度、异常只记类型；补 README 与自测。
- 0.2.0：整条语音 + `speech_text()` 念稿清洗 + 语音意图判断。
