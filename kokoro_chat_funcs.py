"""مولّد تلقائياً — مكتبة kokoro_chat لـ APL.

مكتبة kokoro_chat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kokoro_chat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOKORO_CHAT_FUNCS = {
    "كوكورو_تشات_إعداد_تشات_إعداد": "kokoro_chat.config.ChatConfig",
    "كوكورو_تشات_إعداد_كالكولات_كوست": "kokoro_chat.config.calculate_cost",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة": "kokoro_chat.attitude.state.AttitudeState",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_إلى_برومبت_سيكتيون": "kokoro_chat.attitude.state.AttitudeState.to_prompt_section",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ابلي_وقت_ديكي": "kokoro_chat.attitude.state.AttitudeState.apply_time_decay",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ابلي_يفينت_يمباكت": "kokoro_chat.attitude.state.AttitudeState.apply_event_impact",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ديكي_موديفيرس": "kokoro_chat.attitude.state.AttitudeState.decay_modifiers",
    "كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_سنابشوت": "kokoro_chat.attitude.state.AttitudeState.snapshot",
    "كوكورو_تشات_اتيتود_ليفيلس_جلب_افيكتيون_ليفيل": "kokoro_chat.attitude.levels.get_affection_level",
    "كوكورو_تشات_بروفيديرس_اتيتود_اتيتود_كونتيكست_بروفيدير": "kokoro_chat.providers.attitude.AttitudeContextProvider",
    "كوكورو_تشات_بروفيديرس_اتيتود_اتيتود_كونتيكست_بروفيدير_بويلد": "kokoro_chat.providers.attitude.AttitudeContextProvider.build",
    "كوكورو_تشات_بروفيديرس_بيرسونا_بيرسونا_كونتيكست_بروفيدير": "kokoro_chat.providers.persona.PersonaContextProvider",
    "كوكورو_تشات_بروفيديرس_بيرسونا_بيرسونا_كونتيكست_بروفيدير_بويلد": "kokoro_chat.providers.persona.PersonaContextProvider.build",
    "كوكورو_تشات_بروفيديرس_ريسينت_تشات_ريسينت_تشات_كونتيكست_بروفيدير": "kokoro_chat.providers.recent_chat.RecentChatContextProvider",
    "كوكورو_تشات_بروفيديرس_ريسينت_تشات_ريسينت_تشات_كونتيكست_بروفيدير_بويلد": "kokoro_chat.providers.recent_chat.RecentChatContextProvider.build",
    "كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_ستاتيك_سيستيم_برومبت": "kokoro_chat.prompt.assembler.assemble_static_system_prompt",
    "كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_ستاتيك_سيستيم_برومبت_بلوكس": "kokoro_chat.prompt.assembler.assemble_static_system_prompt_blocks",
    "كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_سيستيم_برومبت": "kokoro_chat.prompt.assembler.assemble_system_prompt",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_انتي_باتيرنس_سيكتيون": "kokoro_chat.prompt.sections.build_anti_patterns_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_بيرسوناليتي_سوماري_سيكتيون": "kokoro_chat.prompt.sections.build_personality_summary_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_تريتس_سيكتيون": "kokoro_chat.prompt.sections.build_traits_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_تشات_نمط_سيكتيون": "kokoro_chat.prompt.sections.build_chat_mode_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_تشاراكتير_سيكتيون": "kokoro_chat.prompt.sections.build_character_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_سبيتش_سيكتيون": "kokoro_chat.prompt.sections.build_speech_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_سين_سيكتيون": "kokoro_chat.prompt.sections.build_scene_section",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_كور_تشاراكتير_سيكتيونس": "kokoro_chat.prompt.sections.build_core_character_sections",
    "كوكورو_تشات_برومبت_سيكتيونس_بويلد_ميس_يكسامبل_سيكتيون": "kokoro_chat.prompt.sections.build_mes_example_section",
    "كوكورو_تشات_برومبت_فورماتير_فورمات_كونفيرساتيون_هيستوري": "kokoro_chat.prompt.formatter.format_conversation_history",
    "كوكورو_تشات_تشاراكتير_لودير_طبّق_ف_2_يامل_إلى_دب": "kokoro_chat.character.loader.map_v2_yaml_to_db",
    "كوكورو_تشات_تشاراكتير_موديل_تشاراكتير": "kokoro_chat.character.model.Character",
    "كوكورو_تشات_تشاراكتير_موديل_تشاراكتير_فروم_دب_موديل": "kokoro_chat.character.model.Character.from_db_model",
    "كوكورو_تشات_تولس_اتيتود_تول_اتيتود_حدّث_نتيجة": "kokoro_chat.tools.attitude_tool.AttitudeUpdateResult",
    "كوكورو_تشات_تولس_اتيتود_تول_حدّث_اتيتود": "kokoro_chat.tools.attitude_tool.update_attitude",
    "كوكورو_تشات_تولس_سيرتش_تول_سيرتش_ميموريس": "kokoro_chat.tools.search_tool.search_memories",
    "كوكورو_تشات_تولس_سيرتش_تول_سيرتش_ميموريس_نتيجة": "kokoro_chat.tools.search_tool.SearchMemoriesResult",
    "كوكورو_تشات_تولس_ميمو_تول_وبسيرت_ميمو": "kokoro_chat.tools.memo_tool.upsert_memo",
    "كوكورو_تشات_تولس_ميمو_تول_وبسيرت_ميمو_نتيجة": "kokoro_chat.tools.memo_tool.UpsertMemoResult",
    "كوكورو_تشات_تولس_ميموري_تول_ساف_ميموري": "kokoro_chat.tools.memory_tool.save_memory",
    "كوكورو_تشات_تولس_ميموري_تول_ساف_ميموري_نتيجة": "kokoro_chat.tools.memory_tool.SaveMemoryResult",
    "كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ريكورد": "kokoro_chat.storage.protocol.AttitudeRecord",
    "كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور": "kokoro_chat.storage.protocol.AttitudeStore",
    "كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_جلب": "kokoro_chat.storage.protocol.AttitudeStore.get",
    "كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_جلب_ور_إنشاء": "kokoro_chat.storage.protocol.AttitudeStore.get_or_create",
    "كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_ساف": "kokoro_chat.storage.protocol.AttitudeStore.save",
    "كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج": "kokoro_chat.storage.protocol.ChatMessage",
    "كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج_وريتير": "kokoro_chat.storage.protocol.ChatMessageWriter",
    "كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج_وريتير_أضف_ميساج": "kokoro_chat.storage.protocol.ChatMessageWriter.add_message",
    "كوكورو_تشات_ستوراج_بروتوكول_تشات_هيستوري_ستور": "kokoro_chat.storage.protocol.ChatHistoryStore",
    "كوكورو_تشات_ستوراج_بروتوكول_تشات_هيستوري_ستور_جلب_ريسينت": "kokoro_chat.storage.protocol.ChatHistoryStore.get_recent",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور": "kokoro_chat.storage.protocol.CacheStore",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ألحق_ميساج": "kokoro_chat.storage.protocol.CacheStore.append_message",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_اتيتود": "kokoro_chat.storage.protocol.CacheStore.get_attitude",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_رولينج_سوماري": "kokoro_chat.storage.protocol.CacheStore.get_rolling_summary",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_ريسينت_ميساجيس": "kokoro_chat.storage.protocol.CacheStore.get_recent_messages",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_اتيتود": "kokoro_chat.storage.protocol.CacheStore.set_attitude",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_رولينج_سوماري": "kokoro_chat.storage.protocol.CacheStore.set_rolling_summary",
    "كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_ريسينت_ميساجيس": "kokoro_chat.storage.protocol.CacheStore.set_recent_messages",
    "كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ريكورد": "kokoro_chat.storage.protocol.RollingSummaryRecord",
    "كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور": "kokoro_chat.storage.protocol.RollingSummaryStore",
    "كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور_جلب_ور_إنشاء": "kokoro_chat.storage.protocol.RollingSummaryStore.get_or_create",
    "كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور_حدّث": "kokoro_chat.storage.protocol.RollingSummaryStore.update",
    "كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور": "kokoro_chat.storage.protocol.MemoStore",
    "كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور_جلب": "kokoro_chat.storage.protocol.MemoStore.get",
    "كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور_وبسيرت": "kokoro_chat.storage.protocol.MemoStore.upsert",
    "كوكورو_تشات_ستوراج_بروتوكول_ميموري_سيرتش_نتيجة": "kokoro_chat.storage.protocol.MemorySearchResult",
    "كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور": "kokoro_chat.storage.protocol.MemoryVectorStore",
    "كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور_أضف": "kokoro_chat.storage.protocol.MemoryVectorStore.add",
    "كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور_سيرتش": "kokoro_chat.storage.protocol.MemoryVectorStore.search",
    "كوكورو_تشات_ستوراج_بروتوكول_وساج_سجل_ستور": "kokoro_chat.storage.protocol.UsageLogStore",
    "كوكورو_تشات_ستوراج_بروتوكول_وساج_سجل_ستور_سجل": "kokoro_chat.storage.protocol.UsageLogStore.log",
    "كوكورو_تشات_ستوراج_بروتوكول_يفينت_ريكورد": "kokoro_chat.storage.protocol.EventRecord",
    "كوكورو_تشات_ستوراج_بروتوكول_يفينت_ستور": "kokoro_chat.storage.protocol.EventStore",
    "كوكورو_تشات_ستوراج_بروتوكول_يفينت_ستور_جلب_حسب_تشاراكتير": "kokoro_chat.storage.protocol.EventStore.get_by_character",
    "كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينتري": "kokoro_chat.lorebook.engine.LorebookEntry",
    "كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينجين": "kokoro_chat.lorebook.engine.LorebookEngine",
    "كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينجين_سكان": "kokoro_chat.lorebook.engine.LorebookEngine.scan",
    "كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير": "kokoro_chat.engine.attitude_manager.AttitudeManager",
    "كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير_حمّل": "kokoro_chat.engine.attitude_manager.AttitudeManager.load",
    "كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير_ساف": "kokoro_chat.engine.attitude_manager.AttitudeManager.save",
    "كوكورو_تشات_ينجين_باكجراوند_بارس_ميموري_سوماري": "kokoro_chat.engine.background.parse_memory_summary",
    "كوكورو_تشات_ينجين_باكجراوند_بارس_يفينت_يمباكت": "kokoro_chat.engine.background.parse_event_impact",
    "كوكورو_تشات_ينجين_باكجراوند_بارس_يكستراكتيد_وسير_معلومات": "kokoro_chat.engine.background.parse_extracted_user_info",
    "كوكورو_تشات_ينجين_باكجراوند_بويلد_بروسيس_ميموري_برومبت": "kokoro_chat.engine.background.build_process_memory_prompt",
    "كوكورو_تشات_ينجين_باكجراوند_بويلد_سوماريز_برومبت": "kokoro_chat.engine.background.build_summarize_prompt",
    "كوكورو_تشات_ينجين_باكجراوند_بويلد_يفينت_اناليسيس_برومبت": "kokoro_chat.engine.background.build_event_analysis_prompt",
    "كوكورو_تشات_ينجين_باكجراوند_بويلد_يكستراكت_وسير_معلومات_برومبت": "kokoro_chat.engine.background.build_extract_user_info_prompt",
    "كوكورو_تشات_ينجين_باكجراوند_ستريب_اب_ماركوب": "kokoro_chat.engine.background.strip_app_markup",
    "كوكورو_تشات_ينجين_باكجراوند_مي_يحتوي_بيرسونال_معلومات": "kokoro_chat.engine.background.may_contain_personal_info",
    "كوكورو_تشات_ينجين_تشات_تشات_ينجين": "kokoro_chat.engine.chat.ChatEngine",
    "كوكورو_تشات_ينجين_تشات_تشات_ينجين_تريجير_يفينت": "kokoro_chat.engine.chat.ChatEngine.trigger_event",
    "كوكورو_تشات_ينجين_تشات_تشات_ينجين_تشات": "kokoro_chat.engine.chat.ChatEngine.chat",
    "كوكورو_تشات_ينجين_تشات_تشات_ينجين_تشات_تدفق": "kokoro_chat.engine.chat.ChatEngine.chat_stream",
    "كوكورو_تشات_ينجين_تشات_تشات_ينجين_جلب_اتيتود": "kokoro_chat.engine.chat.ChatEngine.get_attitude",
    "كوكورو_تشات_ينجين_سوماريزير_سوماريزير": "kokoro_chat.engine.summarizer.Summarizer",
    "كوكورو_تشات_ينجين_سوماريزير_سوماريزير_ميب_سوماريز": "kokoro_chat.engine.summarizer.Summarizer.maybe_summarize",
    "كوكورو_تشات_ينجين_لم_بويلد_ي_كلينت": "kokoro_chat.engine.llm.build_ai_client",
    "كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل": "kokoro_chat.engine.llm.StreamingChannel",
    "كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_تدفق_دون": "kokoro_chat.engine.llm.StreamingChannel.stream_done",
    "كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_تدفق_مقطع": "kokoro_chat.engine.llm.StreamingChannel.stream_chunk",
    "كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_سيند": "kokoro_chat.engine.llm.StreamingChannel.send",
    "كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_ليستين": "kokoro_chat.engine.llm.StreamingChannel.listen",
    "كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت": "kokoro_chat.engine.llm.StreamingMotosanAiClient",
    "كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تدفق": "kokoro_chat.engine.llm.StreamingMotosanAiClient.stream",
    "كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تدفق_ويث_تولس": "kokoro_chat.engine.llm.StreamingMotosanAiClient.stream_with_tools",
    "كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تشات": "kokoro_chat.engine.llm.StreamingMotosanAiClient.chat",
    "كوكورو_تشات_ينجين_لم_نول_تشانيل": "kokoro_chat.engine.llm.NullChannel",
    "كوكورو_تشات_ينجين_لم_نول_تشانيل_تدفق_دون": "kokoro_chat.engine.llm.NullChannel.stream_done",
    "كوكورو_تشات_ينجين_لم_نول_تشانيل_تدفق_مقطع": "kokoro_chat.engine.llm.NullChannel.stream_chunk",
    "كوكورو_تشات_ينجين_لم_نول_تشانيل_سيند": "kokoro_chat.engine.llm.NullChannel.send",
    "كوكورو_تشات_ينجين_لم_نول_تشانيل_ليستين": "kokoro_chat.engine.llm.NullChannel.listen",
    "كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت": "kokoro_chat.engine.llm.UsageTrackingAiClient",
    "كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تدفق": "kokoro_chat.engine.llm.UsageTrackingAiClient.stream",
    "كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تدفق_ويث_تولس": "kokoro_chat.engine.llm.UsageTrackingAiClient.stream_with_tools",
    "كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تشات": "kokoro_chat.engine.llm.UsageTrackingAiClient.chat",
    "كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير": "kokoro_chat.engine.message_manager.MessageManager",
    "كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_أضف_ميساج": "kokoro_chat.engine.message_manager.MessageManager.add_message",
    "كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_بويلد_فيو_شوت_بريفيكس": "kokoro_chat.engine.message_manager.MessageManager.build_few_shot_prefix",
    "كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_جلب_فور_برومبت": "kokoro_chat.engine.message_manager.MessageManager.get_for_prompt",
}

KOKORO_CHAT_CONSTS = {
    "كوكورو_تشات_برومبت_اسيمبلير_STALE_DAYS": "kokoro_chat.prompt.assembler.STALE_DAYS",
    "كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_MEMO_توكينس": "kokoro_chat.prompt.assembler.DEFAULT_MAX_MEMO_TOKENS",
    "كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_MES_يكسامبليس": "kokoro_chat.prompt.assembler.DEFAULT_MAX_MES_EXAMPLES",
    "كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_رولينج_سوماري_توكينس": "kokoro_chat.prompt.assembler.DEFAULT_MAX_ROLLING_SUMMARY_TOKENS",
    "كوكورو_تشات_برومبت_اسيمبلير_افتراضي_سيستيم_برومبت_TOKEN_بودجيت": "kokoro_chat.prompt.assembler.DEFAULT_SYSTEM_PROMPT_TOKEN_BUDGET",
    "كوكورو_تشات_برومبت_اسيمبلير_بلاتفورم_RULES": "kokoro_chat.prompt.assembler.PLATFORM_RULES",
    "كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_MEMO_توكينس": "kokoro_chat.prompt.budget.DEFAULT_MAX_MEMO_TOKENS",
    "كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_MES_يكسامبليس": "kokoro_chat.prompt.budget.DEFAULT_MAX_MES_EXAMPLES",
    "كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_رولينج_سوماري_توكينس": "kokoro_chat.prompt.budget.DEFAULT_MAX_ROLLING_SUMMARY_TOKENS",
    "كوكورو_تشات_برومبت_بودجيت_افتراضي_سيستيم_برومبت_TOKEN_بودجيت": "kokoro_chat.prompt.budget.DEFAULT_SYSTEM_PROMPT_TOKEN_BUDGET",
    "كوكورو_تشات_لوريبوك_ينجين_CHARS_PER_TOKEN": "kokoro_chat.lorebook.engine.CHARS_PER_TOKEN",
    "كوكورو_تشات_ميموري_ميمو_STALE_DAYS": "kokoro_chat.memory.memo.STALE_DAYS",
}

IMPORT_MODULES = ['kokoro_chat', 'kokoro_chat.attitude.levels', 'kokoro_chat.attitude.state', 'kokoro_chat.character.loader', 'kokoro_chat.character.model', 'kokoro_chat.config', 'kokoro_chat.engine.attitude_manager', 'kokoro_chat.engine.background', 'kokoro_chat.engine.chat', 'kokoro_chat.engine.llm', 'kokoro_chat.engine.message_manager', 'kokoro_chat.engine.summarizer', 'kokoro_chat.lorebook.engine', 'kokoro_chat.memory.memo', 'kokoro_chat.prompt.assembler', 'kokoro_chat.prompt.budget', 'kokoro_chat.prompt.formatter', 'kokoro_chat.prompt.sections', 'kokoro_chat.providers.attitude', 'kokoro_chat.providers.persona', 'kokoro_chat.providers.recent_chat', 'kokoro_chat.storage.protocol', 'kokoro_chat.tools.attitude_tool', 'kokoro_chat.tools.memo_tool', 'kokoro_chat.tools.memory_tool', 'kokoro_chat.tools.search_tool']
IMPORT_CHECK = r"(?<![\w.])(?:kokoro_chat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOKORO_CHAT_HELP = [
    "# kokoro_chat - مكتبة kokoro_chat للغة APL",
]

_KOKORO_CHAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kokoro_chat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOKORO_CHAT_CONSTS:
        return KOKORO_CHAT_CONSTS[word]
    if word in KOKORO_CHAT_FUNCS:
        return KOKORO_CHAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOKORO_CHAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOKORO_CHAT_TOKEN.sub(_kokoro_chat_replace, text)
