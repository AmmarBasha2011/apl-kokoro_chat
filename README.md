Last updated: 2026-12-08

# مكتبة kokoro_chat للغة APL

مكتبة kokoro_chat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kokoro_chat`.

## التثبيت

```
عمار مكتبة تحميل kokoro_chat
```

أو من داخل مشروعك:

```apl
استورد kokoro_chat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kokoro_chat`، فلازم تكون متسطبة:

```
pip install kokoro-chat
```

## الكلمات اللي بتضيفها

**130 عنصراً عربياً** (الدوال: 118، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوكورو_تشات_إعداد_تشات_إعداد` | `kokoro_chat.config.ChatConfig` | دالة |
| `كوكورو_تشات_إعداد_كالكولات_كوست` | `kokoro_chat.config.calculate_cost` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة` | `kokoro_chat.attitude.state.AttitudeState` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_إلى_برومبت_سيكتيون` | `kokoro_chat.attitude.state.AttitudeState.to_prompt_section` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ابلي_وقت_ديكي` | `kokoro_chat.attitude.state.AttitudeState.apply_time_decay` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ابلي_يفينت_يمباكت` | `kokoro_chat.attitude.state.AttitudeState.apply_event_impact` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_ديكي_موديفيرس` | `kokoro_chat.attitude.state.AttitudeState.decay_modifiers` | دالة |
| `كوكورو_تشات_اتيتود_حالة_اتيتود_حالة_سنابشوت` | `kokoro_chat.attitude.state.AttitudeState.snapshot` | دالة |
| `كوكورو_تشات_اتيتود_ليفيلس_جلب_افيكتيون_ليفيل` | `kokoro_chat.attitude.levels.get_affection_level` | دالة |
| `كوكورو_تشات_بروفيديرس_اتيتود_اتيتود_كونتيكست_بروفيدير` | `kokoro_chat.providers.attitude.AttitudeContextProvider` | دالة |
| `كوكورو_تشات_بروفيديرس_اتيتود_اتيتود_كونتيكست_بروفيدير_بويلد` | `kokoro_chat.providers.attitude.AttitudeContextProvider.build` | دالة |
| `كوكورو_تشات_بروفيديرس_بيرسونا_بيرسونا_كونتيكست_بروفيدير` | `kokoro_chat.providers.persona.PersonaContextProvider` | دالة |
| `كوكورو_تشات_بروفيديرس_بيرسونا_بيرسونا_كونتيكست_بروفيدير_بويلد` | `kokoro_chat.providers.persona.PersonaContextProvider.build` | دالة |
| `كوكورو_تشات_بروفيديرس_ريسينت_تشات_ريسينت_تشات_كونتيكست_بروفيدير` | `kokoro_chat.providers.recent_chat.RecentChatContextProvider` | دالة |
| `كوكورو_تشات_بروفيديرس_ريسينت_تشات_ريسينت_تشات_كونتيكست_بروفيدير_بويلد` | `kokoro_chat.providers.recent_chat.RecentChatContextProvider.build` | دالة |
| `كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_ستاتيك_سيستيم_برومبت` | `kokoro_chat.prompt.assembler.assemble_static_system_prompt` | دالة |
| `كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_ستاتيك_سيستيم_برومبت_بلوكس` | `kokoro_chat.prompt.assembler.assemble_static_system_prompt_blocks` | دالة |
| `كوكورو_تشات_برومبت_اسيمبلير_اسيمبل_سيستيم_برومبت` | `kokoro_chat.prompt.assembler.assemble_system_prompt` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_انتي_باتيرنس_سيكتيون` | `kokoro_chat.prompt.sections.build_anti_patterns_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_بيرسوناليتي_سوماري_سيكتيون` | `kokoro_chat.prompt.sections.build_personality_summary_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_تريتس_سيكتيون` | `kokoro_chat.prompt.sections.build_traits_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_تشات_نمط_سيكتيون` | `kokoro_chat.prompt.sections.build_chat_mode_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_تشاراكتير_سيكتيون` | `kokoro_chat.prompt.sections.build_character_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_سبيتش_سيكتيون` | `kokoro_chat.prompt.sections.build_speech_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_سين_سيكتيون` | `kokoro_chat.prompt.sections.build_scene_section` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_كور_تشاراكتير_سيكتيونس` | `kokoro_chat.prompt.sections.build_core_character_sections` | دالة |
| `كوكورو_تشات_برومبت_سيكتيونس_بويلد_ميس_يكسامبل_سيكتيون` | `kokoro_chat.prompt.sections.build_mes_example_section` | دالة |
| `كوكورو_تشات_برومبت_فورماتير_فورمات_كونفيرساتيون_هيستوري` | `kokoro_chat.prompt.formatter.format_conversation_history` | دالة |
| `كوكورو_تشات_تشاراكتير_لودير_طبّق_ف_2_يامل_إلى_دب` | `kokoro_chat.character.loader.map_v2_yaml_to_db` | دالة |
| `كوكورو_تشات_تشاراكتير_موديل_تشاراكتير` | `kokoro_chat.character.model.Character` | دالة |
| `كوكورو_تشات_تشاراكتير_موديل_تشاراكتير_فروم_دب_موديل` | `kokoro_chat.character.model.Character.from_db_model` | دالة |
| `كوكورو_تشات_تولس_اتيتود_تول_اتيتود_حدّث_نتيجة` | `kokoro_chat.tools.attitude_tool.AttitudeUpdateResult` | دالة |
| `كوكورو_تشات_تولس_اتيتود_تول_حدّث_اتيتود` | `kokoro_chat.tools.attitude_tool.update_attitude` | دالة |
| `كوكورو_تشات_تولس_سيرتش_تول_سيرتش_ميموريس` | `kokoro_chat.tools.search_tool.search_memories` | دالة |
| `كوكورو_تشات_تولس_سيرتش_تول_سيرتش_ميموريس_نتيجة` | `kokoro_chat.tools.search_tool.SearchMemoriesResult` | دالة |
| `كوكورو_تشات_تولس_ميمو_تول_وبسيرت_ميمو` | `kokoro_chat.tools.memo_tool.upsert_memo` | دالة |
| `كوكورو_تشات_تولس_ميمو_تول_وبسيرت_ميمو_نتيجة` | `kokoro_chat.tools.memo_tool.UpsertMemoResult` | دالة |
| `كوكورو_تشات_تولس_ميموري_تول_ساف_ميموري` | `kokoro_chat.tools.memory_tool.save_memory` | دالة |
| `كوكورو_تشات_تولس_ميموري_تول_ساف_ميموري_نتيجة` | `kokoro_chat.tools.memory_tool.SaveMemoryResult` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ريكورد` | `kokoro_chat.storage.protocol.AttitudeRecord` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور` | `kokoro_chat.storage.protocol.AttitudeStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_جلب` | `kokoro_chat.storage.protocol.AttitudeStore.get` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_جلب_ور_إنشاء` | `kokoro_chat.storage.protocol.AttitudeStore.get_or_create` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_اتيتود_ستور_ساف` | `kokoro_chat.storage.protocol.AttitudeStore.save` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج` | `kokoro_chat.storage.protocol.ChatMessage` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج_وريتير` | `kokoro_chat.storage.protocol.ChatMessageWriter` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_تشات_ميساج_وريتير_أضف_ميساج` | `kokoro_chat.storage.protocol.ChatMessageWriter.add_message` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_تشات_هيستوري_ستور` | `kokoro_chat.storage.protocol.ChatHistoryStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_تشات_هيستوري_ستور_جلب_ريسينت` | `kokoro_chat.storage.protocol.ChatHistoryStore.get_recent` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور` | `kokoro_chat.storage.protocol.CacheStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ألحق_ميساج` | `kokoro_chat.storage.protocol.CacheStore.append_message` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_اتيتود` | `kokoro_chat.storage.protocol.CacheStore.get_attitude` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_رولينج_سوماري` | `kokoro_chat.storage.protocol.CacheStore.get_rolling_summary` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_جلب_ريسينت_ميساجيس` | `kokoro_chat.storage.protocol.CacheStore.get_recent_messages` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_اتيتود` | `kokoro_chat.storage.protocol.CacheStore.set_attitude` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_رولينج_سوماري` | `kokoro_chat.storage.protocol.CacheStore.set_rolling_summary` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ذاكرة_مؤقتة_ستور_ضبط_ريسينت_ميساجيس` | `kokoro_chat.storage.protocol.CacheStore.set_recent_messages` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ريكورد` | `kokoro_chat.storage.protocol.RollingSummaryRecord` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور` | `kokoro_chat.storage.protocol.RollingSummaryStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور_جلب_ور_إنشاء` | `kokoro_chat.storage.protocol.RollingSummaryStore.get_or_create` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_رولينج_سوماري_ستور_حدّث` | `kokoro_chat.storage.protocol.RollingSummaryStore.update` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور` | `kokoro_chat.storage.protocol.MemoStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور_جلب` | `kokoro_chat.storage.protocol.MemoStore.get` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميمو_ستور_وبسيرت` | `kokoro_chat.storage.protocol.MemoStore.upsert` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميموري_سيرتش_نتيجة` | `kokoro_chat.storage.protocol.MemorySearchResult` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور` | `kokoro_chat.storage.protocol.MemoryVectorStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور_أضف` | `kokoro_chat.storage.protocol.MemoryVectorStore.add` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_ميموري_فيكتور_ستور_سيرتش` | `kokoro_chat.storage.protocol.MemoryVectorStore.search` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_وساج_سجل_ستور` | `kokoro_chat.storage.protocol.UsageLogStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_وساج_سجل_ستور_سجل` | `kokoro_chat.storage.protocol.UsageLogStore.log` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_يفينت_ريكورد` | `kokoro_chat.storage.protocol.EventRecord` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_يفينت_ستور` | `kokoro_chat.storage.protocol.EventStore` | دالة |
| `كوكورو_تشات_ستوراج_بروتوكول_يفينت_ستور_جلب_حسب_تشاراكتير` | `kokoro_chat.storage.protocol.EventStore.get_by_character` | دالة |
| `كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينتري` | `kokoro_chat.lorebook.engine.LorebookEntry` | دالة |
| `كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينجين` | `kokoro_chat.lorebook.engine.LorebookEngine` | دالة |
| `كوكورو_تشات_لوريبوك_ينجين_لوريبوك_ينجين_سكان` | `kokoro_chat.lorebook.engine.LorebookEngine.scan` | دالة |
| `كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير` | `kokoro_chat.engine.attitude_manager.AttitudeManager` | دالة |
| `كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير_حمّل` | `kokoro_chat.engine.attitude_manager.AttitudeManager.load` | دالة |
| `كوكورو_تشات_ينجين_اتيتود_ماناجير_اتيتود_ماناجير_ساف` | `kokoro_chat.engine.attitude_manager.AttitudeManager.save` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بارس_ميموري_سوماري` | `kokoro_chat.engine.background.parse_memory_summary` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بارس_يفينت_يمباكت` | `kokoro_chat.engine.background.parse_event_impact` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بارس_يكستراكتيد_وسير_معلومات` | `kokoro_chat.engine.background.parse_extracted_user_info` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بويلد_بروسيس_ميموري_برومبت` | `kokoro_chat.engine.background.build_process_memory_prompt` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بويلد_سوماريز_برومبت` | `kokoro_chat.engine.background.build_summarize_prompt` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بويلد_يفينت_اناليسيس_برومبت` | `kokoro_chat.engine.background.build_event_analysis_prompt` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_بويلد_يكستراكت_وسير_معلومات_برومبت` | `kokoro_chat.engine.background.build_extract_user_info_prompt` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_ستريب_اب_ماركوب` | `kokoro_chat.engine.background.strip_app_markup` | دالة |
| `كوكورو_تشات_ينجين_باكجراوند_مي_يحتوي_بيرسونال_معلومات` | `kokoro_chat.engine.background.may_contain_personal_info` | دالة |
| `كوكورو_تشات_ينجين_تشات_تشات_ينجين` | `kokoro_chat.engine.chat.ChatEngine` | دالة |
| `كوكورو_تشات_ينجين_تشات_تشات_ينجين_تريجير_يفينت` | `kokoro_chat.engine.chat.ChatEngine.trigger_event` | دالة |
| `كوكورو_تشات_ينجين_تشات_تشات_ينجين_تشات` | `kokoro_chat.engine.chat.ChatEngine.chat` | دالة |
| `كوكورو_تشات_ينجين_تشات_تشات_ينجين_تشات_تدفق` | `kokoro_chat.engine.chat.ChatEngine.chat_stream` | دالة |
| `كوكورو_تشات_ينجين_تشات_تشات_ينجين_جلب_اتيتود` | `kokoro_chat.engine.chat.ChatEngine.get_attitude` | دالة |
| `كوكورو_تشات_ينجين_سوماريزير_سوماريزير` | `kokoro_chat.engine.summarizer.Summarizer` | دالة |
| `كوكورو_تشات_ينجين_سوماريزير_سوماريزير_ميب_سوماريز` | `kokoro_chat.engine.summarizer.Summarizer.maybe_summarize` | دالة |
| `كوكورو_تشات_ينجين_لم_بويلد_ي_كلينت` | `kokoro_chat.engine.llm.build_ai_client` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل` | `kokoro_chat.engine.llm.StreamingChannel` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_تدفق_دون` | `kokoro_chat.engine.llm.StreamingChannel.stream_done` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_تدفق_مقطع` | `kokoro_chat.engine.llm.StreamingChannel.stream_chunk` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_سيند` | `kokoro_chat.engine.llm.StreamingChannel.send` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_تشانيل_ليستين` | `kokoro_chat.engine.llm.StreamingChannel.listen` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت` | `kokoro_chat.engine.llm.StreamingMotosanAiClient` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تدفق` | `kokoro_chat.engine.llm.StreamingMotosanAiClient.stream` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تدفق_ويث_تولس` | `kokoro_chat.engine.llm.StreamingMotosanAiClient.stream_with_tools` | دالة |
| `كوكورو_تشات_ينجين_لم_ستريمينج_موتوسان_ي_كلينت_تشات` | `kokoro_chat.engine.llm.StreamingMotosanAiClient.chat` | دالة |
| `كوكورو_تشات_ينجين_لم_نول_تشانيل` | `kokoro_chat.engine.llm.NullChannel` | دالة |
| `كوكورو_تشات_ينجين_لم_نول_تشانيل_تدفق_دون` | `kokoro_chat.engine.llm.NullChannel.stream_done` | دالة |
| `كوكورو_تشات_ينجين_لم_نول_تشانيل_تدفق_مقطع` | `kokoro_chat.engine.llm.NullChannel.stream_chunk` | دالة |
| `كوكورو_تشات_ينجين_لم_نول_تشانيل_سيند` | `kokoro_chat.engine.llm.NullChannel.send` | دالة |
| `كوكورو_تشات_ينجين_لم_نول_تشانيل_ليستين` | `kokoro_chat.engine.llm.NullChannel.listen` | دالة |
| `كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت` | `kokoro_chat.engine.llm.UsageTrackingAiClient` | دالة |
| `كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تدفق` | `kokoro_chat.engine.llm.UsageTrackingAiClient.stream` | دالة |
| `كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تدفق_ويث_تولس` | `kokoro_chat.engine.llm.UsageTrackingAiClient.stream_with_tools` | دالة |
| `كوكورو_تشات_ينجين_لم_وساج_تراكينج_ي_كلينت_تشات` | `kokoro_chat.engine.llm.UsageTrackingAiClient.chat` | دالة |
| `كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير` | `kokoro_chat.engine.message_manager.MessageManager` | دالة |
| `كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_أضف_ميساج` | `kokoro_chat.engine.message_manager.MessageManager.add_message` | دالة |
| `كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_بويلد_فيو_شوت_بريفيكس` | `kokoro_chat.engine.message_manager.MessageManager.build_few_shot_prefix` | دالة |
| `كوكورو_تشات_ينجين_ميساج_ماناجير_ميساج_ماناجير_جلب_فور_برومبت` | `kokoro_chat.engine.message_manager.MessageManager.get_for_prompt` | دالة |
| `كوكورو_تشات_برومبت_اسيمبلير_STALE_DAYS` | `kokoro_chat.prompt.assembler.STALE_DAYS` | ثابت |
| `كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_MEMO_توكينس` | `kokoro_chat.prompt.assembler.DEFAULT_MAX_MEMO_TOKENS` | ثابت |
| `كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_MES_يكسامبليس` | `kokoro_chat.prompt.assembler.DEFAULT_MAX_MES_EXAMPLES` | ثابت |
| `كوكورو_تشات_برومبت_اسيمبلير_افتراضي_MAX_رولينج_سوماري_توكينس` | `kokoro_chat.prompt.assembler.DEFAULT_MAX_ROLLING_SUMMARY_TOKENS` | ثابت |
| `كوكورو_تشات_برومبت_اسيمبلير_افتراضي_سيستيم_برومبت_TOKEN_بودجيت` | `kokoro_chat.prompt.assembler.DEFAULT_SYSTEM_PROMPT_TOKEN_BUDGET` | ثابت |
| `كوكورو_تشات_برومبت_اسيمبلير_بلاتفورم_RULES` | `kokoro_chat.prompt.assembler.PLATFORM_RULES` | ثابت |
| `كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_MEMO_توكينس` | `kokoro_chat.prompt.budget.DEFAULT_MAX_MEMO_TOKENS` | ثابت |
| `كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_MES_يكسامبليس` | `kokoro_chat.prompt.budget.DEFAULT_MAX_MES_EXAMPLES` | ثابت |
| `كوكورو_تشات_برومبت_بودجيت_افتراضي_MAX_رولينج_سوماري_توكينس` | `kokoro_chat.prompt.budget.DEFAULT_MAX_ROLLING_SUMMARY_TOKENS` | ثابت |
| `كوكورو_تشات_برومبت_بودجيت_افتراضي_سيستيم_برومبت_TOKEN_بودجيت` | `kokoro_chat.prompt.budget.DEFAULT_SYSTEM_PROMPT_TOKEN_BUDGET` | ثابت |
| `كوكورو_تشات_لوريبوك_ينجين_CHARS_PER_TOKEN` | `kokoro_chat.lorebook.engine.CHARS_PER_TOKEN` | ثابت |
| `كوكورو_تشات_ميموري_ميمو_STALE_DAYS` | `kokoro_chat.memory.memo.STALE_DAYS` | ثابت |
