# -*- coding: utf-8 -*-
"""docs/index.html を生成(サンプル号の項目一覧を issue_data から差し込む)。"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import issue_data as D
e = html.escape
items = "".join(f"<li>{e(it['title'])} <span class='note'>({e(it['tag'])})</span></li>" for it in D.ITEMS)
PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>顧問先だより | 社労士事務所の月次ニュースレターを、出典つきで下書き(先行登録受付)</title>
<meta name="description" content="顧問先に送る月次の労務・社会保険ニュースレターを、厚生労働省・e-Gov・日本年金機構などの原文にあたって、出典URLつきで下書きします。社労士事務所向け・月額3,980円(予定)の先行登録。">
<!-- 公開前のため noindex。受付開始時にこの行を削除してください。 -->
<meta name="robots" content="noindex">
<link rel="stylesheet" href="style.css"></head><body>
<header class="top"><div class="wrap"><a class="logo" href="#">顧問先だより</a>
<nav><a href="#how">しくみ</a><a href="#sample">サンプル号</a><a href="#price">料金</a><a href="#faq">よくある質問</a><a class="btn" style="padding:6px 16px;margin-left:18px" href="#waitlist">先行登録</a></nav></div></header>

<div class="hero"><div class="wrap">
<span class="pill">社労士事務所向け ／ 先行登録受付中</span>
<h1>顧問先に送る「月次の法改正だより」を、<br>出典つきで下書きします。</h1>
<p class="lead">毎月、厚生労働省・e-Gov・日本年金機構・国税庁などの原文にあたって、中小企業の顧問先に関係する労務・社会保険の改正と期限を整理。すべての項目に出典URLと確認状況を付けた、事務所名入りのニュースレターの下書きをお届けします。先生は確認して送るだけです。</p>
<div class="cta"><a class="btn" href="#waitlist">先行登録する(無料)</a><a class="btn sub" href="sample/komonsaki-dayori-sample-2026-12.pdf">サンプル号(PDF)を見る</a></div>
<p class="note" style="margin-top:12px">現在はサービス準備中です。先行登録の時点で料金は発生しません。</p>
</div></div>

<section><div class="wrap"><h2>こんなお悩みはありませんか</h2>
<div class="grid">
<div class="card"><h3>毎月の作成に時間がかかる</h3><p>改正情報の収集、原文の確認、顧問先向けの言い換え。本業の合間に毎月続けるのは大変です。</p></div>
<div class="card"><h3>正確さに自信を持って出したい</h3><p>ニュースレターは事務所の名前で出るもの。出典と確認状況がひと目でわかる形で整えたい。</p></div>
<div class="card"><h3>顧問先に「頼れる」と思われたい</h3><p>「うちに関係あるの?」に答える、期限つき・やることつきの書き方で、顧問先の信頼につなげたい。</p></div>
</div></div></section>

<section class="alt" id="how"><div class="wrap"><h2>しくみ</h2>
<div class="grid steps">
<div class="card"><h3 class="step">公的機関の原文から下書き</h3><p>厚労省・e-Gov・年金機構・国税庁・消費者庁などの一次情報を確認し、顧問先向けのやさしい文章にまとめます。</p></div>
<div class="card"><h3 class="step">出典と確認状況を明記</h3><p>各項目に出典URLを付与。「確認済」「一部要確認」のラベルと、不確実な点を書いた先生向けの確認メモも付けます。</p></div>
<div class="card"><h3 class="step">先生が確認して、事務所名で配信</h3><p>PDF・HTML・Markdownで出力。事務所名・連絡先を入れて、そのまま顧問先に送れます。</p></div>
</div>
<ul class="chk" style="margin-top:20px">
<li>「今月の3ポイント」「これからのカレンダー」「貴社でやっておくこと」つきで、読まれやすい構成</li>
<li>まだ決まっていない改正は「決まっていない」と明記(推測で断定しません)</li>
<li>引用していない民間記事は根拠に使いません</li>
</ul></div></section>

<section id="sample"><div class="wrap"><h2>サンプル号(2026年12月号)</h2>
<p>実際の公的資料を2026年12月7日に確認して作成したサンプルです。事務所名は仮の表記になっています。</p>
<ul class="items">__ITEMS__</ul>
<p style="margin-top:16px"><a class="btn" href="sample/komonsaki-dayori-sample-2026-12.pdf">PDFをダウンロード</a>
<a class="btn sub" href="sample/komonsaki-dayori-sample-2026-12.html">HTML版</a>
<a class="btn sub" href="sample/komonsaki-dayori-sample-2026-12.md">Markdown版</a></p>
<p class="note">PDFの最終ページは「社労士向けの確認メモ」です。顧問先向けには出力から除外できます。</p></div></section>

<section class="alt" id="price"><div class="wrap"><h2>料金(先行登録)</h2>
<div class="card" style="max-width:520px"><div class="price">3,980円<small> /月(予定)</small></div>
<ul class="chk"><li>月1回のニュースレター下書き(PDF・HTML・Markdown)</li><li>出典URLと確認状況つき</li><li>事務所名・連絡先を入れて出力</li></ul>
<p class="note">価格・内容・開始時期はサービス開始前に確定し、先行登録の方へ先にご案内します。税表記も確定時にお知らせします。登録時点で料金は発生しません。</p></div></div></section>

<section id="waitlist"><div class="wrap"><h2>先行登録</h2>
<p>サービス開始の準備が整い次第、ご案内します。登録は無料で、いつでも取り消せます。</p>
<p>下のボタンを押すとメールソフトが開きます。本文の項目（事務所名、お名前、顧問先数の目安、ご要望）をご記入のうえ、そのまま送信してください。</p>
<p style="margin-top:18px"><a class="btn" href="mailto:morio.ruka.claba@gmail.com?subject=%E9%A1%A7%E5%95%8F%E5%85%88%E3%81%A0%E3%82%88%E3%82%8A%20%E5%85%88%E8%A1%8C%E7%99%BB%E9%8C%B2&body=%E4%BB%A5%E4%B8%8B%E3%82%92%E3%81%94%E8%A8%98%E5%85%A5%E3%81%AE%E3%81%86%E3%81%88%E3%80%81%E3%81%93%E3%81%AE%E3%81%BE%E3%81%BE%E9%80%81%E4%BF%A1%E3%81%97%E3%81%A6%E3%81%8F%E3%81%A0%E3%81%95%E3%81%84%E3%80%82%0A%0A%E4%BA%8B%E5%8B%99%E6%89%80%E5%90%8D%3A%20%0A%E3%81%8A%E5%90%8D%E5%89%8D%3A%20%0A%E9%A1%A7%E5%95%8F%E5%85%88%E6%95%B0%E3%81%AE%E7%9B%AE%E5%AE%89%3A%20%0A%E3%81%94%E8%A6%81%E6%9C%9B%3A%20%0A">メールで先行登録する</a></p>
<p class="hint">メールソフトが開かない場合は、<a href="mailto:morio.ruka.claba@gmail.com?subject=%E9%A1%A7%E5%95%8F%E5%85%88%E3%81%A0%E3%82%88%E3%82%8A%20%E5%85%88%E8%A1%8C%E7%99%BB%E9%8C%B2&body=%E4%BB%A5%E4%B8%8B%E3%82%92%E3%81%94%E8%A8%98%E5%85%A5%E3%81%AE%E3%81%86%E3%81%88%E3%80%81%E3%81%93%E3%81%AE%E3%81%BE%E3%81%BE%E9%80%81%E4%BF%A1%E3%81%97%E3%81%A6%E3%81%8F%E3%81%A0%E3%81%95%E3%81%84%E3%80%82%0A%0A%E4%BA%8B%E5%8B%99%E6%89%80%E5%90%8D%3A%20%0A%E3%81%8A%E5%90%8D%E5%89%8D%3A%20%0A%E9%A1%A7%E5%95%8F%E5%85%88%E6%95%B0%E3%81%AE%E7%9B%AE%E5%AE%89%3A%20%0A%E3%81%94%E8%A6%81%E6%9C%9B%3A%20%0A">morio.ruka.claba@gmail.com</a> 宛に、件名「顧問先だより 先行登録」で同じ内容をお送りください。</p>
<p class="hint">いただいた情報の取扱いは、<a href="privacy.html">プライバシーポリシー</a>をご覧ください。</p>
</div></section>

<section class="alt" id="faq"><div class="wrap"><h2>よくある質問</h2>
<details><summary>内容が間違っていないか心配です</summary><p>公的機関の原文にあたって作成し、項目ごとに出典URLと「確認済/一部要確認」を表示します。ただし誤りがゼロとは保証できないため、配信前に先生が確認いただくことを前提にしています。</p></details>
<details><summary>事務所の名前で配信して問題ありませんか?</summary><p>本サービスは文面の下書きと出典の整理を支援するものです。内容の最終確認、配信の判断、顧問先への責任は事務所(先生)にあります。</p></details>
<details><summary>税務や個別事案への助言もしてくれますか?</summary><p>いいえ。一般的な制度の解説にとどめ、税務や個別の判断は税理士や先生ご自身の確認を前提とした書き方にします。</p></details>
<details><summary>事務所名やロゴを入れられますか?</summary><p>事務所名・連絡先は入れて出力できます。ロゴや文面のトーン調整は、ご要望を伺って検討します。</p></details>
<details><summary>料金はいつから発生しますか?</summary><p>先行登録の時点では発生しません。サービス開始前に内容と料金を改めてご案内します。</p></details>
</div></section>

<footer><div class="wrap"><p>顧問先だより(準備中)／<a href="tokushoho.html">特定商取引法に基づく表記</a>／<a href="privacy.html">プライバシーポリシー</a></p>
<p class="note" style="color:#94a3b8">運営者情報は特定商取引法に基づく表記ページに掲載します(準備中)。</p></div></footer>
</body></html>
"""
open(os.path.join(os.path.dirname(__file__), "..", "docs", "index.html"), "w", encoding="utf-8").write(PAGE.replace("__ITEMS__", items))
print("site built")
