"""No network. Exercise transport parsing, isolation and interruption."""
from verify import ROOT, TemporaryDirectory, Path, unittest, subprocess
import relay as r


class Relay(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.task = r.read(ROOT/'evals/cart02.json')
        self.route = ['codex','claude']
        self.sent = []

    def deliver(self, client, text, timeout):
        self.sent.append((client,text))
        return dict(task_id='cart02', repository_revision='cart-b1', answer='sum(values)',
                    evidence='duplicate retained', verdict='propose' if client=='codex' else 'accept'), {}

    def execute(self, stop=2, retry=False, call=None):
        return r.run(self.task,self.dir,self.route,5,stop,retry,call or self.deliver)

    def test_resume(self):
        self.execute(1)
        path = self.dir/'state.json'
        state = r.read(path)
        state['attempts'][0]['private']='NO_FORWARD'
        r.save(path,state)
        (self.dir/'private.txt').write_text('NO_FORWARD')
        self.execute()
        self.execute()
        self.assertEqual([s[0] for s in self.sent],self.route)
        second = self.sent[1][1]
        self.assertNotIn('NO_FORWARD',second)
        self.assertIn('sum(values)',second)
        self.assertIn('duplicate retained',second)
        self.assertEqual(r.read(path)['steps'][1]['result']['status'],'partial')

    def test_timeout(self):
        self.execute(1)
        def fail(*args):
            raise subprocess.TimeoutExpired('test',1)
        self.assertFalse(self.execute(call=fail))
        with self.assertRaises(ValueError):
            self.execute()
        self.execute(retry=True)
        self.assertEqual(len(self.sent),2)

    def test_reject_drift(self):
        self.execute(1)
        self.task['objective']+=' changed'
        with self.assertRaises(ValueError):
            self.execute()
        self.assertEqual(len(self.sent),1)

    def test_reject_corruption(self):
        self.execute(1)
        path = self.dir/'state.json'
        state = r.read(path)
        state['steps'][0]['handoff']['progress']='different'
        r.save(path,state)
        with self.assertRaises(ValueError):
            self.execute()
        self.assertEqual(len(self.sent),1)

    def test_minimum_scope(self):
        for field, value in [('write_scope',['cart.py']),('objective','token=example'),
                             ('dependencies',['other']),('objective','x'*12001)]:
            with self.subTest(field=field),self.assertRaises(ValueError):
                r.run(dict(self.task,**{field:value}),self.dir,self.route,5,2,False,self.deliver)
        self.assertFalse(self.sent)

    def test_parsers(self):
        reply,_=self.deliver('codex','',1)
        event=dict(subtype='success',result=r.encode(reply),usage=dict(input_tokens=4,private='hidden'))
        self.assertEqual(r.parse('claude',r.encode(event)),(reply,dict(input_tokens=4)))
        with self.assertRaises(ValueError):
            r.parse('claude',r.encode(dict(event,is_error=True)))
        item=dict(type='item.completed',item=dict(type='agent_message',text=r.encode(reply)))
        end=dict(type='turn.completed')
        self.assertEqual(r.parse('codex',r.encode(item)+'\n'+r.encode(end))[0],reply)
        item['item']['type']='command_execution'
        with self.assertRaises(ValueError):
            r.parse('codex',r.encode(item)+'\n'+r.encode(end))
        for k,v in [('task_id','other'),('verdict','accept'),('answer','password=example')]:
            with self.assertRaises(ValueError):
                r.packet(self.task,dict(reply,**{k:v}),False)

    def test_live_receipts_offline(self):
        from evals.relay_report import routes, score
        root = ROOT/'evals/relay'
        report = r.read(root/'report.json')
        for name,route in routes.items():
            state = r.read(root/name/'state.json')
            self.assertEqual(score(self.task,route,state),report[name])
            self.assertTrue(report[name]['final_pass'])
            self.assertEqual([a['stage'] for a in state['attempts']
                              if a['status']=='collected'],[1,2])
            for attempt in state['attempts']:
                prior = None
                if attempt['stage']==2:
                    h = state['steps'][0]['handoff']
                    prior = {k:h[k] for k in ('progress','evidence')}
                self.assertEqual(len(r.prompt(self.task,prior).encode()),attempt['payload_bytes'])
            r.save(self.dir/'state.json',state)
            self.assertTrue(r.run(self.task,self.dir,route,5,2,False,self.deliver))
            self.assertEqual(self.sent,[])
