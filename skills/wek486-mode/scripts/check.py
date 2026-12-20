"""Offline validation. Does not grant access or establish truth."""
import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
KINDS = ('task', 'result', 'handoff')


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def validate(kind, data):
    schema = read(ROOT / 'protocols' / (kind + '.schema.json'))
    Draft202012Validator.check_schema(schema)
    for error in Draft202012Validator(schema).iter_errors(data):
        raise ValueError(f'{kind} {error.json_path}: {error.validator}')
    for field in ('write_scope', 'changed_files'):
        for path in data.get(field, []):
            if re.search(r'[:\\*?\x00-\x1f]', path) or any(
                    part in ('', '.', '..') or part.endswith((' ', '.'))
                    for part in path.split('/')):
                raise ValueError('unsafe relative path')
    if data['task_id'] in data.get('dependencies', []) or data.get('parent_task_id') == data['task_id']:
        raise ValueError('self dependency')
    if re.search(r'(?i)(bearer\s+[\w.-]+|(?:api[_-]?key|password|token)\s*[:=]\s*\S+|-----BEGIN .*PRIVATE KEY)', str(data)):
        raise ValueError('possible credential, redact and review locally')


def bundle(task, result, handoff):
    for kind, data in zip(KINDS, (task, result, handoff)):
        validate(kind, data)
    for source in (task, result):
        for key in source.keys() & handoff.keys() - {'verification', 'context_references'}:
            if source[key] != handoff[key]:
                raise ValueError('handoff mismatch: ' + key)
    if result['verification']['status'] != handoff['verification']:
        raise ValueError('verification mismatch')
    if not set(result['changed_files']).issubset(task['write_scope']):
        raise ValueError('write outside scope')


if __name__ == '__main__':
    mode, *paths = sys.argv[1:] or ['']
    try:
        if mode in KINDS and len(paths) == 1:
            validate(mode, read(paths[0]))
        elif mode == 'bundle' and len(paths) == 3:
            bundle(*map(read, paths))
        else:
            raise ValueError('usage: check.py task|result|handoff FILE or bundle TASK RESULT HANDOFF')
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    print('OK', mode)
