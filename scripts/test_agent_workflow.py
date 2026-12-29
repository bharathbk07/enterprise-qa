import copy
import json
import tempfile
import unittest
from pathlib import Path
from agent_workflow import new_state,replay,add_event,graph,WorkflowError,ROLES

class AgentWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        (self.root/'receipt.txt').write_text('real synthetic fixture observation')
        self.n=0
    def tearDown(self):self.temp.cleanup()
    def state(self,intent='native-tests',scope='local-fixture',caps=None,**kwargs):
        return new_state({'application_id':'shop','environment':'local','revision':'r1','work_id':'WORK-1','objective':'Selected fixture task','intent':intent,'scope':scope,'capabilities':caps or {},**kwargs})
    def stages(self,state):return {s['id']:s for s in replay(state,self.root)['stages']}
    def event(self,state,stage,status='complete',**fields):
        spec=self.stages(state)[stage];r=state['request'];self.n+=1
        return {'schema_version':'1.0',**{k:r[k] for k in ('application_id','environment','revision','work_id')},'stage_id':stage,'role':spec['role'],'activity':spec['activity'],'objective':spec['objective'],'updated_at':f'2026-12-29T00:00:{self.n:02d}Z','status':status,'inputs':[],'outputs':[{'path':'receipt.txt','provenance':'synthetic'}],'blockers':[] if status=='complete' else ['fixture limitation'],'effect_scope':'local-fixture' if spec['activity']=='execute' else 'local-read-only',**fields}
    def apply(self,state,stage,status='complete',**fields):return add_event(state,self.event(state,stage,status,**fields),self.root)
    def native(self,status,revision='r1'):
        result={'schema_version':'1.0','application_id':'shop','environment':'local','revision':revision,'run_id':'RUN-1','runner':'unittest','working_directory':'.','command':['python','-m','unittest'],'execution_kind':'automated-unit','started_at':'2026-12-29T00:00:00Z','ended_at':'2026-12-29T00:00:01Z','runner_exit_code':0 if status=='passed' else 1,'status':status,'report_references':['receipt.txt'],'limitations':[],'tests':[{'test_id':'fixture.test_business','status':status,'attempts':[{'status':status,'evidence_references':['receipt.txt']}]}]}
        (self.root/'run.json').write_text(json.dumps(result))
        return [{'path':'run.json','provenance':'synthetic','kind':'native-run'}]
    def test_repository_review_no_recording_or_load(self):
        steps=self.stages(self.state('repository-review',scope='offline-artifact',caps={'workspace':'available'}))
        self.assertEqual(set(steps),{'inspect','quality-plan','report'})
        self.assertEqual(steps['inspect']['next_action'],'ready')
        self.assertFalse(any(x['approval_boundary'] for x in steps.values()))
    def test_existing_native_tests_do_not_trigger_manual_recording(self):
        steps=self.stages(self.state(caps={'workspace':'available','runner':'available','browser':'unavailable'}))
        self.assertEqual(steps['execute']['activity'],'execute');self.assertTrue(steps['execute']['native_record'])
        self.assertFalse(any(s['role']=='qa-recording' for s in steps.values()))
    def test_selected_domains_only_and_no_active_effect(self):
        steps=self.stages(self.state('full-assessment',domains=['accessibility','data'],scope='offline-artifact'))
        self.assertEqual(set(steps),{'discovery','accessibility','data','architecture','report'})
        self.assertFalse(any(s['activity'] in ('execute','modify','publish') for s in steps.values()))
    def test_jmeter_draft_and_workload_do_not_start_load(self):
        steps=self.stages(self.state('jmeter-plan',scope='offline-artifact'))
        self.assertEqual(steps['inspect']['next_action'],'ready')
        self.assertEqual(steps['workload']['next_action'],'ready')
        self.assertEqual(steps['draft']['status'],'waiting')
        self.assertFalse(any(s['activity']=='execute' for s in steps.values()))
    def test_missing_telemetry_does_not_block_result_analysis(self):
        s=self.state('failure-investigation',scope='production-readonly',caps={'telemetry':'unavailable'})
        self.assertEqual(self.stages(s)['results']['next_action'],'ready')
        s=self.apply(s,'results')
        s=self.apply(s,'telemetry','blocked',outputs=[])
        self.assertEqual(self.stages(s)['rca']['next_action'],'ready')
        s=self.apply(s,'rca')
        self.assertEqual(self.stages(s)['report']['next_action'],'ready')
    def test_failed_preflight_prevents_load_but_allows_partial_report(self):
        s=self.state('performance-run',caps={'runner':'available','telemetry':'unavailable'})
        s=self.apply(s,'workload')
        s=self.apply(s,'preflight','failed')
        steps=self.stages(s)
        self.assertEqual(steps['execute']['status'],'blocked-dependency')
        self.assertEqual(steps['telemetry']['next_action'],'record-blocked-use-permitted-fallback')
        with self.assertRaises(WorkflowError):self.apply(s,'execute',authorization_reference='fixture:approval')
        s=self.apply(s,'telemetry','blocked',outputs=[])
        self.assertEqual(self.stages(s)['analyze']['next_action'],'ready')
    def test_load_requires_actual_approval_reference_and_ready_preflight(self):
        s=self.state('performance-run',caps={'runner':'available'})
        s=self.apply(s,'workload');s=self.apply(s,'preflight')
        self.assertEqual(self.stages(s)['execute']['next_action'],'verify-existing-scoped-approval')
        with self.assertRaises(WorkflowError):self.apply(s,'execute')
        s=self.apply(s,'execute',authorization_reference='fixture:user-authorized')
        self.assertEqual(self.stages(s)['execute']['status'],'complete')
    def test_reject_native_false_green_preserve_failure_then_analyze(self):
        s=self.state();s=self.apply(s,'discover')
        outputs=self.native('failed')
        with self.assertRaises(WorkflowError):self.apply(s,'execute',outputs=outputs)
        s=self.apply(s,'execute','failed',outputs=outputs)
        self.assertEqual(self.stages(s)['analyze']['next_action'],'ready')
        with self.assertRaises(WorkflowError):self.apply(s,'execute',outputs=outputs)
    def test_wrong_revision_rejected(self):
        s=self.state();s=self.apply(s,'discover')
        with self.assertRaises(WorkflowError):self.apply(s,'execute',outputs=self.native('passed','r2'))
    def test_wrong_role_and_stage_rejected(self):
        s=self.state();e=self.event(s,'discover',role='qa-rca')
        with self.assertRaises(WorkflowError):add_event(s,e,self.root)
        e=self.event(s,'discover',stage_id='unplanned')
        with self.assertRaises(WorkflowError):add_event(s,e,self.root)
    def test_blocked_resume_requires_changed_evidence_and_stale_rejected(self):
        s=self.state();s=self.apply(s,'discover','blocked',outputs=[])
        with self.assertRaises(WorkflowError):self.apply(s,'discover')
        e=self.event(s,'discover',resume_reason='Runner configuration discovered',inputs=[{'path':'receipt.txt','provenance':'synthetic'}])
        s=add_event(s,e,self.root)
        with self.assertRaises(WorkflowError):add_event(s,e,self.root)
        self.assertEqual(self.stages(s)['execute']['status'],'planned')
    def test_active_receipt_must_be_reconciled_not_repeated(self):
        s=self.state();s=self.apply(s,'discover')
        s=self.apply(s,'execute','in-progress',outputs=[],blockers=[])
        self.assertEqual(self.stages(s)['execute']['next_action'],'reconcile-active-state')
        with self.assertRaises(WorkflowError):self.apply(s,'execute','in-progress',outputs=[],blockers=[])
    def test_production_and_offline_scope_cannot_execute(self):
        for scope in ('production-readonly','offline-artifact'):
            s=self.state(scope=scope,caps={'runner':'available'});s=self.apply(s,'discover')
            self.assertEqual(self.stages(s)['execute']['next_action'],'record-not-executed-scope')
            with self.assertRaises(WorkflowError):self.apply(s,'execute',outputs=self.native('passed'))
    def test_fix_retest_records_new_revision_as_separate_work(self):
        steps=self.stages(self.state('fix-retest'))
        self.assertEqual(steps['apply']['approval_boundary'],'unchanged-fix-proposal')
        self.assertEqual(steps['retest-plan']['activity'],'plan')
        self.assertNotIn('retest',steps)
    def test_all_role_contracts_have_concrete_outcome(self):
        self.assertEqual(len(ROLES),37)
        for role,contract in ROLES.items():
            self.assertTrue(all(contract.get(k) for k in ('skill','inputs','deliverable','decision_boundary','handoff')),role)

    def test_changed_output_is_detected_on_resume(self):
        state=self.apply(self.state(),'discover')
        (self.root/'receipt.txt').write_text('changed after review')
        with self.assertRaises(WorkflowError):replay(state,self.root)

    def test_completed_effect_must_not_claim_synthetic_real_environment(self):
        state=self.state(scope='authorized-test');state=self.apply(state,'discover')
        with self.assertRaises(WorkflowError):self.apply(state,'execute',outputs=self.native('passed'),effect_scope='approved-external-effect',authorization_reference='fixture:user')
