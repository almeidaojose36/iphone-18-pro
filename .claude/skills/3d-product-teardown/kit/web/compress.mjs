// node compress.mjs in.glb out.glb [normal bits, default 8; 11 for large curved paint] : meshopt compression; positions stay float so part pivots are untouched
import {NodeIO,Logger} from '@gltf-transform/core';import {ALL_EXTENSIONS,EXTMeshoptCompression} from '@gltf-transform/extensions';import {reorder,quantize,dedup,prune} from '@gltf-transform/functions';import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer';
await MeshoptEncoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const d=await io.read(process.argv[2]);d.setLogger(new Logger(Logger.Verbosity.ERROR));
// product.json "snap" (default off): round positions to 1/snap cm and tiling texture coordinates to 1/1024, which packs far smaller
const snap=+process.argv[5]||0;if(snap)for(const m of d.getRoot().listMeshes())for(const p of m.listPrimitives())for(const [k,q] of [['POSITION',snap],['TEXCOORD_0',1024]]){const a=p.getAttribute(k);if(!a)continue;const v=a.getArray().slice();for(let i=0;i<v.length;i++)v[i]=Math.round(v[i]*q)/q;a.setArray(v)}
await d.transform(dedup(),prune({keepAttributes:false,keepLeaves:true,keepExtras:true}),reorder({encoder:MeshoptEncoder}),quantize({pattern:/^(NORMAL|TEXCOORD_0)$/,quantizeNormal:+process.argv[4]||8,quantizeTexcoord:14}));
d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.QUANTIZE});await io.write(process.argv[3],d);
