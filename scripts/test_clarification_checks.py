import unittest
from clarification_checks import assess

class ClarificationTests(unittest.TestCase):
    def item(self,id,kind,**fields):return {'decision_id':id,'kind':kind,**fields}
    def test_repository_review_does_not_ask_for_existing_context(self):
        r=assess([self.item('framework','discoverable'),self.item('workspace','known'),self.item('format','reversible'),self.item('minor-rule','nonessential')])
        self.assertEqual(r['question_candidates'],[])
        self.assertEqual([x['action'] for x in r['decisions']],['inspect','reuse','assume-and-label','report-unresolved'])
    def test_preparation_continues_before_load_approval(self):
        approved_scope=self.item('launch','approval',discovery_complete=True,independent_work_remaining=True,question='Approve the exact prepared test profile?')
        r=assess([approved_scope]);self.assertEqual(r['question_candidates'],[]);self.assertEqual(r['deferred'],['launch'])
        approved_scope['independent_work_remaining']=False
        r=assess([approved_scope]);self.assertEqual(len(r['question_candidates']),1)
        self.assertEqual(r['question_candidates'][0]['kind'],'approval')
    def test_discoverable_required_field_is_not_a_question(self):
        r=assess([self.item('environment','blocked',discovery_complete=False)])
        self.assertEqual(r['question_candidates'],[])
        self.assertEqual(r['decisions'][0]['action'],'inspect')
    def test_duplicate_question_ids_and_missing_concrete_decision_rejected(self):
        with self.assertRaises(ValueError):assess([self.item('a','known'),self.item('a','blocked')])
        with self.assertRaises(ValueError):assess([self.item('a','blocked',discovery_complete=True)])
