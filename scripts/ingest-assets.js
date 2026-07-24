const fs=require('fs'); const {PrismaClient}=require('@prisma/client'); const prisma=new PrismaClient();
async function main(){ await prisma.asset.deleteMany(); await prisma.asset.createMany({data:JSON.parse(fs.readFileSync('./data/assets.json'))}); console.log('Ingested 78 assets'); }
main().finally(()=>prisma.$disconnect());
