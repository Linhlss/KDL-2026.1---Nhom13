import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const modules=process.env.RUNTIME_NODE_MODULES;
if (!modules) throw new Error('Set RUNTIME_NODE_MODULES to the bundled dependency directory');
const require=createRequire(path.join(modules,'package.json'));
const sharp=require('sharp');
const manifestPath=path.join(root,'diagrams/TV3_week4_render_manifest.json');
const manifest=JSON.parse(await fs.readFile(manifestPath,'utf8'));
for (const record of manifest.diagrams) {
  const input=path.join(root,'diagrams',record.name+'.svg');
  const output=path.join(root,'diagrams',record.name+'.png');
  await sharp(input,{density:200}).png().withMetadata({density:200}).toFile(output);
  const metadata=await sharp(output).metadata();
  record.png_width=metadata.width;record.png_height=metadata.height;record.png_density=metadata.density;
  record.png_sha256=crypto.createHash('sha256').update(await fs.readFile(output)).digest('hex');
  if (metadata.density<200) throw new Error('PNG density below 200 dpi');
  process.stdout.write(`PASS ${record.name}: ${metadata.width}x${metadata.height}, ${metadata.density} dpi\n`);
}
await fs.writeFile(manifestPath,JSON.stringify(manifest,null,2)+'\n');
