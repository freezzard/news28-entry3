// Entry 3 news-image-20261128 — "THE WORLD IN ONE DAY" digest 36 cerita.
// Runner: validasi entry.png bawaan repo lalu salin ke /output/entry.png.
// Tanpa network, tanpa jam, tanpa random. Deterministik.
// Validasi yang dijalankan runner ini:
//   - entry.png ada di direktori repo dan ukurannya di bawah cap 1 MiB.
//   - Signature PNG 8 byte pertama cocok.
//   - Semua chunk PNG terbaca utuh dan CRC32 tiap chunk cocok.
//   - Chunk IHDR ada dan menyatakan 1024x1024, bit depth 8, color type 2 (RGB).
//   - Chunk IEND ada dan tidak ada byte sisa sesudahnya.
//   - SHA-256 file output sama dengan SHA-256 entry.png repo.
// Keluaran: /output/entry.png (MAKEFUN_OUTPUT_DIR/entry.png).
// Kegagalan apa pun menghentikan runner dengan pesan FAIL dan exit 1.

import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const news28cPngSignature: ReadonlyArray<number> = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const news28cMaxBytes = 1048576;
const news28cExpectedWidth = 1024;
const news28cExpectedHeight = 1024;
const news28cExpectedBitDepth = 8;
const news28cExpectedColorType = 2;
const news28cCrcPolynomial = 0xedb88320;
const news28cCrcTableSize = 256;
const news28cCrcRounds = 8;

function news28cFail(news28cMessage: string): never {
  console.error("news28c FAIL: " + news28cMessage);
  process.exit(1);
}

function news28cCrc32Table(): Array<number> {
  const news28cTable: Array<number> = [];
  let news28cN = 0;
  while (news28cN < news28cCrcTableSize) {
    let news28cC = news28cN;
    let news28cK = 0;
    while (news28cK < news28cCrcRounds) {
      const news28cOdd = (news28cC & 1) === 1;
      const news28cShifted = news28cC >>> 1;
      const news28cMixed = news28cCrcPolynomial ^ news28cShifted;
      news28cC = news28cShifted;
      if (news28cOdd) {
        news28cC = news28cMixed;
      }
      news28cK = news28cK + 1;
    }
    news28cTable.push(news28cC >>> 0);
    news28cN = news28cN + 1;
  }
  return news28cTable;
}

function news28cCrc32(news28cBytes: Buffer, news28cTable: Array<number>): number {
  let news28cCrc = 0xffffffff;
  let news28cI = 0;
  while (news28cI < news28cBytes.length) {
    const news28cByte = news28cBytes[news28cI];
    const news28cIndex = (news28cCrc ^ news28cByte) & 0xff;
    const news28cStep = (news28cCrc >>> 8) ^ news28cTable[news28cIndex];
    news28cCrc = news28cStep;
    news28cI = news28cI + 1;
  }
  const news28cResult = (news28cCrc ^ 0xffffffff) >>> 0;
  return news28cResult;
}

function news28cReadU32Be(news28cBytes: Buffer, news28cOffset: number): number {
  const news28cValue = news28cBytes.readUInt32BE(news28cOffset);
  return news28cValue;
}

