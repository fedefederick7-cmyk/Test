"""
AI 视频智能特效 API（对外异步入口）。

委托给 effects_core.pipeline.pipeline.EffectsPipeline。
本层职责：构造 RenderTask 请求模型 → 调用管线 → 透传进度回调。
异常→错误码的映射在 EffectsPipeline.run 内完成（返回 (code, message)）。
"""
from typing import Callable, Optional, Tuple

from effects_core.common import get_uuid
from effects_core.models.task import RenderTask
from effects_core.pipeline.pipeline import EffectsPipeline

ProgressCallback = Optional[Callable[[int], None]]


async def video_ai_effect(
    input_path: str,
    output_path: str,
    genre_hint: str = "",
    task_id: str = "",
    srt_path: str = "",
    user_intent: str = "",
    progress_callback: ProgressCallback = None,
) -> Tuple[int, str]:
    """
    AI 视频智能特效 API（异步入口）。

    :param input_path:        输入视频路径（本地或 URL）
    :param output_path:       输出视频路径
    :param genre_hint:        视频题材提示
    :param task_id:           任务唯一标识；空则自动生成
    :param srt_path:          字幕文件路径（SRT 或 JSON）；空则走 ASR
    :param user_intent:       用户意图描述（供 LLM 规划参考，桩阶段暂不使用）
    :param progress_callback: 进度回调，签名 (percent:int) -> None
    :return: (code, message)，0 表示成功
    """
    _task_id = task_id or get_uuid()
    task = RenderTask(
        input_path=input_path,
        output_path=output_path,
        srt_path=srt_path or None,
        task_id=_task_id,
        video_genre=genre_hint,
        user_intent=user_intent,
    )
    return await EffectsPipeline.run(task, progress_callback=progress_callback)


def video_ai_effect_cancel_task(task_id: str) -> Tuple[int, str]:
    """取消指定的智能特效任务。"""
    return EffectsPipeline.cancel_task(task_id)
