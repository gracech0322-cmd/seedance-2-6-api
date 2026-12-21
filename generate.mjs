// Node.js 20+
import { readFile } from 'node:fs/promises';
import { setTimeout as wait } from 'node:timers/promises';

async function run() {
  const key = process.env.SEEGEN_API_KEY;
  if (!key) throw Error('Set SEEGEN_API_KEY first.');
  async function call(route, body) {
    const res = await fetch('https://seegen.ai/api/v1/jobs/' + route, {
      method: body ? 'POST' : 'GET', body, signal: AbortSignal.timeout(45000),
      headers: { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json' }
    });
    if (!res.ok) throw Error('HTTP ' + res.status + ': ' + (await res.text()).slice(0,600));
    return res.json();
  }
  const [flag, value] = process.argv.slice(2);
  if (!value || !['--submit', '--task-id'].includes(flag))
    throw Error('Use --submit FILE or --task-id ID');
  let taskId = value;
  if (flag === '--submit') {
    const body = await readFile(value, 'utf8');
    if (JSON.stringify(JSON.parse(body)).includes('REPLACE_')) throw Error('Replace sample media first.');
    taskId = (await call('createTask', body)).taskId;
    if (!taskId) throw Error('Missing taskId. Check job history before retrying.');
  }
  console.log('taskId:', taskId);
  for (let i = 0; i < 120; i++) {
    const job = await call('queryTask?' + new URLSearchParams({taskId}));
    if (job.status === 'COMPLETED') {
      console.log('Credits:', job.creditsUsed, '\n' + job.output[0].url);
      return;
    }
    if (job.status === 'FAILED') throw Error(JSON.stringify(job.error || 'Generation failed'));
    await wait(5000);
  }
  throw Error('Polling paused. Resume with --task-id ' + taskId);
}
run().catch(e => { console.error(e.message); process.exitCode = 1; });
