import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import crypto from 'node:crypto';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
if(!process.env.RUNTIME_NODE_MODULES)throw Error('Set RUNTIME_NODE_MODULES from load_workspace_dependencies');
const require=createRequire(path.join(process.env.RUNTIME_NODE_MODULES,'package.json'));
const sharp=require('sharp');
const manifestPath=path.join(root,'diagrams/TV3_week5_render_manifest.json');
const manifest=JSON.parse(await fs.readFile(manifestPath,'utf8'));
for(const item of manifest.diagrams){
 const output=path.join(root,'diagrams',item.name+'.png');
 await sharp(path.join(root,'diagrams',item.name+'.svg'),{density:200}).png({compressionLevel:9,palette:true,colours:256,dither:0}).withMetadata({density:200}).toFile(output);
 const m=await sharp(output).metadata();
 item.png_width=m.width;item.png_height=m.height;item.png_density=m.density;
 item.png_encoding='PNG indexed 256 colours; original vector SVG retained';
 item.png_sha256=crypto.createHash('sha256').update(await fs.readFile(output)).digest('hex');
 if(m.density!==200)throw Error('Expected 200 dpi');
 console.log(item.name,m.width,m.height,m.density);
}
await fs.writeFile(manifestPath,JSON.stringify(manifest,null,2)+'\n');
