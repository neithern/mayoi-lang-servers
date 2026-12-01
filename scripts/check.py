"""Check plugin manifests keep the shape Mayoi expects."""
import json, re, sys

SETTING_RE = re.compile(r'\$\{settings\.([^}]+)\}')


def check_refs(server, settings):
    values = [server['command']] + list(server.get('args', []))
    for v in values:
        for key in SETTING_RE.findall(v):
            assert key in settings, 'unknown setting %r in %r' % (key, server['id'])


name = sys.argv[1]
if name == '.':
    expected = sys.argv[2:]
    m = json.load(open('plugin.json'))
    settings = m['contributes']['settings']
    servers = m['contributes']['languageServers']
    assert m['name'] == 'mayoi-lang-servers', 'root name is %r' % m['name']
    assert m.get('enabled') is False, 'root starts on'
    seen = []
    for s in servers:
        assert s['id'].startswith(m['name'] + '.'), 'server id must start with %r' % (m['name'] + '.')
        assert s.get('install'), 'no install command for %r' % s['id']
        check_refs(s, settings)
        seen.extend(s['languages'])
    for lang in expected:
        assert lang in seen, 'language %r missing from root plugin.json' % lang
    print('ok  servers=%d langs=%s' % (len(servers), seen))
else:
    m = json.load(open(name + '/plugin.json'))
    settings = m['contributes']['settings']
    servers = m['contributes']['languageServers']
    assert servers, 'no language server'
    s = servers[0]

    assert m['name'] == name, 'name is %r, not its folder' % m['name']
    assert m.get('enabled') is False, 'starts on'
    assert 'path' in settings, 'no path setting'
    assert s['id'].startswith(name + '.'), 'server id must start with %r' % (name + '.')
    assert s['command'] == '${settings.path}', 'command is %r' % s['command']
    assert s.get('install'), 'no install command'
    check_refs(s, settings)

    print('ok  langs=%s cmd=%s install=%r' % (s['languages'], s['command'], s['install']))
