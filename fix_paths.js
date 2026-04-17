const fs = require('fs');

// 修复 wholesale 版本
let content = fs.readFileSync('H:\\选品网站\\达生源网站\\wholesale\\index.html', 'utf8');
content = content.replace(/\.\.\/imageslamb\//g, '../images/lamb/');
content = content.replace(/\.\.\/imagescooked\//g, '../images/cooked/');
content = content.replace(/\.\.\/imagessauce\//g, '../images/sauce/');
fs.writeFileSync('H:\\选品网站\\达生源网站\\wholesale\\index.html', content, 'utf8');
console.log('wholesale/index.html 路径修复完成');

// 修复 retail 版本
content = fs.readFileSync('H:\\选品网站\\达生源网站\\retail\\index.html', 'utf8');
content = content.replace(/\.\.\/imageslamb\//g, '../images/lamb/');
content = content.replace(/\.\.\/imagescooked\//g, '../images/cooked/');
content = content.replace(/\.\.\/imagessauce\//g, '../images/sauce/');
fs.writeFileSync('H:\\选品网站\\达生源网站\\retail\\index.html', content, 'utf8');
console.log('retail/index.html 路径修复完成');
