import type { DictResource, Word } from '../types'
import { withAppBaseURL } from '../utils/base-url'

async function readJson<T>(path: string): Promise<T> {
  const response = await fetch(withAppBaseURL(path))
  if (!response.ok) throw new Error('课程词库读取失败')
  return response.json()
}

async function loadGlossary() {
  const catalog = await readJson<DictResource[]>('/list/word.json')
  const chapters = await Promise.all(catalog.map(chapter =>
    readJson<Word[]>('/dicts/de/word/' + chapter.url)
  ))
  const glossary = new Map<string, Word>()
  for (const word of chapters.flat()) {
    const key = word.word.toLocaleLowerCase('de')
    if (!glossary.has(key)) glossary.set(key, word)
  }
  for (const [key, word] of Array.from(glossary)) {
    const noun = key.replace(/^(der|die|das) /, '')
    if (!glossary.has(noun)) glossary.set(noun, word)
  }
  return glossary
}

let glossary: ReturnType<typeof loadGlossary> | undefined

export async function queryWord(params?: { word: string }) {
  glossary ??= loadGlossary().catch(error => {
    glossary = undefined
    throw error
  })
  const data = (await glossary).get((params?.word ?? '').normalize('NFC').trim().toLocaleLowerCase('de'))
  return { success: Boolean(data), data }
}