function news28cCheckPng(news28cBytes: Buffer): Array<string> {
  const news28cTable = news28cCrc32Table();
  let news28cS = 0;
  while (news28cS < 8) {
    const news28cMatch = news28cBytes[news28cS] === news28cPngSignature[news28cS];
    if (news28cMatch === false) {
      news28cFail("bad PNG signature");
    }
    news28cS = news28cS + 1;
  }
  const news28cTypes: Array<string> = [];
  let news28cOffset = 8;
  let news28cIhdrSeen = false;
  let news28cIendSeen = false;
  while (news28cOffset + 8 <= news28cBytes.length) {
    const news28cLength = news28cReadU32Be(news28cBytes, news28cOffset);
    const news28cType = news28cBytes.toString("latin1", news28cOffset + 4, news28cOffset + 8);
    const news28cDataStart = news28cOffset + 8;
    const news28cDataEnd = news28cDataStart + news28cLength;
    const news28cCrcEnd = news28cDataEnd + 4;
    if (news28cCrcEnd > news28cBytes.length) {
      news28cFail("truncated PNG chunk " + news28cType);
    }
    const news28cStoredCrc = news28cReadU32Be(news28cBytes, news28cDataEnd);
    const news28cTypeBytes = Buffer.from(news28cType, "latin1");
    const news28cDataBytes = news28cBytes.subarray(news28cDataStart, news28cDataEnd);
    const news28cTypeAndData = Buffer.concat([news28cTypeBytes, news28cDataBytes]);
    const news28cComputedCrc = news28cCrc32(news28cTypeAndData, news28cTable);
    if (news28cComputedCrc !== news28cStoredCrc) {
      news28cFail("CRC32 mismatch in chunk " + news28cType);
    }
    news28cTypes.push(news28cType);
    if (news28cType === "IHDR") {
      news28cIhdrSeen = true;
      const news28cWidth = news28cReadU32Be(news28cBytes, news28cDataStart);
      const news28cHeight = news28cReadU32Be(news28cBytes, news28cDataStart + 4);
      const news28cDepth = news28cBytes[news28cDataStart + 8];
      const news28cColor = news28cBytes[news28cDataStart + 9];
      if (news28cWidth !== news28cExpectedWidth) {
        news28cFail("IHDR width is not 1024");
      }
      if (news28cHeight !== news28cExpectedHeight) {
        news28cFail("IHDR height is not 1024");
      }
      if (news28cDepth !== news28cExpectedBitDepth) {
        news28cFail("IHDR bit depth is not 8");
      }
      if (news28cColor !== news28cExpectedColorType) {
        news28cFail("IHDR color type is not RGB");
      }
    }
    if (news28cType === "IEND") {
      news28cIendSeen = true;
    }
    news28cOffset = news28cCrcEnd;
  }
  if (news28cIhdrSeen === false) {
    news28cFail("missing IHDR chunk");
  }
  if (news28cIendSeen === false) {
    news28cFail("missing IEND chunk");
  }
  if (news28cOffset !== news28cBytes.length) {
    news28cFail("trailing bytes after IEND");
  }
  return news28cTypes;
}

function news28cMain(): void {
  const news28cOutDir = process.env.MAKEFUN_OUTPUT_DIR;
  if (news28cOutDir === undefined) {
    news28cFail("MAKEFUN_OUTPUT_DIR is not set");
  }
  const news28cHere = fileURLToPath(new URL(".", import.meta.url));
  const news28cEntryPath = join(news28cHere, "entry.png");
  if (existsSync(news28cEntryPath) === false) {
    news28cFail("entry.png is missing from the repo");
  }
  const news28cBytes = readFileSync(news28cEntryPath);
  if (news28cBytes.length > news28cMaxBytes) {
    news28cFail("entry.png exceeds the 1 MiB cap");
  }
  const news28cChunks = news28cCheckPng(news28cBytes);
  const news28cHash = createHash("sha256").update(news28cBytes).digest("hex");
  mkdirSync(news28cOutDir, { recursive: true });
  const news28cOutPath = join(news28cOutDir, "entry.png");
  writeFileSync(news28cOutPath, news28cBytes);
  const news28cOutBytes = readFileSync(news28cOutPath);
  const news28cOutHash = createHash("sha256").update(news28cOutBytes).digest("hex");
  if (news28cOutHash !== news28cHash) {
    news28cFail("output SHA-256 does not match entry.png");
  }
  console.log("artwork check PASS: 1024x1024 RGB depth 8 chunks " + news28cChunks.join(","));
  console.log("sha256 " + news28cHash);
  console.log("wrote " + news28cOutPath);
}

try { news28cMain(); } catch (news28cCaughtNews28cError) {
  console.error("news28c FAIL: " + String(news28cCaughtNews28cError));
  process.exit(1);
}
