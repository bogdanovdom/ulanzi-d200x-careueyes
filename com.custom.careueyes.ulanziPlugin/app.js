const WebSocket = require('ws');
const { execFile } = require('child_process');
const path = require('path');

const address = process.argv[2] || '127.0.0.1';
const port = process.argv[3];
const uuid = 'com.custom.careueyes';

if (!port) process.exit(1);

const ws = new WebSocket(`ws://${address}:${port}`);
const pyScript = path.join(__dirname, 'careueyes_ctrl.py');

function runCtrl(mode, action, ticks, msg) {
  execFile('pythonw.exe', [pyScript, mode, action, String(ticks)], { windowsHide: true }, (err, stdout) => {
    if (!err && stdout.trim()) {
      ws.send(JSON.stringify({
        cmd: 'settitle',
        uuid: msg.uuid,
        actionid: msg.actionid,
        context: msg.context,
        title: stdout.trim()
      }));
    }
  });
}

ws.on('open', () => {
  ws.send(JSON.stringify({ code: 0, cmd: 'connected', uuid: uuid }));
});

ws.on('message', (raw) => {
  try {
    const msg = JSON.parse(raw.toString());
    const map = {
      'com.custom.careueyes.brightness': 'brightness',
      'com.custom.careueyes.temperature': 'temperature',
      'com.custom.careueyes.sync': 'sync'
    };
    const mode = map[msg.uuid];
    if (!mode) return;

    if (msg.cmd === 'add' || msg.cmd === 'willAppear') {
      runCtrl(mode, 'get', 0, msg);
    } else if (msg.cmd === 'dialrotate') {
      const dir = (msg.rotateEvent || '').includes('right') ? 1 : -1;
      runCtrl(mode, 'rotate', dir, msg);
    } else if (msg.cmd === 'dialdown') {
      runCtrl(mode, 'reset', 0, msg);
    }
  } catch (e) {}
});