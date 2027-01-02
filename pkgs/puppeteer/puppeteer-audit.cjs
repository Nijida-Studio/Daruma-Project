/* Daruma packaging verifier: exact upstream runtime graph, byte identities, file list. */
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const cp = require('node:child_process');
const assert = require('node:assert/strict');

const [inputs, tree, extract, buildroot, manifest] = process.argv.slice(2);
const locks = fs.readFileSync(path.join(inputs, 'yarn.lock'), 'utf8');
const integrity = new Set([...locks.matchAll(/^  integrity sha512-([A-Za-z0-9+/=]+)$/gm)].map(x => x[1]));
assert.equal(crypto.createHash('sha256').update(locks).digest('hex'),
  'ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd');
const expected = JSON.parse(fs.readFileSync(path.join(inputs, 'graph.json')));
assert.equal(expected.length, 26);
assert.equal(fs.readdirSync(path.join(inputs, 'mirror')).length, 26);
const seen = new Set();

function runtimePackages(dir){
  for(const name of fs.readdirSync(dir).sort()){
    if(name === '.bin' || name === '.yarn-integrity') continue;
    assert.ok(!name.startsWith('.'), 'unexpected node_modules hidden entry: '+name);
    const names = name.startsWith('@') ? fs.readdirSync(path.join(dir,name)).sort().map(x=>name+'/'+x) : [name];
    for(const n of names){
      const f=path.join(dir,n); const pkg = JSON.parse(fs.readFileSync(path.join(f,'package.json')));
      const rel = path.relative(tree,f); const record=expected.find(x=>x[0]===rel);
      assert.ok(record, 'unlisted package: '+rel);
      assert.deepEqual([pkg.name,pkg.version,pkg.license],record.slice(1,4));
      seen.add(rel);
      if(fs.existsSync(path.join(f,'node_modules'))) runtimePackages(path.join(f,'node_modules'));
    }
  }
}
function files(d, root=d, ignoreNested=false){
  return fs.readdirSync(d,{withFileTypes:true}).flatMap(x=>{
    const f=path.join(d,x.name);
    if(ignoreNested && d===root && x.name==='node_modules') return [];
    assert.ok(x.isDirectory()||x.isFile(), 'unexpected nonregular upstream payload: '+f);
    return x.isDirectory()?files(f,root,ignoreNested):[path.relative(root,f)];
  }).sort();
}
runtimePackages(tree);
assert.equal(seen.size, expected.length);
fs.mkdirSync(extract,{recursive:true});
let count=0;
for(const [rel, name, ver, license, tar] of expected){
  const archive=path.join(inputs,'mirror',tar);
  const h=crypto.createHash('sha512').update(fs.readFileSync(archive)).digest('base64');
  assert.ok(integrity.has(h),'digest absent from original lock: '+tar);
  const tmp=path.join(extract,name.replace('/','-')+'-'+ver);
  fs.mkdirSync(tmp,{recursive:true});
  cp.execFileSync('/usr/bin/tar',['-xzf',archive,'--strip-components','1','-C',tmp]);
  const actual=path.join(tree,rel);
  const fromArchive=files(tmp),fromTree=files(actual,actual,true);
  assert.deepEqual(fromTree,fromArchive,'package files '+rel);
  for(const f of fromArchive){assert.deepEqual(fs.readFileSync(path.join(tmp,f)),fs.readFileSync(path.join(actual,f)),rel+'/'+f);count++;}
}
console.log('Verified '+seen.size+' locked runtime package instances and '+count+' published files');
if(buildroot && manifest){
  const entries=[];
  function manifestWalk(abs){
    const rel=abs.slice(buildroot.length);
    assert.ok(/^\/[A-Za-z0-9_@+./-]+$/.test(rel), 'unescaped path in manifest: '+rel);
    const st=fs.lstatSync(abs);assert.ok(st.isDirectory()||st.isFile());
    if(st.isDirectory()){entries.push('%dir '+rel);for(const n of fs.readdirSync(abs).sort())manifestWalk(path.join(abs,n));}
    else entries.push(rel);
  }
  manifestWalk(path.join(buildroot,'opt/daruma.opt/puppeteer'));
  fs.writeFileSync(manifest,entries.join('\n')+'\n');
  console.log('Explicit private directory/file paths: '+entries.length);
}
