import urllib.request, json

urls = [
    'https://api.github.com/repos/baidu/openrasp',
    'https://api.github.com/repos/jvm-rasp/jrasp-agent',
    'https://api.github.com/repos/corazawaf/coraza',
    'https://api.github.com/repos/owasp-modsecurity/ModSecurity',
    'https://api.github.com/repos/semgrep/semgrep',
    'https://api.github.com/repos/github/codeql',
    'https://api.github.com/repos/Bearer/bearer',
    'https://api.github.com/repos/PyCQA/bandit',
    'https://api.github.com/repos/securego/gosec',
    'https://api.github.com/repos/find-sec-bugs/find-sec-bugs',
    'https://api.github.com/repos/SonarSource/sonarqube',
    'https://api.github.com/repos/joernio/joern',
    'https://api.github.com/repos/zaproxy/zaproxy',
    'https://api.github.com/repos/projectdiscovery/nuclei',
    'https://api.github.com/repos/cilium/tetragon',
    'https://api.github.com/repos/falcosecurity/falco',
    'https://api.github.com/repos/kubescape/kubescape',
    'https://api.github.com/repos/golang/vuln',
    'https://api.github.com/repos/DefectDojo/django-DefectDojo',
    'https://api.github.com/repos/ZupIT/horusec',
    'https://api.github.com/repos/presidentbeef/brakeman',
    'https://api.github.com/repos/vimeo/psalm',
    'https://api.github.com/repos/schemathesis/schemathesis',
    'https://api.github.com/repos/google/clusterfuzz'
]

for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.load(response)
            print(f'{data["full_name"]}: {data["stargazers_count"]}')
    except Exception as e:
        print(f'{url}: ERROR - {e}')