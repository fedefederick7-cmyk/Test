from typing import Dict, Tuple

ErrorCode = Tuple[int, str]


class ErrorCodes:
    """统一的接口错误码定义。

    与 effects_core.exceptions.* 的 code 字段对齐。
    EffectsPipeline.run 会把 EffectsError 映射为 (code, message) 返回。
    """

    SUCCESS: ErrorCode = (0, "success")
    INVALID_INPUT: ErrorCode = (400, "输入错误")
    TEMPLATE_NOT_FOUND: ErrorCode = (404, "模板未找到")
    USER_CANCELLED: ErrorCode = (499, "用户取消")
    UNKNOWN_ERROR: ErrorCode = (500, "unknown error")
    SUBTITLE_PROCESS_FAILED: ErrorCode = (501, "字幕处理失败")
    AUDIO_PROCESS_FAILED: ErrorCode = (502, "音频处理失败")
    ASS_GENERATION_FAILED: ErrorCode = (503, "ASS 生成失败")
    ASS_STYLE_NOT_FOUND: ErrorCode = (504, "未找到匹配的字幕样式")
    LLM_FAILED: ErrorCode = (505, "LLM 调用失败")
    FFMPEG_RENDER_FAILED: ErrorCode = (506, "FFmpeg 渲染失败")

    _CODE_MAP: Dict[int, str] = {
        SUCCESS[0]: SUCCESS[1],
        INVALID_INPUT[0]: INVALID_INPUT[1],
        TEMPLATE_NOT_FOUND[0]: TEMPLATE_NOT_FOUND[1],
        USER_CANCELLED[0]: USER_CANCELLED[1],
        UNKNOWN_ERROR[0]: UNKNOWN_ERROR[1],
        SUBTITLE_PROCESS_FAILED[0]: SUBTITLE_PROCESS_FAILED[1],
        AUDIO_PROCESS_FAILED[0]: AUDIO_PROCESS_FAILED[1],
        ASS_GENERATION_FAILED[0]: ASS_GENERATION_FAILED[1],
        ASS_STYLE_NOT_FOUND[0]: ASS_STYLE_NOT_FOUND[1],
        LLM_FAILED[0]: LLM_FAILED[1],
        FFMPEG_RENDER_FAILED[0]: FFMPEG_RENDER_FAILED[1],
    }

    @classmethod
    def get_message(cls, code: int, default: str = "") -> str:
        return cls._CODE_MAP.get(code, default)
