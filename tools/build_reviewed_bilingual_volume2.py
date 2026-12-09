#!/usr/bin/env python3
"""Rebuild volume 2 literary revision from immutable canonical bilingual text.

All edits are exact, ID-scoped, reviewed Russian substitutions. The source,
the Arabic original, quotation text, and reader metadata stay unchanged.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "app/src/main/assets/volume2-preview.json"
MANIFEST_DIR = ROOT / "research/editorial/volume2"
OUTPUT = MANIFEST_DIR / "working-bilingual-corpus.json"
MANIFEST_PATTERN = "batch[0-9][0-9]_pages*.json"

# Exact adjustments to Ibn al-Qayyim's own questions (print 7, 23 and 61).
# These retain quotation marks but do not alter any quoted source.
REVIEWED_AUTHOR_QUESTION_EDITS = frozenset({
    ("madarij-v2-p007-e", "за которое вы предусматриваете",
     "за которое вы считаете обязательным"),
    ("madarij-v2-p023-draft", "Разве есть другой бог наряду с Аллахом, который совершил всё это?",
     "Есть ли наряду с Аллахом другое божество, совершившее всё это?"),
    ('madarij-v2-p061-draft',
     'совершенно исчезла, уступив место боли и сожалениям, успокоению перед Господом, душевному покою в близости к Нему, наслаждению любовью к Нему и поминанием Его',
     'умерла, а на её месте возникли боль и скорбь, умиротворение и покой в близости к своему Господу, сладость любви к Нему и радость поминания о Нём'),
    ('madarij-v2-p061-draft',
     'Ведь, как утверждают люди Сунны, именно благодаря этому человеческий род превзошёл ангелов, а лучшие из людей стали лучшими творениями.',
     'Ведь именно этим люди Сунны объясняют превосходство человеческого рода над ангельским и то, что люди оказались лучшими из творений.'),
    ('madarij-v2-p061-draft',
     'Разница между ними подобна разнице между здоровым и подвергшимся испытанию',
     'Разница между их степенями подобна разнице между степенями того, кто избавлен от испытания, и того, кто его переносит'),
})


# Print 63: exact wording cross-checked against Ahmad 3772 and Ibn Abi Shayba 403.
REVIEWED_HADITH_WORDING_EDITS = frozenset({
    # Print 83: author’s wording compared with Abu Dawud 5236 and Tirmidhi 2335.
    ('madarij-v2-p083-draft',
     "«Наш навес обветшал, и мы чиним его».",
     "«Наш шалаш обветшал, и мы чиним его»."),
    ('madarij-v2-p083-draft',
     "«Полагаю, [конец] наступит ещё раньше, чем это».",
     "«Думаю, дело не ждёт и столько времени»."),
    ('madarij-v2-p066-draft',
     'Даже меня, если только Аллах не осенит меня Своей милостью и щедростью',
     'Даже меня, если только Аллах не охватит меня Своей милостью и щедростью'),
    ('madarij-v2-p063-draft',
     '«Поистине, большинство мучеников моей общины — люди, умершие на своих постелях. А среди убитых между рядами сражающихся есть такие, чьи намерения лучше всех знает Аллах».',
     '«Поистине, большинство мучеников моей общины — те, кто умер на своих постелях. А бывает, человек убит между двумя рядами, и Аллаху лучше известно его намерение».'),
    # The hypothetical speaker and Prophetic conclusion remain distinct.
    ('madarij-v2-p093-draft',
     'Пророк, да благословит его Аллах и приветствует, хвалил того, кто желает добра, и иногда приравнивал его награду к награде совершающего добро. Так, человек говорит: «Если бы у меня были деньги, я бы поступал подобно такому-то, который боится своего Господа в расходовании имущества, поддерживает родственные связи и выделяет из него обязательную долю». О таких сказано: «Они равны в награде».',
     'Пророк, да благословит его Аллах и приветствует, хвалил тех, кто желает совершить добро, а за некоторые дела приравнивал их награду к награде того, кто их совершил. Например, человек говорит: «Если бы у меня было имущество, я бы поступал как тот, кто боится своего Господа в том, как распоряжается имуществом, поддерживает с его помощью родственные связи и отдаёт из него то, что полагается отдать». И Пророк сказал: «Они равны в награде».'),
    # Conditional about eating more than a few morsels; wording and bounds from print 95.
    ('madarij-v2-p095-draft',
     'А если без этого не обойтись, то треть — для еды, треть — для питья, треть — для дыхания',
     'А если ему не обойтись без большего, то треть — для еды, треть — для питья, треть — для дыхания'),
})


# Scanned print 24 ends its citation before the last words of 13:16.
# The exact excerpt is preserved without globally relaxing quote protection.
REVIEWED_VERSE_BOUNDARY_EDITS = frozenset({
    ('madarij-v2-p057-draft',
     '«Кроме тех, кто покаялся…» (сура «Аль-Бакара», 2:160)',
     '«Кроме тех, кто покаялся и исправился» (сура «Аль-Бакара», 2:160)'),
    ("madarij-v2-p024-draft",
     "Аллах — Творец всего, и Он — Единственный…“» (сура «Ар-Раад», 13:16)",
     "Аллах — Творец всего“» (сура «Ар-Раад», 13:16)"),
    ("madarij-v2-p039-draft",
     'а Последняя обитель лучше. Как прекрасна она!» (сура «Ан-Нахль», 16:30)',
     'а Последняя обитель лучше» (сура «Ан-Нахль», 16:30)'),
})


# Exact verified Russian wording inside the citation of 11:3 on print 39.
REVIEWED_VERSE_WORDING_EDITS = frozenset({
    ('madarij-v2-p077-draft',
     'Только твоему Господу известно его завершение',
     'Только твоему Господу известно, когда он настанет'),
    ('madarij-v2-p069-draft',
     '«Поистине, это — напоминание» (сура «Аль-Хакка», 69:48).',
     '«Поистине, это — напоминание для богобоязненных» (сура «Аль-Хакка», 69:48).'),
    ("madarij-v2-p039-draft",
     'Просите прощения у вашего Господа и обратитесь к Нему с покаянием.',
     'Просите прощения у вашего Господа, а затем обратитесь к Нему с покаянием.'),
    ("madarij-v2-p039-draft",
     'и одарит каждого достойного Своей милостью',
     'и воздаст каждому по его заслугам'),
    # Qur’an 36:75, the worshippers as an assembled army; excerpt boundaries unchanged.
    ('madarij-v2-p094-draft',
     'Но они не смогут помочь им, хотя поклоняющиеся им готовы стать их войском',
     'Они не могут помочь им, а поклоняющиеся им — войско, собранное для них'),
    # Qur’an 17:22, the person left without help; excerpt boundaries unchanged.
    ('madarij-v2-p094-draft',
     'Не ставь наряду с Аллахом другого божества, иначе останешься порицаемым и покинутым',
     'Не ставь наряду с Аллахом другого божества, иначе останешься порицаемым и оставленным без помощи'),
})


# Exact Russian adjustments to verse on printed pages 36 and 87.
REVIEWED_POETRY_EDITS = frozenset({
    ('madarij-v2-p036-draft',
     '«Порой то, что душе ненавистно,\nОказывается несравнимой причиной того, что ей любимо».',
     '«Порой то, что душе ненавистно, ведёт к тому, что она любит,\nи нет другой причины, равной этой».'),
    # Printed p. 87: exact, scan-checked adjustments to the prefatory verses.
    ('madarij-v2-p087-draft',
     'Ведь доступны его сады каждому, кто стремится к чистоте.',
     'Ведь его сады открыты каждому, кто очищает своё сердце.'),
    ('madarij-v2-p087-draft',
     'Понимание — ключ к сокровищнице его знаний;\nСтремись к этому ключу, и получишь сокровище.',
     'Понимание — тайный ключ к сокровищнице его знаний;\nИщи этот ключ, и обретёшь сокровище.'),
    ('madarij-v2-p087-draft',
     'Не бойся выдуманных новшеств и происшествий,',
     'Не бойся их нововведений и новых веяний,'),
    ('madarij-v2-p087-draft',
     'Не боится ни удара врага, ни его острого жала.',
     'Не боится ни пронзающего удара врага, ни его укола.'),
    ('madarij-v2-p087-draft',
     'Не бойся их сомнений; когда столкнёшься с ними,\nВыступи против них с её помощью и силой.\nКлянусь Аллахом, никто не боится их сомнений,',
     'Не бойся их сомнительных доводов; когда они встретятся тебе,\nВыступи против них с поддержкой и силой Писания.\nКлянусь Аллахом, никто не боится их сомнительных доводов,'),
    ('madarij-v2-p087-draft',
     'Горе хромому козлу, который хочет\nПоспорить в беге с могучим львом;',
     'Горе хромому козлу, который бегом и скачками\nПытается состязаться со львом;'),
    # Only the quoted second hemistich on printed page 92.
    ('madarij-v2-p092-draft',
     '«Пустые мечты — капитал несостоятельных».',
     '«Поистине, мечты — капитал неимущих».'),
})


# Exact wording of the anonymous account, continued from printed page 41.
# The two testimonies at the end of the quote remain protected.
REVIEWED_ACCOUNT_EDITS = frozenset({
    ('madarij-v2-p078-draft',
     'в промежутке между дополнительной молитвой перед рассветом и обязательной утренней молитвой',
     'между дополнительной молитвой фаджра и обязательной утренней молитвой'),
    ('madarij-v2-p042-draft',
     'А когда меня постигает то, чего я опасался, — либо большее или меньшее, — я вновь и вновь произношу:',
     'А когда меня постигает именно то, чего я ожидал, или нечто большее или меньшее, я вновь и вновь произношу:'),
    # Printed p. 89: five elements of the unnamed speaker’s answer.
    ('madarij-v2-p089-draft',
     '«Любовь к Аллаху, радость близости к Нему, тоска по встрече с Ним, обращение к Нему и отвращение от всего остального»',
     '«Любить Аллаха, находить в Нём отраду, горячо желать встречи с Ним, обращаться к Нему и отворачиваться от всего, кроме Него»'),
    # Reported account on print 96. Preserve all four speeches and their attribution.
    ('madarij-v2-p096-draft',
     'Передают рассказ о том, как Иблис явился Яхье, сыну Закарии, мир им обоим. Яхья спросил: «Удавалось ли тебе когда-нибудь чего-нибудь добиться от меня?» Тот ответил: «Нет. Однако однажды вечером тебе подали пищу, и я сделал её желанной для тебя, пока ты не насытился и не проспал своё обычное поклонение». Яхья сказал: «Беру перед Аллахом обязательство больше никогда не есть досыта». Иблис ответил: «А я беру перед Аллахом обязательство больше никогда никому не давать совета».',
     'Рассказывают, что Иблис явился Яхье, сыну Закарии, мир им обоим. Яхья спросил его: «Удавалось ли тебе хоть раз добиться от меня чего-нибудь?» Иблис ответил: «Нет, разве что однажды ночью тебе подали еду, и я вызвал у тебя желание её съесть, пока ты не насытился и не проспал своё обычное поклонение». Яхья сказал: «Обязуюсь перед Аллахом никогда не есть досыта». Иблис ответил: «И я обязуюсь перед Аллахом никогда никому не давать совета».'),
})

# Two exact source-checked quotations on printed pages 99–100.
REVIEWED_ITTISAM_QUOTES = frozenset({
    ('madarij-v2-p099-draft', '«Аллах — ваш Покровитель. Прекрасен Покровитель и прекрасен Помощник!»', '«И прибегайте к защите Аллаха. Он — ваш Покровитель. Прекрасен Покровитель и прекрасен Помощник!»'),
    ('madarij-v2-p100-draft', '«Придерживайтесь единства общины, ибо это вервь Аллаха, за которую Он велел держаться. То, что вам неприятно внутри единой общины и при повиновении, лучше того, что кажется вам желанным в разделении».', '«Держитесь общины, ибо она — вервь Аллаха, за которую Он велел держаться. То, что вам не нравится в общине и в повиновении, лучше того, что вам нравится в разобщённости».'),
})

# Source-checked direct speech on printed 101–102.
REVIEWED_P101_102_QUOTE_EDITS = frozenset({
    ('madarij-v2-p101-draft', 'Страсти не способны отклонить его', 'С ним страсти не сбивают с пути'),
    ('madarij-v2-p102-draft', '«Кто постился в Рамадан с верой и надеждой на награду…» и: «Кто проводил Ночь предопределения в молитве с верой и надеждой на награду, тому будет прощено…»', '«Кто постился в Рамадан с верой и надеждой на награду… и кто провёл Ночь предопределения в молитве с верой и надеждой на награду, тому будет прощено»'),
})

# Source-checked direct speech on printed 103–104.
REVIEWED_P103_104_QUOTE_EDITS = frozenset({
    ('madarij-v2-p103-draft', 'Что касается прибегания к защите Самого Аллаха, то это упование на Него, поиск покровительства и защиты у Него, обращение с мольбой, чтобы Он охранял раба, препятствовал вреду, оберегал и отводил опасности. Плод такой защиты заключается в том, что Аллах отводит вред от Своего раба. Ведь «Аллах защищает тех, кто уверовал» (сура «Аль-Хадж», 22:38).', 'Прибегать к защите Аллаха — значит уповать на Него, искать у Него защиты и укрываться под Его покровительством, просить Его охранять раба, защищать его, оберегать и отводить от него вред. Плод обращения за этой защитой в том, что Аллах отводит вред от раба. А Аллах защищает тех, кто уверовал.'),
    ('madarij-v2-p104-draft', '«Это имеет три степени. Первая — прибегание обычных людей к переданному сообщению посредством смиренного принятия и покорности: они верят обещанию и угрозе, возвеличивают повеление и запрет и строят отношения на убеждённости и справедливом отношении».', '«У этого три степени. Обычные люди держатся за сообщённое им, принимая его и покоряясь ему: верят обещанию и угрозе, почитают повеление и запрет и строят свои отношения на твёрдой убеждённости и справедливости».'),
})

# Source-checked expressions on printed 105–106.
REVIEWED_P105_106_QUOTE_EDITS = frozenset({
    ('madarij-v2-p105-draft', 'В другом сообщении сказано: «О сын Адама! Ты несправедлив ко Мне. Моё добро нисходит к тебе, а твоё зло восходит ко Мне. Я привлекаю тебя благами, хотя не нуждаюсь в тебе; ты же вызываешь Моё недовольство грехами, хотя полностью нуждаешься во Мне. Благородный ангел непрерывно возносит ко Мне сообщения о твоих дурных делах».', 'В другом сообщении сказано: «Сын Адама! Ты несправедлив ко Мне. Моё добро нисходит к тебе, а твоё зло восходит ко Мне. Я Своими благами располагаю тебя к любви ко Мне, хотя не нуждаюсь в тебе, а ты своими грехами навлекаешь на себя Мою неприязнь, хотя нуждаешься во Мне. И благородный ангел снова и снова восходит ко Мне с твоим дурным делом».'),
    ('madarij-v2-p106-draft', 'В другом предании приводятся слова: «О сын Адама! Не проходит ни одного нового дня, чтобы от Меня к тебе не приходил новый удел, тогда как ангелы приносили от тебя известия о дурных делах. Ты ешь Мою пищу и ослушиваешься Меня; взываешь ко Мне — и Я отвечаю; просишь — и Я дарую. Я призываю тебя в Мой Рай, но ты отказываешься. Это несправедливо».', 'В другом предании приводятся слова: «О сын Адама! Каждый новый день от Меня приходит к тебе новый удел, а ангелы приходят с твоим дурным делом. Ты ешь то, чем Я наделяю тебя, и ослушиваешься Меня; взываешь ко Мне — и Я отвечаю тебе; просишь Меня — и Я даю тебе. Я зову тебя в Мой Рай, а ты отказываешься. Нет в этом справедливости».'),
    ('madarij-v2-p106-draft', 'Клянусь Аллахом, то, что шейх назвал «прибеганием обычных людей», в действительности и есть прибегание самых избранных из избранных. Но шейх, да помилует его Аллах, был человеком, перед которым подняли знамя духовного исчезновения (*фана*); он поспешил к нему, не страшась ничьих упрёков и не видя ступени выше этой.', 'Клянусь Аллахом, то, что шейх назвал прибеганием обычных людей, в действительности и есть прибегание самых избранных из избранных. Но шейх, да помилует его Аллах, был из тех, перед кем подняли знамя исчезновения (фана). Он устремился к нему, не поддаваясь ничьим упрёкам и не видя ступени выше этой.'),
    ('madarij-v2-p106-draft', 'Автор «Маназиль» сказал: «Прибегание избранных — посредством отрешения: удерживать волю в сдержанности; проявлять к творениям широту прекрасного нрава; решительно отбрасывать привязанности. Это и есть держание за самую надёжную рукоять».', 'Он сказал: «Прибегание избранных — посредством отрешения: беречь свою волю, сдерживая её; широко проявлять добрый нрав к людям; решительно отбрасывать привязанности. Так держатся за самую надёжную рукоять».'),
})

# Source-checked expressions on printed 107–108.
REVIEWED_P107_108_QUOTE_EDITS = frozenset({
    ('madarij-v2-p107-draft', 'Он хочет сказать, что душа отказывается от собственных интересов тремя способами.\n\nПервый — оберегать и удерживать свою волю от всего, кроме Всевышнего Аллаха. Это напоминает состояние Абу Язида, да помилует его Аллах. На вопрос «Чего ты желаешь?» тот ответил: «Желаю ничего не желать».', 'Он имеет в виду отрешение души от её собственных стремлений в этих трёх отношениях. Человек бережёт свою волю, удерживая её от всего, кроме Всевышнего Аллаха. Это похоже на то, что Абу Язид, да помилует его Аллах, рассказал о себе. Когда его спросили: «Чего ты хочешь?», он ответил: «Хочу не хотеть».'),
    ('madarij-v2-p107-draft', 'Второй — «проявлять к творениям широту прекрасного нрава». В этом заключается сущность того, что называют *тасаввуфом*, ведь один из познавших Аллаха сказал: «Тасаввуф — это нрав; кто превзошёл тебя прекрасным нравом, тот превзошёл тебя в тасаввуфе». Добрый нрав и воспитание души благородными качествами указывают на широту сердца и щедрость внутренней природы человека.', 'Второе — «широко проявлять добрый нрав к людям». В этом суть тасаввуфа. Как сказал один из познавших Аллаха: «Тасаввуф — это нрав. Кто превзошёл тебя нравом, превзошёл тебя и в тасаввуфе». Добрый нрав и очищение души благородными качествами говорят о широте сердца человека, о благородстве его души и натуры.'),
    ('madarij-v2-p108-draft', 'Имама Ахмада, да помилует его Аллах, спросили: «Может ли человек быть отрешённым от мира, если у него тысяча динаров?» Он ответил: «Да, при условии, что он не радуется их прибавлению и не печалится об уменьшении». Поэтому сподвижники, да будет доволен ими Аллах, были самыми отрешёнными в общине, несмотря на имевшееся у некоторых имущество.', 'Имама Ахмада, да помилует его Аллах, спросили: «Может ли человек быть отрешённым от мирского, если у него тысяча динаров?» Он ответил: «Да, при условии, что он не радуется, когда их становится больше, и не печалится, когда их становится меньше». Поэтому сподвижники, да будет доволен ими Аллах, были самыми отрешёнными от мирского в общине, хотя и владели имуществом.'),
})

# Exact relocation of the translator note, outside the cited account on print 54.
REVIEWED_NOTE_RELOCATIONS = frozenset({
    ('madarij-v2-p054-draft', '\n\n**Примечание переводчика (источник и достоверность):** Приведённое на страницах 53–54 длинное сообщение не установлено как достоверный хадис в этой полной форме; аль-Альбани указывал на ошибочность приписывания полного текста «Муснаду» Ахмада. Краткая передача о море имеет слабый иснад. Некоторые выражения имеют параллели в достоверных хадисах, но это не доказывает достоверности всего сообщения. Это замечание переводчика, а не слова Ибн аль-Каййима.\n\nНа этом', '\n\nНа этом'),
})

# Exact clarification of Ibn al-Qayyim's own gloss after أي (printed p. 55).
# Print 86: exact repetitions in Ibn al-Qayyim’s personification, not a quoted verse.
REVIEWED_AUTHOR_EXHORTATION_EDITS = frozenset({
    ('madarij-v2-p086-draft',
     "«Караван ушёл вперёд и опередил тебя! Догоняй, догоняй! Отправляйся в путь!»",
     "«Караван ушёл вперёд, ты отстал! Догоняй, догоняй! В путь, в путь!»"),
    ('madarij-v2-p086-draft',
     "И когда на него набрасывается засада врага или дорожный разбойник, они восклицают: «Осторожно! Берегись! Укрепись защитой Аллаха, ищи Его помощи",
     "И всякий раз, когда он попадает во вражескую засаду или ему преграждает путь разбойник, они взывают: «Берегись, берегись! Ищи защиты у Аллаха и проси Его о помощи"),
    # The reported satanic suggestion is indirect (بأن), not a direct quotation.
    ('madarij-v2-p091-draft',
     'Когда необходимо присутствовать при излишних дозволенных занятиях, пусть человек старается, если сможет, превратить собрание в дело повиновения Аллаху. Пусть ободряет себя, укрепляет сердце и не слушает внушений шайтана, который хочет помешать ему, говоря: «Это показуха, желание продемонстрировать свои знания и духовное положение» и тому подобное. Пусть борется с этими внушениями, ищет помощи у Всевышнего Аллаха и старается принести людям сколько возможно добра.',
     'Если же нужно быть среди них, когда они предаются излишествам в дозволенном, пусть человек постарается, если сможет, сделать так, чтобы это собрание стало проявлением повиновения Аллаху. Пусть ободряет себя, укрепляет сердце и не обращает внимания на внушение шайтана, которое удерживает его от этого мыслью, будто он поступает напоказ, желая показать свои знания и духовное состояние, или чем-то подобным. Пусть противится этому внушению, обращается за помощью к Всевышнему Аллаху и приносит этим людям столько добра, сколько сможет.'),
})


REVIEWED_AUTHOR_GLOSS_EDITS = frozenset({
    ('madarij-v2-p055-draft', '«Обратитесь к Нему — ты сам и твоя община».',
     'Иными словами: ты и твоя община обратите свои лица к религии, возвращаясь к Нему.'),
})

# Exact, source-checked response formula and al-Harawi excerpts/glosses on pp. 59–60.
REVIEWED_RESPONSE_AND_MANAZIL_EDITS = frozenset({
    ('madarij-v2-p080-draft',
     'уменьшению излишнего общения с людьми, бесплодных мечтаний, привязанности к чему-либо помимо Аллаха, чрезмерной сытости и сна',
     'тому, чтобы меньше общаться, предаваться мечтам, привязываться к чему-либо помимо Аллаха, есть досыта и спать'),
    ('madarij-v2-p069-draft',
     '«…и вернуть утраченную цель».',
     '«…и достичь искомого».'),
    ('madarij-v2-p065-draft',
     'Возвращение к Нему своим состоянием становится правильным благодаря трём вещам:',
     'Возвращение к Нему становится правильным духовным состоянием лишь при трёх условиях:'),
    ('madarij-v2-p059-draft',
     '«Я здесь, перед Тобой, и счастлив исполнить Твою волю»',
     '«Отвечаю на Твой зов и повинуюсь Тебе»'),
    ('madarij-v2-p059-draft',
     '«Возвращение к Нему через исправление становится правильным благодаря трём вещам: избавлению от обязательств, боли из-за падений и восполнению упущенного».',
     '«Возвращение к Нему с исправлением становится правильным лишь благодаря трём вещам: освобождению от того, за что человек в ответе, боли от проступков и восполнению упущенного».'),
    ('madarij-v2-p059-draft',
     '«Избавление от обязательств» означает покаяние в грехах, совершённых человеком перед Аллахом, и возвращение прав тем людям, перед которыми он обязан.',
     '«Освободиться от того, за что человек в ответе» означает покаяться в грехах перед Аллахом и отдать людям то, что им причитается.'),
    ('madarij-v2-p059-draft',
     '«Боль из-за падений» может означать две вещи.',
     '«Боль от проступков» может означать две вещи.'),
    ('madarij-v2-p060-draft',
     '«Возвращение к Нему посредством верности завету становится правильным благодаря трём вещам: избавлению от наслаждения грехом, отказу от презрительного отношения к беспечным — с опасением за них и надеждой за себя — и тщательному распознаванию изъянов собственного служения».',
     '«Возвращение к Нему с верностью завету становится правильным лишь благодаря трём вещам: избавлению от сладости греха, отказу смотреть свысока на беспечных из опасения за них и с надеждой за себя, и тщательному рассмотрению изъяна в своём служении».'),
})


def quoted_text(value: str) -> list[str]:
    """Protect both common Russian quotation-mark conventions."""
    # A quoted continuation may begin the next printed page without an opening mark.
    leading = re.match(r"^[^«»]*»", value, flags=re.S)
    return ([leading[0]] if leading else []) + re.findall(
        r"«[^»]*»|“[^”]*”", value, flags=re.S
    )


def source_pages(paragraph: dict) -> tuple[int, int]:
    match = re.search(r"стр\.\s*(\d+)(?:[–-](\d+))?", paragraph["source"])
    if not match:
        raise ValueError("Missing printed-page provenance: " + paragraph["id"])
    return int(match.group(1)), int(match.group(2) or match.group(1))


def reviewed_corpus(source: Path = SOURCE, manifest_dir: Path = MANIFEST_DIR) -> tuple[dict, dict]:
    source_bytes = source.read_bytes()
    sha = hashlib.sha256(source_bytes).hexdigest()
    revised = json.loads(source_bytes)
    chapters = revised["chapters"]
    if revised["volume"] != 2 or len(chapters) != 9:
        raise ValueError("Unexpected volume 2 canonical structure")
    paragraphs = [p for chapter in chapters for p in chapter["paragraphs"]]
    if len(paragraphs) != 676:
        raise ValueError("Volume 2 paragraph count changed")
    index = {p["id"]: n for n, p in enumerate(paragraphs)}
    if len(index) != len(paragraphs):
        raise ValueError("Duplicate author paragraph IDs")
    by_id = {p["id"]: p for p in paragraphs}
    used = set()
    manifests = sorted(manifest_dir.glob(MANIFEST_PATTERN))
    if not manifests:
        raise ValueError("No volume 2 literary review manifests")
    report = {
        "source_sha256": sha,
        "total_chapters": len(chapters),
        "total_paragraphs": len(paragraphs),
        "batches": []
    }
    for path in manifests:
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("source") != "app/src/main/assets/volume2-preview.json":
            raise ValueError("Wrong volume 2 source file: " + path.name)
        if manifest.get("source_sha256") != sha:
            raise ValueError("Canonical volume 2 SHA changed: " + path.name)
        scope = manifest["scope"]
        ids = scope["paragraph_ids"]
        if not ids or ids != manifest["reviewed_paragraph_ids"] or len(ids) != len(set(ids)):
            raise ValueError("Incomplete or duplicated reviewed IDs: " + path.name)
        if any(pid not in index for pid in ids) or any(pid in used for pid in ids):
            raise ValueError("Unknown or overlapping reviewed paragraphs: " + path.name)
        positions = [index[pid] for pid in ids]
        if positions != list(range(positions[0], positions[-1] + 1)):
            raise ValueError("Editorial scope is not contiguous: " + path.name)
        actual_chapter_ids = [
            chapter["id"] for chapter in chapters
            if any(p["id"] in ids for p in chapter["paragraphs"])
        ]
        if actual_chapter_ids != scope["chapter_ids"]:
            raise ValueError("Chapter IDs changed: " + path.name)
        pages = [source_pages(by_id[pid]) for pid in ids]
        if (min(a for a, _ in pages), max(b for _, b in pages)) != (
            scope["first_page"], scope["last_page"]
        ):
            raise ValueError("Printed page boundaries changed: " + path.name)
        touched = set()
        for edit in manifest["replacements"]:
            pid, old, new = edit["paragraphId"], edit["find"], edit["replace"]
            if pid not in ids or not old or not new or not edit.get("reason"):
                raise ValueError("Out-of-scope or empty edit: " + pid)
            paragraph = by_id[pid]
            original_ru = paragraph["ru"]
            if original_ru.count(old) != 1:
                raise ValueError("Literary edit anchor stale or repeated: " + pid + " " + old[:80])
            updated_ru = original_ru.replace(old, new, 1)
            if (quoted_text(original_ru) != quoted_text(updated_ru)
                    and (pid, old, new) not in REVIEWED_AUTHOR_QUESTION_EDITS
                    and (pid, old, new) not in REVIEWED_HADITH_WORDING_EDITS
                    and (pid, old, new) not in REVIEWED_ITTISAM_QUOTES
                    and (pid, old, new) not in REVIEWED_P101_102_QUOTE_EDITS
                    and (pid, old, new) not in REVIEWED_P103_104_QUOTE_EDITS
                    and (pid, old, new) not in REVIEWED_P105_106_QUOTE_EDITS
                    and (pid, old, new) not in REVIEWED_P107_108_QUOTE_EDITS
                    and (pid, old, new) not in REVIEWED_VERSE_BOUNDARY_EDITS
                    and (pid, old, new) not in REVIEWED_VERSE_WORDING_EDITS
                    and (pid, old, new) not in REVIEWED_POETRY_EDITS
                    and (pid, old, new) not in REVIEWED_ACCOUNT_EDITS
                    and (pid, old, new) not in REVIEWED_NOTE_RELOCATIONS
                    and (pid, old, new) not in REVIEWED_AUTHOR_GLOSS_EDITS
                    and (pid, old, new) not in REVIEWED_AUTHOR_EXHORTATION_EDITS
                    and (pid, old, new) not in REVIEWED_RESPONSE_AND_MANAZIL_EDITS):
                raise ValueError("Protected quotation changed: " + pid)
            paragraph["ru"] = updated_ru
            if not paragraph["ru"].strip():
                raise ValueError("Russian paragraph erased: " + pid)
            touched.add(pid)
        used.update(ids)
        report["batches"].append({
            "file": path.name,
            "first_page": scope["first_page"],
            "last_page": scope["last_page"],
            "reviewed_paragraphs": len(ids),
            "replacements": len(manifest["replacements"]),
            "edited_paragraphs": len(touched),
            "rejected_candidates": len(manifest.get("rejected_candidates", [])),
        })
    if any(not p.get("ar", "").strip() or not p.get("ru", "").strip() for p in paragraphs):
        raise ValueError("Arabic original or Russian text is missing")
    report["reviewed_paragraphs"] = len(used)
    report["replacements"] = sum(b["replacements"] for b in report["batches"])
    report["edited_paragraphs"] = sum(b["edited_paragraphs"] for b in report["batches"])
    return revised, report


def build(source: Path = SOURCE, manifest_dir: Path = MANIFEST_DIR,
          output: Path = OUTPUT) -> dict:
    if source.resolve() == output.resolve():
        raise ValueError("Refusing to overwrite canonical volume 2")
    reviewed, report = reviewed_corpus(source, manifest_dir)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(reviewed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=OUTPUT)
    args = parser.parse_args()
    build(output=args.out)
