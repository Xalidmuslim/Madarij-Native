"""Volume 2 additional literary review tests: no independent religious checking."""
from __future__ import annotations

import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_reviewed_bilingual_volume2 import (
    SOURCE, MANIFEST_DIR, reviewed_corpus
)
from tools.render_volume2_editorial import build as render_build


class Volume2LiteraryReviewTest(unittest.TestCase):
    def test_canonical_source_and_arabic_are_unchanged(self):
        raw = SOURCE.read_bytes()
        original = json.loads(raw)
        revised, report = reviewed_corpus()
        self.assertEqual(report["source_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(len(revised["chapters"]), 9)
        self.assertEqual(sum(len(c["paragraphs"]) for c in revised["chapters"]), 676)
        self.assertEqual(len(report["batches"]), 303)
        self.assertEqual(report["reviewed_paragraphs"], 676)
        self.assertEqual(report["replacements"], 2983)
        self.assertEqual(report["edited_paragraphs"], 670)
        self.assertEqual(report["batches"][0]["rejected_candidates"], 1)
        self.assertEqual(
            {k: v for k, v in original.items() if k != "chapters"},
            {k: v for k, v in revised.items() if k != "chapters"}
        )
        changed_ids = []
        for i, (a_chapter, b_chapter) in enumerate(zip(
            original["chapters"], revised["chapters"]
        )):
            self.assertEqual(set(a_chapter), set(b_chapter))
            for key in a_chapter:
                if key != "paragraphs":
                    self.assertEqual(a_chapter[key], b_chapter[key])
            for p, q in zip(a_chapter["paragraphs"], b_chapter["paragraphs"]):
                self.assertEqual(
                    {k: v for k, v in p.items() if k != "ru"},
                    {k: v for k, v in q.items() if k != "ru"},
                )
                if p["ru"] != q["ru"]:
                    if i == 2:
                        self.assertIn(p["id"], {"madarij-v2-p081-draft", "madarij-v2-p082-draft", "madarij-v2-p083-draft", "madarij-v2-p084-draft", "madarij-v2-p085-draft", "madarij-v2-p086-draft", "madarij-v2-p087-draft", "madarij-v2-p088-draft", "madarij-v2-p089-draft", "madarij-v2-p090-draft", "madarij-v2-p091-draft", "madarij-v2-p092-draft", "madarij-v2-p093-draft", "madarij-v2-p094-draft", "madarij-v2-p095-draft", "madarij-v2-p096-draft", "madarij-v2-p097-draft", "madarij-v2-p098-draft", "madarij-v2-p099-draft", "madarij-v2-p100-draft", "madarij-v2-p101-draft", "madarij-v2-p102-draft", "madarij-v2-p103-draft", "madarij-v2-p104-draft", "madarij-v2-p105-draft", "madarij-v2-p106-draft", "madarij-v2-p107-draft", "madarij-v2-p108-draft", "madarij-v2-p109-draft", "madarij-v2-p110-draft", "madarij-v2-p111-draft", "madarij-v2-p112-draft", "madarij-v2-p113-draft", "madarij-v2-p114-draft", "madarij-v2-p115-draft", "madarij-v2-p116-draft", "madarij-v2-p117-draft", "madarij-v2-p118-draft", "madarij-v2-p119-draft", "madarij-v2-p120-draft", "madarij-v2-p121-draft", "madarij-v2-p122-draft", "madarij-v2-p123-draft", "madarij-v2-p124-draft", "madarij-v2-p125-draft", "madarij-v2-p126-draft", "madarij-v2-p127-draft", "madarij-v2-p128-draft", "madarij-v2-p129-draft", "madarij-v2-p130-draft", "madarij-v2-p131-draft", "madarij-v2-p132-draft", "madarij-v2-p133-draft", "madarij-v2-p134-draft", "madarij-v2-p135-draft", "madarij-v2-p136-draft", "madarij-v2-p137-draft", "madarij-v2-p138-draft", "madarij-v2-p139-draft", "madarij-v2-p140-draft", "madarij-v2-p141-draft", "madarij-v2-p142-draft", "madarij-v2-p143-draft", "madarij-v2-p144-draft", "madarij-v2-p145-draft", "madarij-v2-p146-draft", "madarij-v2-p147-draft", "madarij-v2-p148-draft", "madarij-v2-p149-draft", "madarij-v2-p150-draft"})
                    elif i == 3:
                        self.assertIn(p["id"], {"madarij-v2-p151-draft", "madarij-v2-p152-draft", "madarij-v2-p153-draft", "madarij-v2-p154-draft", "madarij-v2-p155-draft", "madarij-v2-p156-draft", "madarij-v2-p157-draft", "madarij-v2-p158-draft", "madarij-v2-p159-draft", "madarij-v2-p160-draft", "madarij-v2-p161-draft", "madarij-v2-p162-draft", "madarij-v2-p163-draft", "madarij-v2-p164-draft", "madarij-v2-p165-draft", "madarij-v2-p166-draft", "madarij-v2-p167-draft", "madarij-v2-p168-draft", "madarij-v2-p169-draft", "madarij-v2-p170-draft", "madarij-v2-p171-draft", "madarij-v2-p172-draft", "madarij-v2-p173-draft", "madarij-v2-p174-draft", "madarij-v2-p175-draft", "madarij-v2-p176-draft", "madarij-v2-p177-draft", "madarij-v2-p178-draft", "madarij-v2-p179-draft", "madarij-v2-p180-draft", "madarij-v2-p181-draft", "madarij-v2-p182-draft", "madarij-v2-p183-draft", "madarij-v2-p184-draft", "madarij-v2-p185-draft", "madarij-v2-p186-draft", "madarij-v2-p187-draft", "madarij-v2-p188-draft", "madarij-v2-p189-draft", "madarij-v2-p190-draft", "madarij-v2-p191-draft", "madarij-v2-p192-draft", "madarij-v2-p193-draft", "madarij-v2-p194-draft", "madarij-v2-p195-draft", "madarij-v2-p196-draft", "madarij-v2-p197-draft", "madarij-v2-p198-draft", "madarij-v2-p199-draft", "madarij-v2-p200-draft", "madarij-v2-p201-draft", "madarij-v2-p202-draft", "madarij-v2-p203-draft", "madarij-v2-p204-draft", "madarij-v2-p205-draft", "madarij-v2-p206-draft", "madarij-v2-p207-draft", "madarij-v2-p208-draft", "madarij-v2-p209-draft", "madarij-v2-p210-draft", "madarij-v2-p211-draft", "madarij-v2-p212-draft", "madarij-v2-p213-draft", "madarij-v2-p214-draft", "madarij-v2-p215-draft", "madarij-v2-p216-draft", "madarij-v2-p217-draft", "madarij-v2-p218-draft", "madarij-v2-p219-draft", "madarij-v2-p220-draft"})
                    elif i == 4:
                        self.assertIn(p["id"], {"madarij-v2-p221-draft", "madarij-v2-p222-draft", "madarij-v2-p223-draft", "madarij-v2-p224-draft", "madarij-v2-p225-draft", "madarij-v2-p226-draft", "madarij-v2-p227-draft", "madarij-v2-p228-draft", "madarij-v2-p229-draft", "madarij-v2-p230-draft", "madarij-v2-p231-draft", "madarij-v2-p232-draft", "madarij-v2-p233-draft", "madarij-v2-p234-draft", "madarij-v2-p235-draft", "madarij-v2-p236-draft", "madarij-v2-p237-draft", "madarij-v2-p238-draft", "madarij-v2-p239-draft", "madarij-v2-p240-draft", "madarij-v2-p241-draft", "madarij-v2-p242-draft", "madarij-v2-p243-draft", "madarij-v2-p244-draft", "madarij-v2-p245-draft", "madarij-v2-p246-draft", "madarij-v2-p247-draft", "madarij-v2-p248-draft", "madarij-v2-p249-draft", "madarij-v2-p250-draft", "madarij-v2-p251-draft", "madarij-v2-p252-draft", "madarij-v2-p253-draft", "madarij-v2-p254-draft", "madarij-v2-p255-draft", "madarij-v2-p256-draft", "madarij-v2-p257-draft", "madarij-v2-p258-draft", "madarij-v2-p259-draft", "madarij-v2-p260-draft", "madarij-v2-p261-draft", "madarij-v2-p262-draft", "madarij-v2-p263-draft", "madarij-v2-p264-draft", "madarij-v2-p265-draft", "madarij-v2-p266-draft", "madarij-v2-p267-draft", "madarij-v2-p268-draft", "madarij-v2-p269-draft", "madarij-v2-p270-draft", "madarij-v2-p271-draft", "madarij-v2-p272-draft", "madarij-v2-p273-draft", "madarij-v2-p274-draft", "madarij-v2-p275-draft", "madarij-v2-p276-draft", "madarij-v2-p277-draft", "madarij-v2-p278-draft", "madarij-v2-p279-draft", "madarij-v2-p280-draft", "madarij-v2-p281-draft", "madarij-v2-p282-draft", "madarij-v2-p283-draft", "madarij-v2-p284-draft", "madarij-v2-p285-draft", "madarij-v2-p286-draft", "madarij-v2-p287-draft", "madarij-v2-p288-draft", "madarij-v2-p289-draft", "madarij-v2-p290-draft", "madarij-v2-p291-draft", "madarij-v2-p292-draft", "madarij-v2-p293-draft", "madarij-v2-p294-draft", "madarij-v2-p295-draft", "madarij-v2-p296-draft", "madarij-v2-p297-draft", "madarij-v2-p298-draft", "madarij-v2-p299-draft", "madarij-v2-p300-draft", "madarij-v2-p301-draft", "madarij-v2-p302-draft", "madarij-v2-p303-draft", "madarij-v2-p304-draft", "madarij-v2-p305-draft", "madarij-v2-p306-draft", "madarij-v2-p307-draft", "madarij-v2-p308-draft", "madarij-v2-p309-draft", "madarij-v2-p310-draft", "madarij-v2-p311-draft", "madarij-v2-p312-draft", "madarij-v2-p313-draft", "madarij-v2-p314-draft", "madarij-v2-p315-draft", "madarij-v2-p316-draft", "madarij-v2-p317-draft", "madarij-v2-p318-draft", "madarij-v2-p319-draft", "madarij-v2-p320-draft"})
                    elif i == 5:
                        self.assertIn(p["id"], {"madarij-v2-p321-draft", "madarij-v2-p322-draft", "madarij-v2-p323-draft", "madarij-v2-p324-draft", "madarij-v2-p325-draft", "madarij-v2-p326-draft", "madarij-v2-p327-draft", "madarij-v2-p328-draft", "madarij-v2-p329-draft", "madarij-v2-p330-draft", "madarij-v2-p331-draft", "madarij-v2-p332-draft", "madarij-v2-p333-draft", "madarij-v2-p334-draft", "madarij-v2-p335-draft", "madarij-v2-p336-draft", "madarij-v2-p337-draft", "madarij-v2-p338-draft", "madarij-v2-p339-draft", "madarij-v2-p340-draft", "madarij-v2-p341-draft", "madarij-v2-p342-draft", "madarij-v2-p343-draft", "madarij-v2-p344-draft", "madarij-v2-p345-draft", "madarij-v2-p346-draft", "madarij-v2-p347-draft", "madarij-v2-p348-draft", "madarij-v2-p349-draft", "madarij-v2-p350-draft", "madarij-v2-p351-draft", "madarij-v2-p352-draft", "madarij-v2-p353-draft", "madarij-v2-p354-draft", "madarij-v2-p355-draft", "madarij-v2-p356-draft", "madarij-v2-p357-draft", "madarij-v2-p358-draft", "madarij-v2-p359-draft", "madarij-v2-p360-draft", "madarij-v2-p361-draft", "madarij-v2-p362-draft", "madarij-v2-p363-draft", "madarij-v2-p364-draft", "madarij-v2-p365-draft", "madarij-v2-p366-draft", "madarij-v2-p367-draft", "madarij-v2-p368-draft", "madarij-v2-p369-draft", "madarij-v2-p370-draft", "madarij-v2-p371-draft", "madarij-v2-p372-draft", "madarij-v2-p373-draft", "madarij-v2-p374-draft", "madarij-v2-p375-draft", "madarij-v2-p376-draft", "madarij-v2-p377-draft", "madarij-v2-p378-draft", "madarij-v2-p379-draft", "madarij-v2-p380-draft", "madarij-v2-p381-draft", "madarij-v2-p382-draft", "madarij-v2-p383-draft", "madarij-v2-p384-draft", "madarij-v2-p385-draft", "madarij-v2-p386-draft", "madarij-v2-p387-draft", "madarij-v2-p388-draft", "madarij-v2-p389-draft", "madarij-v2-p390-draft", "madarij-v2-p391-draft", "madarij-v2-p392-draft", "madarij-v2-p393-draft", "madarij-v2-p394-draft", "madarij-v2-p395-draft", "madarij-v2-p396-draft", "madarij-v2-p397-draft", "madarij-v2-p398-draft", "madarij-v2-p399-draft", "madarij-v2-p400-draft", "madarij-v2-p401-draft", "madarij-v2-p402-draft", "madarij-v2-p403-draft", "madarij-v2-p404-draft", "madarij-v2-p405-draft", "madarij-v2-p406-draft", "madarij-v2-p407-draft", "madarij-v2-p408-draft", "madarij-v2-p409-draft", "madarij-v2-p410-draft", "madarij-v2-p411-draft", "madarij-v2-p412-draft", "madarij-v2-p413-draft", "madarij-v2-p414-draft", "madarij-v2-p415-draft", "madarij-v2-p416-draft", "madarij-v2-p417-draft", "madarij-v2-p418-draft", "madarij-v2-p419-draft", "madarij-v2-p420-draft"})
                    elif i == 6:
                        self.assertIn(p["id"], {"madarij-v2-p421-draft", "madarij-v2-p422-draft", "madarij-v2-p423-draft", "madarij-v2-p424-draft", "madarij-v2-p425-draft", "madarij-v2-p426-draft", "madarij-v2-p427-draft", "madarij-v2-p428-draft", "madarij-v2-p429-draft", "madarij-v2-p430-draft", "madarij-v2-p431-draft", "madarij-v2-p432-draft", "madarij-v2-p433-draft", "madarij-v2-p434-draft", "madarij-v2-p435-draft", "madarij-v2-p436-draft", "madarij-v2-p437-draft", "madarij-v2-p438-draft", "madarij-v2-p439-draft", "madarij-v2-p440-draft", "madarij-v2-p441-draft", "madarij-v2-p442-draft", "madarij-v2-p443-draft", "madarij-v2-p444-draft", "madarij-v2-p445-draft", "madarij-v2-p446-draft", "madarij-v2-p447-draft", "madarij-v2-p448-draft", "madarij-v2-p449-draft", "madarij-v2-p450-draft", "madarij-v2-p451-draft", "madarij-v2-p452-draft", "madarij-v2-p453-draft", "madarij-v2-p454-draft", "madarij-v2-p455-draft", "madarij-v2-p456-draft", "madarij-v2-p457-draft", "madarij-v2-p458-draft", "madarij-v2-p459-draft", "madarij-v2-p460-draft", "madarij-v2-p461-draft", "madarij-v2-p462-draft", "madarij-v2-p463-draft", "madarij-v2-p464-draft", "madarij-v2-p465-draft", "madarij-v2-p466-draft", "madarij-v2-p467-draft", "madarij-v2-p468-draft", "madarij-v2-p469-draft", "madarij-v2-p470-draft", "madarij-v2-p471-draft", "madarij-v2-p472-draft", "madarij-v2-p473-draft", "madarij-v2-p474-draft", "madarij-v2-p475-draft", "madarij-v2-p476-draft", "madarij-v2-p477-draft", "madarij-v2-p478-draft", "madarij-v2-p479-draft", "madarij-v2-p480-draft", "madarij-v2-p481-draft", "madarij-v2-p482-draft", "madarij-v2-p483-draft", "madarij-v2-p484-draft", "madarij-v2-p485-draft", "madarij-v2-p486-draft", "madarij-v2-p487-draft", "madarij-v2-p488-draft", "madarij-v2-p489-draft", "madarij-v2-p490-draft", "madarij-v2-p491-draft", "madarij-v2-p492-draft", "madarij-v2-p493-draft", "madarij-v2-p494-draft", "madarij-v2-p495-draft", "madarij-v2-p496-draft", "madarij-v2-p497-draft", "madarij-v2-p498-draft", "madarij-v2-p499-draft", "madarij-v2-p500-draft", "madarij-v2-p501-draft", "madarij-v2-p502-draft", "madarij-v2-p503-draft", "madarij-v2-p504-draft", "madarij-v2-p505-draft", "madarij-v2-p506-draft", "madarij-v2-p507-draft", "madarij-v2-p508-draft", "madarij-v2-p509-draft", "madarij-v2-p510-draft", "madarij-v2-p511-draft", "madarij-v2-p512-draft", "madarij-v2-p513-draft", "madarij-v2-p514-draft", "madarij-v2-p515-draft", "madarij-v2-p516-draft", "madarij-v2-p517-draft", "madarij-v2-p518-draft", "madarij-v2-p519-draft", "madarij-v2-p520-draft"})
                    elif i == 7:
                        self.assertIn(p["id"], {"madarij-v2-p521-draft", "madarij-v2-p522-draft", "madarij-v2-p523-draft", "madarij-v2-p524-draft", "madarij-v2-p525-draft", "madarij-v2-p526-draft", "madarij-v2-p527-draft", "madarij-v2-p528-draft", "madarij-v2-p529-draft", "madarij-v2-p530-draft", "madarij-v2-p531-draft", "madarij-v2-p532-draft", "madarij-v2-p533-draft", "madarij-v2-p534-draft", "madarij-v2-p535-draft", "madarij-v2-p536-draft", "madarij-v2-p537-draft", "madarij-v2-p538-draft", "madarij-v2-p539-draft", "madarij-v2-p540-draft", "madarij-v2-p541-draft", "madarij-v2-p542-draft", "madarij-v2-p543-draft", "madarij-v2-p544-draft", "madarij-v2-p545-draft", "madarij-v2-p546-draft", "madarij-v2-p547-draft", "madarij-v2-p548-draft", "madarij-v2-p549-draft", "madarij-v2-p550-draft", "madarij-v2-p551-draft", "madarij-v2-p552-draft", "madarij-v2-p553-draft", "madarij-v2-p554-draft", "madarij-v2-p555-draft", "madarij-v2-p556-draft", "madarij-v2-p557-draft", "madarij-v2-p558-draft", "madarij-v2-p559-draft", "madarij-v2-p560-draft", "madarij-v2-p561-draft", "madarij-v2-p562-draft", "madarij-v2-p563-draft", "madarij-v2-p564-draft", "madarij-v2-p565-draft", "madarij-v2-p566-draft", "madarij-v2-p567-draft", "madarij-v2-p568-draft", "madarij-v2-p569-draft", "madarij-v2-p570-draft", "madarij-v2-p571-draft", "madarij-v2-p572-draft", "madarij-v2-p573-draft", "madarij-v2-p574-draft", "madarij-v2-p575-draft", "madarij-v2-p576-draft", "madarij-v2-p577-draft", "madarij-v2-p578-draft", "madarij-v2-p579-draft", "madarij-v2-p580-draft", "madarij-v2-p581-draft", "madarij-v2-p582-draft", "madarij-v2-p583-draft", "madarij-v2-p584-draft", "madarij-v2-p585-draft", "madarij-v2-p586-draft", "madarij-v2-p587-draft", "madarij-v2-p588-draft", "madarij-v2-p589-draft", "madarij-v2-p590-draft", "madarij-v2-p591-draft", "madarij-v2-p592-draft", "madarij-v2-p593-draft", "madarij-v2-p594-draft", "madarij-v2-p595-draft", "madarij-v2-p596-draft", "madarij-v2-p597-draft", "madarij-v2-p598-draft", "madarij-v2-p599-draft", "madarij-v2-p600-draft", "madarij-v2-p601-draft", "madarij-v2-p602-draft", "madarij-v2-p603-draft", "madarij-v2-p604-draft", "madarij-v2-p605-draft", "madarij-v2-p606-draft", "madarij-v2-p607-draft", "madarij-v2-p608-draft", "madarij-v2-p609-draft", "madarij-v2-p610-draft", "madarij-v2-p611-draft", "madarij-v2-p612-draft", "madarij-v2-p613-draft", "madarij-v2-p614-draft", "madarij-v2-p615-draft", "madarij-v2-p616-draft", "madarij-v2-p617-draft", "madarij-v2-p618-draft", "madarij-v2-p619-draft", "madarij-v2-p620-draft"})
                    elif i == 8:
                        self.assertIn(p["id"], {"madarij-v2-p621-draft", "madarij-v2-p622-draft", "madarij-v2-p623-draft", "madarij-v2-p624-draft", "madarij-v2-p625-draft", "madarij-v2-p626-draft", "madarij-v2-p627-draft", "madarij-v2-p628-draft", "madarij-v2-p629-draft", "madarij-v2-p630-draft", "madarij-v2-p631-draft", "madarij-v2-p632-draft", "madarij-v2-p633-draft", "madarij-v2-p634-draft", "madarij-v2-p635-draft", "madarij-v2-p636-draft", "madarij-v2-p637-draft", "madarij-v2-p638-draft", "madarij-v2-p639-draft", "madarij-v2-p640-draft", "madarij-v2-p641-draft", "madarij-v2-p642-draft", "madarij-v2-p643-draft", "madarij-v2-p644-draft", "madarij-v2-p645-draft", "madarij-v2-p646-draft", "madarij-v2-p647-draft", "madarij-v2-p648-draft", "madarij-v2-p649-draft", "madarij-v2-p650-draft", "madarij-v2-p651-draft", "madarij-v2-p652-draft", "madarij-v2-p653-draft", "madarij-v2-p654-draft", "madarij-v2-p655-draft", "madarij-v2-p656-draft", "madarij-v2-p657-draft", "madarij-v2-p658-draft", "madarij-v2-p659-draft"})
                    else:
                        self.assertIn(i, (0, 1))
                    changed_ids.append(p["id"])
        self.assertEqual(len(changed_ids), 670)
        self.assertEqual(SOURCE.read_bytes(), raw)

    def test_pages59_60_preserve_response_and_accountability(self):
        data, _ = reviewed_corpus()
        pages = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        p59 = pages["madarij-v2-p059-draft"]
        p60 = pages["madarij-v2-p060-draft"]
        self.assertIn("«Отвечаю на Твой зов и повинуюсь Тебе»", p59)
        self.assertNotIn("счастлив", p59)
        self.assertIn("отдать людям то, что им причитается", p59)
        self.assertIn("«Сын Адама!", p59)
        self.assertIn("Оставшееся время жизни верующего бесценно", p60)
        self.assertTrue(p60.endswith("Тогда"))
        self.assertTrue(pages["madarij-v2-p061-draft"].startswith("на смену"))

    def test_pages61_62_preserve_the_two_states_and_ends_means_contrast(self):
        data, _ = reviewed_corpus()
        pages = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        p61 = pages["madarij-v2-p061-draft"]
        p62 = pages["madarij-v2-p062-draft"]
        self.assertTrue(p61.startswith("на смену ей приходят боль и скорбь"))
        self.assertIn("связано с ним", p61)
        self.assertIn("Ответ: у души три состояния", p61)
        self.assertTrue(p61.endswith("пустыни"))
        self.assertTrue(p62.startswith("и безлюдные дали"))
        self.assertIn("сердце Абу Бакра", p62)
        self.assertTrue(p62.endswith("а борьба на Его пути"))
        self.assertTrue(pages["madarij-v2-p063-draft"].startswith("труднее неё"))

    def test_p57_restores_exact_end_of_verse_quote(self):
        data, _ = reviewed_corpus()
        p = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        t = p["madarij-v2-p057-draft"]
        self.assertIn('«Кроме тех, кто покаялся и исправился» (сура «Аль-Бакара», 2:160)', t)
        self.assertNotIn("и разъяснил", t)
        self.assertIn("Покаяние, за которым следует бездействие", t)

    def test_pages55_56_keep_authorial_voice_and_first_kind_of_return(self):
        data, _ = reviewed_corpus()
        p = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        self.assertIn("утвердился на ней, вступил", p["madarij-v2-p055-draft"])
        self.assertIn("возвращаясь к Нему. Подобным образом", p["madarij-v2-p055-draft"])
        self.assertIn("Как сказал Пророк", p["madarij-v2-p056-draft"])
        self.assertNotIn("автор приводит", p["madarij-v2-p056-draft"])
        self.assertIn("слова относятся ко всякому, кто взывает к Аллаху, когда его постигает беда", p["madarij-v2-p056-draft"])

    def test_page54_editorial_note_separated_from_author(self):
        data, _ = reviewed_corpus()
        page = next(p["ru"] for c in data["chapters"] for p in c["paragraphs"]
                    if p["id"] == "madarij-v2-p054-draft")
        self.assertNotIn("Примечание переводчика", page)
        self.assertIn("в делах и в своём состоянии", page)
        self.assertIn("чтобы знать и понимать", page)
        self.assertIn("не установлено как достоверный хадис",
                      (MANIFEST_DIR / "P054_EDITORIAL_NOTE.md").read_text())

    def test_pages_52_and_53_preserve_links_and_attribution(self):
        data, _ = reviewed_corpus()
        p = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        self.assertIn("после исполнения обязательных предписаний", p["madarij-v2-p052-draft"])
        self.assertIn("Аллах любит его", p["madarij-v2-p052-draft"])
        self.assertIn("как передаётся в книге «Муснад»", p["madarij-v2-p053-draft"])
        self.assertNotIn("Далее Ибн аль-Каййим", p["madarij-v2-p053-draft"])
        self.assertIn("«Не проходит и дня", p["madarij-v2-p053-draft"])

    def test_pages_50_and_51_preserve_the_fathers_land_and_love_passage(self):
        data, _ = reviewed_corpus()
        p = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        self.assertIn("взглянул в сторону земель своего отца", p["madarij-v2-p050-draft"])
        self.assertIn("сладость", p["madarij-v2-p051-draft"])
        self.assertIn("Тот, кого он любит", p["madarij-v2-p051-draft"])
        self.assertIn("двери униженности и нужды в Нём", p["madarij-v2-p051-draft"])

    def test_pages_48_and_49_preserve_restoration_and_the_fathers_care(self):
        data, _ = reviewed_corpus()
        p = {v["id"]: v["ru"] for c in data["chapters"] for v in c["paragraphs"]}
        first = p["madarij-v2-p048-draft"]
        second = p["madarij-v2-p049-draft"]
        self.assertTrue(first.startswith("и послать это благо рабу."))
        self.assertIn("Как близко восстановление к этому сокрушённому сердцу", first)
        self.assertIn("до Дня встречи", first)
        self.assertIn("Его можно видеть лишь", second)
        self.assertIn("поил лучшим питьём и давал лучшую одежду", second)
        self.assertTrue(second.endswith("который подвергал его тяжёлому"))

    def test_pages_46_and_47_distinguish_attribution_attributes_and_negation(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p46 = p["madarij-v2-p046-draft"]
        p47 = p["madarij-v2-p047-draft"]
        self.assertIn("Это не хадис Посланника Аллаха", p46)
        self.assertIn("предание сынов Исраиля", p46)
        self.assertIn("силу, волю, речь, желание, жизнь", p46)
        self.assertIn("действующим по своему выбору", p46)
        self.assertIn("Третье толкование строится на отрицании", p47)
        self.assertIn("смирения, сокрушённости, покорности", p47)
        self.assertIn("в нём ничего нет, им ничего не сделаешь", p47)

    def test_pages_44_and_45_keep_moral_distinctions_and_comparisons(self):
        corpus, _ = reviewed_corpus()
        paragraphs = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        p44 = paragraphs["madarij-v2-p044-draft"]["ru"]
        p45 = paragraphs["madarij-v2-p045-draft"]["ru"]
        self.assertIn("в ослушании, так и в повиновении", p44)
        self.assertIn("ему самому, а через него", p44)
        self.assertIn("как ужаленный", p44)
        self.assertIn("раб достанется не всем им", p45)
        self.assertIn("кто сумеет его захватить", p45)

    def test_page_41_preserves_blessings_causality_and_both_recompenses(self):
        corpus, _ = reviewed_corpus()
        page = next(p["ru"] for chapter in corpus["chapters"] for p in chapter["paragraphs"] if p["id"] == "madarij-v2-p041-draft")
        self.assertIn("блага и бедствия, которые постигают раба от Аллаха", page)
        self.assertIn("происходят из-за грехов", page)
        self.assertIn("скорые награды и наказания", page)

    def test_pages_42_and_43_restore_account_and_distinguish_agency(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertTrue(pages["madarij-v2-p041-draft"].endswith("и не заглажу его"))
        self.assertTrue(pages["madarij-v2-p042-draft"].startswith("покаянием,"))
        self.assertIn("именно то, чего я ожидал, или нечто большее или меньшее", pages["madarij-v2-p042-draft"])
        self.assertIn("Тот, Кто дал ему власть", pages["madarij-v2-p043-draft"])

    def test_pages_39_and_40_restore_exact_citation_and_meaning(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('а Последняя обитель лучше» (сура «Ан-Нахль», 16:30)', by_id["madarij-v2-p039-draft"])
        self.assertIn('Просите прощения у вашего Господа, а затем обратитесь к Нему с покаянием.', by_id["madarij-v2-p039-draft"])
        self.assertIn('и воздаст каждому по его заслугам', by_id["madarij-v2-p039-draft"])
        self.assertIn('Верное толкование: она бывает и в земной жизни, и в барзахе.', by_id["madarij-v2-p039-draft"])
        self.assertIn('сильная жадность и изнурительные хлопоты о мирском, сожаление об упущенном: и когда желаемого ещё не достиг, и когда достиг, но утратил.', by_id["madarij-v2-p039-draft"])
        self.assertIn('Какая жизнь может быть теснее этой, если бы сердце только это чувствовало?', by_id["madarij-v2-p039-draft"])
        self.assertIn('В этом мире такие страдания слабее, чем в барзахе. Но почувствовать их мешает то, что человек с головой погружается в опьянение страстями, гонит это от сердца и не задумывается об этом.', by_id["madarij-v2-p040-draft"])
        self.assertIn('многократно превосходящие сладость этих деяний.', by_id["madarij-v2-p040-draft"])
        self.assertTrue(by_id["madarij-v2-p038-draft"].endswith("«Тем, кто"))

    def test_scanned_pages_36_to_38_preserve_distinctions_and_poetry(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('Отпускающий грехи и любит отпускать грехи и тех, кто прощает других', by_id["madarij-v2-p036-draft"])
        self.assertIn('Долготерпеливый и любит долготерпеливых', by_id["madarij-v2-p036-draft"])
        self.assertIn('Из любви к покаянию, прощению, отпущению грехов и снисхождению Он сотворил тех, кого прощает, чьё покаяние принимает и кому отпускает грехи.', by_id["madarij-v2-p036-draft"])
        self.assertIn('«Порой то, что душе ненавистно, ведёт к тому, что она любит,\nи нет другой причины, равной этой».', by_id["madarij-v2-p036-draft"])
        self.assertIn('поскольку в этом — совершенство Его владычества, полнота хвалы, многообразие прославления и совершенство могущества.', by_id["madarij-v2-p037-draft"])
        self.assertIn('Ведь то, что неотделимо от чего-либо, не может существовать без него.', by_id["madarij-v2-p037-draft"])
        self.assertIn('Девятый взгляд — возрастание веры и множество подтверждений веры.', by_id["madarij-v2-p037-draft"])
        self.assertIn('в земной и Последней жизни', by_id["madarij-v2-p038-draft"])
        self.assertIn('а иные поступки ненавидит и наказывает за них определённым образом. Они сообщали, что того, кто повинуется Его повелениям, Аллах вознаграждает поддержкой, приумножением и благами для сердец, тел и имущества; раб замечает приумножение даров и укрепление во всём своём положении.', by_id["madarij-v2-p038-draft"])
        self.assertIn('ущерб, порча, слабость, унижение, бесчестье, ничтожность положения, теснота жизни и её тяготы.', by_id["madarij-v2-p038-draft"])

    def test_scanned_pages_33_to_35_preserve_distinct_names_and_actions(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('сама жизнь предполагает действие: всякий живой действует', by_id["madarij-v2-p033-draft"])
        self.assertIn('Многопрощающий, Принимающий покаяние, Отпускающий грехи', by_id["madarij-v2-p033-draft"])
        self.assertIn('И имя Долготерпеливый предполагает того, по отношению к кому проявляется Его долготерпение.', by_id["madarij-v2-p033-draft"])
        self.assertIn('Он — Отпускающий грехи и любит отпускать грехи,', by_id["madarij-v2-p033-draft"])
        self.assertIn('любит прощать и любит покаяние.', by_id["madarij-v2-p034-draft"])
        self.assertIn('прощение промахов, снисхождение к оступившимся, отпущение дурных поступков и прощение преступлений', by_id["madarij-v2-p034-draft"])
        self.assertIn('имена Милосердный, Отпускающий грехи и Прощающий — имя Карающий', by_id["madarij-v2-p035-draft"])
        self.assertIn('мольбу с просьбой, обращение с хвалой и обращение через поклонение', by_id["madarij-v2-p035-draft"])
        self.assertTrue(by_id["madarij-v2-p033-draft"].rstrip().endswith("любит отпускать грехи,"))
        self.assertTrue(by_id["madarij-v2-p034-draft"].startswith("любит прощать"))

    def test_scanned_pages_30_to_32_preserve_author_meaning_and_boundary(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('и целей, для достижения которых эти действия служат путями и средствами', by_id["madarij-v2-p030-draft"])
        self.assertIn('Они — свидетели Аллаха в отношении этих групп, те, кому эти группы вверены, и судьи между ними.', by_id["madarij-v2-p030-draft"])
        self.assertIn('и не относятся к тем,', by_id["madarij-v2-p030-draft"])
        self.assertIn('кто разделил своё дело на части.', by_id["madarij-v2-p031-draft"])
        self.assertIn('Каждое такое действие связано с объектом, без которого оно не совершается.', by_id["madarij-v2-p031-draft"])
        self.assertIn('Так судит о Нём тот, кто судит дурно. Кто приписывает Ему это, тот не воздаёт Аллаху должного и не возвеличивает Его, как подобает.', by_id["madarij-v2-p032-draft"])
        self.assertIn('поскольку это означало бы лишить их совершенства и того, что из них следует.', by_id["madarij-v2-p032-draft"])
        self.assertTrue(by_id["madarij-v2-p030-draft"].rstrip().endswith("и не относятся к тем,"))
        self.assertTrue(by_id["madarij-v2-p031-draft"].startswith("кто разделил"))

    def test_scan_pages_27_to_29_restore_comparison_and_distinct_terms(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('Он не лишает этого дара тех, кто его достоин, и не даёт его тем, кто его недостоин.', by_id["madarij-v2-p027-draft"])
        self.assertIn('Так и вы не опережайте Аллаха и Его Посланника: не говорите, пока он не скажет, и не действуйте, пока он не велит.', by_id["madarij-v2-p027-draft"])
        self.assertIn('желают вам прямого пути и блага так же, как вы пожелали веры', by_id["madarij-v2-p028-draft"])
        self.assertIn('вы бы не уверовали, и ваши души не приняли бы веру', by_id["madarij-v2-p028-draft"])
        self.assertIn('убил одних, а других взял в плен.', by_id["madarij-v2-p028-draft"])
        self.assertIn('сводя всё к одной лишь воле, без причины и без мудрости', by_id["madarij-v2-p029-draft"])
        self.assertIn('а неверующие были оставлены без помощи, вследствие чего не уверовали', by_id["madarij-v2-p029-draft"])

    def test_pages_15_to_17_preserve_source_distinctions(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, phrase in ((15, "считающих их тяжкими"), (16, "даёт Своим созданиям узнать о Нём"), (17, "близость и особое достоинство")):
            self.assertIn(phrase, russian[f"madarij-v2-p{page:03d}-draft"])

    def test_pages_18_to_20_keep_authorial_relations(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, phrase in ((18, "Тем самым они заслужили"), (19, "ни он, ни его потомки"), (20, "Аллах открывает ему")):
            self.assertIn(phrase, russian[f"madarij-v2-p{page:03d}-draft"])

    def test_page_23_keeps_question_about_the_other_deity(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        paragraph = russian["madarij-v2-p023-draft"]
        self.assertIn("«Есть ли наряду с Аллахом другое божество, совершившее всё это?»", paragraph)
        self.assertIn("Разве есть наряду с Аллахом другое божество? Нет, это люди, уклоняющиеся от истины»", paragraph)

    def test_page_24_retains_printed_verse_boundary(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        paragraph = russian["madarij-v2-p024-draft"]
        self.assertIn("Аллах — Творец всего“» (сура «Ар-Раад», 13:16)", paragraph)
        self.assertIn("Вот творение Аллаха. Покажите Мне, что сотворили те, кто помимо Него", paragraph)

    def test_pages_63_and_64_keep_the_intention_and_the_effect_on_the_heart(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p63, p64, p65 = (russian[f"madarij-v2-p{n:03d}-draft"] for n in (63, 64, 65))
        self.assertIn("Аллаху лучше известно его намерение»", p63)
        self.assertIn("Но надейся на милость для них", p63)
        self.assertIn("не дают им дойти до Него", p64)
        self.assertIn("и люди смотрят на него со всех сторон", p64)
        self.assertTrue(p64.endswith("и различило бы приближённых к Аллаху"))
        self.assertTrue(p65.startswith("и Его врагов, и благодаря этому"))

    def test_page_63_hadith_rejects_other_wording(self):
        with tempfile.TemporaryDirectory() as folder:
            filename = "batch22_pages063_064.json"
            manifest = json.loads((MANIFEST_DIR / filename).read_text())
            edit = manifest["replacements"][1]
            edit["replace"] = edit["replace"].replace("намерение", "положение")
            temp = Path(folder)
            (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_pages_65_and_66_keep_the_two_meanings_distinct(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p65, p66 = (russian[f"madarij-v2-p{n:03d}-draft"] for n in (65, 66))
        self.assertIn("не станет строить дворец, разрушая город", p65)
        self.assertIn("в его взоре не остаётся собственного действия", p66)
        self.assertIn("Аллах не охватит меня Своей милостью и щедростью", p66)
        self.assertIn("нуждается в Аллахе во всех отношениях", p66)

    def test_pages_65_and_66_source_exceptions_reject_other_wording(self):
        filename = "batch23_pages065_066.json"
        for index, anchor in ((3, "лишь"), (6, "щедростью")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads((MANIFEST_DIR / filename).read_text())
                edit = manifest["replacements"][index]
                self.assertIn(anchor, edit["replace"])
                edit["replace"] = edit["replace"].replace(anchor, "замена")
                temp = Path(folder)
                (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=temp)

    def test_pages_67_and_68_restore_the_gift_and_the_work_of_the_heart(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p67, p68 = (russian[f"madarij-v2-p{n:03d}-draft"] for n in (67, 68))
        self.assertIn("не был вызван ничем с его стороны", p67)
        self.assertIn("Ему принадлежит решение и прежде, и после", p67)
        self.assertIn("не перестаёт возвращаться от размышления к припоминанию", p68)
        self.assertIn("искать цели, исходя из их начал", p68)

    def test_pages_69_and_70_keep_the_targets_of_remembrance(self):
        corpus, _ = reviewed_corpus()
        ru = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p69, p70 = (ru[f"madarij-v2-p{n:03d}-draft"] for n in (69, 70))
        self.assertTrue(p69.startswith("«…и достичь искомого»."))
        self.assertIn("напоминание для богобоязненных", p69)
        self.assertIn("о том, на что указывают знамения", p69)
        self.assertIn("Он отсутствует сердцем", p70)

    def test_page_69_source_exceptions_reject_other_wording(self):
        filename = "batch25_pages069_070.json"
        for index, anchor in ((0, "искомого"), (3, "богобоязненных")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads((MANIFEST_DIR / filename).read_text())
                edit = manifest["replacements"][index]
                self.assertIn(anchor, edit["replace"])
                edit["replace"] = edit["replace"].replace(anchor, "замена")
                temp = Path(folder)
                (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=temp)

    def test_pages_71_and_72_distinguish_seeing_and_local_lessons(self):
        corpus, _ = reviewed_corpus()
        ru = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p71, p72 = (ru[f"madarij-v2-p{n:03d}-draft"] for n in (71, 72))
        self.assertIn("не различил подробностей зрением", p71)
        self.assertIn("что вытекает из них", p71)
        self.assertIn("решений предопределения и из того, как они исполняются", p72)

    def test_pages_73_and_74_preserve_the_two_fruits_and_three_audiences(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p73, p74 = (russian[f"madarij-v2-p{n:03d}-draft"] for n in (73, 74))
        self.assertIn("стремление следует за осознанием", p73)
        self.assertIn("обрести искомое настолько полно, насколько возможно", p73)
        self.assertIn("он может спокойно распорядиться заработанным", p73)
        self.assertIn("он уже не испытывает острой нужды в ободрении и предостережении", p74)
        self.assertIn("или же собственно надежда и страх", p74)
        self.assertIn("тот, кто возражает и отрицает", p74)

    def test_pages_75_and_76_keep_the_definite_path_and_the_three_arguments(self):
        corpus, _ = reviewed_corpus()
        ru = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p75, p76 = (ru[f"madarij-v2-p{n:03d}-draft"] for n in (75, 76))
        self.assertIn("посылки строгого доказательства", p75)
        self.assertIn("привести Коран в соответствие", p75)
        self.assertIn("это определённый путь к спасению, которого ничем не заменить", p76)

    def test_pages_77_and_78_keep_the_verse_and_authorial_boundaries(self):
        corpus, _ = reviewed_corpus()
        ru = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p77, p78 = (ru[f"madarij-v2-p{n:03d}-draft"] for n in (77, 78))
        self.assertIn("Только твоему Господу известно, когда он настанет", p77)
        self.assertIn("между дополнительной молитвой фаджра и обязательной утренней молитвой", p78)
        self.assertNotIn("Примечание переводчика", p78)

    def test_pages_77_and_78_exact_source_edits_reject_other_wording(self):
        filename = "batch29_pages077_078.json"
        for index, anchor in ((1, "настанет"), (6, "фаджра")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads((MANIFEST_DIR / filename).read_text())
                edit = manifest["replacements"][index]
                self.assertIn(anchor, edit["replace"])
                edit["replace"] = edit["replace"].replace(anchor, "замена")
                temp = Path(folder)
                (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=temp)

    def test_pages_79_and_80_keep_the_markers_of_remembrance(self):
        corpus, _ = reviewed_corpus()
        ru = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p79, p80 = (ru[f"madarij-v2-p{n:03d}-draft"] for n in (79, 80))
        self.assertIn("Раб с каждым мгновением своей жизни приближается", p79)
        self.assertIn("покоряться велениям души", p80)
        self.assertIn("меньше общаться, предаваться мечтам", p80)
        self.assertTrue(p79.endswith("«Такой-то"))
        self.assertTrue(p80.startswith("знает дни арабов и дни людей»"))

    def test_page_80_manazil_quote_rejects_non_source_changes(self):
        filename = "batch30_pages079_080.json"
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads((MANIFEST_DIR / filename).read_text())
            edit = manifest["replacements"][7]
            self.assertIn("меньше", edit["replace"])
            edit["replace"] = edit["replace"].replace("меньше", "больше")
            temp = Path(folder)
            (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_page_81_82_keeps_images_and_authorial_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        p81 = pages["madarij-v2-p081-draft"]["ru"]
        p82 = pages["madarij-v2-p082-draft"]["ru"]
        self.assertIn("пока свитки деяний ещё не свёрнуты", p81)
        self.assertIn("которое допивает его хозяин. От мира осталось столько же", p81)
        self.assertIn("Она уже движется ему навстречу", p81)
        self.assertTrue(p82.endswith("у их обветшавшего шалаша из тростника."))
        self.assertTrue(pages["madarij-v2-p083-draft"]["ru"].startswith("Они ремонтировали его."))
        self.assertNotIn("спешить записать добрые дела", p81)

    def test_invalid_anchor_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads(
                (MANIFEST_DIR / "batch01_pages003_010.json").read_text()
            )
            manifest["replacements"][0]["find"] = "Фраза, отсутствующая в источнике."
            temp = Path(folder)
            (temp / "batch01_pages003_010.json").write_text(
                json.dumps(manifest, ensure_ascii=False), encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "anchor stale or repeated"):
                reviewed_corpus(manifest_dir=temp)

    def test_quoted_text_cannot_be_edited(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads(
                (MANIFEST_DIR / "batch01_pages003_010.json").read_text()
            )
            manifest["replacements"].append({
                "paragraphId": "madarij-v2-p005-05",
                "find": "Пречист Тот, Кто создал его для причинения порчи",
                "replace": "Изменённая прямая цитата",
                "reason": "Test only",
            })
            temp = Path(folder)
            (temp / "batch01_pages003_010.json").write_text(
                json.dumps(manifest, ensure_ascii=False), encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_poetry_exception_rejects_other_wording(self):
        with tempfile.TemporaryDirectory() as folder:
            filename = "batch08_pages036_038.json"
            manifest = json.loads((MANIFEST_DIR / filename).read_text())
            poem = next(e for e in manifest["replacements"] if e["find"].startswith("«Порой "))
            poem["replace"] = poem["replace"].replace("равной", "подобной")
            temp = Path(folder)
            (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_verse_continuation_rejects_unapproved_wording(self):
        with tempfile.TemporaryDirectory() as folder:
            filename = "batch09_pages039_040.json"
            manifest = json.loads((MANIFEST_DIR / filename).read_text())
            edit = manifest["replacements"][0]
            edit["replace"] = edit["replace"].replace("лучше", "прекраснее")
            temp = Path(folder)
            (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_anonymous_account_exception_does_not_allow_other_wording(self):
        with tempfile.TemporaryDirectory() as folder:
            filename = "batch11_pages042_043.json"
            manifest = json.loads((MANIFEST_DIR / filename).read_text())
            edit = manifest["replacements"][0]
            edit["replace"] = edit["replace"].replace("ожидал", "опасался")
            temp = Path(folder)
            (temp / filename).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_pages_83_84_preserve_report_and_six_objects(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p83 = pages["madarij-v2-p083-draft"]
        p84 = pages["madarij-v2-p084-draft"]
        self.assertIn("«Наш шалаш обветшал, и мы чиним его»", p83)
        self.assertIn("«Думаю, дело не ждёт и столько времени»", p83)
        self.assertNotIn("[конец]", p83)
        self.assertIn("Аль-Хасан, да будет доволен им Аллах, сказал:", p83)
        self.assertIn("с путём к Нему", p84)
        self.assertTrue(p84.endswith("откликнется на его зов и придёт туда."))
        self.assertTrue(pages["madarij-v2-p085-draft"].startswith("Вот шесть вещей"))

    def test_page83_hadith_allows_only_verified_wording(self):
        file = MANIFEST_DIR / "batch32_pages083_084.json"
        value = json.loads(file.read_text())
        for edit in value["replacements"][:2]:
            with self.subTest(edit=edit["find"]), tempfile.TemporaryDirectory() as folder:
                modified = copy.deepcopy(value)
                at = value["replacements"].index(edit)
                modified["replacements"][at]["replace"] = edit["replace"].replace("».", "!»")
                (Path(folder) / file.name).write_text(json.dumps(modified, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_85_86_keep_distinctions_and_the_prayer(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p85 = pages["madarij-v2-p085-draft"]
        p86 = pages["madarij-v2-p086-draft"]
        self.assertIn("дают ему мерило и свет", p85)
        self.assertNotIn("способность различения", p85)
        self.assertIn("встретит своего Господа и предстанет перед Ним", p85)
        self.assertTrue(p85.endswith("религиозного законодательства"))
        self.assertTrue(p86.startswith("и предопределения"))
        self.assertIn("Догоняй, догоняй! В путь, в путь!", p86)
        self.assertIn("Берегись, берегись!", p86)
        self.assertIn("“Достаточно мне Аллаха, и прекрасный Он Покровитель”", p86)
        self.assertTrue(pages["madarij-v2-p087-draft"].startswith("«Очисти сердце"))

    def test_page86_exhortation_exceptions_are_exact(self):
        file = MANIFEST_DIR / "batch33_pages085_086.json"
        value = json.loads(file.read_text())
        for at, text in ((9, "В путь"), (10, "Берегись")):
            with self.subTest(text=text), tempfile.TemporaryDirectory() as folder:
                modified = copy.deepcopy(value)
                edit = modified["replacements"][at]
                edit["replace"] = edit["replace"].replace(text, "Спеши", 1)
                (Path(folder) / file.name).write_text(json.dumps(modified, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_87_88_keep_source_structure_and_quotations(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p87 = pages["madarij-v2-p087-draft"]
        p88 = pages["madarij-v2-p088-draft"]
        self.assertIn("козлу, который бегом и скачками", p87)
        self.assertIn("сомнительных доводов", p87)
        self.assertIn("пронзающего удара врага, ни его укола", p87)
        self.assertIn("тех, кто преграждает путь", p87)
        self.assertTrue(p87.endswith("И эти"))
        self.assertTrue(p88.startswith("пять вещей гасят его свет"))
        self.assertIn("рай уже в этой жизни", p88)
        self.assertIn("«Ведь мертвец не чувствует боли от раны»", p88)
        self.assertIn("«Поистине, в этом мире есть рай; кто не войдёт в него, тот не войдёт в Рай Последней жизни»", p88)

    def test_page87_poetry_exceptions_are_exact(self):
        file = MANIFEST_DIR / "batch34_pages087_088.json"
        value = json.loads(file.read_text())
        for at in range(6):
            with self.subTest(at=at), tempfile.TemporaryDirectory() as folder:
                modified = copy.deepcopy(value)
                modified["replacements"][at]["replace"] += " (добавление)"
                (Path(folder) / file.name).write_text(json.dumps(modified, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_89_90_keep_qualified_account_and_quranic_passages(self):
        before = json.loads(SOURCE.read_text())
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        page = pages["madarij-v2-p089-draft"]
        p90 = pages["madarij-v2-p090-draft"]
        self.assertIn("находить в Нём отраду", page)
        self.assertIn("или произнёс нечто подобное", page)
        self.assertIn("единственное слово", page)
        self.assertIn("дружба неизбежно обратится в ненависть и вражду", p90)
        self.assertTrue(p90.endswith("например на пятничной молитве"))
        p90_before = next(p["ru"] for c in before["chapters"] for p in c["paragraphs"] if p["id"] == "madarij-v2-p090-draft")
        import re
        self.assertEqual(re.findall(r"«([^»]*)»", p90), re.findall(r"«([^»]*)»", p90_before))

    def test_page89_anonymous_account_exception_is_exact(self):
        file = MANIFEST_DIR / "batch35_pages089_090.json"
        value = json.loads(file.read_text())
        with tempfile.TemporaryDirectory() as folder:
            value["replacements"][0]["replace"] = value["replacements"][0]["replace"].replace("отраду", "блаженство")
            (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_91_92_keep_indirect_speech_and_half_verse(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p91, p92 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (91, 92))
        self.assertIn("вокруг Трона", p91)
        self.assertIn("будто он поступает напоказ", p91)
        self.assertNotIn("«", p91)
        self.assertTrue(p91.endswith("пасть ниц у Его двери"))
        self.assertTrue(p92.startswith("в смирении."))
        self.assertIn("«Поистине, мечты — капитал неимущих».", p92)
        self.assertEqual(p92.count("«"), 1)
        self.assertTrue(p92.endswith("он вдруг пробуждается"))
        self.assertTrue(pages["madarij-v2-p093-draft"].startswith("и вот у него"))

    def test_pages_91_92_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch36_pages091_092.json"
        for index, exact, wrong in [(2, "свои знания", "свою славу"), (7, "неимущих", "богатых")]:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_93_94_keep_source_boundaries_and_category_order(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p93, p94 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (93, 94))
        self.assertIn("собственная рука да циновка", p93)
        self.assertIn("«Они равны в награде».", p93)
        self.assertEqual(p93.count("«"), 2)
        self.assertTrue(p93.endswith("не отрывает его от Аллаха"))
        self.assertTrue(p94.startswith("и не преграждает ему путь"))
        self.assertIn("собранное для них»", p94)
        self.assertIn("оставленным без помощи»", p94)
        markers = ("одолевают, но его хвалят", "порицают, но ему оказывают поддержку",
                   "хвалят и поддерживают", "его и не хвалят, и не поддерживают")
        positions = [p94.index(marker) for marker in markers]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(p94.count("«"), 6)

    def test_pages_93_94_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch37_pages093_094.json"
        variants = ((2, "равны в награде", "различаются в награде"),
                    (6, "собранное", "победившее"),
                    (9, "без помощи", "без хвалы"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_95_96_food_heart_and_reported_story_are_distinct(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p95, p96 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (95, 96))
        self.assertIn("портит сердце само по себе", p95)
        self.assertIn("портит сердце своим количеством", p95)
        self.assertIn("открывает и расширяет их", p95)
        self.assertIn("не обойтись без большего", p95)
        self.assertEqual(p95.count("«"), 1)
        self.assertTrue(p96.startswith("Рассказывают, что"))
        self.assertEqual(p96.count("«"), 4)
        self.assertTrue(p96.endswith("потому что"))
        self.assertTrue(pages["madarij-v2-p097-draft"].startswith("это время"))

    def test_pages_95_96_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch38_pages095_096.json"
        variants = ((4, "для дыхания", "для сна"), (5, "однажды ночью", "каждую ночь"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_97_98_keep_sleep_attribution_and_continuation(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p96, p97, p98 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (96, 97, 98))
        self.assertTrue(p96.endswith("потому что"))
        self.assertTrue(p97.startswith("это время"))
        self.assertIn("Это составляет восемь часов. Врачи считают", p97)
        self.assertIn("пока не минует первая вечерняя тьма", p97)
        self.assertTrue(p97.endswith("человеку не приносят пользы"))
        self.assertTrue(p98.startswith("ни сердце, ни тело."))
        self.assertEqual(p97.count("«"), 0)
        self.assertTrue(p98.endswith("* * *"))

    def test_pages_99_100_keep_verse_boundary_and_attribution(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p99, p100 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (99, 100))
        self.assertIn("«И прибегайте к защите Аллаха. Он — ваш Покровитель.", p99)
        self.assertIn("Прекрасен Покровитель и прекрасен Помощник!»", p99)
        self.assertIn("защищает от заблуждения, а прибегание к Самому Аллаху — от гибели", p99)
        self.assertTrue(p99.endswith("хотя все они указывали"))
        self.assertTrue(p100.startswith("на этот смысл."))
        self.assertIn("Ибн Масуд, да будет доволен им Аллах, передал от Пророка", p100)

    def test_pages_99_100_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch40_pages099_100.json"
        variants = ((1, "к защите Аллаха", "к помощи людей"), (7, "в повиновении", "в неповиновении"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_101_102_preserve_attribution_and_source_excerpt(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p101, p102 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (101, 102))
        self.assertIn("С ним страсти не сбивают с пути", p101)
        self.assertIn("тот — от своего отца, а его отец — от Абу Хурайры", p101)
        self.assertTrue(p101.endswith("расточение"))
        self.assertTrue(p102.startswith("имущества и чрезмерное количество вопросов»."))
        self.assertIn("тому будет прощено»", p102)
        self.assertNotIn("тому будет прощено…", p102)
        self.assertIn("вера — внимание к повелению. Искренность побуждения", p102)

    def test_pages_101_102_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch41_pages101_102.json"
        variants = ((0, "не сбивают", "сбивают"), (4, "тому будет прощено", "тому будут прощены все грехи"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_103_104_allusion_continuation_and_attribution(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p103, p104, p105 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (103, 104, 105))
        self.assertIn("А Аллах защищает тех, кто уверовал.", p103)
        self.assertNotIn("22:38", p103)
        self.assertIn("даёт ему у Себя защиту от Себя", p103)
        self.assertTrue(p103.endswith("какую пользу или вред оно приносит,"))
        self.assertTrue(p104.startswith("что оно дарует, в чём отказывает и как воздействует, к Аллаху."))
        self.assertNotIn("самостоятельного свидетельствования", p104)
        self.assertIn("Сторонник учения о единстве бытия толкует это", p104)
        self.assertIn("Поэт сказал:", p104)
        self.assertTrue(p104.endswith("и такая"))
        self.assertTrue(p105.startswith("позиция не спасёт"))

    def test_pages_103_104_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch42_pages103_104.json"
        variants = ((0, "Аллах защищает", "Аллах не защищает"), (5, "обещанию и угрозе", "только обещанию"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            # Preserve the structural quote difference on the unquoted allusion.
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_105_106_reports_and_authorial_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p105, p106, p107 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (105, 106, 107))
        self.assertIn("не подобают рабу и не принадлежат ему", p105)
        self.assertIn("приписываемом Божественной речи", p105)
        self.assertIn("ангел снова и снова восходит ко Мне с твоим дурным делом", p105)
        self.assertIn("Каждый новый день от Меня приходит к тебе новый удел", p106)
        self.assertIn("а ангелы приходят с твоим дурным делом", p106)
        self.assertIn("подняли знамя исчезновения (фана)", p106)
        self.assertNotIn("Автор «Маназиль»", p106)
        self.assertTrue(p106.endswith("самую надёжную рукоять»."))
        self.assertTrue(p107.startswith("Он имеет в виду отрешение души"))

    def test_pages_105_106_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch43_pages105_106.json"
        variants = ((1, "благородный ангел", "благородный человек"),
                    (2, "а ты отказываешься", "а ты соглашаешься"),
                    (3, "самых избранных из избранных", "всех людей"),
                    (4, "отбрасывать привязанности", "принимать привязанности"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_107_108_wording_attribution_and_continuation(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p106, p107, p108 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (106, 107, 108))
        second_quotation = "широко проявлять добрый нрав к людям"
        self.assertIn(second_quotation, p106)
        self.assertIn(f"«{second_quotation}»", p107)
        self.assertIn("«Хочу не хотеть»", p107)
        self.assertIn("Как сказал один из познавших Аллаха", p107)
        self.assertNotIn("аль-Каттани", p107)
        self.assertIn("идёт две мили с тем, кто заставил его пройти одну", p107)
        self.assertTrue(p107.endswith("отвергнуть и оставить привязанности"))
        self.assertTrue(p108.startswith("внешне и внутренне."))
        self.assertIn("у него тысяча динаров", p108)
        self.assertIn("хотя и владели имуществом", p108)
        self.assertIn("крючья на Сырате и не дают человеку перейти", p108)

    def test_pages_107_108_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch44_pages107_108.json"
        variants = ((0, "Хочу не хотеть", "Хочу всё"),
                    (1, "превзошёл тебя и в тасаввуфе", "превзошёл тебя и в чистоте"),
                    (5, "тысяча динаров", "сто динаров"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_109_110_wording_and_quote_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p109, p110, p111 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (109, 110, 111))
        self.assertIn("прибегание избранных из избранных", p109.lower())
        self.assertIn("«الاستحذاء»", p109)
        self.assertNotIn("الاستخذاء", p109)
        self.assertIn("это не совершенство", p109)
        self.assertIn("«И совершай земной поклон и приближайся»", p110)
        self.assertNotIn("Не повинуйся ему", p110)
        self.assertIn("Мною он слышит, Мною видит, Мною действует рукой и Мною ходит", p110)
        self.assertTrue(p110.endswith("не к глухому и не к"))
        self.assertTrue(p111.startswith("отсутствующему!"))

    def test_pages_109_110_quote_exceptions_do_not_allow_variants(self):
        file = MANIFEST_DIR / "batch45_pages109_110.json"
        variants = ((0, "избранных из избранных", "обычных людей"),
                    (2, "всецело обратился к Нему", "отвернулся от Него"),
                    (3, "совершай земной поклон", "не совершай земной поклон"),
                    (4, "Мною видит", "сам по себе видит"),
                    (5, "поберегите себя", "говорите громче"))
        for index, exact, wrong in variants:
            value = json.loads(file.read_text())
            edit = value["replacements"][index]
            self.assertIn(exact, edit["replace"])
            edit["replace"] = edit["replace"].replace(exact, wrong)
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_111_112_retain_subjects_and_objects_of_desire(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p111, p112, p113 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (111, 112, 113))
        self.assertIn("отказ от посредников", p111)
        self.assertNotIn("оставил Его повеления за спиной", p111)
        self.assertIn("«Всецело обратиться к Нему, возвеличивая Его»", p111)
        self.assertTrue(p111.rstrip().endswith("то"))
        self.assertIn("единство желаемого, а не желающего и не самого желания", p112)
        self.assertIn("к духовному исчезновению в любви", p112)
        self.assertTrue(p113.startswith("так, что в нём не осталось"))

    def test_pages_113_114_preserve_flight_and_its_directions(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p113, p114 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (113, 114))
        self.assertIn("Сердце и душа влекутся", p113)
        self.assertIn("всё, кроме желаемого Возлюбленным", p113)
        self.assertEqual(p114.count("«Так бегите же к Аллаху»"), 2)
        self.assertIn("а несчастные — от Него, но не к Нему", p114)
        self.assertIn("Бегите от Него к Нему и поступайте, повинуясь Ему", p114)

    def test_page_114_quote_imperative_cannot_be_reversed(self):
        file = MANIFEST_DIR / "batch47_pages113_114.json"
        value = json.loads(file.read_text())
        edit = value["replacements"][3]
        edit["replace"] = edit["replace"].replace("бегите же к Аллаху", "бегите же от Аллаха")
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_115_116_preserve_the_two_kinds_of_ignorance_and_resolve(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p115, p116 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (115, 116))
        self.assertIn("не поступать так, как требует это знание", p115)
        self.assertIn("принимает покаяние лишь тех", p115)
        self.assertIn("подлинность решимости", p116)
        self.assertIn("наставление обо всём и разъяснение всего", p116)

    def test_pages_117_118_preserve_sufficiency_and_the_two_readings(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p117, p118 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (117, 118))
        self.assertIn("Аллах достаточен во всём, что его заботит", p117)
        self.assertIn("от внешних форм к основам", p118)
        self.assertIn("Ибрахим не сомневался, когда говорил это, и мы не сомневались", p118)

    def test_pages_119_120_preserve_stages_and_distinguish_the_two_groups(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p119, p120 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (119, 120))
        self.assertIn("непременно увидите её воочию", p119)
        self.assertIn("от внешних форм к основам", p119)
        self.assertTrue(p119.endswith("знать его, понимать, исполнять"))
        self.assertTrue(p120.startswith("и соблюдать в своём внутреннем состоянии."))
        self.assertIn("вторые — неверующие, безбожники и лицемеры, а первые", p120)

    def test_pages_121_122_preserve_both_kinds_of_personal_share(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p121, p122, p123 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (121, 122, 123))
        self.assertIn("от личных долей к отрешённости", p121)
        self.assertIn("даже желательным, если другое дело Аллах любит больше", p121)
        self.assertIn("воспользоваться ею — часть полного служения Аллаху", p122)
        self.assertTrue(p122.endswith("а затем от свидетельствования"))
        self.assertTrue(p123.startswith("собственного бегства — к Истинному"))

    def test_pages_123_124_preserve_distinctions_and_the_full_verse(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p123, p124 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (123, 124))
        self.assertIn("бегства от созерцания бегства", p123)
        self.assertIn("это не высшая из стоянок и ступеней", p123)
        self.assertIn("посредством Аллаха, от Аллаха и к Аллаху", p123)
        self.assertIn("такие и есть богобоязненные»", p124)
        self.assertIn("и самому быть правдивым, и верить тем, кто говорит правду", p124)
        self.assertIn("полное соблюдение прав в отношениях", p124)

    def test_page_124_restored_verse_cannot_be_truncated_again(self):
        file = MANIFEST_DIR / "batch52_pages123_124.json"
        value = json.loads(file.read_text())
        value["replacements"][6]["replace"] = value["replacements"][6]["replace"].replace(
            "такие и есть богобоязненные", "именно они…"
        )
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_125_126_preserve_relative_priority_of_knowledge(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p125, p126 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (125, 126))
        self.assertIn("слышит зов только спереди, а не позади себя", p125)
        self.assertIn("сделать его судьёй над состоянием", p126)
        self.assertIn("делают состояние судьёй над ним", p126)
        self.assertIn("отказ от возражений и отказ искать воздаяния взамен", p126)
        self.assertTrue(p126.endswith("к единству их источника."))

    def test_page_126_verified_quote_cannot_drop_one_of_its_parts(self):
        file = MANIFEST_DIR / "batch53_pages125_126.json"
        value = json.loads(file.read_text())
        value["replacements"][9]["replace"] = value["replacements"][9]["replace"].replace(
            ", отказ от возражений", ""
        )
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_127_128_distinguish_absence_in_perception_from_denial_in_belief(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p126, p127, p128, p129 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (126, 127, 128, 129))
        self.assertTrue(p126.endswith("к единству их источника."))
        self.assertTrue(p127.startswith("Второе — подняться"))
        self.assertIn("одного его недостаточно, но без него нельзя обойтись", p127)
        self.assertIn("а созерцаемое овладело его сердцем", p127)
        self.assertTrue(p127.endswith("Но чтобы он заслуживал"))
        self.assertTrue(p128.startswith("похвалы за то, что созерцает"))
        self.assertIn("отрицание в знании и убеждении противоречит самой истине", p128)
        self.assertIn("качества выпадают лишь из поля восприятия", p128)
        self.assertIn("продолжая верить в них и признавать, что они действительно существуют", p128)
        self.assertTrue(p128.endswith("Мы не отрицаем этого и признаём это, но вопрос"))
        self.assertTrue(p129.startswith("в том, какую ступень"))

    def test_pages_129_130_distinguish_harawi_reading_from_author_judgment_and_reward(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p128, p129, p130, p131 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (128, 129, 130, 131))
        self.assertTrue(p128.endswith("но вопрос"))
        self.assertTrue(p129.startswith("в том, какую ступень занимает это созерцание"))
        self.assertIn("«отказа от возражений»", p129)
        self.assertIn("Именно это он и имеет в виду.\n\nВторое", p129)
        self.assertIn("Это толкование совершеннее первого и выше него", p129)
        self.assertIn("«отказа искать воздаяния взамен»", p129)
        self.assertIn("не может не принимать в расчёт воздаяние", p129)
        self.assertIn("не умаляют ни их ступеней, ни чистоты их поклонения", p129)
        self.assertTrue(p129.endswith("по сравнению"))
        self.assertTrue(p130.startswith("с теми воздаяниями, которых ищут избранные, имеет изъян."))
        self.assertIn("если люди стремятся только к таким воздаяниям", p130)
        self.assertIn("ни изъяна, ни недостатка", p130)
        self.assertIn("ни изъяном в их поклонении, ни чем-либо, что его умаляет", p130)
        self.assertIn("от чего велено освободиться самому рабу", p130)
        self.assertTrue(p130.endswith("А Аллах знает лучше.\n\n* * *"))
        self.assertTrue(p131.startswith("Раздел\n\nСреди стоянок"))

    def test_pages_129_130_quoted_terms_do_not_allow_unverified_alterations(self):
        file = MANIFEST_DIR / "batch55_pages129_130.json"
        value = json.loads(file.read_text())
        for row_idx, good, bad in [
            (1, "отказа от возражений", "отказа от сомнений"),
            (3, "отказа искать воздаяния взамен", "отказа от любой награды"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                row["replace"] = row["replace"].replace(good, bad)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_131_132_listening_and_exact_verse_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p131, p132, p133 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (131, 132, 133))
        self.assertIn("Ему известно о добре в них", p131)
        self.assertIn("они отвернулись бы, так и не приняв услышанного", p131)
        self.assertIn("шумите при его чтении”» (сура «Фуссылат», 41:26)", p131)
        self.assertNotIn("чтобы одержать верх", p131)
        self.assertTrue(p131.endswith("Сколько же раз в Коране звучат"))
        self.assertTrue(p132.startswith("Его слова «Неужели вы не слышите?»"))
        self.assertIn("или уши, которыми слышат", p132)
        self.assertIn("побуждает его устремляться или избегать", p132)
        self.assertIn("«Мною он слышит, Мною видит»", p132)
        self.assertIn("какова причина слушания и что к нему побуждает", p132)
        self.assertTrue(p133.startswith("То, что можно услышать, разделяется на три вида."))

    def test_pages_131_132_verified_verse_exceptions_reject_expansion(self):
        file = MANIFEST_DIR / "batch56_pages131_132.json"
        value = json.loads(file.read_text())
        for row_idx, good, bad in [
            (1, "так и не приняв услышанного", "потом вернулись бы"),
            (2, "при его чтении”", "при его чтении, быть может, вы одолеете”"),
            (4, "или уши", "либо глаза"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                row["replace"] = row["replace"].replace(good, bad)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_133_134_distinguish_what_is_heard_from_types_of_listening(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p133, p134, p135 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (133, 134, 135))
        self.assertIn("не любит и не ненавидит это", p133)
        self.assertIn("слышать ушами, понимать и осмысливать, откликаться и принимать", p133)
        self.assertTrue(p133.endswith("слова уверовавших джиннов:"))
        self.assertTrue(p134.startswith("«Мы услышали удивительный Коран"))
        self.assertEqual(p134.count("они отвернулись бы, так и не приняв услышанного"), 2)
        self.assertIn("если бы Аллах знал, что эти неверующие примут наставление", p134)
        self.assertIn("плодом которого становится повиновение", p134)
        self.assertTrue(p135.startswith("Примером слушания, означающего принятие"))

    def test_pages_133_134_exact_verse_exception_rejects_unverified_edits(self):
        file = MANIFEST_DIR / "batch57_pages133_134.json"
        value = json.loads(file.read_text())
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][6]
            row["replace"] = row["replace"].replace("так и не приняв услышанного", "не вернулись бы", 1)
            (Path(folder) / file.name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_135_136_keep_two_readings_and_limits_of_the_verse(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p135, p136, p137 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (135, 136, 137))
        self.assertIn("И среди вас есть те, кто прислушивается к ним» (сура «Ат-Тауба», 9:47)", p135)
        self.assertIn("кто принимает их слова и откликается на них", p135)
        self.assertIn("лишь оставив позади и их самих, и их шпионов и осведомителей", p135)
        self.assertIn("об их собратьях из числа иудеев", p136)
        self.assertIn("пожирают нажитое запретным путём» (сура «Аль-Маида», 5:42)", p136)
        self.assertIn("соединяет три стороны", p136)
        self.assertIn("«Спешите к успеху! Спешите к успеху!»", p136)
        self.assertTrue(p136.endswith("и напоминание, ведущее к познанию"))
        self.assertTrue(p137.startswith("и размышление над знамением"))

    def test_pages_135_136_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch58_pages135_136.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (0, "«прислушивается»", "«подглядывает»"),
            (3, "нажитое запретным путём", "запретную пищу"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_137_138_retain_scope_and_report_boundary(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p136, p137, p138, p139 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (136, 137, 138, 139))
        self.assertTrue(p136.endswith("и напоминание, ведущее к познанию"))
        self.assertTrue(p137.startswith("и размышление над знамением"))
        self.assertIn("в напеве шахида", p137)
        self.assertIn("имущество и деньги", p137)
        self.assertIn("сообразно тому, сколько в его сердце", p137)
        self.assertTrue(p138.startswith("Вот почему все эти люди"))
        self.assertIn("большинство этих стихов, быть может", p138)
        self.assertIn("мать своих детей из числа невольниц", p138)
        self.assertIn("того, кто это принимает, и того, кто этим доволен", p138)
        self.assertIn("«кораном шайтана»", p138)
        self.assertTrue(p138.endswith("«Шайтан сказал: “Господь мой"))
        self.assertTrue(p139.startswith("дай мне Коран”"))

    def test_pages_139_140_restore_the_arabic_comparisons_and_scope(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p138, p139, p140, p141 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (138, 139, 140, 141))
        self.assertIn("или как слова одного из ранних мусульман", p138)
        self.assertTrue(p139.startswith("дай мне Коран”"))
        self.assertIn("Когда я слушаю твою речь", p139)
        self.assertIn("«Когда они слышат пустые речи, то отворачиваются от них»", p139)
        self.assertIn("«Когда они проходят мимо пустословия, проходят с достоинством»", p139)
        self.assertIn("Аль-Хасан или кто-то другой", p139)
        self.assertTrue(p140.startswith("Ибн Масуд, да будет доволен им Аллах"))
        self.assertIn("кричат на чтеца", p140)
        self.assertIn("заплясали, словно медведи", p140)
        self.assertNotIn("словно мухи", p140)
        self.assertTrue(p141.startswith("«Бубен, свирель"))

    def test_pages_139_140_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch60_pages139_140.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (0, "дай мне Коран", "дай мне Твой Коран"),
            (2, "твою речь", "чужие речи"),
            (3, "проходят с достоинством", "не останавливаются"),
            (8, "словно медведи", "словно мухи"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                self.assertIn(original, row["replace"])
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_141_142_keep_counterarguments_and_source_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p141, p142, p143 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (141, 142, 143))
        self.assertIn("свирель и напев шахида", p141)
        self.assertEqual(p141.lower().count("с помощью аллаха, ради аллаха и от аллаха"), 2)
        self.assertIn("не сделает Аллах равными", p141)
        self.assertTrue(p141.endswith("находят в нём отдых, а"))
        self.assertTrue(p142.startswith("ребёнок затихает"))
        self.assertIn("«Самый отвратительный из голосов — голос осла»", p142)
        self.assertIn("«Они будут наслаждаться в саду»", p142)
        self.assertIn("ничему не внимает — то есть ничего не слушает", p142)
        self.assertIn("Абу Муса сказал ему: «Если бы я знал", p142)
        self.assertTrue(p143.startswith("В качестве довода"))

    def test_pages_141_142_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch61_pages141_142.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (0, "напев шахида", "сладкий напев"),
            (6, "будут наслаждаться в саду", "услышат в саду пение"),
            (8, "этому человеку дарована", "Абу Муса даровал"),
            (8, "как следует", "ещё более"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                self.assertIn(original, row["replace"])
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_143_144_keep_permission_and_source_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p143, p144, p145 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (143, 144, 145))
        self.assertIn("Так это объяснил Ахмад", p143)
        self.assertIn("слышал напев погонщика верблюдов и дозволил его", p143)
        self.assertTrue(p143.endswith("строки раджаза"))
        self.assertTrue(p144.startswith("при рытье рва:"))
        self.assertIn("Если нас позовут, мы придём».", p144)
        self.assertTrue(p144.endswith("Он просил аль-Асвада ибн"))
        self.assertTrue(p145.startswith("Сари прочитать стихи"))

    def test_pages_143_144_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch62_pages143_144.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (0, "насколько сумеет", "обязательно"),
            (0, "Украшайте Коран своими голосами", "Украшайте пение"),
            (1, "наш праздник", "их праздник"),
            (5, "Если нас позовут, мы придём", "Мы никого не позовём"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                self.assertIn(original, row["replace"])
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_145_146_keep_poetry_and_the_opponents_argument(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p145, p146 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (145, 146))
        self.assertIn("«Всё, кроме Аллаха, ложно».", p145)
        self.assertIn("как молния в дождевой туче", p145)
        self.assertIn("Тебе больше всех подходит этот стих", p146)
        self.assertIn("Ещё один их довод", p146)
        self.assertIn("любовь угодна Милостивому", p146)

    def test_pages_145_146_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch63_pages145_146.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (1, "ложно", "преходяще и ложно"),
            (3, "молния в дождевой туче", "туча, полная молний"),
            (4, "подходит этот стих", "подходят эти стихи"),
            (5, "столько-то", "«многие»"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                self.assertIn(original, row["replace"])
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_147_148_keep_author_reply_and_two_page_transitions(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p147, p148, p149 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (147, 148, 149))
        self.assertTrue(p147.startswith("Они также говорят"))
        self.assertIn("Ответ: это уход", p147)
        self.assertIn("в запретном, обязательном, нежелательном, желательном и дозволенном", p147)
        self.assertIn("Учёные единогласно признавали запрет некоторых", p147)
        self.assertIn("а большинство из них считало запретными их все", p147)
        self.assertTrue(p147.endswith("И можно ли из того, что"))
        self.assertTrue(p148.startswith("верблюду и ребёнку"))
        self.assertIn("чтобы мужчины украшали себя золотом и серебром", p148)
        self.assertTrue(p148.endswith("и что именно слушают?.."))
        self.assertTrue(p149.startswith("…Ведь и среди видов слушания"))

    def test_pages_147_148_exact_exceptions_reject_unverified_quotes(self):
        file = MANIFEST_DIR / "batch64_pages147_148.json"
        value = json.loads(file.read_text())
        for row_idx, original, changed in [
            (10, "Запрет на это доказан", "На это нет запрета"),
            (10, "а запрет слушания — нет", "и запрет слушания тоже"),
            (11, "доказательств запрета слушания нет", "слушание всегда дозволено"),
        ]:
            with self.subTest(row_idx=row_idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                row = manifest["replacements"][row_idx]
                self.assertIn(original, row["replace"])
                row["replace"] = row["replace"].replace(original, changed, 1)
                (Path(folder) / file.name).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_pages_149_150_keep_author_distinctions_and_transition(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p148, p149, p150, p151 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (148, 149, 150, 151))
        self.assertTrue(p148.endswith("и что именно слушают?.."))
        self.assertIn("и среди видов слушания, и среди того, что слушают", p149)
        self.assertIn("слушали, давали слушать другим и изучали вместе", p149)
        self.assertIn("дозволял его и внимал ему", p149)
        self.assertTrue(p149.endswith("на голоса женщин"))
        self.assertTrue(p150.startswith("и безбородых юношей"))
        self.assertIn("день или около того", p150)
        self.assertIn("тому, кто это испытал, а не к тому, кто такого опыта не имеет", p150)
        self.assertTrue(p150.endswith("состоящего из всего перечисленного нами…"))
        self.assertTrue(p151.startswith("…об устройстве этих собраний"))

    def test_pages_151_152_keep_quotation_and_directions(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p150, p151, p152, p153 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (150, 151, 152, 153))
        self.assertTrue(p150.endswith("состоящего из всего перечисленного нами…"))
        self.assertTrue(p151.startswith("…об устройстве этих собраний"))
        self.assertIn("не достигшие половой зрелости", p151)
        self.assertIn("«свирелью шайтана»", p151)
        self.assertIn("«Торговля подобна ростовщичеству» (Коран, 2:275)", p151)
        self.assertIn("души и сердца", p151)
        self.assertIn("познания, духовные вкушения, переживания и состояния", p152)
        self.assertIn("судят ли по ним или же судят о них", p152)
        self.assertTrue(p152.endswith("а эти поклоняются самим себе."))
        self.assertTrue(p153.startswith("Удивительно, что они взялись"))

    def test_pages_153_154_keep_comparisons_and_authorial_boundary(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p152, p153, p154, p155 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (152, 153, 154, 155))
        self.assertTrue(p152.endswith("а эти поклоняются самим себе."))
        self.assertIn("При прежних страстях их состояние было лучше", p153)
        self.assertIn("киблой их сердец", p153)
        self.assertIn("духовное вкушение, состояние или переживание", p153)
        self.assertTrue(p154.startswith("Тот, кто ставит это выше"))
        self.assertIn("Чьим же вкушением тогда взвешивать", p154)
        self.assertNotIn("Умар", p154)
        self.assertTrue(p154.endswith("прежде чем расспросить о нём"))
        self.assertTrue(p155.startswith("мужчин, женщин и бедуинов."))

    def test_pages_155_156_restore_scanned_excerpt_and_rule(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p155, p156, p157 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (155, 156, 157))
        self.assertIn("состоянии или духовном вкушении", p155)
        self.assertIn("«Люди! Мужчина ошибся, а женщина оказалась права»", p155)
        self.assertIn("«как мираж на равнине:", p156)
        self.assertIn("Аллах скор в расчёте» (Коран, 24:39)", p156)
        self.assertNotIn("чьи дела", p156)
        self.assertNotIn("Примечание к арабскому источнику", p156)
        self.assertIn("явный преобладающий вред", p156)
        self.assertIn("острие иглы", p156)
        self.assertIn("«заклинанием, ведущим к прелюбодеянию»", p156)
        self.assertTrue(p157.startswith("Люди видели:"))

    def test_p156_quran_excerpt_does_not_allow_any_other_boundary(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                raw = original.read_text()
                if original.name == "batch68_pages155_156.json":
                    raw = raw.replace("«как мираж на равнине:", "«А дела неверующих — как мираж на равнине:")
                (manifests / original.name).write_text(raw)
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p156-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_157_158_reinstate_poetic_images_and_authorial_speech(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p157, p158 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (157, 158))
        poem = p157.split("\n\n")[-1]
        self.assertEqual(len(poem.splitlines()), 20)
        self.assertNotIn("Далее следуют стихи:", p157)
        self.assertIn("не нуждается в доказательствах", p157)
        self.assertIn("жесток был к ним их чашник", poem)
        self.assertIn("будь же доволен", poem)
        self.assertIn("довольство, свойственное опередившим", p158)
        self.assertIn("терпение, свойственное людям правой стороны", p158)
        self.assertIn("хадисе Анаса", p158)
        self.assertIn("Мне были запрещены лишь два", p158)
        self.assertNotIn("приписываются", p158)

    def test_p157_158_excerpts_block_new_changes(self):
        for marker, edited, pid in (
            ("будь же доволен", "будь готов", 157),
            ("Мне были запрещены лишь два", "Я запретил два", 158),
        ):
            with self.subTest(pid=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                for original in MANIFEST_DIR.glob("batch*.json"):
                    raw = original.read_text()
                    if original.name == "batch69_pages157_158.json":
                        raw = raw.replace(marker, edited)
                    (manifests / original.name).write_text(raw)
                with self.assertRaisesRegex(ValueError, f"Protected quotation changed: madarij-v2-p{pid:03d}-draft"):
                    reviewed_corpus(manifest_dir=manifests)

    def test_pages_159_160_keep_images_quotation_and_transition(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p159, p160, p161 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (159, 160, 161))
        self.assertIn("снимет с себя любовь к слушанию стихов", p159)
        self.assertIn("его вкушение, его питьё, его состояние и его переживание", p159)
        self.assertIn("Я думал, что любовь довела меня до предела", p159)
        self.assertNotIn("когда мы расстались", p159)
        self.assertIn("так что стали видны её волосы", p160)
        self.assertIn("«Нет для неё неприкосновенности:", p160)
        self.assertIn("засуха, неурожай и дурные правители", p160)
        self.assertTrue(p160.endswith("И что же? Ведь одни"))
        self.assertTrue(p161.startswith("из приближённых Аллаха"))

    def test_p159_poem_cannot_be_replaced_with_another_witness(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                raw = original.read_text()
                if original.name == "batch70_pages159_160.json":
                    manifest = json.loads(raw)
                    poem, = (edit for edit in manifest["replacements"]
                             if edit["replace"].startswith("«Я думал, что любовь"))
                    marker = "когда мы встретились и я увидел её красоту"
                    self.assertIn(marker, poem["replace"])
                    poem["replace"] = poem["replace"].replace(
                        marker, "когда мы расстались, я вспомнил прошлое", 1
                    )
                    raw = json.dumps(manifest, ensure_ascii=False)
                (manifests / original.name).write_text(raw)
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p159-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_161_162_keep_witness_attribution_and_modalities(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p161, p162, p163 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (161, 162, 163))
        self.assertTrue(p161.startswith("из приближённых Аллаха порицали их"))
        self.assertIn("не мешает порицать его", p161)
        self.assertIn("«Обитатели Рая выступили навстречу обитателям Рая»", p161)
        self.assertTrue(p161.endswith("об упоминании"))
        self.assertTrue(p162.startswith("их красоты, близости с ними и разлуки с ними"))
        self.assertIn("откликаться на призыв обещанной награды", p162)
        self.assertIn("прийти к созерцанию благодеяния»", p162)
        self.assertIn("повинуясь Аллаху, Всемогущему и Великому", p162)
        self.assertTrue(p163.startswith("В стремлении есть ещё одна польза"))

    def test_p162_manazil_quote_cannot_silently_substitute_variant(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch71_pages161_162.json":
                    for edit in parsed["replacements"]:
                        edit["replace"] = edit["replace"].replace(
                            "со стремлением откликаться", "из богобоязненности откликаться"
                        )
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p162-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_163_164_keep_quran_verse_witness_and_conditions(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p163, p164, p165 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (163, 164, 165))
        self.assertIn("не дал взамен ничего, что давало бы ему право на этот дар", p163)
        self.assertIn("«Они считают своё принятие ислама благодеянием тебе. Скажи: „Не считайте своё принятие ислама благодеянием мне. Напротив, это Аллах оказал вам благодеяние, наставив вас к вере, если вы правдивы“» (Коран, 49:17).", p163)
        self.assertIn("или то, чего Он тебе не дал»", p163)
        self.assertIn("за ней следует терпение", p164)
        self.assertIn("ни воображение, ни суша, ни море", p164)
        self.assertIn("Если с этим соединяются искреннее покаяние и добрые дела", p164)
        self.assertTrue(p164.endswith("во всякое время созерцать Того, к Кому устремляются,"))
        self.assertTrue(p165.startswith("и в каждый миг быть обращённым к конечной цели"))

    def test_p164_poem_cannot_silently_substitute_variant(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch72_pages163_164.json":
                    for edit in parsed["replacements"]:
                        edit["replace"] = edit["replace"].replace(
                            "за ней следует терпение", "за ней следует награда"
                        )
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p164-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_165_166_restore_only_the_printed_quran_excerpt(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p for c in data["chapters"] for p in c["paragraphs"]}
        p165, p166, p167 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (165, 166, 167))
        self.assertIn("Его качества и имена", p165["ru"])
        self.assertIn("Его обещание и угрозу", p165["ru"])
        self.assertTrue(p165["ru"].endswith("то, что подобает Его совершенству"))
        self.assertTrue(p166["ru"].startswith("и о чём говорится в услышанном"))
        text = p166["ru"]
        verse = "«Аллах по Своему дозволению наставил уверовавших к той истине, о которой разошлись во мнениях. И Аллах ведёт, кого пожелает, прямым путём» (Коран, 2:213)."
        self.assertEqual(text.count(verse), 1)
        self.assertNotIn("Примечание:", text)
        self.assertIn("Откуда тебе знать", text)
        self.assertIn("и наставление, и назидание", text)
        self.assertTrue(p167["ru"].startswith("«Постоянно быть обращённым к конечной цели»"))

    def test_p166_quran_excerpt_cannot_lose_permission_qualifier(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch73_pages165_166.json":
                    for edit in parsed["replacements"]:
                        edit["replace"] = edit["replace"].replace(" по Своему дозволению", "")
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p166-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_167_168_preserve_quran_and_the_focus_of_listening(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p167, p168, p169 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (167, 168, 169))
        self.assertIn("«Поистине, к твоему Господу — окончательное возвращение» (Коран, 53:42)", p167)
        self.assertIn("сосредоточивается на услышанном", p167)
        self.assertIn("с помощью Аллаха, от Аллаха и ради Аллаха", p167)
        self.assertIn("слушание, которое устраняет помехи раскрытию", p167)
        self.assertIn("Он видит Того, Кто даёт ему услышать, а не посредника", p168)
        self.assertIn("и в знании, и в действительности", p168)
        self.assertIn("Всевышний Аллах — Первый и Последний", p168)
        self.assertTrue(p168.endswith("Аллах знает лучше."))
        self.assertTrue(p169.startswith("**Раздел**"))

    def test_p167_cannot_substitute_another_manazil_witness(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch74_pages167_168.json":
                    for edit in parsed["replacements"]:
                        edit["replace"] = edit["replace"].replace(
                            "устраняет помехи раскрытию", "смывает помехи раскрытию"
                        )
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p167-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_169_170_keep_the_distinction_and_restore_verse_boundary(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p169, p170, p171 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (169, 170, 171))
        self.assertIn("Пророк, да благословит его Аллах и приветствует, запретил двоим из троих", p169)
        self.assertIn("«О Аллах, поистине, я прошу Твоей защиты от тревоги и печали»", p169)
        self.assertTrue(p169.endswith("а разница между ними в том,"))
        self.assertIn("тревогу, если оно ещё впереди, и печаль, если уже позади", p170)
        self.assertIn("«И нет вины на тех, кто пришёл", p170)
        self.assertIn("из их глаз текли слёзы от печали, что им нечего было потратить» (9:92)", p170)
        self.assertIn("не за саму печаль, а за силу веры", p170)
        self.assertIn("тревога, усталость или печаль ни постигла верующего", p170)
        self.assertTrue(p171.startswith("Что касается сообщения Хинда"))

    def test_p170_verse_allowlist_cannot_omit_restored_opening(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch75_pages169_170.json":
                    for edit in parsed["replacements"]:
                        edit["replace"] = edit["replace"].replace("И нет вины на тех, кто пришёл", "Они пришли")
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p170-draft"):
                reviewed_corpus(manifest_dir=manifests)

    def test_pages_171_172_keep_author_and_editor_judgments_separate(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p171, p172, p173 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (171, 172, 173))
        self.assertIn("Хинда ибн Аби Халы", p171)
        self.assertIn("и мы не знаем, достоверны ли они", p171)
        self.assertNotIn("аль-Баззар", p171)
        self.assertTrue(p172.startswith("Даже если допустить, что это сообщение достоверно"))
        self.assertIn("Аллах любит его терпение в беде", p172)
        self.assertIn("Говорят, что оно есть в Торе", p172)
        self.assertIn("«Его глаза побелели от печали, и он сдерживал скорбь»", p172)
        self.assertIn("если она не вызвана ослушанием", p172)
        self.assertTrue(p172.endswith("Но печаль не относится к ступеням духовного пути."))
        self.assertTrue(p173.startswith("**Раздел**"))

    def test_p172_alternative_quotation_wording_is_not_allowed(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            modified = False
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch76_pages171_172.json":
                    for edit in parsed["replacements"]:
                        if "когда ненавидит раба" in edit["replace"]:
                            edit["replace"] = edit["replace"].replace(
                                "когда ненавидит раба", "когда не любит раба"
                            )
                            modified = True
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            self.assertTrue(modified)
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p172-draft"):
                reviewed_corpus(manifest_dir=manifests)


    def test_pages_173_174_distinguish_service_acts_and_the_two_distractions(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p173, p174, p175 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (173, 174, 175))
        self.assertIn("даже когда совершают само дело", p173)
        self.assertNotIn("пропущенных обязательных делах", p173)
        self.assertIn("без благого общения с Ним", p174)
        self.assertIn("вместо поминания, которое приводит к созерцанию", p174)
        self.assertIn("занята поминанием, но не достигает созерцания", p174)
        self.assertIn("из-за слабости самого поминания", p174)
        self.assertIn("как плачет о том, что перестал плакать", p174)
        self.assertTrue(p174.endswith("порицаемая радость."))
        self.assertTrue(p175.startswith("Если же от печали его отвлекла похвальная радость"))

    def test_p174_quote_restoration_cannot_invent_an_object_of_contemplation(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            modified = False
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch77_pages173_174.json":
                    for edit in parsed["replacements"]:
                        a = "«душа отвлекается от созерцания»"
                        if a in edit["replace"]:
                            edit["replace"] = edit["replace"].replace(
                                a, "«душа отвлекается от созерцания смысла»"
                            )
                            modified = True
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            self.assertTrue(modified)
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p174-draft"):
                reviewed_corpus(manifest_dir=manifests)


    def test_pages_175_176_keep_the_three_conflicts_and_five_grounds(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p175, p176, p177 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (175, 176, 177))
        self.assertIn("не является ступенью пути", p175)
        self.assertIn("духовных воздействий, а не мыслей", p175)
        self.assertIn("какой из них больше угоден Аллаху и какой Он любит больше", p176)
        self.assertIn("освобождают сердце от всех намерений", p176)
        self.assertIn("прибегают к истихаре и мольбе", p176)
        self.assertIn("другое благо, недостижимое при ином выборе", p176)
        self.assertIn("Таковы пять оснований для предпочтения", p176)
        self.assertTrue(p177.startswith("Когда такое побуждение приходит"))

    def test_p175_protection_keeps_thoughts_out_of_the_al_harawi_quote(self):
        with tempfile.TemporaryDirectory() as root:
            manifests = Path(root)
            modified = False
            for original in MANIFEST_DIR.glob("batch*.json"):
                parsed = json.loads(original.read_text())
                if original.name == "batch78_pages175_176.json":
                    for edit in parsed["replacements"]:
                        a = "воздействий, а не мыслей"
                        if a in edit["replace"]:
                            edit["replace"] = edit["replace"].replace(
                                a, "воздействий и мыслей"
                            )
                            modified = True
                (manifests / original.name).write_text(json.dumps(parsed, ensure_ascii=False))
            self.assertTrue(modified)
            with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p175-draft"):
                reviewed_corpus(manifest_dir=manifests)


    def test_pages_177_178_preserve_steps_attribution_and_continuation(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p177, p178, p179 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (177, 178, 179))
        self.assertIn("Ведь Всевышний Аллах говорит:", p177)
        self.assertNotIn("Они ссылались", p177)
        self.assertIn("решения предопределения", p177)
        self.assertIn("сопротивление, скрытое или явное", p177)
        self.assertTrue(p177.endswith("Когда же они исполняют предписания"))
        self.assertTrue(p178.startswith("и видят, что это было для них благом"))
        self.assertIn("Подчиниться тому, к чему призывает знание, обязательно", p178)
        self.assertTrue(p178.endswith("Аллах знает лучше."))
        self.assertTrue(p179.startswith("**Раздел**"))


    def test_pages_179_180_preserve_witnesses_and_authorial_boundaries(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p179, p180, p181 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (179, 180, 181))
        self.assertIn("Страх обязателен для каждого.", p179)
        self.assertIn("«Меня одного страшитесь» (2:41)", p179)
        self.assertNotIn("(2:40)", p179)
        self.assertIn("опережают в них других» (Коран, 23:57–61)", p179)
        self.assertIn("‹Те, кто отдаёт то, что отдаёт, а сердца их трепещут›", p179)
        self.assertIn("прелюбодеяние, пьёт вино и ворует?", p179)
        self.assertIn("постится, молится и раздаёт милостыню и боится", p179)
        self.assertIn("Аль-Хасан, да будет доволен им Аллах", p180)
        self.assertIn("аль-Джунайд, да будет доволен им Аллах", p180)
        self.assertIn("что их дела будут отвергнуты", p180)
        self.assertIn("Слова *ваджаль*, *хауф*, *хашья* и *рахба*", p180)
        self.assertNotIn("[со знанием]", p180)
        self.assertIn("Это страх, соединённый со знанием.", p180)
        self.assertTrue(p181.startswith("Итак, страх — это движение"))

    def test_p179_180_keep_exact_quote_exceptions_narrow(self):
        for old, new, pid in (
            ("своему Господу, — именно", "своему Господу, — только немногие", "179"),
            ("они повиновались Ему", "они не повиновались Ему", "180"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch80_pages179_180.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_pages_181_182_preserve_terms_and_join_the_hadith(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p181, p182, p183 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (181, 182, 183))
        self.assertIn("*الرهب* и *الهرب*", p181)
        self.assertIn("Страх и *хашья* соразмерны знанию и познанию.", p181)
        self.assertTrue(p181.endswith("«Если бы вы знали"))
        self.assertTrue(p182.startswith("то, что знаю я, вы мало смеялись бы"))
        self.assertIn("вышли бы на дороги, взывая к Всевышнему Аллаху».", p182)
        self.assertNotIn("на возвышенности", p182)
        self.assertIn("от своего Господа к своему Господу", p182)
        self.assertTrue(p183.startswith("Ибрахим ибн Шайбан"))

    def test_p181_182_protect_both_halves_of_hadith_independently(self):
        for old, new, pid in (
            ("«Если бы вы знали", "«Даже если бы вы знали", "181"),
            ("вышли бы на дороги", "вышли бы на вершины", "182"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch81_pages181_182.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_p183_184_protect_checked_quotations(self):
        for old, new, pid in (
            ("изгоняет из него этот мир", "изгоняет из него стремление к этому миру", "183"),
            ("из веры в предостережение", "из отрицания предостережения", "184"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch82_pages183_184.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_pages_183_184_distinguish_fear_from_love_and_preserve_transition(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p183, p184, p185 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (183, 184, 185))
        self.assertIn("не испытают страха и не будут печалиться", p183)
        self.assertIn("их любовь к Господу умножится, и страх не последует за ними туда", p184)
        self.assertIn("Я слышал, как шейхуль-ислам Ибн Таймийя, да помилует его Аллах", p184)
        self.assertTrue(p184.endswith("о чём ничего не ведает."))
        self.assertTrue(p185.startswith("Страх связан с двумя вещами:"))

    def test_p185_186_protect_checked_quotations(self):
        for old, new, pid in (
            ("страх перед скрытым воздаянием", "страх перед открытым воздаянием", "185"),
            ("и ты ими обольстился", "и ты ими не обольстился", "186"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch83_pages185_186.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_pages_185_186_join_the_prose_and_keep_distinct_concepts(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p185, p186, p187 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (185, 186, 187))
        self.assertIn("у него возникает страх.", p185)
        self.assertIn("он лишится этого присутствия, бодрствования и сладости", p185)
        self.assertTrue(p185.endswith("и вот человек"))
        self.assertTrue(p186.startswith("переворачивает ладони и бьёт правой о левую!"))
        self.assertIn("и среди ясных ночей приходит омрачение", p186)
        self.assertNotIn("третья степень", p186.lower())
        self.assertTrue(p187.startswith("Он сказал: «Это благоговение,"))

    def test_p187_188_protect_checked_quotations(self):
        for old, new, pid in (
            ("оберегает того, кто ведёт доверительную беседу", "оберегает того, кто наблюдает", "187"),
            ("преобладает надежда, сердце портится", "преобладает страх, сердце портится", "188"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch84_pages187_188.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_pages_187_188_distinguish_munajat_from_musamara_and_keep_transition(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p187, p188, p189 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (187, 188, 189))
        self.assertIn("доверительную беседу", p187)
        self.assertIn("сокровенная мольба", p187)
        self.assertIn("неприступность, сила и мощь, власть и господство", p187)
        self.assertIn("крыло надежды становилось сильнее крыла страха", p188)
        self.assertIn("надежда — тот, кто песней побуждает двигаться, страх — тот, кто подгоняет", p188)
        self.assertTrue(p189.startswith("**Раздел**"))

    def test_p189_190_checked_citations_and_boundary(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p189, p190, p191 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (189, 190, 191))
        self.assertIn("не ради Аллаха и не в соответствии", p189)
        self.assertNotIn("о людях Рая", p189)
        self.assertTrue(p189.endswith("либо из-за грехов,"))
        self.assertTrue(p190.startswith("которые потопят его и окружат"))
        self.assertIn("Хотел бы кто-нибудь из вас", p190)
        self.assertIn("пока не потопил свои дела", p190)
        self.assertTrue(p191.startswith("из-за того, что они не исполняют велений"))

    def test_p189_190_keeps_protection_against_unreviewed_quote_changes(self):
        for old, new, pid in (
            ("Аллах оказал нам милость", "Аллах воздал нам", "189"),
            ("Хотел бы кто-нибудь из вас", "Хотели бы все вы", "190"),
            ("пока не потопил свои дела", "пока не потопил все свои дела", "190"),
        ):
            with self.subTest(page=pid, text=old), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch85_pages189_190.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_p191_192_distinguishes_causes_and_preserves_quote_scope(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p191, p192, p193 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (191, 192, 193))
        self.assertIn("как бы в неё не проникла какая-либо причина", p191)
        self.assertIn("наблюдаемые причины приводят к своим следствиям", p191)
        self.assertNotIn("самостоятельную силу", p191)
        self.assertIn("признавать причины и силы", p192)
        self.assertIn("дела, нрав и воля", p192)
        self.assertTrue(p193.startswith("**Раздел**"))

    def test_p191_192_rejects_unreviewed_quote_edits(self):
        for old, new, pid in (
            ("в неё не проникла какая-либо причина", "она не отказалась от причин", "191"),
            ("сохранять серьёзность", "сохранять серьёзность намерения", "192"),
        ):
            with self.subTest(page=pid), tempfile.TemporaryDirectory() as root:
                manifests = Path(root)
                modified = False
                for source in MANIFEST_DIR.glob("batch*.json"):
                    obj = json.loads(source.read_text())
                    if source.name == "batch86_pages191_192.json":
                        for edit in obj["replacements"]:
                            if old in edit["replace"]:
                                self.assertFalse(modified)
                                edit["replace"] = edit["replace"].replace(old, new)
                                modified = True
                    (manifests / source.name).write_text(json.dumps(obj, ensure_ascii=False))
                self.assertTrue(modified)
                with self.assertRaisesRegex(ValueError, "Protected quotation changed: madarij-v2-p" + pid):
                    reviewed_corpus(manifest_dir=manifests)

    def test_p193_194_begin_humility_and_restore_author_verse_boundary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p193 = pages["madarij-v2-p193-draft"]
        p194 = pages["madarij-v2-p194-draft"]
        self.assertIn("при поминании Аллаха и ниспосланной истине?» (Коран, 57:16)", p193)
        self.assertNotIn("и чтобы они не были подобны", p193)
        self.assertNotIn("Примечание переводчика", p193)
        self.assertTrue(p193.endswith("сосредоточенности на Нём."))
        self.assertIn("прошло всего четыре года", p193)
        self.assertIn("по прошествии тринадцати лет с начала ниспослания Корана", p193)
        self.assertIn("опровергают его слова, опираясь на истину, он принимает истину", p194)
        self.assertIn("утихает дым в груди", p194)
        self.assertIn("Приводится сообщение, что Пророк", p194)

    def test_p193_rejects_unsourced_extension_to_quran_excerpt(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads((MANIFEST_DIR / "batch87_pages193_194.json").read_text())
            row = manifest["replacements"][1]
            row["replace"] = row["replace"].replace(
                "и ниспосланной истине?»", "и ниспосланной истине и чтобы они не были подобны прежним общинам?»"
            )
            p = Path(folder) / "batch87_pages193_194.json"
            p.write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_p195_196_link_hudhayfa_report_without_adding_footnotes(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p195 = pages["madarij-v2-p195-draft"]
        p196 = pages["madarij-v2-p196-draft"]
        p197 = pages["madarij-v2-p197-draft"]
        self.assertIn("Один из сподвижников, да будет доволен им Аллах", p195)
        self.assertIn("Порицалось, когда человек показывал больше смирения", p195)
        self.assertNotIn("Последнее, что вы утратите", p195 + p196)
        self.assertTrue(p195.endswith("— смирение. И скоро ты"))
        self.assertTrue(p196.startswith("войдёшь в мечеть, где молятся сообща, и не увидишь среди них ни одного смиренного»."))
        self.assertIn("Сахль сказал: «Когда сердце человека смиренно, шайтан не приближается к нему».", p196)
        self.assertIn("возвеличивание, любовь, смирение и сокрушённость", p196)
        self.assertTrue(p197.startswith("«Смиренно принять повеление»"))

    def test_p195_196_rejects_unsourced_changes_to_both_halves_of_hudhayfa_report(self):
        batch = "batch88_pages195_196.json"
        value = json.loads((MANIFEST_DIR / batch).read_text())
        for idx, old, new in [
            (2, "И скоро ты", "Но потом ты"),
            (3, "войдёшь в мечеть", "покинешь мечеть"),
        ]:
            with self.subTest(idx=idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                edit = manifest["replacements"][idx]
                self.assertIn(old, edit["replace"])
                edit["replace"] = edit["replace"].replace(old, new)
                (Path(folder) / batch).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_p197_198_preserve_both_rulings_and_exact_verse(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p197, p198, p199 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (197, 198, 199))
        self.assertIn("покорность обоим решениям", p197)
        self.assertIn("перед своим Господом и удерживал душу от страсти» (79:40)", p197)
        self.assertIn("Господь надзирает за Своим рабом: Он знает о нём всё, властен над ним и является его Господом.", p197)
        self.assertIn("Страх перед этим неизбежно смиряет сердце.", p197)
        self.assertIn("дело совершено не так, как ты считаешь подобающим для своего Господа", p198)
        self.assertIn("не предъявляет требований и не вступает в схватку", p198)
        self.assertTrue(p199.startswith("Что до «ощущать дуновение духовного исчезновения»"))

    def test_p197_198_rejects_unsourced_verse_extension_and_quote_rewording(self):
        batch = "batch89_pages197_198.json"
        value = json.loads((MANIFEST_DIR / batch).read_text())
        for idx, old, new in [
            (3, "от страсти» (79:40)", "от страсти, тому Рай будет пристанищем» (79:40)"),
            (5, "оказал тебе добро", "пообещал тебе добро"),
        ]:
            with self.subTest(idx=idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                edit = manifest["replacements"][idx]
                self.assertIn(old, edit["replace"])
                edit["replace"] = edit["replace"].replace(old, new)
                (Path(folder) / batch).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_p199_200_keep_fana_distinction_and_author_boundary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p199, p200, p201 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (199, 200, 201))
        self.assertIn("шейх считает *фана* конечной целью", p199)
        self.assertIn("и в более достойном, и в менее достойном его виде", p199)
        self.assertIn("и сердце, и время, и его состояние с Аллахом", p199)
        self.assertTrue(p199.endswith("да освятит Аллах его душу,"))
        self.assertTrue(p200.startswith("то, чего не видел у других."))
        self.assertIn("я до сих пор постоянно обновляю свой ислам", p200)
        self.assertTrue(p200.endswith("перед Господом небес»."))
        self.assertTrue(p201.startswith("«Без Него я никогда ничем не владею,"))

    def test_p199_200_rejects_unsourced_manazil_or_poem_variant(self):
        batch = "batch90_pages199_200.json"
        value = json.loads((MANIFEST_DIR / batch).read_text())
        for idx, old, new in [
            (1, "видеть, что благодеяние исходит только от Аллаха", "видеть добрые дела только у себя"),
            (10, "перед Господом небес", "перед Господом творений"),
        ]:
            with self.subTest(idx=idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                edit = manifest["replacements"][idx]
                self.assertIn(old, edit["replace"])
                edit["replace"] = edit["replace"].replace(old, new)
                (Path(folder) / batch).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_p201_202_keep_reward_distinct_from_repetition_obligation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p201, p202, p203 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (201, 202, 203))
        self.assertTrue(p201.startswith("«Без Него я никогда ничем не владею,"))
        self.assertIn("видеть, что благодеяние исходит только от Аллаха", p201)
        self.assertIn("чтобы оно соответствовало тому, что истинно на самом деле", p201)
        self.assertIn("Если речь идёт о награде", p202)
        self.assertIn("осмыслил в своей молитве и в чём смирился перед Господом", p202)
        self.assertIn("её половина, треть, четверть…» — и так до одной десятой", p202)
        self.assertIn("по установлениям земной жизни и отпадает ли обязанность восполнить её", p202)
        self.assertIn("правоведы разошлись в том, обязан ли он совершить её снова", p202)
        self.assertTrue(p203.startswith("Сторонники обязательного повторения"))

    def test_p201_202_rejects_unsourced_changes_to_poem_or_manazil(self):
        batch = "batch91_pages201_202.json"
        value = json.loads((MANIFEST_DIR / batch).read_text())
        for idx, old, new in [
            (0, "И нет у меня доли", "И нет у Него доли"),
            (1, "благодеяние исходит только от Аллаха", "благодеяние исходит от людей"),
        ]:
            with self.subTest(idx=idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                edit = manifest["replacements"][idx]
                self.assertIn(old, edit["replace"])
                edit["replace"] = edit["replace"].replace(old, new)
                (Path(folder) / batch).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_p203_204_retain_attribution_and_prayer_repetition(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p203, p204 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (203, 204))
        self.assertTrue(p203.startswith("Сторонники обязательного повторения"))
        self.assertIn("ни обязанность восполнить молитву не отпала", p203)
        self.assertIn("одной её части", p203)
        self.assertIn("их царь отстранён и бездействует", p203)
        self.assertTrue(p204.startswith("Они говорили: части тела"))
        self.assertIn("служение его подданных и воинов", p204)
        self.assertIn("«Поистине, Аллах не отвечает на мольбу, исходящую от беспечного сердца»", p204)
        self.assertIn("Если речь только о просьбе", p204)
        self.assertTrue(p204.endswith("молитвам…» (Коран, 107:4–5)."))

    def test_p203_204_reject_unsourced_reported_speech_and_hadith_changes(self):
        batch = "batch92_pages203_204.json"
        value = json.loads((MANIFEST_DIR / batch).read_text())
        for idx, old, new in [
            (1, "цель и сердцевина", "лишь необязательное украшение"),
            (6, "не отвечает на мольбу", "всегда отвечает на мольбу"),
        ]:
            with self.subTest(idx=idx), tempfile.TemporaryDirectory() as folder:
                manifest = json.loads(json.dumps(value))
                edit = manifest["replacements"][idx]
                self.assertIn(old, edit["replace"])
                edit["replace"] = edit["replace"].replace(old, new)
                (Path(folder) / batch).write_text(json.dumps(manifest, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch93_pages205_206_prayer_and_forgetfulness(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p204, p205, p206, p207 = [pages[f"madarij-v2-p{n}-draft"] for n in range(204, 208)]
        self.assertIn("107:4–5", p204)
        self.assertNotIn("107:6", p205)
        self.assertTrue(p205.startswith("Быть беспечным по отношению к молитве не значит вовсе оставить её"))
        self.assertTrue(p205.endswith("«Господь наш, Тебе"))
        self.assertTrue(p206.startswith("хвала»,"))
        self.assertIn("Сторонники другого мнения сказали", p206)
        self.assertIn("пока тот уже не знает, сколько ракаатов совершил", p206)
        self.assertIn("Если бы она была недействительной, как вы утверждаете", p206)
        self.assertTrue(p206.endswith("«За всякую забывчивость — два поклона»."))
        self.assertTrue(p207.startswith("Он не сделал исключения"))
        self.assertNotIn("три или четыре", p206)
        self.assertNotIn("после приветствия", p206)

    def test_batch93_keeps_other_hadith_changes_protected(self):
        name = "batch93_pages205_206.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((7, "сидя, совершит два земных поклона"), (9, "За всякую забывчивость — два поклона")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = json.loads(json.dumps(value))
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "четыре земных поклона")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch94_preserves_the_two_questions_about_repetition(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p206, p207, p208, p209 = [pages[f"madarij-v2-p{n}-draft"] for n in range(206, 210)]
        self.assertTrue(p206.endswith("«За всякую забывчивость — два поклона»."))
        self.assertIn("не сделал исключения", p207)
        self.assertIn("принимал то, что лицемеры проявляли открыто", p207)
        self.assertIn("освобождает его от наказания, но не приносит ему награды", p207)
        self.assertTrue(p207.endswith("кого приблизил к себе"))
        self.assertTrue(p208.startswith("правитель, удостоив его сокровенной беседы"))
        self.assertEqual(p208.count("под обязанностью повторить молитву"), 2)
        self.assertIn("это его выбор: обрести их или самому себя их лишить", p208)
        self.assertIn("наказываем за отказ и применяем к нему постановления", p208)
        self.assertTrue(p208.endswith("**Это второе мнение более правильно.** Аллах знает лучше."))
        self.assertTrue(p209.startswith("**Раздел**"))

    def test_batch95_verifies_ikhbat_and_restores_the_lifelong_journey(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p209, p210, p211 = [pages[f"madarij-v2-p{n}-draft"] for n in range(209, 212)]
        self.assertIn("«И обрадуй смиренных» (Коран, 22:34)", p209)
        self.assertIn("и расходует из того, чем Мы их наделили", p209)
        self.assertIn("смиренно обратился к своему Господу", p209)
        self.assertIn("в нём заключены также смыслы", p209)
        self.assertIn("пока дышит", p210)
        self.assertIn("с пресной водой у первого водопоя", p210)
        self.assertNotIn("к месту отдыха", p210)
        self.assertTrue(p210.endswith("стремление низвергает желание забыть о цели»."))
        self.assertTrue(p211.startswith("Идущего к своей цели"))

    def test_batch95_keeps_other_quotation_wording_protected(self):
        name = "batch95_pages209_210.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((1, "обрадуй смиренных"), (8, "низвергает желание забыть")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = json.loads(json.dumps(value))
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "недостоверные слова")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch96_preserves_harawi_repetitions_and_second_degree(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p210, p211, p212, p213 = [pages[f"madarij-v2-p{n}-draft"] for n in range(210, 214)]
        for phrase in ("Защита целиком подчиняет себе страсть",
                       "Воля восполняет то, что упущено по беспечности",
                       "Стремление низвергает желание забыть о цели"):
            self.assertIn(phrase.casefold(), p210.casefold())
            self.assertIn(f"«{phrase}»", p211)
        self.assertIn("как падают в колодец", p211)
        self.assertIn("оно уже никогда не оживёт", p211)
        self.assertIn("если его воля укрепилась и он усердно идёт вперёд", p212)
        self.assertNotIn("когда на пути мало спутников", p212)
        self.assertTrue(p212.endswith("«Твоё одиночество на пути поиска — признак подлинности поиска»"))
        self.assertTrue(p213.startswith("Другой говорил"))

    def test_batch96_protects_the_exact_checked_quotations(self):
        name = "batch96_pages211_212.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((1, "целиком подчиняет себе страсть"),
                              (5, "никакая причина не заставляет")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = json.loads(json.dumps(value))
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch97_preserves_the_self_reproaching_soul_and_exact_attributions(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p213, p214, p215 = [pages[f"madarij-v2-p{n}-draft"] for n in range(213, 216)]
        self.assertIn("не замечает, что другие ниже него по степени", p213)
        self.assertIn("вкушает сладость веры и убеждённости", p213)
        self.assertTrue(p213.endswith("это признак того, что его сердце"))
        self.assertTrue(p214.startswith("отрезано от Аллаха"))
        self.assertIn("одно из двух толкований", p214)
        self.assertIn("«Клянусь душой, упрекающей себя» (Коран, 75:2)", p214)
        self.assertIn("ни в благополучии, ни в беде", p214)
        self.assertIn("клялся Аллахом, что верующий всегда укоряет себя", p214)
        self.assertIn("«Чего я хотел, когда говорил это? Чего я хотел, когда ел?»", p214)
        self.assertTrue(p215.startswith("Мукатиль сказал"))

    def test_batch97_protects_the_exact_checked_sayings(self):
        name = "batch97_pages213_214.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((3, "он постоянно укоряет собственную душу"),
                              (9, "Чего я хотел, когда ел?")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = json.loads(json.dumps(value))
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch98_restores_only_the_printed_mountain_analogy(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p215, p216, p217 = [pages[f"madarij-v2-p{n}-draft"] for n in range(215, 218)]
        self.assertIn("Тот, чьё приношение принято, не подобен тому, кому его приношение вернули", p215)
        self.assertIn("Как сказал Абу Язид, да помилует его Аллах: «Я увидел во сне", p215)
        self.assertIn("„Оставь свою душу и приходи“»", p215)
        self.assertNotIn("будто бы", p215)
        self.assertTrue(p215.endswith("поворачивают от неё назад,"))
        self.assertTrue(p216.startswith("потому что не могут пройти её"))
        self.assertIn("слабость решимости и намерения", p216)
        self.assertIn("«все страхи оборачиваются безопасностью»", p216)
        self.assertTrue(p216.endswith("её охраняет стража Милостивого."))
        self.assertNotIn("грабител", p215 + p216)
        self.assertTrue(p217.startswith("Между рабом"))

    def test_batch98_protects_the_printed_poetic_excerpt(self):
        name = "batch98_pages215_216.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][7]
            row["replace"] = row["replace"].replace("все страхи оборачиваются безопасностью", "Спи: все страхи оборачиваются безопасностью")
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_batch99_preserves_printed_boundaries_and_removes_only_the_inline_task_note(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p217, p218 = [pages[f"madarij-v2-p{n}-draft"] for n in (217, 218)]
        self.assertIn("терпение на короткое время", p217)
        self.assertIn("«и не замечает, что другие ниже него по степени»", p217)
        self.assertIn("сойти со своей стоянки, опуститься со своей ступени и повернуть назад", p217)
        self.assertIn("страшась скрытого замысла Аллаха", p217)
        self.assertIn("И ты видишь".lower(), p218)
        self.assertIn("полем после жатвы", p218)
        self.assertIn("людям размышляющим»", p218)
        self.assertIn("«Скажи: земные блага невелики, а Последняя жизнь лучше для богобоязненных»", p218)
        self.assertIn("чтобы испытать их этим", p218)
        self.assertNotIn("Примечание:", p218)

    def test_batch99_protects_the_printed_boundary_of_4_77(self):
        name = "batch99_pages217_218.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][-1]
            row["replace"] = row["replace"].replace(
                "для богобоязненных»", "для богобоязненных, и с вами не поступят несправедливо ни на йоту»"
            )
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_batch100_verifies_quran_and_removes_only_the_stale_review_note(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p219, p220, p221 = [pages[f"madarij-v2-p{n}-draft"] for n in range(219, 222)]
        self.assertIn("87:16–17", p219)
        self.assertIn("18:7–8", p219)
        self.assertIn("серебряные двери их домов и ложа", p219)
        self.assertIn("а также золото", p219)
        self.assertNotIn("требуется отдельно сопоставить", p219)
        self.assertTrue(p219.endswith("И эта формулировка"))
        self.assertTrue(p220.startswith("— одна из самых удачных"))
        self.assertIn("что было вам даровано» (Коран, 57:23)", p220)
        self.assertNotIn("хвастлив", p220)
        self.assertNotIn("[к Аллаху]", p220)
        self.assertTrue(p221.startswith("Ибн Хафиф"))

    def test_batch100_protects_the_exact_checked_quotations(self):
        name = "batch100_pages219_220.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((1, "а также золото"), (5, "не приносит пользы"),
                              (10, "а любовь —")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = json.loads(json.dumps(value))
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch101_keeps_zuhd_images_and_cross_page_question(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p221, p222, p223 = [pages[f"madarij-v2-p{n}-draft"] for n in range(221, 224)]
        self.assertIn("не питать далёких надежд", p221)
        self.assertIn("у которого есть тысяча динаров", p221)
        self.assertIn("без принуждения", p221)
        self.assertIn("вводит тебе в нос уксус и горчицу", p222)
        self.assertIn("не быть привязанным к собственной душе", p222)
        self.assertIn("«Они отдают предпочтение другим перед собой, даже если сами нуждаются» (Коран, 59:9)", p222)
        self.assertTrue(p222.endswith("сяду вместе с ними?»"))
        self.assertTrue(p223.startswith("Яхья ответил"))
        self.assertNotIn("освобождение от собственной души", p222)

    def test_batch101_quotes_remain_closed_to_unverified_paraphrase(self):
        name = "batch101_pages221_222.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "находить"), (4, "уксус и горчицу"), (6, "лавку упования")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch102_preserves_attributions_and_conditions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p223, p224, p225 = [pages[f"madarij-v2-p{n}-draft"] for n in range(223, 226)]
        for phrase in ("на три дня лишит тебя удела", "на ковёр отрешённых",
                       "я не могу быть уверен, что ты не опозоришься",
                       "отрешённость простых людей", "имамом в восьми областях",
                       "сердце покидает свою родину"):
            self.assertIn(phrase, p223)
        for phrase in ("внешним образам, главенству", "У Суфьяна был капитал",
                       "аль-Хасану или кому-то другому", "что в руке Аллаха",
                       "Его передавали и с возведением к Пророку"):
            self.assertIn(phrase, p224)
        self.assertTrue(p225.startswith("**Раздел**"))

    def test_batch102_quotes_remain_closed_to_unverified_paraphrase(self):
        name = "batch102_pages223_224.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "на три дня"), (1, "простых людей"), (8, "или растрачивать имущество")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch103_keeps_speakers_and_qualification_across_page_break(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p225, p226 = [pages[f"madarij-v2-p{n}-draft"] for n in (225, 226)]
        self.assertIn("В этом мире нет дозволенного", p225)
        self.assertIn("брать из него лишь то, что берёт человек в крайней нужде", p225)
        self.assertTrue(p225.endswith("благодарить Его за Его блага,"))
        self.assertTrue(p226.startswith("прибегать к их помощи"))
        self.assertIn("а он благодарит Аллаха за них, то его состояние лучше", p226)
        self.assertNotIn("лучше состояния полного отказа", p226)
        self.assertTrue(p226.endswith("а для избранных — благоговейным опасением»."))
        self.assertIn("полностью отказаться от влечения", p226)

    def test_batch103_quotes_remain_closed_to_unverified_paraphrase(self):
        name = "batch103_pages225_226.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((1, "нет дозволенного"), (7, "от влечения"), (8, "полностью")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch104_preserves_hadith_span_and_distinct_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p227, p228 = [pages[f"madarij-v2-p{n}-draft"] for n in (227, 228)]
        self.assertIn("кто впал в сомнительное, тот впал и в запретное", p227)
        self.assertNotIn("защищает свою религию и честь", p227)
        self.assertTrue(p227.endswith("охраняемый участок Аллаха…»"))
        self.assertTrue(p228.startswith("«…это то, что Он запретил."))
        self.assertIn("смерть и то, что следует за ней", p228)
        self.assertIn("ни в ночь пребывания в Муздалифе, ни в ночи пребывания в Мине", p228)
        self.assertIn("хотя по религиозным установлениям", p228)

    def test_batch104_hadith_remains_closed_to_unverified_paraphrase(self):
        name = "batch104_pages227_228.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((3, "у каждого царя"), (4, "кусочек плоти")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch105_keeps_exact_conditions_and_source_metaphor(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p227, p229, p230, p231 = [pages[f"madarij-v2-p{n}-draft"] for n in (227, 229, 230, 231)]
        for fragment in ("после отказа от запретного", "из опасения заслужить упрёк", "из нежелания умалить собственное достоинство"):
            self.assertIn(fragment, p227)
            self.assertIn(fragment, p229.lower())
        self.assertIn("Предосудительно, если человек печётся только об этом", p229)
        self.assertIn("не отсечёшь его — оно отсечёт тебя", p230)
        self.assertNotIn("Как говорили", p230)
        self.assertTrue(p230.endswith("Передают об одном из таких людей:"))
        self.assertTrue(p231.startswith("во время близости с женой"))

    def test_batch105_quotes_remain_closed_to_unverified_paraphrase(self):
        name = "batch105_pages229_230.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "после отказа"), (4, "мало верности"), (5, "запаса"), (7, "меч")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                if index == 7:
                    row["replace"] = row["replace"].replace("Ведь время", "Говорили: «Ведь время") + "»"
                else:
                    row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch106_preserves_heart_hand_contrast_and_acquisition(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p230, p231, p232 = [pages[f"madarij-v2-p{n}-draft"] for n in (230, 231, 232)]
        self.assertTrue(p230.endswith("Передают об одном из таких людей:"))
        self.assertTrue(p231.startswith("во время близости с женой"))
        for phrase in ("ни когда пользуется им, ни когда оставляет его",
                       "свободно сердце, а не когда от него пусты руки",
                       "перед ними поднято иное знамя"):
            self.assertIn(phrase, p231)
        self.assertIn("перестать замечать собственное приобретение", p232)
        self.assertIn("и тогда, когда берёт, и тогда, когда оставляет", p232)
        self.assertTrue(p232.endswith("сердце, считающее мирское малым"))

    def test_batch106_quotes_remain_closed_to_unverified_paraphrase(self):
        name = "batch106_pages231_232.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((3, "унять тревогу души"), (5, "собственное приобретение"), (7, "равным")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                if index == 7:
                    row["replace"] = "«Произвольная фраза». " + row["replace"]
                else:
                    self.assertIn(phrase, row["replace"])
                    row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch107_preserves_page_joins_and_exact_source_reading(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p232, p233, p234, p235 = [pages[f"madarij-v2-p{n}-draft"] for n in (232, 233, 234, 235)]
        self.assertTrue(p232.endswith("сердце, считающее мирское малым"))
        self.assertTrue(p233.startswith("и одинаково относящееся"))
        self.assertIn("русло, по которому к нему приходит дар Аллаха", p233)
        self.assertIn("взирая на долину истинных смыслов»", p232)
        self.assertIn("«взирая на долину истинных смыслов»", p233)
        self.assertIn("Она открывает мне лицо", p233)
        self.assertIn("«И одежды свои очисти» (Коран, 74:4)", p234)
        self.assertNotIn("23:51", p234)
        self.assertTrue(p234.endswith("нечистот, при которых нельзя совершать молитву"))
        self.assertTrue(p235.startswith("потому что многобожники"))

    def test_batch107_does_not_authorize_unverified_quotation_rewrites(self):
        name = "batch107_pages233_234.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((2, "долину истинных смыслов"), (3, "отвращает меня от любви"),
                              (5, "одежды свои очисти"), (6, "одежды вероломца"),
                              (7, "будучи благочестивым")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch108_keeps_commentary_and_report_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p234, p235, p236, p237 = [pages[f"madarij-v2-p{n}-draft"] for n in (234, 235, 236, 237)]
        self.assertTrue(p234.endswith("нечистот, при которых нельзя совершать молитву"))
        self.assertTrue(p235.startswith("потому что многобожники не очищались"))
        self.assertIn("«Признак прекрасного ислама человека — оставление того, что его не касается»", p235)
        self.assertTrue(p235.endswith("от слов, взглядов,"))
        self.assertTrue(p236.startswith("слушания, действий рук, ходьбы, размышлений"))
        self.assertIn("«О Абу Хурайра! Будь богобоязненно осмотрителен", p236)
        self.assertNotIn("остерегайся запретного", p236)
        self.assertTrue(p237.startswith("Абу Сулейман ад-Дарани"))

    def test_batch108_rejects_unverified_changes_to_quotations(self):
        name = "batch108_pages235_236.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "одежды свои укороти"), (4, "Признак прекрасного ислама"),
                              (6, "отказ от всего сомнительного"), (7, "Будь богобоязненно осмотрителен"),
                              (8, "удерживать себя"), (9, "Отрешиться от главенства")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch109_restores_page_seam_and_attributions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p237, p238, p239 = [pages[f"madarij-v2-p{n}-draft"] for n in (237, 238, 239)]
        self.assertNotIn("предопределением", p237)
        self.assertIn("в каждое мгновение", p237)
        self.assertTrue(p237.endswith("то, что вызывает сомнение в твоей душе…»"))
        self.assertTrue(p238.startswith("«…то я оставлял»."))
        self.assertIn("что губит религию?", p238)
        self.assertIn("Абу Хурайра, да будет доволен им Аллах, сказал:", p238)
        self.assertIn("Некоторые предшественники сказали:", p238)
        self.assertTrue(p239.startswith("Некоторые сподвижники"))

    def test_batch109_quote_changes_require_exact_verified_tuples(self):
        name = "batch109_pages237_238.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "довольство имеющимся"), (1, "Внутреннее"),
                              (4, "вызывает сомнение"), (5, "я оставлял"),
                              (7, "тысячи мер"), (8, "отрешённости"), (9, "предосудительного")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch110_preserves_sayings_and_restores_ranks(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p239, p240, p241 = [pages[f"madarij-v2-p{n}-draft"] for n in (239, 240, 241)]
        self.assertTrue(p239.startswith("Некоторые сподвижники, да будет доволен ими Аллах"))
        self.assertNotIn("Абу Бакр", p239)
        self.assertIn("как он опасается, может ему повредить", p239)
        self.assertIn("или воздерживаться из почтения»", p239)
        self.assertTrue(p240.startswith("Слова «или воздерживаться из почтения»"))
        self.assertIn("начало и низшая ступень отрешённости", p240)
        self.assertTrue(p240.endswith("С этого начинается воздержание стремящегося."))
        self.assertTrue(p241.startswith("Шейх сказал: «У богобоязненного воздержания три степени."))

    def test_batch110_quote_changes_require_exact_verified_tuples(self):
        name = "batch110_pages239_240.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "семьдесят видов"), (1, "предельной тщательностью"),
                              (4, "воздерживаться из почтения")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch111_keeps_three_goals_and_nested_quotation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p241, p242, p243 = [pages[f"madarij-v2-p{n}-draft"] for n in (241, 242, 243)]
        self.assertIn("уберечь душу, сохранить добрые дела и охранить веру", p241)
        self.assertIn("Самая малая польза", p241)
        self.assertIn("при сопоставлении с дурными", p241)
        self.assertIn("бо́льшую его часть", p241)
        self.assertIn("всех последователей Сунны", p242)
        self.assertIn("Это и есть налёт, о котором сказал Аллах: „Нет же!", p242)
        self.assertIn("покрыло их сердца налётом“ (Коран, 83:14)»", p242)
        self.assertIn("вернул лицемеров к их лицемерию", p242)
        self.assertNotIn("Не перестанешь", p242)
        self.assertTrue(p243.startswith("Так Он сделал грех нарушения завета"))

    def test_batch111_quote_changes_require_exact_verified_tuples(self):
        name = "batch111_pages241_242.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        for index, phrase in ((0, "уберечь душу"), (1, "уберечь душу"),
                              (4, "Нет же!"), (5, "Что с вами"), (6, "За нарушение")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                edit = copy.deepcopy(value)
                row = edit["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(edit, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch112_preserves_the_two_degrees_and_joins(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p242, p243, p244, p245 = [pages[f"madarij-v2-p{n}-draft"] for n in range(242, 246)]
        self.assertTrue(p242.endswith("» (5:13)."))
        self.assertTrue(p243.startswith("Так Он сделал грех нарушения завета причиной"))
        self.assertIn("сводит их на нет или ослабляет их", p243)
        self.assertIn("«Грехи — предвестники неверия, подобно тому как горячка — предвестник смерти»", p243)
        self.assertIn("в чём нет ничего предосудительного", p244)
        self.assertIn("«Это несовместимо с высшими ступенями, хотя отказ от неё не является условием спасения»", p244)
        self.assertTrue(p244.endswith("а её свет от угасания."))
        self.assertTrue(p245.startswith("Именно это он имеет в виду"))

    def test_batch112_protects_the_verified_second_degree_quote(self):
        name = "batch112_pages243_244.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][5]
            row["replace"] = row["replace"].replace("ничего предосудительного", "явное зло")
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_batch113_preserves_limits_and_the_two_page_joins(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p244, p245, p246, p247 = [pages[f"madarij-v2-p{n}-draft"] for n in range(244, 248)]
        self.assertTrue(p244.endswith("а её свет от угасания."))
        self.assertIn("«чтобы сохранить нравственную чистоту»", p245)
        self.assertIn("«Таковы границы Аллаха, не приближайтесь к ним» (Коран, 2:187)", p245)
        self.assertIn("«Таковы границы Аллаха, не преступайте их» (2:229)", p245)
        self.assertIn("как отрицание от утверждения", p245)
        self.assertTrue(p245.endswith("Если не трудится ради Аллаха,"))
        self.assertTrue(p246.startswith("то непременно трудится ради другого. Об этом уже говорилось."))
        self.assertIn("исчезновение и собранность — доля раба", p246)
        self.assertTrue(p246.endswith("и оно состоит в следующем:"))
        self.assertTrue(p247.startswith("не отступать от того, чего Он хочет"))

    def test_batch113_protects_the_verified_third_degree_quote(self):
        name = "batch113_pages245_246.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][3]
            row["replace"] = row["replace"].replace("сердечной собранности", "раздора")
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_batch114_preserves_causal_pairs_and_the_two_foundations(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p247, p248, p249 = [pages[f"madarij-v2-p{n}-draft"] for n in range(247, 250)]
        self.assertIn("как в различении, так и в собранности", p247)
        self.assertIn("Довольство имеющимся рождает довольство.", p247)
        self.assertIn("Вера в предопределение рождает упование", p247)
        self.assertNotIn("Довольство предопределением", p247)
        self.assertIn("как много исходит от Него и как мало повиновения с твоей стороны", p247)
        self.assertIn("поселить его в обители Последней жизни", p248)
        self.assertIn("брать свою долю из каждого аята и применять эти аяты к недугам", p248)
        self.assertTrue(p248.endswith("У Аллаха просим помощи."))
        self.assertTrue(p249.startswith("**Раздел**"))

    def test_batch115_preserves_the_two_forms_and_page_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p248, p249, p250, p251 = [pages[f"madarij-v2-p{n}-draft"] for n in range(248, 252)]
        self.assertTrue(p248.endswith("У Аллаха просим помощи."))
        self.assertIn("«Поминай имя своего Господа и полностью посвяти себя Ему» (Коран, 73:8)", p249)
        self.assertIn("*та‘аллум* и *тафаххум*", p249)
        self.assertIn("всецело обращай себя к Нему и сам всецело обращайся к Нему", p249)
        self.assertIn("„Ему принадлежит истинный призыв“ (Коран, 13:14)", p250)
        self.assertIn("не оглядывается на вознаграждение", p250)
        self.assertTrue(p250.endswith("Как сказано:"))
        self.assertTrue(p251.startswith("«Честь душ — стать их рабами"))

    def test_batch115_protects_the_harawi_excerpt(self):
        name = "batch115_pages249_250.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            row = value["replacements"][3]
            row["replace"] = row["replace"].replace("истинный призыв", "ложный призыв")
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_batch116_preserves_the_two_sides_and_causal_order(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p250, p251, p252, p253 = [pages[f"madarij-v2-p{n}-draft"] for n in range(250, 254)]
        self.assertTrue(p250.endswith("Как сказано:"))
        self.assertTrue(p251.startswith("«Честь душ — стать их рабами"))
        self.assertIn("Ему принадлежит истинный призыв", p251)
        self.assertIn("Даже если бы Он не установил награду", p251)
        self.assertTrue(p251.endswith("Без них обеих он невозможен."))
        self.assertIn("Соединение возможно только после такого отрешения.", p252)
        self.assertIn("постигшее его не могло его миновать, а миновавшее не могло его постичь", p252)
        self.assertTrue(p252.endswith("нет смысла бояться кого-либо, кроме Аллаха."))
        self.assertTrue(p253.startswith("В покорности есть и ещё одна тонкая польза"))

    def test_batch116_keeps_exact_bounds_on_its_three_quote_exceptions(self):
        name = "batch116_pages251_252.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((0, "стать их рабами"), (4, "личных интересов"), (8, "созерцанию истины")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch117_preserves_relief_and_soul_as_two_terms_across_pages(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p253, p254, p255 = [pages[f"madarij-v2-p{n}-draft"] for n in range(253, 256)]
        self.assertIn("Отрада для души — то же, что душа для тела", p253)
        self.assertIn("с Его дозволения и по Его воле", p253)
        self.assertTrue(p253.endswith("ведь душе"))
        self.assertTrue(p254.startswith("необходимо к чему-то привязываться."))
        self.assertIn("где прольётся дождь и где сойдёт милость", p254)
        self.assertTrue(p254.endswith("истинам имён и атрибутов."))
        self.assertTrue(p255.startswith("Правдивый и проницательный человек"))

    def test_batch117_does_not_allow_unverified_quote_changes(self):
        name = "batch117_pages253_254.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index in (2, 7):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                row["replace"] = row["replace"].replace("раскрытия»", "угадывания»")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch118_rejoins_the_stop_and_the_two_aspects(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p254, p255, p256, p257 = [pages[f"madarij-v2-p{n}-draft"] for n in range(254, 258)]
        self.assertTrue(p254.endswith("истинам имён и атрибутов."))
        self.assertIn("спускаются в долину угасания", p255)
        self.assertTrue(p255.endswith("каждому, кто усердно ищет,"))
        self.assertTrue(p256.startswith("и с неё он либо повернёт вспять"))
        self.assertIn("раб желает не чего-то от Него, а того, чего желает Он", p256)
        self.assertTrue(p256.endswith("включает и различение, и собранность"))
        self.assertTrue(p257.startswith("и полнота служения"))

    def test_batch118_keeps_restored_citations_protected(self):
        name = "batch118_pages255_256.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((1, "быть впереди"), (3, "выправить прямоту"),
                              (4, "к достижению цели"), (5, "начала собранности"),
                              (11, "Тебе одному мы поклоняемся"), (12, "Тебя одного просим о помощи")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch119_distinguishes_what_help_is_sought_for_and_keeps_citations(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p256, p257, p258, p259 = [pages[f"madarij-v2-p{n}-draft"] for n in range(256, 260)]
        self.assertTrue(p256.endswith("включает и различение, и собранность"))
        self.assertTrue(p257.startswith("и полнота служения"))
        self.assertIn("в каком деле он просит помощи", p257)
        self.assertIn("в достижении каких он просит помощи у своего Господа", p257)
        self.assertIn("если он замечает одно лишь различение", p257)
        self.assertEqual(p258, "Так стало ясно, что слова «Тебе одному мы поклоняемся и Тебя одного просим о помощи» заключают в себе и собранность, и различение. У Аллаха просим помощи.")
        self.assertTrue(p259.startswith("**Раздел**"))

    def test_batch120_keeps_the_quoted_subject_and_distinguishes_hope_from_good_opinion(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p259, p260, p261 = [pages[f"madarij-v2-p{n}-draft"] for n in (259, 260, 261)]
        self.assertIn("Те, к кому они взывают, сами ищут", p259)
        self.assertIn("боятся Его наказания» (Коран, 17:57)", p259)
        self.assertNotIn("2:218", p259)
        self.assertIn("с добрыми мыслями о своём Господе", p259)
        self.assertIn("Аллах, Могущественный и Великий, говорит:", p259)
        self.assertIn("надеется, что посев взойдёт", p260)
        self.assertIn("надеется на милость Аллаха без дел", p260)
        self.assertNotIn("искренне раскаявшегося", p260)
        self.assertTrue(p261.startswith("У идущего есть два взгляда."))

    def test_batch120_keeps_ayahs_hadiths_and_definitions_protected(self):
        name = "batch120_pages259_260.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((1, "Те, к кому они взывают"), (2, "праведное дело"),
                              (3, "добрыми мыслями"), (4, "пусть же думает"), (6, "доверие к щедрости")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch121_keeps_both_reasons_for_hope_and_joins_the_next_page(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p261, p262, p263 = [pages[f"madarij-v2-p{n}-draft"] for n in (261, 262, 263)]
        self.assertIn("птица держится ровно и её полёт совершенен", p261)
        self.assertIn("полностью простит его в Последней жизни", p261)
        self.assertIn("более веские основания надеяться", p261)
        self.assertIn("смирением оттого, что он видит свой грех", p261)
        self.assertIn("в делах я полагаюсь на искренность", p261)
        self.assertIn("Но как мне уберечь свои дела", p261)
        self.assertIn("Шейхуль-ислам дорог нам", p262)
        self.assertIn("в ней есть противодействие, а с другой — возражение", p262)
        self.assertTrue(p262.endswith("то это потому,"))
        self.assertTrue(p263.startswith("что надежда есть привязанность раба"))

    def test_batch121_protects_verified_quotes_and_their_reprises(self):
        name = "batch121_pages261_262.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((1, "два крыла"), (2, "признак надежды"),
                              (4, "полагаюсь на искренность"), (5, "самая слабая"),
                              (7, "самая слабая"), (8, "противодействие")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                if index == 1:
                    phrase = "оба крыла"
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch122_keeps_the_two_directions_and_distinguishes_poetry_from_commentary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p262, p263, p264, p265 = [pages[f"madarij-v2-p{n}-draft"] for n in (262, 263, 264, 265)]
        self.assertTrue(p262.endswith("то это потому,"))
        self.assertTrue(p263.startswith("что надежда есть привязанность"))
        self.assertIn("чего желает от своего Владыки", p263)
        self.assertIn("чего его Владыка желает от него", p263)
        self.assertIn("даже если воля Возлюбленного обернётся для него мучением", p263)
        self.assertIn("потому что желанное не досталось другому", p263)
        self.assertIn("он непременно это получит", p263)
        self.assertIn("А в разлуке — раб господ».\n\nТак он сказал", p264)
        self.assertIn("она охлаждает жар страха", p264)
        self.assertTrue(p265.startswith("На это следует ответить:"))

    def test_batch122_protects_two_poems_and_explanatory_direct_speech(self):
        name = "batch122_pages263_264.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((6, "сладости моего восторга"),
                              (7, "что Ты желаешь сделать со мной"), (8, "раб господ")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch123_preserves_both_errors_and_the_speakers(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p265, p266, p267 = [pages[f"madarij-v2-p{n}-draft"] for n in (265, 266, 267)]
        self.assertIn("стали испытанием для двух групп", p265)
        self.assertIn("совершенная правдивость", p265)
        self.assertIn("Они тоже несправедливы и впадают в крайность", p265)
        self.assertIn("Они порицали их последствия", p266)
        self.assertIn("Я видел во сне наставника", p266)
        self.assertIn("аль-Джурайри увидел аль-Джунайда", p266)
        self.assertTrue(p266.endswith("одна из высочайших"))
        self.assertTrue(p267.startswith("и наиболее достойных стоянок стремящихся."))

    def test_batch123_does_not_authorize_other_quote_edits(self):
        name = "batch123_pages265_266.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((6, "намёки людей этого пути"), (7, "задавали мне старушки"),
                              (8, "выражения"), (9, "стоянок стремящихся")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch124_restores_the_first_ayah_and_keeps_excerpt_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p267, p268, p269 = [pages[f"madarij-v2-p{n}-draft"] for n in (267, 268, 269)]
        self.assertIn("не могут избавить вас от беды", p267)
        self.assertIn("боятся Его наказания» (Коран, 17:56–57)", p267)
        self.assertNotIn("много поминает", p267)
        self.assertNotIn("сажень", p267)
        self.assertIn("соперничество с волей", p268)
        self.assertIn("с каждым усилением любви", p268)
        self.assertTrue(p269.startswith("Надежда крепнет по мере того, как крепнет любовь."))

    def test_batch124_does_not_authorize_other_quote_edits(self):
        name = "batch124_pages267_268.json"
        original = (MANIFEST_DIR / name).read_text(encoding="utf-8")
        for index, phrase in ((0, "прекрасный пример"), (1, "Сын Адама"),
                              (2, "приближусь к нему на локоть"), (3, "от беды"),
                              (5, "соперничество с волей"), (8, "любви")):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as folder:
                value = json.loads(original)
                row = value["replacements"][index]
                self.assertIn(phrase, row["replace"])
                row["replace"] = row["replace"].replace(phrase, "произвольная замена")
                (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                    reviewed_corpus(manifest_dir=Path(folder))

    def test_batch125_preserves_the_hopes_and_the_argument_from_supplication(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p269, p270, p271 = [pages[f"madarij-v2-p{n}-draft"] for n in (269, 270, 271)]
        self.assertIn("приобрести или сохранить", p269)
        self.assertIn("степени у Него", p269)
        self.assertIn("в надежде и в самой просьбе", p270)
        self.assertIn("простить Ему угоднее, чем воздать карой", p270)
        self.assertTrue(p270.endswith("взыскивать до последнего,"))
        self.assertTrue(p271.startswith("а оставить взыскание"))

    def test_batch126_preserves_who_closes_the_doors_and_both_page_joins(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p270, p271, p272, p273 = [pages[f"madarij-v2-p{n}-draft"] for n in (270, 271, 272, 273)]
        self.assertTrue(p270.endswith("взыскивать до последнего,"))
        self.assertTrue(p271.startswith("а оставить взыскание"))
        self.assertIn("по отношению к Творцу", p271)
        self.assertTrue(p271.endswith("чем Он доволен,"))
        self.assertTrue(p272.startswith("и не позволяя этому войти"))
        self.assertIn("сам раб дурным выбором", p272)
        self.assertTrue(p272.endswith("совершенно немыслимо,"))
        self.assertTrue(p273.startswith("ведь надежда"))

    def test_batch127_preserves_the_two_wills_and_the_bounds_of_the_report(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p273, p274 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (273, 274))
        self.assertIn("противопоставлять одному Его волению другое", p273)
        self.assertIn("Это и есть ложное притязание.", p273)
        self.assertIn("а не ради Его всеобщей предопределяющей воли", p273)
        self.assertIn("его надежда сделана одной из причин", p274)
        self.assertIn("принял его с довольством и покорился", p274)
        self.assertNotIn("гибель", p274)

    def test_batch128_preserves_hope_argument_and_page_joins(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p275, p276, p277 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (275, 276, 277))
        self.assertIn("устремление сердца к тому, чего человек надеется достичь", p275)
        self.assertTrue(p275.endswith("в служении Ему, ради"))
        self.assertTrue(p276.startswith("того самого, чего желает его собственная душа"))
        self.assertIn("О Аббас, о дядя Посланника Аллаха, проси Аллаха о благополучии»", p276)
        self.assertTrue(p276.endswith("Он сказал:"))
        self.assertTrue(p277.startswith("«Скажи: „О Аллах"))

    def test_batch128_quotation_guard_rejects_an_unauthorised_extension(self):
        name = "batch128_pages275_276.json"
        with tempfile.TemporaryDirectory() as folder:
            original = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
            passage = next(r for r in original["replacements"] if "О Аббас" in r["replace"])
            passage["replace"] = passage["replace"].replace("о благополучии»", "о благополучии в этом и будущем мире»")
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(original), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch129_preserves_the_limits_of_authorial_citations(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p277, p278, p279 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (277, 278, 279))
        self.assertIn("„О Аллах, поистине, Ты — Прощающий, Ты любишь прощать. Прости же меня“", p277)
        self.assertIn("тебя от мучения Огня, это было бы лучше для тебя»", p277)
        self.assertNotIn("мучения в могиле", p277)
        self.assertIn("Были даже те, кто говорил", p278)
        self.assertIn("произносить мольбы вполголоса", p278)
        self.assertTrue(p278.endswith("ответил:"))
        self.assertTrue(p279.startswith("«Об этом мы и молимся вполголоса»"))

    def test_batch129_quote_guard_rejects_an_expanded_variant(self):
        name = "batch129_pages277_278.json"
        with tempfile.TemporaryDirectory() as folder:
            original = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
            passage = next(r for r in original["replacements"] if "Умм Хабибе" in r["replace"])
            passage["replace"] = passage["replace"].replace("мучения Огня,", "мучения Огня и могилы,")
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(original), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch130_retains_hypothetical_and_actual_contentment(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p279, p280, p281 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (279, 280, 281))
        self.assertIn("как опьянённый и подобные ему", p279)
        self.assertTrue(p279.endswith("самому малому испытанию,"))
        self.assertTrue(p280.startswith("он бы закричал"))
        self.assertIn("Решимость быть довольным — одно, а действительное довольство — другое.", p280)
        self.assertIn("На того, кто не просит Аллаха, Он гневается", p280)
        self.assertNotIn("Самнун", p280)
        self.assertTrue(p281.startswith("Ещё одна польза надежды"))

    def test_batch130_guard_rejects_replacing_the_printed_verse(self):
        name = "batch130_pages279_280.json"
        with tempfile.TemporaryDirectory() as folder:
            original = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
            passage = next(r for r in original["replacements"] if "Мне не обойтись" in r["replace"])
            passage["replace"] = passage["replace"].replace("Мне не обойтись без любви к Тебе.", "Нет у меня доли ни в ком, кроме Тебя.")
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(original), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch131_preserves_names_fear_and_enumeration(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p281, p282, p283 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (281, 282, 283))
        self.assertIn("погонщик песней ведёт караван", p281)
        self.assertIn("имена Аллаха и их смыслы", p281)
        self.assertIn("«У Аллаха — прекраснейшие имена; призывайте Его посредством них»", p281)
        self.assertIn("надежда здесь употреблена в значении страха. Точнее же, она неразлучна со страхом", p282)
        self.assertIn("когда они получат то, на что надеялись, и минует то, чего они боялись", p282)
        self.assertTrue(p282.endswith("терпение и благодарность,"))
        self.assertTrue(p283.startswith("довольство, обращение к Аллаху"))

    def test_batch132_keeps_the_hoopoe_and_first_degree_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p283, p284, p285 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (283, 284, 285))
        self.assertIn("«Я узнал то, о чём ты не знаешь»", p283)
        self.assertNotIn("Сабы", p283)
        self.assertIn("не знает больше пророка Аллаха", p284)
        self.assertIn("да освятит Аллах его душу", p284)
        self.assertIn("Первая степень", p284)
        self.assertNotIn("Вторая степень", p284)
        self.assertTrue(p284.endswith("человеческой натуры,"))
        self.assertTrue(p285.startswith("которые она предъявляет рабу."))

    def test_batch132_guard_rejects_replacing_the_quote_about_hope(self):
        name = "batch132_pages283_284.json"
        with tempfile.TemporaryDirectory() as folder:
            original = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
            passage = next(r for r in original["replacements"] if "У надежды три степени" in r["replace"])
            passage["replace"] = passage["replace"].replace("охотно оставить запретное", "отказаться от всех удовольствий")
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(original), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch133_keeps_hope_meeting_and_precise_quran_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p285, p286, p287 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (285, 286, 287))
        self.assertIn("вред для неё перевешивает пользу от любимого", p285)
        self.assertIn("строгому соблюдению всех границ воздержания", p285)
        self.assertTrue(p285.endswith("Они надеются достичь своей цели,"))
        self.assertTrue(p286.startswith("очистив своё время и устремление"))
        self.assertIn("позднее или сразу", p286)
        self.assertIn("приложить усилия, чтобы их узнать, и приучать себя не преступать их", p286)
        self.assertIn("пробуждает тоску по Нему, омрачает жизнь и ослабляет тягу к творениям", p286)
        self.assertIn("со своим Господом, пусть совершает праведное дело» (Коран, 18:110)", p286)
        self.assertIn("непременно наступит» (Коран, 29:5)", p286)
        self.assertNotIn("пусть знает", p286)
        self.assertTrue(p286.endswith("исчезает ли она при встрече с любимым"))
        self.assertTrue(p287.startswith("или остаётся?"))

    def test_batch133_guard_rejects_extending_quran_excerpt(self):
        name = "batch133_pages285_286.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "18:110" in r["replace"])
        row["replace"] = row["replace"].replace(
            "праведное дело»", "праведное дело и никого не приобщает в поклонении»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch134_keeps_the_two_views_and_poem_page_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p287, p288, p289 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (287, 288, 289))
        self.assertIn("На этот счёт есть два мнения:", p287)
        self.assertIn("любящий снимает с плеч посох тоски", p287)
        self.assertIn("тоска при встрече усиливается и не исчезает", p287)
        self.assertIn("Когда же любимый скрывается из виду", p287)
        self.assertIn("Когда шатры сближаются с шатрами", p287)
        self.assertTrue(p287.endswith("в нашей большой книге о любви"))
        self.assertTrue(p288.startswith("и в книге «Путешествие двух переселений»"))
        self.assertIn("Что до слов «омрачает жизнь»", p288)
        self.assertIn("Среди творений только с ним", p288)
        verse = p288.split("\n\n")[-1]
        self.assertEqual(len(verse.splitlines()), 12)
        self.assertTrue(verse.endswith("когда будут испытаны тайны»."))
        self.assertTrue(p289.startswith("«Пусть у тебя будет одна забота"))
        self.assertEqual(len(p289.splitlines()), 16)

    def test_batch134_guard_rejects_mutation_of_the_poem(self):
        name = "batch134_pages287_288.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Умри от недуга любви" in r["replace"])
        row["replace"] = row["replace"].replace("радостью и благодарностью", "страхом")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch135_keeps_poem_end_and_harawi_argument_boundary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p289, p290, p291 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (289, 290, 291))
        self.assertEqual(len(p289.splitlines()), 16)
        self.assertIn("по каким качествам тебя окликнут", p289)
        self.assertIn("за ней терпение, подкреплённое ясным видением", p289)
        self.assertIn("взойдёт на минбары", p289)
        self.assertTrue(p289.endswith("в сердце»."))
        self.assertIn("«И они взывали к Нам с устремлением и страхом» (Коран, 21:90)", p290)
        self.assertIn("надежда есть ожидание желанного, а устремление — его поиск", p290)
        self.assertIn("с делом, которое преградит ему вход", p290)
        self.assertTrue(p290.endswith("с уверенностью в действительности искомого»."))
        self.assertTrue(p291.startswith("Таков смысл слов шейха"))

    def test_batch135_guard_rejects_extending_ayat_21_90(self):
        name = "batch135_pages289_290.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "21:90" in r["replace"])
        row["replace"] = row["replace"].replace(
            "и страхом»", "и страхом и были смиренными перед Нами»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch136_distinguishes_hope_ihsan_and_lawful_concessions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p291, p292, p293 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (291, 292, 293))
        self.assertIn("не уверен, что войдёт в него", p291)
        self.assertIn("веру, которая рождается из дошедших до человека сообщений", p291)
        self.assertIn("созерцание Истинного", p291)
        self.assertIn("похвальное фана — это полное осуществление ихсана", p292)
        self.assertIn("как Ему ненавистно ослушание». Так принятие послаблений", p292)
        self.assertIn("два ракаата вместо четырёх", p292)
        self.assertTrue(p292.endswith("послабления бывают двух видов."))
        self.assertTrue(p293.startswith("Первый —"))

    def test_batch136_guard_rejects_replacing_musnad_excerpt_with_other_variant(self):
        name = "batch136_pages291_292.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Муснаде" in r["replace"])
        row["replace"] = row["replace"].replace(
            "как Ему ненавистно ослушание»", "как любит исполнение Его строгих предписаний»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch137_keeps_two_kinds_of_concessions_and_page_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p293, p294, p295 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (293, 294, 295))
        self.assertIn("можно есть мертвечину, кровь и свинину", p293)
        self.assertIn("беременной и кормящей из опасения за своих детей", p293)
        self.assertIn("Второй вид — послабления, основанные на толкованиях", p293)
        self.assertTrue(p293.endswith("тростниковые свирели,"))
        self.assertTrue(p294.startswith("тамбуры, уды, барабаны"))
        self.assertIn("«مُدْهَامَّتَانِ» («Два тёмно-зелёных сада», сура «Ар-Рахман», 55:64)", p294)
        self.assertIn("так и не выпрямившись", p294)
        self.assertTrue(p294.endswith("он не надеется ни на что, кроме самой цели»."))
        self.assertTrue(p295.startswith("Устремление людей духовного состояния"))

    def test_batch137_guard_rejects_reversing_end_of_harawi_quote(self):
        name = "batch137_pages293_294.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "кроме самой цели" in r["replace"])
        row["replace"] = row["replace"].replace(
            "не надеется ни на что, кроме самой цели", "утрачивает надежду на саму цель"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch138_preserves_two_readings_and_alternative_meanings_of_caution(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p295, p296, p297 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (295, 296, 297))
        self.assertIn("не заботясь о том, что с ним случится", p295)
        self.assertIn("сила его влияния соответствует силе его состояния", p295)
        self.assertIn("к высшей цели в фана", p295)
        self.assertIn("быть выше того, чтобы обращать внимание", p295)
        self.assertTrue(p295.endswith("опасение открыть"))
        self.assertTrue(p296.startswith("людям своё состояние"))
        self.assertIn("Возможно, он имеет в виду иное", p296)
        self.assertIn("Аллаху, Пречист Он и Всевышний, известно лучше.", p296)
        self.assertTrue(p297.startswith("**Раздел**"))

    def test_batch138_guard_rejects_reversing_absence_of_dispersion(self):
        name = "batch138_pages295_296.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Третья степень" in r["replace"])
        row["replace"] = row["replace"].replace(
            "не остаётся и следа рассеянности", "остаётся рассеянность"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch139_keeps_verse_boundary_and_the_three_parses(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p297, p298, p299 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (297, 298, 299))
        self.assertIn("но не соблюли его как должно» (Коран, 57:27)", p297)
        self.assertIn("По мнению куфийцев, им управляет сам названный глагол", p297)
        self.assertIn("по мнению басрийцев — опущенный глагол", p297)
        self.assertIn("Полная остановка делается после слов «сострадание и милость»", p297)
        self.assertIn("действующие лица различны", p298)
        self.assertIn("эти слова замещают дополнение", p298)
        self.assertIn("На это указывают слова «они ввели его сами»", p298)
        self.assertTrue(p299.startswith("Затем Аллах порицал их"))

    def test_batch139_guard_rejects_extending_quran_57_27(self):
        name = "batch139_pages297_298.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Затем Мы послали" in r["replace"])
        row["replace"] = row["replace"].replace(
            "но не соблюли его как должно»", "но не соблюли его как должно. Мы дали уверовавшим из них награду»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch140_preserves_obligation_argument_and_source_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p299, p300, p301 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (299, 300, 301))
        self.assertIn("В отношении одного из двух обрядов", p299)
        self.assertIn("принятое самим поступком, сильнее", p299)
        self.assertEqual(p299.count("не оглядываясь на них"), 2)
        self.assertIn("Его слова «хранение с заботой»", p300)
        self.assertIn("Говорили: «Признак довольства Аллаха", p300)
        self.assertIn("Завершив молитву словами приветствия", p300)
        self.assertTrue(p300.endswith("прощения после очищения."))
        self.assertTrue(p301.startswith("Кто видит, что он должен"))

    def test_batch140_guard_rejects_dropping_printed_harawi_repetition(self):
        name = "batch140_pages299_300.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "У него три степени" in r["replace"])
        row["replace"] = row["replace"].replace(
            ", не оглядываясь на них»", "»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch141_preserves_harawi_and_two_readings(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p301, p302, p303 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (301, 302, 303))
        self.assertIn("не перечислять их и не упоминать о них", p301)
        self.assertIn("ради Лика Аллаха и в стремлении к Его довольству", p301)
        self.assertIn("Аль-Харави сказал:", p301)
        self.assertIn("а духовное состояние — притязанием", p301)
        self.assertIn("кто носит две одежды лжи", p302)
        self.assertIn("данной во временное пользование, а не прочной собственности", p302)
        self.assertIn("указать и на то, что ниже неё", p302)
        self.assertTrue(p303.startswith("Итак, человек"))

    def test_batch141_rejects_changing_the_dual_in_the_hadith(self):
        name = "batch141_pages301_302.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "две одежды лжи" in r["replace"])
        row["replace"] = row["replace"].replace("две одежды лжи", "одежду лжи")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch142_preserves_three_steps_and_both_printed_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p303, p304, p305 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (303, 304, 305))
        self.assertIn("порицает свою душу, когда убеждённости нет", p303)
        self.assertIn("очистившись от следа собственной души", p303)
        self.assertIn("выверить намерение и цель, соблюсти искренность", p303)
        self.assertTrue(p303.endswith("отделение от неё он назвал"))
        self.assertTrue(p304.startswith("чистотой."))
        self.assertTrue(p304.endswith("созерцая высшее искомое и самую возвышенную цель."))
        self.assertTrue(p305.startswith("**Раздел**"))

    def test_batch142_does_not_allow_shortening_al_harawi(self):
        name = "batch142_pages303_304.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Аль-Харави сказал:" in r["replace"])
        row["replace"] = row["replace"].replace(", очистившись от следа собственной души", "")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch143_preserves_quran_limits_and_condition(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p305, p306, p307 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (305, 306, 307))
        verses = p305.split("\n\n")[2]
        self.assertEqual(verses,
            "Всевышний сказал: «Знайте, что Аллах знает то, что в ваших душах; остерегайтесь же Его» "
            "(Коран, 2:235); «Аллах наблюдает за всякой вещью» (33:52); "
            "«Он с вами, где бы вы ни находились» (57:4).")
        self.assertIn("Если же ты не видишь Его, то Он видит тебя", p305)
        self.assertIn("видит его, слышит его слова и ведает его делами", p305)
        self.assertIn("лишиться своей доли от Господа", p306)
        self.assertTrue(p306.endswith("страх отдаляет тебя от грехов…»"))
        self.assertTrue(p307.startswith("«…а муракаба"))

    def test_batch143_rejects_replacing_madarij_wording_with_qushayri_variant(self):
        name = "batch143_pages305_306.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Зу-н-Нун" in r["replace"])
        row["replace"] = row["replace"].replace("то, что ниспослал Аллах", "то, чему Аллах отдал предпочтение")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch144_preserves_path_not_just_awareness_and_its_joins(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p306, p307, p308, p309 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (306, 307, 308, 309))
        self.assertTrue(p306.endswith("страх отдаляет тебя от грехов…»"))
        self.assertTrue(p307.startswith("«…а муракаба выводит тебя на путь истин»."))
        self.assertIn("Абу Усману ан-Найсабури", p307)
        self.assertNotIn("ан-Насрабази", p307)
        self.assertIn("падения в Его глазах", p308)
        self.assertIn("тем дальше от творений", p308)
        self.assertTrue(p308.endswith("радость, блаженство и наслаждение, которые человек находит в такой близости."))
        self.assertTrue(p309.startswith("Радость сердца об Аллахе"))
        self.assertEqual(report["replacements"], 2983)

    def test_batch144_rejects_merging_distinct_steps_in_harawi_excerpt(self):
        name = "batch144_pages307_308.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if r["replace"].startswith("Автор «Маназиль»"))
        row["replace"] = row["replace"].replace("с близостью, которая поддерживает, и ", "")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch145_keeps_actor_and_precise_quotation_limits(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p309, p310, p311 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (309, 310, 311))
        self.assertIn("«Вкус веры ощутил тот, кто доволен Аллахом как Господом, исламом как религией и Мухаммадом как Посланником»", p309)
        self.assertIn("Аллах избавил его от неверия", p309)
        self.assertIn("щедро воздаёт». Он имел в виду", p309)
        self.assertIn("сладость в сердце, силу, облегчение и отраду", p309)
        self.assertIn("взгляде Господа, обращённом к тебе", p310)
        self.assertIn("намерения, которое противоречит Его воле", p310)
        self.assertIn("любви, которая соперничает с любовью к Нему", p310)
        self.assertTrue(p310.endswith("которые некоторые люди называют"))
        self.assertTrue(p311.startswith("неопровержимыми доводами разума."))

    def test_batch145_rejects_reversing_who_observes_whom_in_harawi(self):
        name = "batch145_pages309_310.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Вторая степень" in r["replace"])
        row["replace"] = row["replace"].replace("взгляде Господа, обращённом к тебе", "твоём взгляде, обращённом к Господу")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch146_preserves_joins_and_does_not_import_note(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p311, p312, p313 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (311, 312, 313))
        self.assertIn("оставили большую часть того, о чём им напомнили", p311)
        self.assertTrue(p311.endswith("посредством духовных ощущений,"))
        self.assertTrue(p312.startswith("состояний духовного восторга"))
        self.assertIn("Беда разрослась и едва не… если бы не то", p312)
        self.assertIn("Его закон, справедливость и установленные Им пределы", p312)
        self.assertTrue(p312.endswith("Другие") and p313.startswith("сказали:"))

    def test_batch146_protected_span_requires_exact_verified_replacement(self):
        name = "batch146_pages311_312.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "ложных «откровений»" in r["find"])
        row["replace"] = row["replace"].replace("ложных прозрений", "ложных «откровений»")
        # Also alter the quote so it cannot coincidentally match the old extraction.
        row["replace"] = row["replace"].replace("ложных «откровений»", "ложных «пророчеств»")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch147_keeps_three_lists_and_attributes_the_explanation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p313, p314, p315 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (313, 314, 315))
        self.assertIn("ощущения, состояния духовного восторга и прозрения", p313)
        self.assertIn("мы предпочтём ощущения и прозрения", p313)
        self.assertIn("сразило наповал", p313)
        self.assertTrue(p313.endswith("Это возражение"))
        self.assertTrue(p314.startswith("невежд."))
        self.assertIn("против того, что Он ей уделил, и против Его деяний", p314)
        self.assertIn("По его мнению, без этого муракаба неполна", p314)
        self.assertIn("из твоего восприятия исчезло", p314)
        self.assertTrue(p315.startswith("Поминание отвлекает от чувственного восприятия."))

    def test_batch147_rejects_reversing_reported_positions(self):
        name = "batch147_pages313_314.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "«Вам — переданное," in r["replace"])
        row["replace"] = row["replace"].replace("«Вам — переданное, нам — разум»", "«Вам — разум, нам — переданное»")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch148_preserves_direction_and_the_two_kinds_of_contemplation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p315, p316 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (315, 316))
        self.assertIn("Истина взирает на него", p315)
        self.assertIn("навстречу знамени единобожия; наблюдать", p315)
        self.assertTrue(p315.endswith("один лишь Аллах"))
        self.assertTrue(p316.startswith("существует без начала"))
        self.assertIn("Вновь наступают лишь моменты его проявления", p316)
        self.assertIn("А эти люди подразумевают другое", p316)
        self.assertIn("даёт веру и познание", p316)

    def test_batch148_does_not_allow_a_variant_in_the_quoted_degree(self):
        name = "batch148_pages315_316.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Третья степень" in r["replace"])
        row["replace"] = row["replace"].replace("оберегать искренность", "искать избавления")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch149_preserves_authorial_distinctions_and_the_section_boundary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p316, p317, p318, p319 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (316, 317, 318, 319))
        self.assertIn("Первое созерцание совершеннее и полнее", p316)
        self.assertTrue(p317.startswith("Второе же созерцание"))
        self.assertIn("избранных из избранных", p317)
        self.assertIn("море без берега и в тёмную ночь без рассвета", p317)
        self.assertIn("и различение, и единство", p317)
        self.assertIn("оберегать искренность от ловушки самого наблюдения", p318)
        self.assertTrue(p318.endswith("чего Господь хочет от тебя."))
        self.assertTrue(p319.startswith("**Раздел**"))

    def test_batch149_quotation_is_not_a_wildcard(self):
        name = "batch149_pages317_318.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "ловушки" in r["replace"])
        row["replace"] = row["replace"].replace("оберегать искренность", "искать избавления")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch150_keeps_harawi_reading_and_continues_the_reported_view(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p319, p320, p321 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (319, 320, 321))
        self.assertIn("Коран, 22:30", p319)
        self.assertIn("Автор «Маназиль», да помилует его Аллах", p319)
        self.assertIn("дерзких посягательств", p319)
        self.assertIn("не оглядываясь ни на кого", p320)
        self.assertIn("как они считают, занят своей целью", p320)
        self.assertTrue(p321.startswith("По их мнению"))

    def test_batch150_rejects_reversing_who_is_looking(self):
        name = "batch150_pages319_320.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "не оглядываясь" in r["replace"])
        row["replace"] = row["replace"].replace("не оглядываясь ни на кого", "чтобы никто на него не смотрел")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch151_keeps_both_directions_of_the_dispute_and_the_recipient_of_thanks(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p321, p322, p323 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (321, 322, 323))
        self.assertIn("тяжбой с собственной душой", p321)
        self.assertIn("тяжбу за собственную душу", p321)
        self.assertIn("в предании из исраилиятов", p321)
        self.assertIn("благодарность Благодетелю", p322)
        self.assertNotIn("обладатель этих созданий", p322)
        self.assertIn("сверх того", p322)
        self.assertTrue(p323.startswith("Именно эти два блага"))

    def test_batch151_rejects_extending_the_quran_excerpt(self):
        name = "batch151_pages321_322.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "38:25" in r["replace"])
        row["replace"] = row["replace"].replace("«Воистину, у Нас", "«Мы простили ему это. Воистину, у Нас")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch152_preserves_attribution_and_printed_joins(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p323, p324, p325 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (323, 324, 325))
        self.assertIn("которым поклонялись многобожники", p323)
        self.assertIn("О Своих пророках и посланниках", p323)
        self.assertNotIn("По объяснению этой группы", p323)
        self.assertTrue(p323.endswith("относится"))
        self.assertTrue(p324.startswith("к пророкам"))
        self.assertIn("по мнению большинства толкователей. Все они", p324)
        self.assertIn("Те, которые говорят", p324)
        self.assertIn("Ты не сотворил всё это напрасно…", p324)
        self.assertTrue(p325.startswith("«…Пречист Ты!"))

    def test_batch152_rejects_extending_the_printed_quran_excerpt(self):
        name = "batch152_pages323_324.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "9:72" in r["replace"])
        row["replace"] = row["replace"].replace(
            "довольство Аллаха выше»", "довольство Аллаха выше. Это и есть великий успех»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch153_printed_promise_and_speakers(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p324, p325, p326, p327 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (324, 325, 326, 327))
        self.assertIn("Ты не сотворил всё это напрасно…", p324)
        self.assertTrue(p325.startswith("«…Пречист Ты!"))
        self.assertIn("о чём они просили Его, — это Рай.", p325)
        self.assertNotIn("включает Рай", p325)
        self.assertIn("Своём близком друге Ибрахиме", p325)
        self.assertIn("кто попросит её для него, удостоится его заступничества", p325)
        self.assertIn("Мы с Муазом молимся о том же", p326)
        self.assertNotIn("длинные мольбы", p326)
        self.assertIn("помимо тех, кто записывает дела людей", p326)
        self.assertIn("ищут защиты от Огня и боятся его", p326)
        self.assertFalse(p327.startswith("В достоверном хадисе"))

    def test_batch153_does_not_replace_authors_hadith_ending(self):
        name = "batch153_pages325_326.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Беру вас в свидетели" in r["replace"])
        row["replace"] = row["replace"].replace(
            "они искали защиты”»", "они искали защиты”. Сидевший с ними также прощён»"
        )
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch163_preserves_source_reading_and_hadith_page_join(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p345, p346, p347 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (345, 346, 347))
        self.assertIn("не приобщает к своему Господу в поклонении", p345)
        self.assertIn("В «Сахихе» от Анаса ибн Малика", p345)
        self.assertIn("их призыв охватывает их со всех сторон", p345)
        self.assertNotIn("их общая мольба", p345)
        self.assertTrue(p346.startswith("То есть при этих трёх вещах"))
        self.assertIn("Они делали это, чтобы о них говорили", p346)
        self.assertIn("тому другому оно и принадлежит", p346)
        self.assertTrue(p347.startswith("В другом предании говорится"))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch164_preserves_author_quote_boundary_and_page_join(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p347, p348, p349 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (347, 348, 349))
        self.assertIn("возьми свою награду", p347)
        self.assertIn("но смотрит на ваши сердца».", p347)
        self.assertIn("но до Него дойдёт ваша богобоязненность»", p347)
        self.assertIn("Искренность не становится полной без правдивости", p348)
        self.assertTrue(p348.endswith("Когда же он перестаёт видеть собственную искренность,"))
        self.assertTrue(p349.startswith("он становится искренним и очищенным."))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch165_preserves_active_passive_and_printed_attributions(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p349, p350, p351 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (349, 350, 351))
        self.assertTrue(p349.startswith("он становится искренним и очищенным."))
        self.assertIn("Аль-Джунайд, да будет доволен им Аллах", p349)
        self.assertIn("Макхуль сказал:", p350)
        self.assertIn("прекращаются многочисленные наущения и показуха", p350)
        self.assertTrue(p351.startswith("То есть в поступке"))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch166_keeps_contrast_of_wills_and_authorial_quote_bounds(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p351, p352 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (351, 352))
        self.assertIn("воля Аллаха, а не его собственная воля", p351)
        self.assertIn("если не пожелает Аллах»", p351)
        self.assertTrue(p351.endswith("От того, что таково,"))
        self.assertTrue(p352.startswith("не исходит добро"))
        self.assertIn("Но Аллах очищает, кого пожелает»", p352)
        self.assertIn("но не собственный раб господина", p352)
        self.assertEqual(len(report["batches"]), 303)

    def test_batch167_keeps_hadith_subjects_and_printed_ascetic_count(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p353, p354, p355 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (353, 354, 355))
        self.assertIn("шайтан украдкой отнимает из молитвы раба", p353)
        self.assertIn("непременно нужно уходить после неё только направо", p353)
        self.assertIn("ни на миг не доволен собой", p353)
        self.assertIn("четыреста ракаатов", p354)
        self.assertIn("оттого, что они возвращаются к своему Господу»", p354)
        self.assertTrue(p354.endswith("который постится, молится"))
        self.assertTrue(p355.startswith("и даёт милостыню"))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch168_restores_distinct_decree_and_command_and_quote_bounds(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p355, p356, p357 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (355, 356, 357))
        self.assertIn("невысоким мнением о себе", p355)
        self.assertTrue(p355.endswith("движешься, когда оно движется,"))
        self.assertTrue(p356.startswith("останавливаешься на его стоянках"))
        self.assertIn("религиозное веление", p356)
        self.assertIn("решение Аллаха о том, чему быть", p356)
        self.assertIn("если не пожелает Аллах, Господь миров»", p356)
        self.assertIn("если не пожелает Аллах».", p356)
        self.assertTrue(p357.startswith("Занимайся служением Ему"))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch169_keeps_both_conditions_and_the_printed_harawi_reading(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p357, p358, p359 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (357, 358, 359))
        self.assertIn("не раздваивается стремление", p357)
        self.assertIn("нет искренности и следования", p357)
        self.assertIn("не приложил усилий и не сделал своё стремление единым", p357)
        self.assertIn("чтобы его не омрачала привычка", p358)
        self.assertTrue(p358.endswith("там, где нужно действовать,"))
        self.assertTrue(p359.startswith("разъединяет там, где нужно соединять"))
        self.assertEqual(len(report["batches"]), 303)

    def test_batch170_keeps_opposites_and_the_printed_version_of_the_anecdote(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p359, p360 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (359, 360))
        self.assertIn("держится у земли там, где нужно лететь", p359)
        self.assertIn("останавливается там, где надо продвигаться", p359)
        self.assertIn("но на деле это требование привычки", p359)
        self.assertTrue(p360.startswith("Признак этого таков"))
        self.assertIn("принести ей воды на глоток", p360)
        self.assertNotIn("любила привычное путешествие", p360)
        self.assertEqual(len(report["batches"]), 303)

    def test_batch171_preserves_al_junayd_and_distinguishes_the_authors_response(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p361, p362 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (361, 362))
        self.assertIn("аль-Джунайд ибн Мухаммад, да помилует его Аллах", p361)
        self.assertIn("Тот, кто крадёт и прелюбодействует, в лучшем положении", p361)
        self.assertTrue(p361.endswith("если только мне не воспрепятствуют»."))
        self.assertIn("кто не знает Коран наизусть и не записывает хадисы", p362)
        self.assertEqual(p362.count("Посланника"), 2)
        self.assertIn("Отсюда их вывод:", p362)
        self.assertTrue(p362.endswith("как вытаскивают волос из теста!"))

    def test_batch172_distinguishes_knowledge_from_its_call_to_differentiation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p361, p363, p364, p365 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (361, 363, 364, 365))
        self.assertIn("двум телам для этих двух духов", p363)
        self.assertIn("он поклоняется, руководствуясь знанием", p363)
        self.assertIn("не откликается на его призыв к различению", p363)
        self.assertIn("на чужбину, в одиночестве", p364)
        for excerpt in ("не подчинялось установленной форме", "не обращалось к личной доле"):
            self.assertIn(excerpt, p361)
            self.assertIn(f"«{excerpt}»", p364)
        self.assertTrue(p364.endswith("которое несёт принуждение,"))
        self.assertTrue(p365.startswith("предохранение его"))

    def test_batch173_retains_the_two_short_hadith_quotes_and_the_page_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p364, p365, p366, p367 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (364, 365, 366, 367))
        self.assertTrue(p364.endswith("которое несёт принуждение,"))
        self.assertTrue(p365.startswith("предохранение его от болезни ослабления рвения"))
        self.assertIn("«И мне дарована отрада глаз в молитве»", p365)
        self.assertIn("«Биляль, дай нам отдохнуть молитвой!»", p365)
        self.assertIn("огонь стремления угас", p366)
        self.assertIn("к обращению к Аллаху всем сердцем", p366)
        self.assertTrue(p367.startswith("Или же смысл таков"))

    def test_batch174_keeps_reward_distinct_from_the_end_and_verse_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p367, p368 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (367, 368))
        self.assertIn("кто любит тебя ради чего-то, тот отвернётся", p367)
        self.assertIn("их намерение и искренность исправляют изъян их слов", p367)
        self.assertIn("вечно в награду за то, что делали", p368)
        self.assertIn("и пусть держатся его те, кто покаялся вместе с тобой", p368)
        self.assertIn("«Скажи: “Я всего лишь человек", p368)
        self.assertIn("просите у Него прощения”» (сура «Фуссылат», 41:6)", p368)
        self.assertIn("«Не приобщать к Аллаху никого и ничего»", p368)
        self.assertTrue(p368.endswith("верность чистому единобожию."))

    def test_batch217_preserves_the_three_kinds_and_junayd_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p453, p454 = (pages[f"madarij-v2-p{n}-draft"] for n in (453, 454))
        self.assertIn("с помощью Аллаха**, **ради Аллаха** и **с Аллахом", p453)
        self.assertIn("верховые животные", p453)
        self.assertIn("их шатры", p453)
        self.assertTrue(p453.endswith("очень…"))
        self.assertTrue(p454.startswith("…трудно. А терпеть с Аллахом ещё труднее»."))
        self.assertIn("глотая горечь беды", p454)
        self.assertNotIn("разные стороны одной стоянки", p454)

    def test_batch217_rejects_an_expanded_quran_excerpt(self):
        path = MANIFEST_DIR / "batch217_pages453_454.json"
        manifest = json.loads(path.read_text())
        change = next(x for x in manifest["replacements"] if "(16:127)" in x["replace"])
        change["replace"] = change["replace"].replace(
            "с помощью Аллаха» (16:127)", "с помощью Аллаха, и не печалься о них» (16:127)", 1
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch216_preserves_yusuf_attribution_and_comparison(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p451, p452 = (pages[f"madarij-v2-p{n}-draft"] for n in (451, 452))
        self.assertIn("терпеть и надеяться на воздаяние", p451)
        self.assertIn("«Удерживай себя рядом с теми", p451)
        self.assertIn("братья бросили его в колодец, продали", p451)
        self.assertTrue(p451.endswith("не по его…"))
        self.assertTrue(p452.startswith("…воле: от него это не зависело"))
        self.assertIn("предпочтя то, что у Аллаха", p452)
        self.assertIn("лучше терпения при воздержании от запретного", p452)
        self.assertIn("примерно двадцатью доводами", p452)

    def test_batch216_rejects_reversing_ibn_taymiyyas_comparison(self):
        path = MANIFEST_DIR / "batch216_pages451_452.json"
        manifest = json.loads(path.read_text())
        change = next(x for x in manifest["replacements"] if "лучше терпения при воздержании" in x["replace"])
        change["replace"] = change["replace"].replace("при воздержании от", "при совершении", 1)
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch215_restores_commands_and_preserves_quote_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p449, p450 = (pages[f"madarij-v2-p{n}-draft"] for n in (449, 450))
        self.assertIn("обретают предводительство в религии", p449)
        self.assertIn("терпение — сияние", p449)
        self.assertEqual((p449 + p450).count("Кто старается терпеть"), 1)
        self.assertIn("темнокожая женщина", p450)
        self.assertIn("Попроси же Аллаха", p450)
        self.assertIn("велел терпеть и при бедствии", p450)
        self.assertNotIn("особенно трудно принять", p450)

    def test_batch215_rejects_an_unsupported_addition_to_the_request(self):
        path = MANIFEST_DIR / "batch215_pages449_450.json"
        manifest = json.loads(path.read_text())
        change = next(x for x in manifest["replacements"] if "Попроси же Аллаха" in x["replace"])
        change["replace"] = change["replace"].replace(
            "Попроси же Аллаха", "Попроси же Аллаха исцелить меня и", 1
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch214_preserves_the_page_join_and_hadith_attribution(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p447, p448, p449 = (pages[f"madarij-v2-p{n}-draft"] for n in (447, 448, 449))
        self.assertIn("«Лишь терпеливым воздадут", p447)
        self.assertIn("Таковы и слова Пророка", p447)
        self.assertTrue(p447.endswith("праведные дела, воздаяние за них и уделы даруются только…"))
        self.assertTrue(p448.startswith("…терпеливым."))
        self.assertNotIn("Я слышал", p448)
        self.assertTrue(p449.startswith("Я слышал, как шейхуль-ислам"))

    def test_batch214_rejects_losing_the_restriction_in_39_10(self):
        path = MANIFEST_DIR / "batch214_pages447_448.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][0]
        self.assertIn("Лишь терпеливым", change["replace"])
        change["replace"] = change["replace"].replace("Лишь терпеливым", "Терпеливым", 1)
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch213_preserves_attributions_and_excerpt_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p445, p446 = (pages[f"madarij-v2-p{n}-draft"] for n in (445, 446))
        self.assertIn("Имам Ахмад сказал", p445)
        self.assertIn("В Коране терпение упоминается шестнадцатью способами.", p445)
        self.assertNotIn("по его подсчёту", p445)
        self.assertIn("«Не слабейте» (3:139)", p445)
        self.assertTrue(p446.startswith("Ведь слабость происходит от отсутствия терпения."))
        self.assertIn("лучше для терпеливых» (16:126)", p446)
        self.assertIn("для вас лучше» (4:25)", p446)
        self.assertIn("«И Он непременно воздаст", p446)
        self.assertNotIn("«Мы непременно", p446)

    def test_batch213_rejects_replacing_printed_reading_with_first_person(self):
        path = MANIFEST_DIR / "batch213_pages445_446.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][-1]
        change["replace"] = change["replace"].replace(
            "И Он непременно воздаст", "И Мы непременно воздадим", 1
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch212_preserves_perception_and_two_kinds_of_submission(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p443, p444 = (pages[f"madarij-v2-p{n}-draft"] for n in (443, 444))
        self.assertIn("не в смысле слияния", p443)
        self.assertIn("пока из его созерцания не исчезнут", p443)
        self.assertIn("первая — начало, вторая — середина, третья — завершение", p443)
        self.assertIn("Второй вид относится к знанию и познанию, первый — к состоянию.", p444)
        self.assertIn("Истинный Сам вверяет тебя Себе", p444)
        self.assertIn("раб избавляется от притязания на собственную покорность", p444)

    def test_batch212_rejects_reversing_who_entrusts_the_servant(self):
        path = MANIFEST_DIR / "batch212_pages443_444.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][2]
        change["replace"] = change["replace"].replace(
            "Сам Истинный вверяет тебя Себе", "ты сам вверяешь себя Истинному", 1
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch211_distinguishes_state_from_judgment_and_intention(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p441, p442 = (pages[f"madarij-v2-p{n}-draft"] for n in (441, 442))
        self.assertIn("кого исправляет только здоровье", p441)
        self.assertIn("сделать состояние судьёй над знанием", p441)
        self.assertIn("как будто видит и созерцает", p442)
        self.assertIn("Если же состояние противоречит знанию", p442)
        self.assertIn("Если раскрытие достоверно и действительно соответствует истине", p442)
        self.assertIn("не для того, чтобы человек оставил намерение", p442)

    def test_batch211_rejects_reversing_the_second_degree(self):
        path = MANIFEST_DIR / "batch211_pages441_442.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][3]
        change["replace"] = change["replace"].replace("вверить знание состоянию", "вверить состояние знанию", 1)
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch210_keeps_six_elements_and_the_preferred_reading(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p439, p440 = (pages[f"madarij-v2-p{n}-draft"] for n in (439, 440))
        self.assertIn("Его деяние не зависит от этих средств", p439)
        self.assertIn("Итак, здесь шесть вещей", p439)
        self.assertIn("Таково представление, которое возникает первым", p439)
        self.assertIn("Второй смысл, если пожелает Аллах, ближе", p440)
        self.assertIn("единобожие в делах, намерениях и стремлениях", p440)
        self.assertIn("по величине, свойствам и видам", p440)

    def test_batch210_rejects_reversing_the_al_harawi_excerpt(self):
        path = MANIFEST_DIR / "batch210_pages439_440.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][-1]
        change["replace"] = change["replace"].replace("согласие с тем", "несогласие с тем", 1)
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch209_restores_authorial_distinctions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p437, p438 = (pages[f"madarij-v2-p{n}-draft"] for n in (437, 438))
        self.assertIn("сначала приписывает дело себе", p437)
        self.assertIn("примешиваются неприязнь и внутреннее стеснение", p437)
        self.assertIn("смене держав и распределении уделов", p437)
        self.assertIn("о Его деяниях, о Последнем дне", p438)
        self.assertIn("раб хочет от Господа", p438)
        self.assertIn("самая суть сиддикийи", p438)
        self.assertNotIn("два возможных объяснения", p438)

    def test_batch209_rejects_reversing_authorial_quote(self):
        path = MANIFEST_DIR / "batch209_pages437_438.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][0]
        self.assertIn("одна из высших степеней", change["replace"])
        change["replace"] = change["replace"].replace("одна из высших степеней", "одна из низших степеней")
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch208_distinguishes_submission_from_passivity(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p435, p436 = (pages[f"madarij-v2-p{n}-draft"] for n in (435, 436))
        self.assertIn("не приносит ему пользы на пути", p435)
        self.assertIn("покорность Его установлению в религии", p436)
        self.assertIn("избрать его судьёй, не испытывать внутреннего стеснения и покориться", p436)
        self.assertIn("и он не в силах это сделать", p436)
        self.assertIn("нельзя покоряться тому, что ему велено отвратить", p436)
        self.assertIn("которые Аллах любит больше", p436)

    def test_batch207_preserves_attributions_and_continuation_of_patience(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p433, p434, p435 = (pages[f"madarij-v2-p{n}-draft"] for n in (433, 434, 435))
        self.assertIn("не упустит долю, которую Аллах ему отвёл", p433)
        self.assertIn("в сообщении от Абдуллаха ибн Масуда, переданном от Пророка ﷺ", p433)
        self.assertTrue(p433.endswith("завеса, преграждающая взору путь."))
        self.assertTrue(p434.startswith("Если же он не достигнет и этой стоянки"))
        self.assertIn("с довольством и убеждённостью", p434)
        self.assertIn("испытаний на пути к искомому", p434)
        self.assertTrue(p434.endswith("забыть цель, к которой ведут эти средства."))
        self.assertTrue(p435.startswith("Что касается освобождения"))

    def test_batch207_rejects_replacing_consent_with_external_witness(self):
        path = MANIFEST_DIR / "batch207_pages433_434.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][2]
        change["replace"] = change["replace"].replace(
            "с довольством и убеждённостью", "с терпением и убеждённостью"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch206_keeps_two_page_join_and_limits_second_degree(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p431, p432 = (pages[f"madarij-v2-p{n}-draft"] for n in (431, 432))
        self.assertIn("Если бы вверение было сердцем", p431)
        self.assertIn("Доверие относится к упованию так же, как ихсан к вере", p431)
        self.assertTrue(p431.endswith("доверяющий Аллаху убеждён в следующем:"))
        self.assertTrue(p432.startswith("когда Аллах выносит решение"))
        self.assertIn("удела, повиновения, духовного состояния, знания", p432)
        self.assertIn("убеждённость, подобную видению", p432)
        self.assertTrue(p432.endswith("то мягкость терпения»."))

    def test_batch206_rejects_replacing_ayn_with_printed_manazil_variant(self):
        path = MANIFEST_DIR / "batch206_pages431_432.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][9]
        change["replace"] = change["replace"].replace(
            "убеждённость, подобную видению", "богатство убеждённости"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch205_distinguishes_state_and_preserves_circle_variants(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p429, p430 = (pages[f"madarij-v2-p{n}-draft"] for n in (429, 430))
        self.assertIn("помимо описанного созерцания", p429)
        self.assertTrue(p429.endswith("а второе — их состояние."))
        self.assertIn("точка круга вверения и сердцевина сердца покорности", p430)
        self.assertIn("Назвав доверие «точкой круга упования»", p430)
        self.assertIn("«Если испугаешься за него, брось его в реку, не бойся и не печалься» (28:7)", p430)
        self.assertNotIn("Мы вернём", p430)
        self.assertTrue(p430.endswith("на одинаковом расстоянии от центра;"))

    def test_batch205_rejects_normalizing_authorial_circle_variant(self):
        path = MANIFEST_DIR / "batch205_pages429_430.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][7]
        change["replace"] = change["replace"].replace(
            "«точкой круга упования»", "«точкой круга вверения»"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch204_preserves_two_readings_across_page_break(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p427, p428 = (pages[f"madarij-v2-p{n}-draft"] for n in (427, 428))
        self.assertIn("не принуждает его делать то, что вызывает Его гнев", p427)
        self.assertIn("человек гибнет от Аллаха, а не вследствие своих грехов, то это неверно", p427)
        self.assertTrue(p427.endswith("широта Его прощения и милосердия,"))
        self.assertTrue(p428.startswith("а также осознание человеком своей крайней нужды"))
        self.assertIn("уберегают его от гибели из-за грехов", p428)
        self.assertNotIn("прежних грехов", p428)
        self.assertIn("И его самого, и эти средства поддерживает один Аллах", p428)
        self.assertIn("отнесение действий к творениям", p428)
        self.assertIn("Кто дал им бытие", p428)

    def test_batch204_rejects_gloss_inside_al_harawi_quote(self):
        path = MANIFEST_DIR / "batch204_pages427_428.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][3]
        change["replace"] = change["replace"].replace(
            "ни греха, который губит", "ни греха, который неизбежно губит"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch203_keeps_the_two_answers_and_restores_the_human_analogy(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p425, p426 = (pages[f"madarij-v2-p{n}-draft"] for n in (425, 426))
        self.assertIn("благо или его противоположность", p425)
        self.assertIn("что лучше для него в земной и будущей жизни", p425)
        self.assertIn("\n\nЭто подобно тому, как человек поручает своё дело другому", p425)
        self.assertIn("того, что угодно Тому, Кого он любит", p425)
        self.assertIn("в утверждении религии и призыве к Аллаху", p426)
        self.assertIn("не отчаивается в Его помощи и не полагается на своё намерение»", p426)
        self.assertIn("«Но Аллаху было ненавистно их выступление, и Он удержал их. И было сказано:", p426)
        self.assertTrue(p426.endswith("и за то, что не дарует её другим."))

    def test_batch203_rejects_replacing_passive_in_quran_excerpt(self):
        path = MANIFEST_DIR / "batch203_pages425_426.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][7]
        change["replace"] = change["replace"].replace(
            "И было сказано: “Оставайтесь", "И они сказали: “Оставайтесь"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch202_keeps_the_sources_separate_and_restores_the_three_stages(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p423, p424 = (pages[f"madarij-v2-p{n}-draft"] for n in (423, 424))
        self.assertIn("и назвал его Уповающим", p423)
        self.assertIn("Абдуллах ибн Амр сказал: «Я прочитал в Торе", p423)
        self.assertIn("благодаря ему они одержали верх над своими народами", p423)
        self.assertIn("«И я вверяю своё дело Аллаху» (40:44)", p423)
        self.assertTrue(p423.endswith("Избери же Его своим Поверенным» (73:9)."))
        self.assertNotIn("(73:9)", p424)
        self.assertIn("Он сказал: «Если бы Аллах не дозволил", p424)
        self.assertEqual(p424.count("одна из дверей"), 4)
        self.assertIn("Под причиной он имеет в виду", p424)
        self.assertIn("до применения средства, и во время его применения, и после", p424)
        self.assertNotIn("ат-Тилимсани", p424)

    def test_batch202_rejects_extending_compact_prophetic_description(self):
        path = MANIFEST_DIR / "batch202_pages423_424.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][0]
        change["replace"] = change["replace"].replace(
            "не кричит на рынках”", "не кричит на рынках и прощает тех, кто причиняет ему зло”"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch201_keeps_negation_and_distinguishes_author_from_al_harawi(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p421, p422 = (pages[f"madarij-v2-p{n}-draft"] for n in (421, 422))
        self.assertIn("Но в уповании его нет, значит, нет его и во вверении.", p421)
        self.assertIn("не догнать даже пыли и с кем нам не бежать на одном поприще", p421)
        self.assertIn("У кого есть знание, пусть укажет на него.", p421)
        self.assertIn("«Тебе одному мы поклоняемся и Тебя одного просим о помощи»", p422)
        self.assertIn("Автор «Маназиль» сказал:", p422)
        self.assertIn("вверение — и до её возникновения, и после.", p422)
        self.assertIn("вверить царскую власть царю своего времени", p422)
        self.assertIn("если бы кто-нибудь сказал, что упование выше вверения", p422)

    def test_batch201_rejects_reversing_quoted_cause_order(self):
        path = MANIFEST_DIR / "batch201_pages421_422.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][5]
        change["replace"] = change["replace"].replace(
            "после того, как возникает причина", "до того, как возникает причина"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch200_distinguishes_reliance_from_entrustment_and_keeps_source_order(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p419, p420 = (pages[f"madarij-v2-p{n}-draft"] for n in (419, 420))
        order = ["То, что принадлежит Ему одному?", "Или то, что принадлежит тебе одному?", "Или то, что принадлежит вам обоим?"]
        positions = [p419.index(option) for option in order]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("Второе и третье невозможно", p419)
        self.assertNotIn("кажется бессмысленной", p419)
        self.assertTrue(p419.endswith("одна из самых сильных причин его"))
        self.assertTrue(p420.startswith("упования и одно из самых сильных побуждений к нему."))
        self.assertIn("три изъяна упования", p420)
        self.assertIn("имеется в виду лишь вверение своего дела Аллаху", p420)
        self.assertIn("«О Аллах, я предал себя Тебе и вверил Тебе моё дело»", p420)
        self.assertIn("«И я вверяю своё дело Аллаху.", p420)
        self.assertTrue(p420.endswith("«И Аллах уберёг его от зла их козней» (40:45)."))
        self.assertNotIn("постигло род", p420)

    def test_batch200_blocks_extending_printed_quran_excerpt(self):
        path = MANIFEST_DIR / "batch200_pages419_420.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][-1]
        change["replace"] = change["replace"].replace(
            "от зла их козней»", "от зла их козней, а род фараона постигло тяжкое наказание»"
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch199_restores_the_role_of_means_and_the_limits_of_authorial_excerpts(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p416, p417, p418 = (pages[f"madarij-v2-p{n}-draft"] for n in (416, 417, 418))
        self.assertTrue(p416.endswith("не пренебрегал ни одним из средств."))
        self.assertIn("проводника-многобожника", p417)
        self.assertIn("через самого Посланника Аллах наставил миры на прямой путь", p417)
        self.assertIn("уловили издалека аромат их упования", p417)
        self.assertTrue(p417.endswith("наполняли сердца верным руководством"))
        self.assertTrue(p418.startswith("и верой,"))
        self.assertNotIn("ради более полезного поклонения", p418)
        self.assertIn("обязанностей, которым они мешали", p418)
        self.assertNotIn("равноправного", p418)
        self.assertTrue(p418.endswith("один лишь Истинный владеет всеми вещами»."))

    def test_batch199_rejects_reintroducing_qualification_to_the_harawi_excerpt(self):
        path = MANIFEST_DIR / "batch199_pages417_418.json"
        manifest = json.loads(path.read_text())
        change = manifest["replacements"][-1]
        self.assertIn("которую с Ним никто не разделяет", change["replace"])
        change["replace"] = change["replace"].replace(
            "которую с Ним никто не разделяет",
            "которую с Ним не разделяет ни один равноправный соучастник",
        )
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            (dest / path.name).write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=dest)

    def test_batch198_preserves_the_means_and_the_two_distinct_groups(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p415 = pages["madarij-v2-p415-draft"]
        p416 = pages["madarij-v2-p416-draft"]
        self.assertIn("его упование становится подлинным", p415)
        self.assertIn("Их оберегала их искренность", p415)
        self.assertIn("его очищение будет недействительным", p415)
        self.assertTrue(p415.endswith("Разве движение его ног,"))
        self.assertTrue(p416.startswith("то, что он переставляет их в пути"))
        self.assertIn("опирается на Аллаха, а не на себя", p416)
        self.assertIn("ему есть оправдание", p416)
        self.assertIn("духовным путём и ступенью", p416)
        self.assertIn("противоречат Шариату и разуму", p416)

    def test_batch197_preserves_hadith_attribution_exceptions_and_explanation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p413 = pages["madarij-v2-p413-draft"]
        p414 = pages["madarij-v2-p414-draft"]
        self.assertIn("От него же в обоих «Сахихах»", p413)
        self.assertIn("сказал с минбара", p413)
        self.assertNotIn("за положенным правом", p413)
        self.assertIn("от Ибн Масуда, да будет доволен им Аллах, переданы слова Пророка ﷺ", p413)
        self.assertEqual(p414.count("или, как он сказал"), 2)
        self.assertIn("“Такого-то действительно постигла нужда”", p414)
        self.assertIn("хотя не обрёл его, потому что доверяет известному ему средству", p414)
        self.assertNotIn("гарантированном запасе", p414)

    def test_batch196_preserves_cross_page_quote_and_printed_oath_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p411 = pages["madarij-v2-p411-draft"]
        p412 = pages["madarij-v2-p412-draft"]
        self.assertIn("дозволена при крайней необходимости", p411)
        self.assertIn("прямо сказал, что это не обязательно", p411)
        self.assertTrue(p411.endswith("Поэтому просьба"))
        self.assertTrue(p412.startswith("сотворённого к сотворённому — это просьба нуждающегося к нуждающемуся»."))
        self.assertEqual(p412.count("Разве вы не присягнёте Посланнику Аллаха"), 2)
        self.assertIn("И ничего не просите у людей", p412)
        self.assertNotIn("и повиновались", p412)
        self.assertIn("действительно видел некоторых из тех людей", p412)
        self.assertIn("пока не встретит Аллаха", p412)

    def test_batch195_preserves_harawi_cross_page_reason_and_author_reply(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p409 = pages["madarij-v2-p409-draft"]
        p410 = pages["madarij-v2-p410-draft"]
        self.assertIn("принести пользу людям и оставить притязания»", p409)
        self.assertIn("Молодость, досуг и достаток", p409)
        self.assertTrue(p409.endswith("человек избавляется от"))
        self.assertTrue(p410.startswith("того, что люди обращают на него внимание."))
        self.assertIn("на нём держатся небеса и земля, и ради него существуют Рай и Огонь", p410)
        self.assertIn("а те три имеют значение как средства", p410)
        self.assertIn("и без оглядки на средства", p410)
        self.assertTrue(p410.endswith("человек ни у кого ничего не просит."))

    def test_batch194_preserves_objection_answer_and_the_verse_condition(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p407 = pages["madarij-v2-p407-draft"]
        p408 = pages["madarij-v2-p408-draft"]
        self.assertIn("Самого Себя назначил воздаянием, и уповающему достаточно Его", p407)
        self.assertIn("изгладит его дурные дела» (65:5)", p407)
        self.assertIn("Кто уповает на Аллаха, тому Его достаточно» (65:3)", p407)
        self.assertIn("вверить Ему дело, опереться на Него и довериться Ему", p407)
        self.assertIn("Если возразят: «Если всё дело принадлежит Аллаху", p407)
        self.assertTrue(p407.endswith("а не к избранным»."))
        self.assertTrue(p408.startswith("Ответ таков:"))
        self.assertIn("отстраняет себя от самой сути поклонения", p408)
        self.assertIn("На Аллаха уповайте, если вы верующие»", p408)
        self.assertIn("Верующие лишь те", p408)
        self.assertIn("в четырёх местах Своей Книги", p408)
        self.assertNotIn("дополнительным украшениям", p408)

    def test_batch193_preserves_exception_and_the_scope_of_the_verse(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p405 = pages["madarij-v2-p405-draft"]
        p406 = pages["madarij-v2-p406-draft"]
        self.assertIn("и почесть от Господа", p405)
        self.assertIn("самый слабый из путей для избранных», то это нельзя утверждать без оговорок", p405)
        self.assertIn("Так уповай на Аллаха: поистине, ты на ясной истине", p405)
        self.assertIn("когда Он уже указал нам наши пути?»", p406)
        self.assertIn("это упование посланников и пророков", p406)
        self.assertIn("они приобретают и совершают поступки", p406)

    def test_batch192_separates_entrusting_another_from_acting_on_their_behalf(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p403 = pages["madarij-v2-p403-draft"]
        p404 = pages["madarij-v2-p404-draft"]
        self.assertIn("поручить другому действовать за себя и вверить ему дело", p403)
        self.assertIn("действовать вместо того, кто поручил тебе дело", p403)
        self.assertIn("Катада сказал: «Мы поручили это восемнадцати пророкам,", p403)
        self.assertTrue(p404.startswith("которых Мы упомянули», то есть перед этим аятом."))
        self.assertIn("если жители земли не уверуют в это", p404)
        self.assertIn("Он Сам заступает место Своего раба", p404)
        self.assertIn("если имеется в виду, что человеку велено хранить то, что ему поручено", p404)

    def test_batch191_preserves_reliance_knowledge_and_the_printed_names(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p401 = pages["madarij-v2-p401-draft"]
        p402 = pages["madarij-v2-p402-draft"]
        self.assertTrue(p401.startswith("«Это его решимость быть довольным"))
        self.assertIn("состояние упования — нечто большее, чем знание о нём", p401)
        self.assertTrue(p401.endswith("Многопрощающий и Принимающий покаяние,"))
        self.assertTrue(p402.startswith("Отпускающий грехи и Милостивый."))
        self.assertIn("Дарующий почёт, Унижающий, Понижающий, Возвышающий и Удерживающий", p402)
        self.assertIn("за половину дирхама", p402)

    def test_batch190_preserves_reliance_while_taking_means(self):
        data, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p399 = pages["madarij-v2-p399-draft"]
        p400 = pages["madarij-v2-p400-draft"]
        self.assertIn("не полагается на причины, не доверяется им и не ищет в них опоры, хотя человек ими пользуется", p399)
        self.assertIn("снять с себя требование шариата", p399)
        self.assertNotIn("самостоятельным господином сердца", p399)
        self.assertIn("тревога, горе и страх", p400)
        self.assertIn("будь то приятное ему или неприятное", p400)
        self.assertIn("если бы воды Замзама ушли глубоко под землю", p400)

    def test_batch189_does_not_expand_or_reorder_the_istikhara_witness(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p397 = pages["madarij-v2-p397-draft"]
        p398 = pages["madarij-v2-p398-draft"]
        self.assertIn("сам желая и выбирая это, а не по принуждению и не по необходимости", p397)
        self.assertIn("Или сказал что-то близкое по смыслу.", p398)
        self.assertIn("прошу Тебя о Твоей щедрости»", p398)
        self.assertIn("Ты знаешь, а я не знаю; Ты можешь, а я не могу", p398)
        self.assertIn("польза сейчас и впоследствии", p398)
        self.assertNotIn("великой щедрости", p398)
        self.assertEqual(len(report["batches"]), 303)

    def test_batch188_checks_the_cross_page_images_and_sixth_degree_distinction(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p395 = pages["madarij-v2-p395-draft"]
        p396 = pages["madarij-v2-p396-draft"]
        self.assertIn("сердце отстраняется от причин, а тело прибегает к ним", p395)
        self.assertIn("Господь впустил его туда", p395)
        self.assertEqual(p395.count("во много раз больше"), 2)
        self.assertTrue(p396.startswith("то потеря дирхема его не огорчит."))
        self.assertIn("к тому, что Он делает с тобой, а не к тому, что Он велел тебе делать", p396)
        self.assertEqual(len(report["batches"]), 303)

    def test_batch187_preserves_reported_speech_and_the_role_of_causes(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p393 = pages["madarij-v2-p393-draft"]
        p394 = pages["madarij-v2-p394-draft"]
        self.assertIn("дозволяет лишь читать её, не обращаясь с просьбой", p393)
        self.assertIn("помимо двух названных вами случаев остаётся третий", p393)
        self.assertIn("тело будет действовать, прибегая к ним", p394)
        self.assertIn("упование раба не станет правильным", p394.lower())
        self.assertNotIn("самостоятельной", p394)
        self.assertEqual(len(report["batches"]), 303)

    def test_batch186_preserves_authorial_distinctions_and_the_qualified_attribution(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p391, p392 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (391, 392))
        self.assertIn("довольство, добровольный выбор, покорность и опора", p391)
        self.assertIn("все дела объемлет Его знание", p391)
        self.assertIn("утверждает эти качества».\n\nКакое же упование", p391)
        self.assertTrue(p392.startswith("**Раздел**\n\n**Вторая ступень**"))
        self.assertIn("будто признание причин вредит упованию", p392)
        self.assertIn("уповал он или нет, молился или нет", p392)
        self.assertIn("будет он уповать или оставит упование", p392)
        self.assertIn("Аллах не взыскал за ошибку и забывчивость", p392)
        self.assertEqual(report["batches"][185]["replacements"], 11)

    def test_batch185_preserves_the_page_join_and_all_three_rows_of_al_daqqaq(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p389, p390 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (389, 390))
        self.assertIn("а заработок был его Сунной", p389)
        self.assertIn("яснее и выше", p389)
        self.assertTrue(p389.endswith("А что до оставления"))
        self.assertTrue(p390.startswith("дозволенных средств, то"))
        self.assertIn("ради большей пользы, такой отказ похвален. Иначе он порицаем.", p390)
        for group in (
            "качество верующих", "качество приближённых Аллаха", "качество единобожников",
            "качество простых людей", "качество избранных", "качество избранных из избранных",
            "качество пророков", "покорность — качество Ибрахима", "качество нашего Пророка ﷺ»",
        ):
            self.assertIn(group, p390)
        self.assertTrue(p390.endswith("Всё это слова ад-Даккака."))
        self.assertEqual(report["batches"][184]["replacements"], 11)

    def test_batch184_restores_the_cross_page_quote_and_distinguishes_the_five_elements(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p387, p388 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (387, 388))
        self.assertIn("внешне и внутренне", p387)
        self.assertIn("его сердце не тревожится", p387)
        self.assertTrue(p387.endswith("«Упование — отдать тело служению, а сердцем держаться"))
        self.assertTrue(p388.startswith("господства Аллаха и быть уверенным, что Его достаточно."))
        self.assertIn("а если отказывают, терпит».\n\nТаким образом, он назвал пять составляющих:", p388)
        self.assertIn("Его решение и предопределение", p388)
        self.assertIn("“От тебя — нет”", p388)
        self.assertNotIn("испытания огнём", p388)
        self.assertIn("упование правильно только тогда, когда человек пользуется причинами", p388)
        self.assertEqual(report["batches"][183]["replacements"], 10)

    def test_batch183_preserves_printed_attribution_and_quote_boundaries(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p385, p386 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (385, 386))
        self.assertIn("Имам Ахмад, да будет доволен им Аллах", p385)
        self.assertNotIn("Джунайд", p385)
        self.assertIn("ни к делам, совершаемым телом, ни к знанию и постижению", p385)
        self.assertTrue(p385.split("\n\n")[-1].startswith("Или объясняют"))
        self.assertIn("Когда он доволен Аллахом как Тем, Кому вверяет свои дела", p386)
        self.assertIn("даже пользуясь этими средствами", p386)
        self.assertIn("от собственной силы и мощи». Раб обретает силу уповать лишь тогда", p386)
        self.assertEqual(report["batches"][182]["replacements"], 11)

    def test_batch182_preserves_the_three_hadith_clauses_and_three_outcomes(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p382, p383, p384, p385 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (382, 383, 384, 385))
        self.assertTrue(p382.endswith("произнесёт следующие слова:"))
        self.assertIn("Нет силы и мощи иначе как с помощью Аллаха", p383)
        self.assertIn("Ты наставлен, о тебе позаботились, и ты защищён", p383)
        self.assertNotIn("тебе достаточно защиты", p383)
        self.assertIn("обитатели небес и земли", p383)
        self.assertIn("Его приближённые и избранные", p383)
        self.assertIn("буханку хлеба", p384)
        self.assertIn("любимо Аллахом и угодно Ему", p384)
        self.assertIn("вызывает Его гнев и ненавистно Ему", p384)
        self.assertTrue(p384.endswith("если не воспользуется им, чтобы повиноваться Аллаху."))
        self.assertTrue(p385.startswith("**Раздел**"))
        self.assertEqual(report["batches"][181]["replacements"], 10)

    def test_batch182_rejects_erasing_the_middle_clause_of_the_hadith(self):
        name = "batch182_pages383_384.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Ты наставлен" in r["replace"])
        row["replace"] = row["replace"].replace("Ты наставлен, о тебе позаботились, и ты защищён", "Ты наставлен и защищён")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch181_restores_the_quoted_speakers_and_tawakkul_examples(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p381, p382, p383 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (381, 382, 383))
        self.assertIn("60:4). И сказал: «Скажи:", p381)
        self.assertIn("О Своих пророках и посланниках Он сказал", p381)
        self.assertIn("Верующие лишь те", p381)
        self.assertIn("когда им читают Его аяты", p381)
        self.assertIn("не просят читать над ними рукъю", p382)
        self.assertEqual(p382.count("Нам достаточно Аллаха, и прекрасен Он Покровитель"), 2)
        self.assertIn("от того, чтобы Ты ввёл меня в заблуждение", p382)
        self.assertTrue(p382.endswith("произнесёт следующие слова:"))
        self.assertTrue(p383.startswith("«Во имя Аллаха"))
        self.assertEqual(report["batches"][180]["replacements"], 10)

    def test_batch181_rejects_an_unprinted_addition_to_the_hadith(self):
        name = "batch181_pages381_382.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "не просят читать" in r["replace"])
        row["replace"] = row["replace"].replace("не верят в дурные", "не прижигаются, не верят в дурные")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch180_distinguishes_effort_from_seeing_it_and_evidence_from_cause(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p379, p380, p381 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (379, 380, 381))
        self.assertIn("Отрицать усилие — одно, а не видеть его — другое.", p379)
        self.assertNotIn("борьбу с дурными привычками", p379)
        self.assertIn("Истинный, да будет величественно Его имя, утверждает его и исправляет", p379)
        self.assertIn("Созерцаемый отвлекает человека от его собственного созерцания", p379)
        self.assertIn("как признаки, по которым её узнают, а не как причины, которые её порождают", p380)
        self.assertTrue(p380.endswith("Аллах знает лучше."))
        self.assertIn("стоянка упования на Аллаха", p381)

    def test_batch179_preserves_three_groups_and_authorial_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p377, p378 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (377, 378))
        self.assertIn("«Держитесь второго различения»", p377)
        self.assertIn("Он видит различие в собранности и множество в единстве", p377)
        self.assertTrue(p377.endswith("тьма души и видение…"))
        self.assertTrue(p378.startswith("…того, что она приобрела своими усилиями."))
        self.assertIn("«Тебе в этом деле ничего не принадлежит» (сура «Аль Имран», 3:128)", p378)
        self.assertNotIn("самолюбования", p378)
        self.assertIn("а потому, что Аллах хранит тебя", p378)

    def test_batch178_preserves_three_realities_and_printed_quote_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p375, p376 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (375, 376))
        self.assertIn("не достигнутое собственными усилиями", p375)
        self.assertIn("Умеренность на пути и в Сунне лучше усердия", p375)
        self.assertNotIn("Убайй", p375)
        self.assertTrue(p376.startswith("«…отказ от притязаний не только на уровне знания"))
        self.assertIn("Их объединяет третья действительность", p376)
        self.assertIn("У них созерцание этой действительности и растворение в ней", p376)
        self.assertIn("лишь очертания и тени", p376)

    def test_batch177_restores_six_parts_and_two_exits_from_moderation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p373, p374, p375 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (373, 374, 375))
        self.assertIn("истины, скрытые от пребывающего в раздельности", p373)
        parts = p373.split("Эта степень включает шесть вещей: ", 1)[1]
        self.assertEqual(len(parts.split(";")), 6)
        self.assertIn("а не следование побуждениям своего состояния", parts)
        self.assertNotIn("Умеренность не означает леность", p373)
        self.assertIn("Если первый отступает от одной её границы, то второй переступает другую", p374)
        self.assertIn("свой пост — с их постом, а своё чтение — с их чтением", p374)
        self.assertTrue(p374.endswith("отход от Сунны к нововведению."))
        self.assertTrue(p375.startswith("Один отходит к нововведению"))

    def test_batch176_restores_authorial_terms_and_does_not_expand_the_ayah(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p370, p371, p372 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (370, 371, 372))
        self.assertTrue(p370.endswith("в хадисе Саубана он сообщил, что…"))
        self.assertTrue(p371.startswith("…людям это не под силу."))
        self.assertIn("Пусть же никто не полагается на свои дела", p371)
        self.assertIn("«Держитесь же прямого пути к Нему» (сура «Фуссылат», 41:6)", p371)
        self.assertNotIn("просите у Него прощения", p371)
        self.assertIn("в устремлении и воле. Это и есть два вида единобожия", p371)
        self.assertIn("но не с самим этим состоянием", p372)
        self.assertIn("дела тех, кто отрешился от мирского", p372)
        self.assertIn("от находящегося в низинах скрыто то, что видно с возвышенностей", p372)

    def test_batch175_preserves_page_joins_and_the_authorial_hadith_variants(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p369, p370, p371 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (369, 370, 371))
        self.assertIn("не петлять, как лисы", p369)
        self.assertIn("да будет доволен ими обоими Аллах", p369)
        self.assertTrue(p369.endswith("поклонении Ему"))
        self.assertTrue(p370.startswith("и не отворачивались от Него"))
        self.assertIn("‘Я уверовал в Аллаха’, а затем держись прямого пути", p370)
        self.assertTrue(p370.split("\n\n")[2].startswith("От Саубана передано"))
        self.assertIn("Попадайте в цель и приближайтесь к ней", p370)
        self.assertTrue(p370.endswith("в хадисе Саубана он сообщил, что…"))
        self.assertTrue(p371.startswith("…людям это не под силу."))

    def test_batch163_rejects_reverting_the_authors_wording_in_the_hadith(self):
        name = "batch163_pages345_346.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "их призыв" in r["replace"])
        row["replace"] = row["replace"].replace("их призыв", "их общая мольба")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch162_preserves_direction_and_printed_quotation_limits(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p343, p344 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (343, 344))
        self.assertIn("созерцание бывает только даром", p343)
        self.assertIn("она может идти наперекор его намерению, а может быть сомнением", p343)
        self.assertIn("искренне посвящая Ему религию» (сура «Аль-Баййина», 98:5)", p344)
        self.assertIn("О Абу Али", p344)
        self.assertTrue(p344.endswith("Затем он прочитал слова Всевышнего:"))

    def test_batch161_preserves_poem_attribution_and_three_distinctions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p341, p342 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (341, 342))
        self.assertIn("Да освятит Аллах душу аш-Шафии", p341)
        self.assertIn("Абу Абдаллахом Ибн Таймийей", p341)
        self.assertTrue(p342.startswith("«Если любовь к сподвижникам Мухаммада"))
        self.assertIn("Да простит Аллах третьего", p342)
        self.assertIn("значит приписывать Аллаху тело", p342)
        self.assertIn("оберегать непринуждённость", p342)
        self.assertIn("оберегать радость", p342)
        self.assertIn("именем Аллаха аль-Басит", p342)
        self.assertNotIn("принимать их как религиозную истину нельзя", p342)

    def test_batch161_does_not_allow_an_unsourced_change_to_harawi(self):
        name = "batch161_pages341_342.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Третья степень" in r["replace"])
        row["replace"] = row["replace"].replace("не проникло", "проникло")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch160_keeps_harawi_excerpts_and_page_join(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p339, p340, p341 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (339, 340, 341))
        self.assertIn("явного, более вероятного значения слова в пользу менее вероятного", p339)
        self.assertIn("то вправо, то влево, в стороне от дороги", p339)
        self.assertTrue(p340.startswith("Ещё до них это передавало"))
        self.assertIn("явный смысл этих текстов не предполагает уподобления", p340)
        self.assertIn("который единогласно порицали предшественники", p340)
        self.assertIn("его враги, джахмиты, по своему обыкновению", p340)
        self.assertTrue(p341.startswith("Так джахмиты обвиняют приверженцев хадиса и Сунны"))

    def test_batch160_rejects_unsourced_change_to_nested_excerpt(self):
        name = "batch160_pages339_340.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "В его словах" in r["replace"])
        row["replace"] = row["replace"].replace("«не выходить", "«выходить")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch159_keeps_the_two_layers_of_maliks_answer(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p337, p338 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (337, 338))
        self.assertIn("не невежд, а мусульманскую общину в целом", p337)
        self.assertIn("он опустил голову, и его покрыл пот", p337)
        self.assertIn("Вознесение известно, но каково оно — разуму непостижимо", p337)
        self.assertIn("Поистине, Я с вами двумя: слышу и вижу", p338)
        self.assertIn("отрицание сходства — от отрицания самих атрибутов", p338)
        self.assertIn("могуществу, Руке, Лику, довольству", p338)

    def test_batch159_does_not_allow_an_unverified_malik_variant(self):
        name = "batch159_pages337_338.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "его покрыл пот" in r["replace"])
        row["replace"] = row["replace"].replace("Вера в него обязательна", "Вера в него желательна")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch158_distinguishes_praiseworthy_example_from_showing_off(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p335, p336 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (335, 336))
        self.assertIn("Так поступать напоказ похвально.", p335)
        self.assertIn("или страх перед ним", p335)
        self.assertIn("в таком внимании к другим нет показухи", p335)
        self.assertTrue(p335.endswith("милостыню того, кто подаёт тайно."))
        self.assertTrue(p336.startswith("Например, человек в беде"))
        self.assertIn("такую же награду, какую получат те, кто подал вслед за ним", p336)
        self.assertIn("страх и стремление к награде вовсе не относятся к поклонению собственной душе", p336)
        self.assertTrue(p336.endswith("чтобы приобщиться к делу правдивых."))

    def test_batch158_blocks_unverified_changes_to_al_harawi_quote(self):
        name = "batch158_pages335_336.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "не оглядываться ни на кого" in r["replace"])
        row["replace"] = row["replace"].replace("красоваться перед людьми", "исповедовать показную религию")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch157_preserves_whom_the_group_condemns_and_why_desire_remains(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p333, p334 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (333, 334))
        self.assertIn("положение большинства приверженцев калама", p333)
        self.assertIn("кто верит в отраду созерцания Его Лика", p333)
        self.assertIn("больше, чем между востоком и западом", p333)
        self.assertTrue(p333.endswith("по положению считают их близкими"))
        self.assertTrue(p334.startswith("к неодушевлённым предметам"))
        self.assertIn("кто ещё этого не достиг, в его пути есть изъян", p334)
        self.assertIn("при сохранном разуме и восприятии — это невозможно", p334)
        self.assertTrue(p334.endswith("приобрести ведущие к ней причины."))

    def test_batch157_prevents_removing_one_purpose_from_the_groups_statement(self):
        name = "batch157_pages333_334.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "между востоком и западом" in r["replace"])
        row["replace"] = row["replace"].replace(", ни ради спасения от Его Огня", "")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch156_preserves_join_and_distinguishes_the_groups(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p331, p332 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (331, 332))
        self.assertIn("Нам достаточно Его", p331)
        self.assertIn("ни свободного, ни раба иного господина", p331)
        self.assertTrue(p331.endswith("Здесь нужны"))
        self.assertTrue(p332.startswith("подробное объяснение и разграничение."))
        self.assertIn("к лучшим женщинам мира", p332)
        self.assertIn("Он разделил их на эти две группы", p332)
        self.assertIn("Третьи хотят получить от Аллаха, но к Самому Аллаху не стремятся.", p332)

    def test_batch156_keeps_the_authors_comment_outside_the_verse(self):
        name = "batch156_pages331_332.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "к лучшим женщинам мира" in r["replace"])
        row["replace"] = row["replace"].replace("кто творит добро»", "кто творит добро, жёнам Пророка»")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch155_preserves_speakers_and_all_elements_of_first_question(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p329, p330, p331 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (329, 330, 331))
        self.assertIn("«Аллах призывает к Обители мира» (10:25)", p329)
        self.assertIn("А верно будет сказать так", p329)
        self.assertIn("Большинство людей ошибается", p329)
        self.assertTrue(p329.endswith("отрада для глаз в близости к Нему"))
        self.assertTrue(p330.startswith("и в Его довольстве."))
        self.assertIn("Аллах не даровал им ничего более дорогого", p330)
        self.assertIn("оно верно и когда тот, кого любят, рядом, и когда его нет рядом", p330)
        self.assertTrue(p330.endswith("с его наслаждением и отрадой для глаз?"))
        self.assertTrue(p331.startswith("А есть ли вообще отрада"))

    def test_batch155_disallows_expanding_the_report_beyond_printed_excerpt(self):
        name = "batch155_pages329_330.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "Аллах не даровал им" in r["replace"])
        row["replace"] = row["replace"].replace("Клянусь Аллахом, Аллах", "И Он удалил завесу, и Аллах")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch154_printed_argument_and_page_break(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p327, p328 = (pages[f"madarij-v2-p{n:03d}-draft"] for n in (327, 328))
        self.assertIn("не что иное, как вера", p327)
        self.assertIn("«Ищите у Аллаха защиты от Огня»", p327)
        self.assertIn("колышущееся душистое растение", p327)
        self.assertIn("«Говорите: “Если пожелает Аллах”»", p327)
        self.assertTrue(p327.endswith("побуждал их к нему,"))
        self.assertTrue(p328.startswith("это заняло бы очень много времени."))
        self.assertIn("мусульманину, которому нечего надеть", p328)
        self.assertIn("высокой цели, свободной от таких изъянов", p328)

    def test_batch154_does_not_import_another_version_of_the_narration(self):
        name = "batch154_pages327_328.json"
        value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
        row = next(r for r in value["replacements"] if "которому нечего надеть" in r["replace"])
        row["replace"] = row["replace"].replace("в райские одеяния", "в зелёные райские одеяния в День воскресения")
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder)
            for artifact in MANIFEST_DIR.glob("batch*.json"):
                if artifact.name != name:
                    (custom / artifact.name).symlink_to(artifact)
            (custom / name).write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=custom)

    def test_batch126_only_allows_the_exact_illustrative_speech(self):
        name = "batch126_pages271_272.json"
        with tempfile.TemporaryDirectory() as folder:
            value = json.loads((MANIFEST_DIR / name).read_text(encoding="utf-8"))
            row = value["replacements"][3]
            self.assertIn("уберегу", row["replace"])
            row["replace"] = row["replace"].replace("уберегу", "произвольная замена")
            (Path(folder) / name).write_text(json.dumps(value, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=Path(folder))

    def test_russian_comparison_and_bilingual_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            report = render_build(
                output_json=dest / "ru.json",
                output_html=dest / "ru.html",
                bilingual_html=dest / "bilingual.html",
            )
            self.assertEqual(report["totalChapters"], 9)
            self.assertEqual(report["totalParagraphs"], 676)
            self.assertEqual(report["reviewedParagraphs"], 676)
            self.assertEqual(report["corrections"], 2983)
            self.assertEqual(report["editedParagraphs"], 670)
            self.assertEqual(len(report["changes"]), 670)
            report_batches = {r["paragraphId"]: r["batch"] for r in report["changes"]}
            self.assertEqual(report_batches["madarij-v2-p219-draft"], 100)
            self.assertEqual(report_batches["madarij-v2-p220-draft"], 100)
            self.assertEqual(report_batches["madarij-v2-p221-draft"], 101)
            self.assertEqual(report_batches["madarij-v2-p222-draft"], 101)
            self.assertEqual(report_batches["madarij-v2-p223-draft"], 102)
            self.assertEqual(report_batches["madarij-v2-p224-draft"], 102)
            self.assertEqual(report_batches["madarij-v2-p225-draft"], 103)
            self.assertEqual(report_batches["madarij-v2-p226-draft"], 103)
            self.assertEqual(report_batches["madarij-v2-p227-draft"], 104)
            self.assertEqual(report_batches["madarij-v2-p228-draft"], 104)
            self.assertEqual(report_batches["madarij-v2-p229-draft"], 105)
            self.assertEqual(report_batches["madarij-v2-p230-draft"], 105)
            self.assertEqual(report_batches["madarij-v2-p231-draft"], 106)
            self.assertEqual(report_batches["madarij-v2-p232-draft"], 106)
            self.assertEqual(report_batches["madarij-v2-p233-draft"], 107)
            self.assertEqual(report_batches["madarij-v2-p234-draft"], 107)
            self.assertEqual(report_batches["madarij-v2-p235-draft"], 108)
            self.assertEqual(report_batches["madarij-v2-p236-draft"], 108)
            self.assertEqual(report_batches["madarij-v2-p237-draft"], 109)
            self.assertEqual(report_batches["madarij-v2-p238-draft"], 109)
            self.assertEqual(report_batches["madarij-v2-p239-draft"], 110)
            self.assertEqual(report_batches["madarij-v2-p240-draft"], 110)
            self.assertEqual(report_batches["madarij-v2-p241-draft"], 111)
            self.assertEqual(report_batches["madarij-v2-p242-draft"], 111)
            self.assertEqual(report_batches["madarij-v2-p243-draft"], 112)
            self.assertEqual(report_batches["madarij-v2-p244-draft"], 112)
            self.assertEqual(report_batches["madarij-v2-p245-draft"], 113)
            self.assertEqual(report_batches["madarij-v2-p246-draft"], 113)
            self.assertEqual(report_batches["madarij-v2-p247-draft"], 114)
            self.assertEqual(report_batches["madarij-v2-p248-draft"], 114)
            self.assertEqual(report_batches["madarij-v2-p249-draft"], 115)
            self.assertEqual(report_batches["madarij-v2-p250-draft"], 115)
            self.assertEqual(report_batches["madarij-v2-p251-draft"], 116)
            self.assertEqual(report_batches["madarij-v2-p252-draft"], 116)
            self.assertEqual(report_batches["madarij-v2-p253-draft"], 117)
            self.assertEqual(report_batches["madarij-v2-p254-draft"], 117)
            self.assertEqual(report_batches["madarij-v2-p255-draft"], 118)
            self.assertEqual(report_batches["madarij-v2-p256-draft"], 118)
            self.assertEqual(report_batches["madarij-v2-p257-draft"], 119)
            self.assertEqual(report_batches["madarij-v2-p258-draft"], 119)
            self.assertEqual(report_batches["madarij-v2-p259-draft"], 120)
            self.assertEqual(report_batches["madarij-v2-p260-draft"], 120)
            self.assertEqual(report_batches["madarij-v2-p261-draft"], 121)
            self.assertEqual(report_batches["madarij-v2-p262-draft"], 121)
            self.assertEqual(report_batches["madarij-v2-p263-draft"], 122)
            self.assertEqual(report_batches["madarij-v2-p264-draft"], 122)
            self.assertEqual(report_batches["madarij-v2-p265-draft"], 123)
            self.assertEqual(report_batches["madarij-v2-p266-draft"], 123)
            self.assertEqual(report_batches["madarij-v2-p267-draft"], 124)
            self.assertEqual(report_batches["madarij-v2-p268-draft"], 124)
            self.assertEqual(report_batches["madarij-v2-p269-draft"], 125)
            self.assertEqual(report_batches["madarij-v2-p270-draft"], 125)
            self.assertEqual(report_batches["madarij-v2-p271-draft"], 126)
            self.assertEqual(report_batches["madarij-v2-p272-draft"], 126)
            self.assertEqual(
                len({r["paragraphId"] for r in report["changes"]}), 670
            )
            self.assertIn("наставить кого-либо или ввести его в заблуждение", json.loads(SOURCE.read_text(encoding="utf-8"))["chapters"][1]["paragraphs"][3]["ru"])
            self.assertTrue(all(
                "oldRussian" in r and "newRussian" in r and r["reasons"]
                for r in report["changes"]
            ))
            self.assertTrue(all("ar" not in r for r in report["changes"]))
            russian = (dest / "ru.html").read_text(encoding="utf-8")
            bilingual = (dest / "bilingual.html").read_text(encoding="utf-8")
            self.assertEqual(russian.count('<article>'), 670)
            self.assertEqual(bilingual.count('<article class="bilingual-pair">'), 676)
            self.assertIn('lang="ar"', bilingual)
            self.assertNotIn('lang="ar"', russian)


if __name__ == "__main__":
    unittest.main()
