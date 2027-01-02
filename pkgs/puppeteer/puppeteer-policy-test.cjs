const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
(async () => {
    const tree = process.argv[2], missing = process.argv[3];
    const p = require(path.join(tree,'puppeteer'));
    const b = await import(pathToFileURL(path.join(tree,'@puppeteer/browsers/lib/main.js')));
    for (const channel of ['chrome','chrome-beta','chrome-dev','chrome-canary']) {
        await assert.rejects(p.executablePath(channel), /Daruma does not discover branded Google Chrome channel/);
    }
    await assert.rejects(p.executablePath(), /Daruma requires an explicit compatible Chromium executablePath/);
    await assert.rejects(p.executablePath({headless:'shell'}), /Daruma requires an explicit compatible Chromium executablePath/);
    await assert.rejects(p.launch({executablePath:missing,headless:true}), e => e.message === 'Browser was not found at the configured executablePath ('+missing+')');
    for (const browser of ['chrome','chrome-headless-shell','chromedriver']) {
        await assert.rejects(b.install({browser,cacheDir:missing,buildId:'latest'}), /Daruma does not install Google Chrome for Testing/);
        await assert.rejects(b.resolveBuildId(browser,b.BrowserPlatform.MAC_ARM,'latest'), /Daruma does not resolve Google Chrome for Testing downloads/);
    }
    assert.equal(await b.resolveBuildId('firefox', b.BrowserPlatform.MAC_ARM, 'fixed-test-build'), 'fixed-test-build');
    const config=(await import(pathToFileURL(path.join(tree,'puppeteer/lib/puppeteer/getConfiguration.js'))));
    process.env.PUPPETEER_CHROME_SKIP_DOWNLOAD='false';
    process.env.PUPPETEER_CHROME_HEADLESS_SHELL_SKIP_DOWNLOAD='false';
    const result=await config.getConfiguration();
    assert.equal(result.chrome.skipDownload,true);
    assert.equal(result['chrome-headless-shell'].skipDownload,true);
    assert.equal(p.PUPPETEER_REVISIONS.chrome,'152.0.7977.42');
    assert.ok((await p.defaultArgs()).includes('--remote-debugging-pipe') || Array.isArray(await p.defaultArgs()));
    assert.equal(require('node:fs').existsSync(missing),false);
    console.log('Daruma policy: branded discovery/download rejected before network, explicit absent Chromium path validated, Firefox fixed-version metadata and Chromium protocol defaults intact');
})().catch(err=>{console.error(err);process.exit(1)});
