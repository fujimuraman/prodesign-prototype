<?php
// /llms.txt（.htaccess から書き換え）: AI サービス向けの会社案内（Markdown）。
// Google 検索はこのファイルを使わない（公式に明記）。読む AI サービスのための補助で、中身はサイトのページから自動で作る。
declare(strict_types=1);
require_once __DIR__ . '/lib.php';
$u = site_url(); $o = seo_org(); $pg = seo_pages();
$L = ['# 株式会社プロデザイン（ProDesign）', '', '> ' . $o['description'] . $o['disambiguatingDescription'], '',
  '- 会社名: 株式会社プロデザイン（英語表記: ProDesign Co., Ltd.）',
  '- 代表: 代表取締役 ' . $o['founder']['name'],
  '- 所在地: 〒013-0052 秋田県横手市大屋寺内字堀ノ内61',
  '- 電話: 0182-32-1121 / FAX: 0182-32-1145 / メール: ' . $o['email'] . '（平日 9:00〜17:00）',
  '- 起業: 2014年 / 法人化: 2017年10月', '- 対応地域: 秋田県内・全国', '- 公式サイト: ' . $u . '/', '', '## ページ', ''];
foreach ($pg as $x) $L[] = '- [' . $x['name'] . '](' . $u . $x['path'] . '): ' . $x['desc'];
array_push($L, '', '## 事業', '');
foreach (seo_services() as $s) $L[] = '- [' . $s['name'] . '](' . $s['url'] . '): ' . $s['description'] . (isset($s['offers']) ? '費用は1時間あたり3,800円。' : '費用は案件ごとの見積り。');
array_push($L, '', '## 施工実績（装置）', '');
foreach (seo_works() as $w) if ($w['client'] !== '') $L[] = '- ' . $w['name'] . ': ' . $w['desc'];
array_push($L, '', '## よくあるご質問', '');
foreach (seo_faq() as [$q, $a]) array_push($L, '### ' . $q, '', $a, '');
array_push($L, '## 最近のニュース', '');
try { foreach (array_slice(all_posts(), 0, 10) as $p) $L[] = '- ' . $p['date'] . ' [' . $p['title'] . '](' . $u . '/post/' . $p['slug'] . ')'; } catch (Throwable $e) { error_log('llms: ' . $e->getMessage()); }
header('Content-Type: text/plain; charset=utf-8'); header('Cache-Control: public, max-age=3600'); header('X-Robots-Tag: noindex');
echo implode("\n", $L) . "\n";
