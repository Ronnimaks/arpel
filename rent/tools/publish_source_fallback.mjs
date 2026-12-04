// Recovery path for an unavailable bundled Sites workflow. Credentials stay in
// hidden stdin and the child Git environment; no credentials are written to disk.
import { spawnSync } from 'node:child_process';
import { readFileSync, realpathSync } from 'node:fs';
import path from 'node:path';

const [projectId] = process.argv.slice(2);
const gitExe = 'C:\\Users\\katya_gaudi\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\git\\cmd\\git.exe';
let credential;
const redact = value => credential?.token ? String(value).split(credential.token).join('[redacted]') : String(value);
try {
  const manifest = JSON.parse(readFileSync('.openai/hosting.json', 'utf8'));
  if (!projectId || manifest.project_id !== projectId) throw Error('Site project mismatch.');
  if (['GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_COMMON_DIR'].some(key => process.env[key])) throw Error('Git directory overrides are not allowed.');
  credential = await new Promise((resolve, reject) => {
    let buffer = '';
    const terminal = process.stdin.isTTY;
    if (terminal) process.stdin.setRawMode(true);
    process.stdin.setEncoding('utf8');
    const finish = () => {
      if (terminal) process.stdin.setRawMode(false);
      process.stdin.pause();
      try { resolve(JSON.parse(buffer.trim()).credential); } catch { reject(Error('Invalid credential input.')); }
    };
    process.stdin.on('data', chunk => {
      if (chunk.includes('\u0003')) process.exit(130);
      buffer += chunk;
      if (buffer.includes('\n') || buffer.includes('\r')) finish();
    });
    process.stdin.on('end', finish);
    console.log('Ready for credential JSON on stdin (input is hidden).');
  });
  if (!credential?.token || credential.auth_mode !== 'http_extra_header') throw Error('Expected an HTTP-header source credential.');
  const destination = new URL(credential.remote_url);
  if (destination.protocol !== 'https:' || destination.hostname !== 'git.chatgpt-team.site' || !destination.pathname.endsWith('/' + projectId + '.git')) throw Error('Unexpected Site source destination.');
  const run = (args, network = false, allowed = [0]) => {
    const env = {...process.env, GIT_TERMINAL_PROMPT:'0'};
    if (network) Object.assign(env, {
      GIT_CONFIG_COUNT:'2', GIT_CONFIG_KEY_0:'http.' + credential.remote_url + '.extraHeader',
      GIT_CONFIG_VALUE_0:'Authorization: Bearer ' + credential.token,
      GIT_CONFIG_KEY_1:'credential.helper', GIT_CONFIG_VALUE_1:''
    });
    const r = spawnSync(gitExe,args,{env,encoding:'utf8',windowsHide:true,timeout:120000});
    if (r.error || !allowed.includes(r.status)) throw Error(redact(r.stderr || r.error?.message || 'Git operation failed.'));
    return r;
  };
  if (realpathSync(run(['rev-parse','--show-toplevel']).stdout.trim()) !== realpathSync('.')) throw Error('Git root must be this Site checkout.');
  run(['check-ref-format','refs/heads/' + credential.branch]);
  if (run(['ls-remote','--get-url',credential.remote_url]).stdout.trim() !== credential.remote_url) throw Error('Git URL rewriting is not allowed.');
  run(['add','--all','--','.']);
  run(['add','-f','--','dist/assets/hero-arpel-autumn.jpg']);
  if (run(['diff','--cached','--quiet'],false,[0,1]).status === 1) run(['commit','-m','Use approved exterior and a clear interior photo placeholder']);
  const head = run(['rev-parse','--verify','HEAD']).stdout.trim();
  if (!/^[a-f0-9]{40}$/.test(head) || run(['status','--porcelain']).stdout.trim()) throw Error('Site checkout must be committed and clean.');
  run(['push',credential.remote_url,head + ':refs/heads/' + credential.branch],true);
  const pushed = run(['ls-remote','--heads',credential.remote_url,'refs/heads/' + credential.branch],true).stdout.trim().split(/\s+/)[0];
  if (pushed !== head || run(['rev-parse','HEAD']).stdout.trim() !== head) throw Error('The remote source does not match local HEAD.');
  console.log(JSON.stringify({project_id:projectId,checkout_path:path.resolve('.'),commit_sha:head}));
} catch (error) {
  console.error(redact(error.message));
  process.exitCode = 1;
}
