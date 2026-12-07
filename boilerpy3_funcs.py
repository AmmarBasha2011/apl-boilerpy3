"""مولّد تلقائياً — مكتبة boilerpy3 لـ APL.

مكتبة boilerpy3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boilerpy3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOILERPY3_FUNCS = {
    "بويليربي_3_بارسير_انتشور_نص_تاج_اكتيون": "boilerpy3.parser.AnchorTextTagAction",
    "بويليربي_3_بارسير_انتشور_نص_تاج_اكتيون_بدء": "boilerpy3.parser.AnchorTextTagAction.start",
    "بويليربي_3_بارسير_انتشور_نص_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.AnchorTextTagAction.changes_tag_level",
    "بويليربي_3_بارسير_انتشور_نص_تاج_اكتيون_نهاية": "boilerpy3.parser.AnchorTextTagAction.end",
    "بويليربي_3_بارسير_بلوك_تاج_اكتيون": "boilerpy3.parser.BlockTagAction",
    "بويليربي_3_بارسير_بلوك_تاج_اكتيون_بدء": "boilerpy3.parser.BlockTagAction.start",
    "بويليربي_3_بارسير_بلوك_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.BlockTagAction.changes_tag_level",
    "بويليربي_3_بارسير_بلوك_تاج_اكتيون_نهاية": "boilerpy3.parser.BlockTagAction.end",
    "بويليربي_3_بارسير_بلوك_تاج_لابيل_اكتيون": "boilerpy3.parser.BlockTagLabelAction",
    "بويليربي_3_بارسير_بلوك_تاج_لابيل_اكتيون_بدء": "boilerpy3.parser.BlockTagLabelAction.start",
    "بويليربي_3_بارسير_بلوك_تاج_لابيل_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.BlockTagLabelAction.changes_tag_level",
    "بويليربي_3_بارسير_بلوك_تاج_لابيل_اكتيون_نهاية": "boilerpy3.parser.BlockTagLabelAction.end",
    "بويليربي_3_بارسير_بودي_تاج_اكتيون": "boilerpy3.parser.BodyTagAction",
    "بويليربي_3_بارسير_بودي_تاج_اكتيون_بدء": "boilerpy3.parser.BodyTagAction.start",
    "بويليربي_3_بارسير_بودي_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.BodyTagAction.changes_tag_level",
    "بويليربي_3_بارسير_بودي_تاج_اكتيون_نهاية": "boilerpy3.parser.BodyTagAction.end",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير": "boilerpy3.parser.BoilerpipeHTMLParser",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير_فيد": "boilerpy3.parser.BoilerpipeHTMLParser.feed",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير_هاندل_بيانات": "boilerpy3.parser.BoilerpipeHTMLParser.handle_data",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير_هاندل_ستارتاج": "boilerpy3.parser.BoilerpipeHTMLParser.handle_starttag",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير_هاندل_ستارتيندتاج": "boilerpy3.parser.BoilerpipeHTMLParser.handle_startendtag",
    "بويليربي_3_بارسير_بويليربيب_HTML_بارسير_هاندل_يندتاج": "boilerpy3.parser.BoilerpipeHTMLParser.handle_endtag",
    "بويليربي_3_بارسير_بويليربيب_SAX_كونتينت_هاندلير": "boilerpy3.parser.BoilerpipeSAXContentHandler",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير": "boilerpy3.parser.BoilerpipeBaseParser",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_أضف_توكين": "boilerpy3.parser.BoilerpipeBaseParser.add_token",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_أضف_لابيل_اكتيون": "boilerpy3.parser.BoilerpipeBaseParser.add_label_action",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_أضف_نص_بلوك": "boilerpy3.parser.BoilerpipeBaseParser.add_text_block",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_أضف_وهيتيسباك_يف_نيسيساري": "boilerpy3.parser.BoilerpipeBaseParser.add_whitespace_if_necessary",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_إلى_نص_دوكومينت": "boilerpy3.parser.BoilerpipeBaseParser.to_text_document",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_امسح_نص_بوفير": "boilerpy3.parser.BoilerpipeBaseParser.clear_text_buffer",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_بدء_دوكومينت": "boilerpy3.parser.BoilerpipeBaseParser.start_document",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_بدء_يليمينت": "boilerpy3.parser.BoilerpipeBaseParser.start_element",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_تشاراكتيرس": "boilerpy3.parser.BoilerpipeBaseParser.characters",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_توكينيز": "boilerpy3.parser.BoilerpipeBaseParser.tokenize",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_ريسيكل": "boilerpy3.parser.BoilerpipeBaseParser.recycle",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_ضبط_تيتل": "boilerpy3.parser.BoilerpipeBaseParser.set_title",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_فلوش_بلوك": "boilerpy3.parser.BoilerpipeBaseParser.flush_block",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_نهاية_دوكومينت": "boilerpy3.parser.BoilerpipeBaseParser.end_document",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_نهاية_يليمينت": "boilerpy3.parser.BoilerpipeBaseParser.end_element",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_هل_كلمة": "boilerpy3.parser.BoilerpipeBaseParser.is_word",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_يجنورابل_وهيتيسباك": "boilerpy3.parser.BoilerpipeBaseParser.ignorable_whitespace",
    "بويليربي_3_بارسير_تاج_اكتيون": "boilerpy3.parser.TagAction",
    "بويليربي_3_بارسير_تاج_اكتيون_بدء": "boilerpy3.parser.TagAction.start",
    "بويليربي_3_بارسير_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.TagAction.changes_tag_level",
    "بويليربي_3_بارسير_تاج_اكتيون_نهاية": "boilerpy3.parser.TagAction.end",
    "بويليربي_3_بارسير_تشينيد": "boilerpy3.parser.Chained",
    "بويليربي_3_بارسير_تشينيد_بدء": "boilerpy3.parser.Chained.start",
    "بويليربي_3_بارسير_تشينيد_تشانجيس_تاج_ليفيل": "boilerpy3.parser.Chained.changes_tag_level",
    "بويليربي_3_بارسير_تشينيد_نهاية": "boilerpy3.parser.Chained.end",
    "بويليربي_3_بارسير_سبيسيال_توكينس": "boilerpy3.parser.SpecialTokens",
    "بويليربي_3_بارسير_فونت_تاج_اكتيون": "boilerpy3.parser.FontTagAction",
    "بويليربي_3_بارسير_فونت_تاج_اكتيون_بدء": "boilerpy3.parser.FontTagAction.start",
    "بويليربي_3_بارسير_فونت_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.FontTagAction.changes_tag_level",
    "بويليربي_3_بارسير_فونت_تاج_اكتيون_نهاية": "boilerpy3.parser.FontTagAction.end",
    "بويليربي_3_بارسير_كومون_تاج_اكتيونس": "boilerpy3.parser.CommonTagActions",
    "بويليربي_3_بارسير_كونديتيونال_لابيل_اكتيون": "boilerpy3.parser.ConditionalLabelAction",
    "بويليربي_3_بارسير_كونديتيونال_لابيل_اكتيون_أضف_إلى": "boilerpy3.parser.ConditionalLabelAction.add_to",
    "بويليربي_3_بارسير_لابيل_اكتيون": "boilerpy3.parser.LabelAction",
    "بويليربي_3_بارسير_لابيل_اكتيون_أضف_إلى": "boilerpy3.parser.LabelAction.add_to",
    "بويليربي_3_بارسير_لابيل_اكتيون_أضف_لابيلس_إلى": "boilerpy3.parser.LabelAction.add_labels_to",
    "بويليربي_3_بارسير_ماركوب_تاج_اكتيون": "boilerpy3.parser.MarkupTagAction",
    "بويليربي_3_بارسير_ماركوب_تاج_اكتيون_بدء": "boilerpy3.parser.MarkupTagAction.start",
    "بويليربي_3_بارسير_ماركوب_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.MarkupTagAction.changes_tag_level",
    "بويليربي_3_بارسير_ماركوب_تاج_اكتيون_جلب_انسيستور_لابيلس": "boilerpy3.parser.MarkupTagAction.get_ancestor_labels",
    "بويليربي_3_بارسير_ماركوب_تاج_اكتيون_نهاية": "boilerpy3.parser.MarkupTagAction.end",
    "بويليربي_3_بارسير_يجنورابل_يليمينت_تاج_اكتيون": "boilerpy3.parser.IgnorableElementTagAction",
    "بويليربي_3_بارسير_يجنورابل_يليمينت_تاج_اكتيون_بدء": "boilerpy3.parser.IgnorableElementTagAction.start",
    "بويليربي_3_بارسير_يجنورابل_يليمينت_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.IgnorableElementTagAction.changes_tag_level",
    "بويليربي_3_بارسير_يجنورابل_يليمينت_تاج_اكتيون_نهاية": "boilerpy3.parser.IgnorableElementTagAction.end",
    "بويليربي_3_بارسير_ينلين_تاج_اكتيون": "boilerpy3.parser.InlineTagAction",
    "بويليربي_3_بارسير_ينلين_تاج_اكتيون_بدء": "boilerpy3.parser.InlineTagAction.start",
    "بويليربي_3_بارسير_ينلين_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.InlineTagAction.changes_tag_level",
    "بويليربي_3_بارسير_ينلين_تاج_اكتيون_نهاية": "boilerpy3.parser.InlineTagAction.end",
    "بويليربي_3_بارسير_ينلين_تاج_لابيل_اكتيون": "boilerpy3.parser.InlineTagLabelAction",
    "بويليربي_3_بارسير_ينلين_تاج_لابيل_اكتيون_بدء": "boilerpy3.parser.InlineTagLabelAction.start",
    "بويليربي_3_بارسير_ينلين_تاج_لابيل_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.InlineTagLabelAction.changes_tag_level",
    "بويليربي_3_بارسير_ينلين_تاج_لابيل_اكتيون_نهاية": "boilerpy3.parser.InlineTagLabelAction.end",
    "بويليربي_3_بارسير_ينلين_وهيتيسباك_تاج_اكتيون": "boilerpy3.parser.InlineWhitespaceTagAction",
    "بويليربي_3_بارسير_ينلين_وهيتيسباك_تاج_اكتيون_بدء": "boilerpy3.parser.InlineWhitespaceTagAction.start",
    "بويليربي_3_بارسير_ينلين_وهيتيسباك_تاج_اكتيون_تشانجيس_تاج_ليفيل": "boilerpy3.parser.InlineWhitespaceTagAction.changes_tag_level",
    "بويليربي_3_بارسير_ينلين_وهيتيسباك_تاج_اكتيون_نهاية": "boilerpy3.parser.InlineWhitespaceTagAction.end",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس": "boilerpy3.document.DefaultLabels",
    "بويليربي_3_دوكومينت_نص_بلوك": "boilerpy3.document.TextBlock",
    "بويليربي_3_دوكومينت_نص_بلوك_أضف_لابيل": "boilerpy3.document.TextBlock.add_label",
    "بويليربي_3_دوكومينت_نص_بلوك_أضف_لابيلس": "boilerpy3.document.TextBlock.add_labels",
    "بويليربي_3_دوكومينت_نص_بلوك_احذف_لابيل": "boilerpy3.document.TextBlock.remove_label",
    "بويليربي_3_دوكومينت_نص_بلوك_ضبط_هل_كونتينت": "boilerpy3.document.TextBlock.set_is_content",
    "بويليربي_3_دوكومينت_نص_بلوك_كلون": "boilerpy3.document.TextBlock.clone",
    "بويليربي_3_دوكومينت_نص_بلوك_ميرج_التالي": "boilerpy3.document.TextBlock.merge_next",
    "بويليربي_3_دوكومينت_نص_بلوك_يملك_لابيل": "boilerpy3.document.TextBlock.has_label",
    "بويليربي_3_دوكومينت_نص_دوكومينت": "boilerpy3.document.TextDocument",
    "بويليربي_3_دوكومينت_نص_دوكومينت_إحصاءات": "boilerpy3.document.TextDocumentStatistics",
    "بويليربي_3_دوكومينت_نص_دوكومينت_إحصاءات_افج_نوم_كلمات": "boilerpy3.document.TextDocumentStatistics.avg_num_words",
    "بويليربي_3_دوكومينت_نص_دوكومينت_جلب_نص": "boilerpy3.document.TextDocument.get_text",
    "بويليربي_3_فيلتيرس_أدنى_فولتيكست_كلمات_صفّي": "boilerpy3.filters.MinFulltextWordsFilter",
    "بويليربي_3_فيلتيرس_أدنى_فولتيكست_كلمات_صفّي_بروسيس": "boilerpy3.filters.MinFulltextWordsFilter.process",
    "بويليربي_3_فيلتيرس_أدنى_كلاوس_كلمات_صفّي": "boilerpy3.filters.MinClauseWordsFilter",
    "بويليربي_3_فيلتيرس_أدنى_كلاوس_كلمات_صفّي_بروسيس": "boilerpy3.filters.MinClauseWordsFilter.process",
    "بويليربي_3_فيلتيرس_أدنى_كلاوس_كلمات_صفّي_هل_كلاوس_اكسيبتيد": "boilerpy3.filters.MinClauseWordsFilter.is_clause_accepted",
    "بويليربي_3_فيلتيرس_أدنى_كلمات_صفّي": "boilerpy3.filters.MinWordsFilter",
    "بويليربي_3_فيلتيرس_أدنى_كلمات_صفّي_بروسيس": "boilerpy3.filters.MinWordsFilter.process",
    "بويليربي_3_فيلتيرس_أضف_بريسيدينج_لابيلس_صفّي": "boilerpy3.filters.AddPrecedingLabelsFilter",
    "بويليربي_3_فيلتيرس_أضف_بريسيدينج_لابيلس_صفّي_بروسيس": "boilerpy3.filters.AddPrecedingLabelsFilter.process",
    "بويليربي_3_فيلتيرس_ارتيكل_ميتاداتا_صفّي": "boilerpy3.filters.ArticleMetadataFilter",
    "بويليربي_3_فيلتيرس_ارتيكل_ميتاداتا_صفّي_بروسيس": "boilerpy3.filters.ArticleMetadataFilter.process",
    "بويليربي_3_فيلتيرس_بلوك_بروكسيميتي_فوسيون": "boilerpy3.filters.BlockProximityFusion",
    "بويليربي_3_فيلتيرس_بلوك_بروكسيميتي_فوسيون_بروسيس": "boilerpy3.filters.BlockProximityFusion.process",
    "بويليربي_3_فيلتيرس_بويليربلات_بلوك_صفّي": "boilerpy3.filters.BoilerplateBlockFilter",
    "بويليربي_3_فيلتيرس_بويليربلات_بلوك_صفّي_بروسيس": "boilerpy3.filters.BoilerplateBlockFilter.process",
    "بويليربي_3_فيلتيرس_بويليربيب_صفّي": "boilerpy3.filters.BoilerpipeFilter",
    "بويليربي_3_فيلتيرس_بويليربيب_صفّي_بروسيس": "boilerpy3.filters.BoilerpipeFilter.process",
    "بويليربي_3_فيلتيرس_بويليربيب_صفّي_سوبتراكت_بلوكس": "boilerpy3.filters.BoilerpipeFilter.subtract_blocks",
    "بويليربي_3_فيلتيرس_تيرميناتينج_بلوكس_فيندير": "boilerpy3.filters.TerminatingBlocksFinder",
    "بويليربي_3_فيلتيرس_تيرميناتينج_بلوكس_فيندير_بروسيس": "boilerpy3.filters.TerminatingBlocksFinder.process",
    "بويليربي_3_فيلتيرس_تيرميناتينج_بلوكس_فيندير_ستارتس_ويث_رقم": "boilerpy3.filters.TerminatingBlocksFinder.starts_with_number",
    "بويليربي_3_فيلتيرس_دوكومينت_تيتل_طابق_كلاسيفير": "boilerpy3.filters.DocumentTitleMatchClassifier",
    "بويليربي_3_فيلتيرس_دوكومينت_تيتل_طابق_كلاسيفير_بروسيس": "boilerpy3.filters.DocumentTitleMatchClassifier.process",
    "بويليربي_3_فيلتيرس_دوكومينت_تيتل_طابق_كلاسيفير_جد_بوتينتيال_تيتليس": "boilerpy3.filters.DocumentTitleMatchClassifier.find_potential_titles",
    "بويليربي_3_فيلتيرس_دوكومينت_تيتل_طابق_كلاسيفير_جلب_الأطول_جزء": "boilerpy3.filters.DocumentTitleMatchClassifier.get_longest_part",
    "بويليربي_3_فيلتيرس_دوكومينت_تيتل_طابق_كلاسيفير_جلب_نوم_كلمات": "boilerpy3.filters.DocumentTitleMatchClassifier.get_num_words",
    "بويليربي_3_فيلتيرس_دينسيتي_روليس_كلاسيفير": "boilerpy3.filters.DensityRulesClassifier",
    "بويليربي_3_فيلتيرس_دينسيتي_روليس_كلاسيفير_بروسيس": "boilerpy3.filters.DensityRulesClassifier.process",
    "بويليربي_3_فيلتيرس_دينسيتي_روليس_كلاسيفير_كلاسيفي": "boilerpy3.filters.DensityRulesClassifier.classify",
    "بويليربي_3_فيلتيرس_سوراوندينج_إلى_كونتينت_صفّي": "boilerpy3.filters.SurroundingToContentFilter",
    "بويليربي_3_فيلتيرس_سوراوندينج_إلى_كونتينت_صفّي_بروسيس": "boilerpy3.filters.SurroundingToContentFilter.process",
    "بويليربي_3_فيلتيرس_سيمبل_بلوك_فوسيون_بروسيسور": "boilerpy3.filters.SimpleBlockFusionProcessor",
    "بويليربي_3_فيلتيرس_سيمبل_بلوك_فوسيون_بروسيسور_بروسيس": "boilerpy3.filters.SimpleBlockFusionProcessor.process",
    "بويليربي_3_فيلتيرس_صفّي_سلسلة": "boilerpy3.filters.FilterChain",
    "بويليربي_3_فيلتيرس_صفّي_سلسلة_بروسيس": "boilerpy3.filters.FilterChain.process",
    "بويليربي_3_فيلتيرس_قسّم_باراجراف_بلوكس_صفّي": "boilerpy3.filters.SplitParagraphBlocksFilter",
    "بويليربي_3_فيلتيرس_قسّم_باراجراف_بلوكس_صفّي_بروسيس": "boilerpy3.filters.SplitParagraphBlocksFilter.process",
    "بويليربي_3_فيلتيرس_كانولا_صفّي": "boilerpy3.filters.CanolaFilter",
    "بويليربي_3_فيلتيرس_كانولا_صفّي_بروسيس": "boilerpy3.filters.CanolaFilter.process",
    "بويليربي_3_فيلتيرس_كانولا_صفّي_كلاسيفي": "boilerpy3.filters.CanolaFilter.classify",
    "بويليربي_3_فيلتيرس_كونتينت_فوسيون": "boilerpy3.filters.ContentFusion",
    "بويليربي_3_فيلتيرس_كونتينت_فوسيون_بروسيس": "boilerpy3.filters.ContentFusion.process",
    "بويليربي_3_فيلتيرس_كيب_لارجيست_بلوك_صفّي": "boilerpy3.filters.KeepLargestBlockFilter",
    "بويليربي_3_فيلتيرس_كيب_لارجيست_بلوك_صفّي_بروسيس": "boilerpy3.filters.KeepLargestBlockFilter.process",
    "بويليربي_3_فيلتيرس_كيب_لارجيست_فولتيكست_بلوك_صفّي": "boilerpy3.filters.KeepLargestFulltextBlockFilter",
    "بويليربي_3_فيلتيرس_كيب_لارجيست_فولتيكست_بلوك_صفّي_بروسيس": "boilerpy3.filters.KeepLargestFulltextBlockFilter.process",
    "بويليربي_3_فيلتيرس_لابيل_إلى_بويليربلات_صفّي": "boilerpy3.filters.LabelToBoilerplateFilter",
    "بويليربي_3_فيلتيرس_لابيل_إلى_بويليربلات_صفّي_بروسيس": "boilerpy3.filters.LabelToBoilerplateFilter.process",
    "بويليربي_3_فيلتيرس_لابيل_إلى_كونتينت_صفّي": "boilerpy3.filters.LabelToContentFilter",
    "بويليربي_3_فيلتيرس_لابيل_إلى_كونتينت_صفّي_بروسيس": "boilerpy3.filters.LabelToContentFilter.process",
    "بويليربي_3_فيلتيرس_لابيل_فوسيون": "boilerpy3.filters.LabelFusion",
    "بويليربي_3_فيلتيرس_لابيل_فوسيون_بروسيس": "boilerpy3.filters.LabelFusion.process",
    "بويليربي_3_فيلتيرس_لابيل_فوسيون_ماركوب_لابيلس_فقط": "boilerpy3.filters.LabelFusion.markup_labels_only",
    "بويليربي_3_فيلتيرس_لابيل_فوسيون_يكوال_لابيلس": "boilerpy3.filters.LabelFusion.equal_labels",
    "بويليربي_3_فيلتيرس_مارك_يفيريثينج_كونتينت_صفّي": "boilerpy3.filters.MarkEverythingContentFilter",
    "بويليربي_3_فيلتيرس_مارك_يفيريثينج_كونتينت_صفّي_بروسيس": "boilerpy3.filters.MarkEverythingContentFilter.process",
    "بويليربي_3_فيلتيرس_نوم_كلمات_روليس_كلاسيفير": "boilerpy3.filters.NumWordsRulesClassifier",
    "بويليربي_3_فيلتيرس_نوم_كلمات_روليس_كلاسيفير_بروسيس": "boilerpy3.filters.NumWordsRulesClassifier.process",
    "بويليربي_3_فيلتيرس_نوم_كلمات_روليس_كلاسيفير_كلاسيفي": "boilerpy3.filters.NumWordsRulesClassifier.classify",
    "بويليربي_3_فيلتيرس_هيوريستيك_صفّي_أساس": "boilerpy3.filters.HeuristicFilterBase",
    "بويليربي_3_فيلتيرس_هيوريستيك_صفّي_أساس_جلب_نوم_فول_نص_كلمات": "boilerpy3.filters.HeuristicFilterBase.get_num_full_text_words",
    "بويليربي_3_فيلتيرس_يجنور_بلوكس_بعد_كونتينت_صفّي": "boilerpy3.filters.IgnoreBlocksAfterContentFilter",
    "بويليربي_3_فيلتيرس_يجنور_بلوكس_بعد_كونتينت_صفّي_بروسيس": "boilerpy3.filters.IgnoreBlocksAfterContentFilter.process",
    "بويليربي_3_فيلتيرس_يجنور_بلوكس_بعد_كونتينت_فروم_نهاية_صفّي": "boilerpy3.filters.IgnoreBlocksAfterContentFromEndFilter",
    "بويليربي_3_فيلتيرس_يجنور_بلوكس_بعد_كونتينت_فروم_نهاية_صفّي_بروسيس": "boilerpy3.filters.IgnoreBlocksAfterContentFromEndFilter.process",
    "بويليربي_3_فيلتيرس_يكسباند_تيتل_إلى_كونتينت_صفّي": "boilerpy3.filters.ExpandTitleToContentFilter",
    "بويليربي_3_فيلتيرس_يكسباند_تيتل_إلى_كونتينت_صفّي_بروسيس": "boilerpy3.filters.ExpandTitleToContentFilter.process",
    "بويليربي_3_فيلتيرس_ينفيرتيد_صفّي": "boilerpy3.filters.InvertedFilter",
    "بويليربي_3_فيلتيرس_ينفيرتيد_صفّي_بروسيس": "boilerpy3.filters.InvertedFilter.process",
    "بويليربي_3_ماركير_HTML_بويليربيب_ماركير": "boilerpy3.marker.HTMLBoilerpipeMarker",
    "بويليربي_3_ماركير_HTML_بويليربيب_ماركير_بروسيس": "boilerpy3.marker.HTMLBoilerpipeMarker.process",
    "بويليربي_3_ماركير_انوثير_بويلير_بيب_HTML_بارسير": "boilerpy3.marker.AnotherBoilerPipeHTMLParser",
    "بويليربي_3_ماركير_انوثير_بويلير_بيب_HTML_بارسير_خطأ": "boilerpy3.marker.AnotherBoilerPipeHTMLParser.error",
    "بويليربي_3_ماركير_انوثير_بويلير_بيب_HTML_بارسير_هاندل_ستارتاج": "boilerpy3.marker.AnotherBoilerPipeHTMLParser.handle_starttag",
    "بويليربي_3_ماركير_يمبليمينتاتيون": "boilerpy3.marker.Implementation",
    "بويليربي_3_ماركير_يمبليمينتاتيون_بدء_دوكومينت": "boilerpy3.marker.Implementation.start_document",
    "بويليربي_3_ماركير_يمبليمينتاتيون_بدء_يليمينت": "boilerpy3.marker.Implementation.start_element",
    "بويليربي_3_ماركير_يمبليمينتاتيون_بروسيس": "boilerpy3.marker.Implementation.process",
    "بويليربي_3_ماركير_يمبليمينتاتيون_تشاراكتيرس": "boilerpy3.marker.Implementation.characters",
    "بويليربي_3_ماركير_يمبليمينتاتيون_نهاية_دوكومينت": "boilerpy3.marker.Implementation.end_document",
    "بويليربي_3_ماركير_يمبليمينتاتيون_نهاية_يليمينت": "boilerpy3.marker.Implementation.end_element",
    "بويليربي_3_يكستراكتورس_ارتيكل_سينتينسيس_يكستراكتور": "boilerpy3.extractors.ArticleSentencesExtractor",
    "بويليربي_3_يكستراكتورس_ارتيكل_يكستراكتور": "boilerpy3.extractors.ArticleExtractor",
    "بويليربي_3_يكستراكتورس_افتراضي_يكستراكتور": "boilerpy3.extractors.DefaultExtractor",
    "بويليربي_3_يكستراكتورس_كانولا_يكستراكتور": "boilerpy3.extractors.CanolaExtractor",
    "بويليربي_3_يكستراكتورس_كيب_يفيريثينج_ويث_أدنى_K_كلمات_صفّي": "boilerpy3.extractors.KeepEverythingWithMinKWordsFilter",
    "بويليربي_3_يكستراكتورس_كيب_يفيريثينج_يكستراكتور": "boilerpy3.extractors.KeepEverythingExtractor",
    "بويليربي_3_يكستراكتورس_لارجيست_كونتينت_يكستراكتور": "boilerpy3.extractors.LargestContentExtractor",
    "بويليربي_3_يكستراكتورس_نوم_كلمات_روليس_يكستراكتور": "boilerpy3.extractors.NumWordsRulesExtractor",
    "بويليربي_3_يكستراكتورس_يكستراكتور": "boilerpy3.extractors.Extractor",
    "بويليربي_3_يكستراكتورس_يكستراكتور_اقرأ_فروم_ملف": "boilerpy3.extractors.Extractor.read_from_file",
    "بويليربي_3_يكستراكتورس_يكستراكتور_اقرأ_فروم_ورل": "boilerpy3.extractors.Extractor.read_from_url",
    "بويليربي_3_يكستراكتورس_يكستراكتور_بارس_دوك": "boilerpy3.extractors.Extractor.parse_doc",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_دوك": "boilerpy3.extractors.Extractor.get_doc",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_دوك_فروم_ملف": "boilerpy3.extractors.Extractor.get_doc_from_file",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_دوك_فروم_ورل": "boilerpy3.extractors.Extractor.get_doc_from_url",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_كونتينت": "boilerpy3.extractors.Extractor.get_content",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_كونتينت_فروم_ملف": "boilerpy3.extractors.Extractor.get_content_from_file",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_كونتينت_فروم_ورل": "boilerpy3.extractors.Extractor.get_content_from_url",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_ماركيد_هتمل": "boilerpy3.extractors.Extractor.get_marked_html",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_ماركيد_هتمل_فروم_ملف": "boilerpy3.extractors.Extractor.get_marked_html_from_file",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_ماركيد_هتمل_فروم_ورل": "boilerpy3.extractors.Extractor.get_marked_html_from_url",
    "بويليربي_3_يكستراكتورس_يكستراكتور_جلب_ورل_ينكودينج": "boilerpy3.extractors.Extractor.get_url_encoding",
    "بويليربي_3_يكسيبتيونس_HTML_يكستراكتيون_خطأ": "boilerpy3.exceptions.HTMLExtractionError",
}

BOILERPY3_CONSTS = {
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_EVENT_END_TAG": "boilerpy3.parser.BoilerpipeBaseParser.EVENT_END_TAG",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_EVENT_START_TAG": "boilerpy3.parser.BoilerpipeBaseParser.EVENT_START_TAG",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_EVENT_تشاراكتيرس": "boilerpy3.parser.BoilerpipeBaseParser.EVENT_CHARACTERS",
    "بويليربي_3_بارسير_بويليربيب_أساس_بارسير_EVENT_وهيتيسباك": "boilerpy3.parser.BoilerpipeBaseParser.EVENT_WHITESPACE",
    "بويليربي_3_بارسير_سبيسيال_توكينس_انتشور_TEXT_END": "boilerpy3.parser.SpecialTokens.ANCHOR_TEXT_END",
    "بويليربي_3_بارسير_سبيسيال_توكينس_انتشور_TEXT_START": "boilerpy3.parser.SpecialTokens.ANCHOR_TEXT_START",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_HR": "boilerpy3.document.DefaultLabels.HR",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_MIGHT_BE_كونتينت": "boilerpy3.document.DefaultLabels.MIGHT_BE_CONTENT",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_TITLE": "boilerpy3.document.DefaultLabels.TITLE",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_ارتيكل_ميتاداتا": "boilerpy3.document.DefaultLabels.ARTICLE_METADATA",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_ستريكتلي_NOT_كونتينت": "boilerpy3.document.DefaultLabels.STRICTLY_NOT_CONTENT",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_ماركوب_بريفيكس": "boilerpy3.document.DefaultLabels.MARKUP_PREFIX",
    "بويليربي_3_دوكومينت_افتراضي_لابيلس_ينديكاتيس_END_OF_TEXT": "boilerpy3.document.DefaultLabels.INDICATES_END_OF_TEXT",
}

IMPORT_MODULES = ['boilerpy3', 'boilerpy3.document', 'boilerpy3.exceptions', 'boilerpy3.extractors', 'boilerpy3.filters', 'boilerpy3.marker', 'boilerpy3.parser']
IMPORT_CHECK = r"(?<![\w.])(?:boilerpy3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOILERPY3_HELP = [
    "# boilerpy3 - مكتبة boilerpy3 للغة APL",
]

_BOILERPY3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boilerpy3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOILERPY3_CONSTS:
        return BOILERPY3_CONSTS[word]
    if word in BOILERPY3_FUNCS:
        return BOILERPY3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOILERPY3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOILERPY3_TOKEN.sub(_boilerpy3_replace, text)
