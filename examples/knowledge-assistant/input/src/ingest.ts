import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import type { Piece } from "./search.ts";

const SIZE = 1200;

/** Cuts all text files of a folder into pieces. */
export async function ingest(folder: string): Promise<Piece[]> {
  const pieces: Piece[] = [];
  for (const name of await readdir(folder)) {
    if (!name.endsWith(".txt")) continue;
    const text = await readFile(join(folder, name), "utf8");
    for (let start = 0; start < text.length; start += SIZE) {
      pieces.push({ id: pieces.length, text: text.slice(start, start + SIZE) });
    }
  }
  return pieces;
}
