// Offline lookup against an external Chip Hippo checkout. No ledger access.
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const [root, ...queries] = process.argv.slice(2)
if (!root) throw Error('Pass the Chip Hippo checkout directory, then optional part numbers')
const { CHIP_DEFS } = await import(pathToFileURL(resolve(root, 'src/web/scripts/catalog/index.js')))
const rows = JSON.parse(readFileSync(new URL('../overview/7400_series_ic_overview.json', import.meta.url)))
const master = new Map(rows.map(row => [row.PartNumber, row]))
const models = new Map()
for (const { family, id } of CHIP_DEFS) {
  if (family !== '74LS') continue
  const number = id.match(/^74LS([0-9]+)$/)?.[1]
  if (!number) throw Error('Review catalog entry: ' + id)
  const key = '74x' + number
  if (models.has(key)) throw Error('Ambiguous model: ' + key)
  models.set(key, id)
}
if (!models.size) throw Error('No models found')

function lookup(input) {
  const q = input.trim().toUpperCase()
  const generic = q.match(/^74X([0-9]+)$/)
  const ls = q.match(/^(?:SN|DM)?74LS([0-9]+)A?N?$/)
  if (!generic && !ls) return '要確認（74x または 74LS を指定）'
  const key = '74x' + (generic ?? ls)[1]
  const row = master.get(key)
  const model = models.get(key)
  if (!row) return 'マスター外 ' + (model ?? key)
  if (!model) return key + ' 未収録'
  return [key, model, '候補', 'usage/' + row.Category + '/' + key + '/' + key + '.md', 'structures/parts/' + key + '.md'].join('  ')
}

if (queries.length) {
  for (const q of queries) console.log(q, lookup(q))
} else {
  const matches = [...models.keys()].filter(k => master.has(k))
  console.log('models', models.size, 'matched', matches.length, 'master', master.size)
  for (const key of models.keys()) console.log(lookup(key))
}
