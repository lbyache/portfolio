import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const buencommit = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/buencommit" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    section: z.enum(['debug-mental', 'commit-semanal', 'para-curiosas']),
    date: z.coerce.date(),
    tags: z.array(z.string()).optional(),
    order: z.number().optional(),
  }),
});

export const collections = {
  buencommit,
};