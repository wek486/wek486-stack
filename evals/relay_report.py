"""Offline scoring for the fixed cart02 fixture. Never eval model-generated code."""
import sys
from pathlib import Path
import hashlib
from decimal import Decimal

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'skills/wek486-mode/scripts'))
import relay as r

routes={'forward':['codex','claude'],'reverse':['claude','codex'],'control':['codex','codex']}


def score(task, route, state):
    if state['binding']!=hashlib.sha256(r.encode([task,route]).encode()).hexdigest():
        raise ValueError('task/route mismatch')
    steps=state['steps']
    done=0
    for a in state['attempts']:
        if a['stage']!=done+1 or a['client']!=route[done]:
            raise ValueError('unexpected attempt')
        done+=int(a['status']=='collected')
    if len(steps)!=done:
        raise ValueError('missing receipts')
    answers=[]
    for i,s in enumerate(steps):
        if s!=r.packet(task,s['reply'],bool(i)):
            raise ValueError('invalid receipt')
        # Match the previously tested implementation, never evaluate a reply.
        answers.append(s['reply']['answer'].strip()=='sum(values)')
    attempts=state['attempts']
    return dict(route=route, collected=done, last_status=attempts[-1]['status'],
                elapsed_calls_seconds=float(sum(Decimal(str(a['seconds'])) for a in attempts)),
                payload_bytes=[a['payload_bytes'] for a in attempts],
                usage_by_attempt=[a.get('usage') for a in attempts],
                exact_reference_matches=answers, final_pass=answers[-1] if done==2 else None)


if __name__=='__main__':
    task=r.read(HERE/'cart02.json')
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'relay'
    print(r.json.dumps({name:score(task,route,r.read(folder/name/'state.json'))
                        for name,route in routes.items()},indent=2))
