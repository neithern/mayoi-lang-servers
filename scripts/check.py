"""Check one plugin manifest keeps the shape Mayoi expects."""
import json, sys

name = sys.argv[1]
m = json.load(open(name + '/plugin.json'))
servers = m['contributes']['languageServers']
assert servers, 'no language server'
s = servers[0]

assert m['name'] == name, 'name is %r, not its folder' % m['name']
assert m.get('enabled') is False, 'starts on'
assert 'path' in m['contributes']['settings'], 'no path setting'
assert s['id'].startswith(name + '.'), 'server id must start with %r' % (name + '.')
assert s['command'] == '${settings.path}', 'command is %r' % s['command']
assert s.get('install'), 'no install command'

print('ok  langs=%s cmd=%s install=%r' % (s['languages'], s['command'], s['install']))
