import readline from 'readline';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const contentDir = path.join(__dirname, '..', 'src', 'content', 'buencommit');

const sections = ['debug-mental', 'commit-semanal', 'para-curiosas'];

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

function ask(question) {
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      resolve(answer.trim());
    });
  });
}

function slugify(text) {
  return text
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^\w\s-]/g, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .trim();
}

async function main() {
  console.log('\n✨ Nuevo artículo Buencommit\n');

  const title = await ask('Título: ');
  if (!title) {
    console.log('Error: El título es obligatorio');
    process.exit(1);
  }

  const description = await ask('Descripción: ');
  if (!description) {
    console.log('Error: La descripción es obligatoria');
    process.exit(1);
  }

  console.log('\nSecciones disponibles:');
  sections.forEach((s, i) => console.log(`  ${i + 1}. ${s}`));
  const sectionAnswer = await ask('\nSección (número o nombre): ');
  const sectionIndex = parseInt(sectionAnswer) - 1;
  const section =
    sections[sectionIndex] ||
    sections.find((s) => s === sectionAnswer) ||
    'debug-mental';

  const slug = slugify(title);
  const sectionDir = path.join(contentDir, section);
  const filePath = path.join(sectionDir, `${slug}.md`);

  if (fs.existsSync(filePath)) {
    console.log(`\n⚠️  Ya existe: ${filePath}`);
    const overwrite = await ask('¿Sobrescribir? (y/n): ');
    if (overwrite.toLowerCase() !== 'y') {
      console.log('Cancelado');
      process.exit(0);
    }
  }

  const today = new Date().toISOString().split('T')[0];

  const content = `---
title: ${title}
description: "${description}"
section: ${section}
date: ${today}
order: 1
---

`;

  fs.mkdirSync(sectionDir, { recursive: true });
  fs.writeFileSync(filePath, content, 'utf-8');

  console.log(`\n✅ Creado: ${filePath}`);

  const editor = process.env.EDITOR || 'code';
  const open = await ask('¿Abrir en editor? (y/n): ');
  if (open.toLowerCase() === 'y') {
    const { execSync } = await import('child_process');
    try {
      execSync(`${editor} "${filePath}"`, { stdio: 'inherit' });
    } catch {
      console.log(`No se pudo abrir con ${editor}. Abrí manualmente: ${filePath}`);
    }
  }

  rl.close();
}

main().catch(console.error);
