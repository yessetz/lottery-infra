import fs from 'node:fs';
import path from 'node:path';
import { JSDOM } from 'jsdom';
const { window } = new JSDOM('');
globalThis.window = window;
globalThis.document = window.document;
const {default: mermaid} = await import('mermaid');
mermaid.initialize({startOnLoad:false,securityLevel:'loose'});
function* files(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const f=path.join(dir,e.name);if(e.isDirectory())yield* files(f);else if(f.endsWith('.md'))yield f;}}
let count=0;
for(const f of ['AGENTS.md',...files('docs')]){const body=fs.readFileSync(f,'utf8');for(const match of body.matchAll(/```mermaid\n([\s\S]*?)\n```/g)){try{await mermaid.parse(match[1]);count++;}catch(e){throw new Error(`${f}: ${e.message}`);}}}
console.log(`Validated ${count} Mermaid diagrams`);
