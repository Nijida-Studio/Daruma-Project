const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto'),a=require('node:assert/strict');
const [inputs,dest,source,buildroot,manifest]=process.argv.slice(2);
const lock=fs.readFileSync(path.join(inputs,'yarn.lock'),'utf8');
a.equal(crypto.createHash('sha256').update(lock).digest('hex'),'ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd');
const expected=new Set([...lock.matchAll(/^  integrity sha512-([A-Za-z0-9+/=]+)$/gm)].map(x=>x[1]));let graph=[];
const walk=(d)=>fs.readdirSync(d,{withFileTypes:true}).flatMap(x=>{a.ok(x.isDirectory()||x.isFile(),'nonregular input '+x.name);return x.isDirectory()?walk(path.join(d,x.name)):path.join(d,x.name)});
a.deepEqual(fs.readdirSync(path.join(inputs,'mirror')).sort(),['browser-ui-test-0.25.2.tgz','css-unit-converter-1.1.2.tgz','pngjs-3.4.0.tgz','readline-sync-1.4.10.tgz']);
for(const tar of fs.readdirSync(path.join(inputs,'mirror')).sort()){
 const f=path.join(inputs,'mirror',tar);const sha=crypto.createHash('sha512').update(fs.readFileSync(f)).digest('base64');a.ok(expected.has(sha));
 const name=tar.replace(/-\d+\.\d+\.\d+\.tgz$/,'');const out=path.join(dest,name);fs.mkdirSync(out,{recursive:true});cp.execFileSync('/usr/bin/tar',['-xzf',f,'--strip-components','1','-C',out]);
 const p=require(path.join(out,'package.json'));a.equal(p.name,name);a.equal(p.license,'MIT');graph.push({name,version:p.version,license:p.license,tar,sha512:sha,dependencies:p.dependencies||{}});
}
a.deepEqual(graph,JSON.parse(fs.readFileSync(path.join(inputs,'graph.json'))));
const p=path.join(dest,'browser-ui-test');let n=0;for(const f of walk(path.join(p,'src'))){a.deepEqual(fs.readFileSync(f),fs.readFileSync(path.join(source,path.relative(p,f))));n++}
a.equal(n,30);console.log('all '+n+' published src files byte-identical to exact upstream commit; four verified runtime tarballs');
if(buildroot && manifest){
 const entries=[];const tree=path.join(buildroot,'opt/daruma.opt/browser-ui-test/node_modules');fs.mkdirSync(tree,{recursive:true});
 for(const d of fs.readdirSync(dest).sort()){
  const out=path.join(tree,d);fs.cpSync(path.join(dest,d),out,{recursive:true,preserveTimestamps:true});
 }
 // Exclude upstream pngjs developer-only lint config and dependency lock.
 fs.unlinkSync(path.join(tree,'pngjs/.eslintrc.json'));fs.unlinkSync(path.join(tree,'pngjs/yarn.lock'));
 // The owning package, not this RPM, supplies Puppeteer's privately pinned dependency graph.
 fs.symlinkSync('/opt/daruma.opt/puppeteer/node_modules/puppeteer',path.join(tree,'puppeteer'),'dir');
 function visit(abs){const rel=abs.slice(buildroot.length);a.ok(/^\/[A-Za-z0-9_@+./-]+$/.test(rel),'unescaped path: '+rel);const st=fs.lstatSync(abs);if(st.isDirectory()){entries.push('%dir '+rel);for(const n of fs.readdirSync(abs).sort())visit(path.join(abs,n));}else{if(st.isSymbolicLink())a.equal(rel,'/opt/daruma.opt/browser-ui-test/node_modules/puppeteer');else a.ok(st.isFile());entries.push(rel);}}
 visit(path.dirname(tree));fs.writeFileSync(manifest,entries.join('\n')+'\n');console.log(entries.length+' explicit private directories/files including single dependency symlink');
}
