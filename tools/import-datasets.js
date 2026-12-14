// Load the DataWithBaraa sales dataset into MySQL.
// Creates three databases (bronze, silver, gold) so course queries like
// `SELECT * FROM bronze.crm_cust_info` work unchanged.
//
// Run:  mysqlsh --uri root@localhost --file tools/import-datasets.js

const fs = require('fs');
const path = require('path');

const ROOT = 'E:/data-analytics-journey/reference/01_datasets/csv-files';

const files = fs.readdirSync(ROOT).filter(f => f.endsWith('.csv'));
if (files.length === 0) {
  print('No CSVs found in ' + ROOT);
  return;
}

let ok = 0, failed = 0;

for (const f of files) {
  const m = f.match(/^(bronze|silver|gold)\.(.+)\.csv$/);
  if (!m) { print('skip (unexpected name): ' + f); continue; }
  const schema = m[1];
  const table = m[2];

  print('\n== ' + schema + '.' + table + ' ==');
  session.sql('CREATE DATABASE IF NOT EXISTS `' + schema + '`').execute();

  try {
    util.importTable(path.join(ROOT, f).replace(/\\/g, '/'), {
      schema: schema,
      table: table,
      dialect: 'csv',
    });
    ok++;
  } catch (e) {
    failed++;
    print('FAILED ' + schema + '.' + table + ': ' + e.message);
  }
}

print('\nImported ' + ok + ' table(s), ' + failed + ' failed.');
