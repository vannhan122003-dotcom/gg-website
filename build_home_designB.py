#!/usr/bin/env python3
"""Build the design-B homepage (page 1448) as Elementor data and push it.
Original saved in ~/Documents/GG website/backups/home_1448_FULL_before_designB_20261128.json
and as draft page 3036 ("Trang chủ – BẢN GỐC")."""
import sys, json
sys.path.insert(0, "/Users/nhan/bin/ggweb")
import wp, wotd
from gg_sticky import STICKY
from gg_lang import LANG   # flag language switch, visitor pages

UP = "https://ggacademy.edu.vn/wp-content/uploads/"
LOGO = UP + "2026/07/Logo-GG-1-895x1024.png"
IDP = UP + "2026/11/idp-ielts-logo.png"
TEACHER = UP + "2026/11/ms-an-my-gg-academy.png"  # Ms. An My cut-out (photo version: 2026/11/giao-vien-ms-an-my-gg-academy.jpg)  # Ms. An My (was 2026/08/website-1.png)
IELTS_R = "https://ggacademy.edu.vn/ielts-reading/"
TOEIC_R = "https://ggacademy.edu.vn/toeic-reading/"
SITE = "https://ggacademy.edu.vn/"
TEACHER2 = UP + "2026/11/ms-khanh-binh-3-gg-academy.png"  # Ms. Khánh Bình cut-out v3 (media 3081; v2 = ms-khanh-binh-2-gg-academy.png), introduces the courses

CSS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
/* ===== GG homepage – design B (scoped to page 1448) ===== */
body.page-id-1448,body.page-id-1448 #page,body.page-id-1448 .site-content,body.page-id-1448 #content,body.page-id-1448 .ast-container{background:#C8E9EA!important}
body.page-id-1448 .elementor-1448 .e-con{--padding-top:0;--padding-bottom:0;--padding-left:0;--padding-right:0}
.ggb{--g:#0f4d3f;--g2:#1f7a5c;--lime:#7fbf3f;--ink:#14231e;--mut:#5c6b66;--line:#dfe8e2;font-family:"Be Vietnam Pro",system-ui,sans-serif;color:var(--ink);line-height:1.5}
.ggb *,.ggb *::before,.ggb *::after{box-sizing:border-box}
.ggb h1,.ggb h2,.ggb h3,.ggb p{margin:0;padding:0;font-family:inherit;color:inherit;text-transform:none}
.ggb a{text-decoration:none;color:inherit}
.ggb img{display:block;max-width:100%;height:auto}
.ggb .wrap{max-width:1140px;margin:0 auto;padding:0 24px}
/* header */
.ggb .hdr{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:16px 0}
.ggb .logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--ink)}
.ggb .logo img{height:40px;width:auto}
.ggb .nav{display:flex;gap:20px;font-weight:500;font-size:15px;white-space:nowrap}.ggb .logo{white-space:nowrap;flex-shrink:0}.ggb .wrap:has(>.hdr){max-width:1380px}@media(max-width:1600px){.ggb .nav{gap:14px;font-size:14.5px}}@media(max-width:1440px){.ggb .hdr .lock{zoom:.85}.ggb .nav{gap:11px;font-size:14px}}@media(max-width:1240px){.ggb .hdr .lock{zoom:.72}.ggb .logo{font-size:16px}.ggb .nav{gap:9px;font-size:13.5px}}
.ggb .nav a:hover{color:var(--g2)}
.ggb .lock{display:flex;flex-direction:column;align-items:flex-end;gap:5px}
.ggb .lock small{font-size:11px;color:var(--mut);font-weight:500}
.ggb .lrow{display:flex;align-items:center;gap:12px;padding:7px 14px;border-radius:14px;background:linear-gradient(135deg,#fff 0%,#eef0f2 50%,#dfe3e7 100%);border:1px solid #d9dee2;box-shadow:0 3px 10px rgba(0,0,0,.06)}
.ggb .lgg{height:30px;width:auto}
.ggb .lsp{font-size:10.5px;font-weight:800;letter-spacing:1.2px;line-height:1.2;color:#4a5158;text-align:center;padding:0 12px;border-left:1px solid #c7cdd2;border-right:1px solid #c7cdd2}
.ggb .lidp{height:22px;width:auto}
.ggb .burger{display:none;background:none;border:0;font-size:26px;line-height:1;color:var(--ink);cursor:pointer;padding:4px 6px}
.ggb .mnav{display:none}
.ggb .mnav.open{display:flex;flex-direction:column;gap:2px;background:#fff;border-radius:16px;padding:10px;margin-bottom:10px;box-shadow:0 8px 24px rgba(0,0,0,.08)}
.ggb .mnav a{padding:12px 14px;border-radius:10px;font-weight:600}
.ggb .mnav a:hover{background:#eef7ea}
/* flowing text */
.ggb .mq{position:relative;overflow:hidden;padding:12px 0;border-radius:999px;background:rgba(255,255,255,.75);border:1px solid rgba(26,91,216,.12);box-shadow:0 4px 18px rgba(20,33,61,.06);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);margin:4px 0 6px}
.ggb .mq__t{display:flex;width:max-content;align-items:center;gap:14px;animation:ggmq 40s linear infinite;white-space:nowrap}
.ggb .mq:hover .mq__t{animation-play-state:paused}
.ggb .mq .vi{font-size:17px;font-weight:700;background:linear-gradient(90deg,#E8335E,#FF9A00);-webkit-background-clip:text;background-clip:text;color:transparent}
.ggb .mq .en{font-size:16px;font-weight:500;color:#1A5BD8;opacity:.85}
.ggb .mq b{width:6px;height:6px;border-radius:50%;background:linear-gradient(135deg,#FF9A00,#1FA2FF);margin:0 18px;flex:none}
@keyframes ggmq{from{transform:translateX(0)}to{transform:translateX(calc(-50% - 7px))}}
@media (prefers-reduced-motion:reduce){.ggb .mq__t{animation:none}}
/* hero */
.ggb .hero{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:60px;align-items:center;padding:22px 0 40px}
.ggb .pic{position:relative;width:300px;max-width:100%;padding-top:10px}
.ggb .pic .arch{position:absolute;left:-22px;right:-22px;bottom:0;top:64px;border-radius:180px 180px 28px 28px;
  background:linear-gradient(160deg,#f3faef 0%,#dff0d4 55%,#c3e3ae 100%);box-shadow:0 16px 36px rgba(15,77,63,.18)}
.ggb .pic img{position:relative;width:100%;height:auto;display:block;filter:drop-shadow(0 8px 14px rgba(15,77,63,.18))}
.ggb .pic .tag{position:absolute;right:-34px;bottom:26px;background:#fff;border-radius:999px;padding:8px 14px;font-size:13px;font-weight:600;
  color:#14231e;box-shadow:0 8px 20px rgba(0,0,0,.12);white-space:nowrap}
.ggb .pic .tag b{color:#E8335E}
.ggb .tryline{font-weight:700;color:var(--g);margin-bottom:10px;font-size:15px;text-align:center}
.ggb .rwrap{display:flex;gap:14px;margin-bottom:6px}
.ggb .rbtn{flex:1;display:inline-flex;align-items:center;justify-content:center;padding:21px 16px;border-radius:16px;font-size:16.5px;font-weight:800;text-transform:uppercase;letter-spacing:.2px;white-space:nowrap;color:#fff!important;box-shadow:0 8px 20px rgba(0,0,0,.15);transition:transform .25s,box-shadow .25s}
.ggb .rbtn.ielts{background:linear-gradient(90deg,#FF9A00,#E8335E)}.ggb .rbtn.ielts:hover{background:linear-gradient(90deg,#E8335E,#FF9A00)}
.ggb .rbtn.toeic{background:linear-gradient(90deg,#1FA2FF,#1A5BD8)}.ggb .rbtn.toeic:hover{background:linear-gradient(90deg,#1A5BD8,#1FA2FF)}
.ggb .rbtn.vocab{background:linear-gradient(90deg,#1DB97A,#0E8A6A)}.ggb .rbtn.vocab:hover{background:linear-gradient(90deg,#0E8A6A,#1DB97A)}
.ggb .rbtn:hover{transform:scale(1.05);box-shadow:0 12px 26px rgba(0,0,0,.2)}
.ggb h1{font-size:40px;line-height:1.1;letter-spacing:-1px;font-weight:800;margin:24px 0 14px}
.ggb h1 em{font-style:normal;background:linear-gradient(90deg,#0f4d3f,#7fbf3f);-webkit-background-clip:text;background-clip:text;color:transparent}
.ggb .lead{font-size:18px;color:var(--mut);line-height:1.65}
.ggb .consult{display:inline-flex;align-items:center;margin-top:16px;padding:10px 18px;border-radius:999px;font-size:14px;font-weight:700;color:#fff!important;background:linear-gradient(90deg,#0f4d3f,#1f7a5c);box-shadow:0 6px 16px rgba(15,77,63,.22);transition:transform .2s}
.ggb .consult:hover{transform:translateY(-2px)}
/* sections */
.ggb .sec{padding:56px 0}
.ggb .head{margin-bottom:32px}
.ggb .head small{display:block;font-weight:700;color:var(--g2);font-size:13px;letter-spacing:.5px}
.ggb h2{font-size:36px;line-height:1.15;letter-spacing:-.8px;font-weight:800;margin-top:6px}
.ggb .grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.ggb .card{background:#fff;border-radius:24px;padding:12px;box-shadow:0 8px 24px rgba(0,0,0,.06);transition:transform .2s;display:block}
.ggb .card:hover{transform:translateY(-6px)}
.ggb .card img{border-radius:16px;width:100%}
.ggb .card h3{font-size:18px;font-weight:700;margin:14px 8px 4px}
.ggb .card span{display:inline-block;margin:0 8px 8px;color:var(--g2);font-weight:700;font-size:14px}
.ggb .wcard{position:relative;border-radius:24px;overflow:hidden;height:380px;box-shadow:0 10px 26px rgba(0,0,0,.1)}
.ggb .wcard img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.ggb .wcard:hover img{transform:scale(1.06)}
.ggb .wtx{position:absolute;left:0;right:0;bottom:0;padding:22px;color:#fff;background:linear-gradient(180deg,rgba(9,40,32,0) 0%,rgba(9,40,32,.82) 38%,rgba(9,40,32,.95) 100%)}
.ggb .wn{font-size:13px;font-weight:800;letter-spacing:2px;color:var(--lime)}
.ggb .wtx h3{font-size:19px;font-weight:700;margin:4px 0 8px;color:#fff}
.ggb .wtx p{font-size:14px;line-height:1.55;opacity:.92;color:#fff}
/* Khoảnh khắc tại GG – continuous flow, two rows in opposite directions, pause on hover */
.ggb .flow{overflow:hidden;margin:0 -24px 14px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 5%,#000 95%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 5%,#000 95%,transparent 100%)}
.ggb .ft{display:flex;gap:14px;width:max-content}
.ggb .ft img{height:210px;width:auto;max-width:none;border-radius:18px;box-shadow:0 6px 16px rgba(0,0,0,.08)}
.ggb .flow{overflow-x:auto;scrollbar-width:none}.ggb .flow::-webkit-scrollbar{display:none}
.ggb .galbox{position:relative}
.ggb .gnav,.ggb .gnav:focus{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:40px!important;height:40px!important;min-height:0!important;
  padding:0!important;margin:0!important;border:1px solid rgba(15,77,63,.12)!important;border-radius:50%!important;cursor:pointer;display:grid;place-items:center;
  background:rgba(255,255,255,.88)!important;color:#0f4d3f!important;font-size:0!important;line-height:0!important;letter-spacing:0!important;
  box-shadow:0 4px 14px rgba(0,0,0,.12);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);transition:background .2s,color .2s,transform .2s;outline:none}
.ggb .gnav svg{display:block}
.ggb .gnav:hover{background:#0f4d3f!important;color:#fff!important;transform:translateY(-50%) scale(1.06)}
.ggb .gprev{left:6px}.ggb .gnext{right:6px}
@media(max-width:760px){.ggb .gnav,.ggb .gnav:focus{width:34px!important;height:34px!important}.ggb .gnav svg{width:17px;height:17px}}
@keyframes ggflow{from{transform:translateX(0)}to{transform:translateX(calc(-50% - 7px))}}
@media (prefers-reduced-motion:reduce){.ggb .ft{animation:none}}
@media(max-width:760px){.ggb .ft img{height:150px}}
.ggb .gal{display:flex;gap:14px;overflow-x:auto;padding-bottom:8px;scroll-snap-type:x mandatory}
.ggb .gal img{height:260px;width:auto;max-width:none;border-radius:20px;scroll-snap-align:start}
/* courses + Ms. Khánh Bình (right) */
.ggb .cwrap{display:grid;grid-template-columns:1fr 320px;gap:60px;align-items:center}
.ggb .grid2c{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:660px}
.ggb .grid2c .card h3{margin-top:10px}
.ggb .pic2{justify-self:center;margin-top:60px}
.ggb .pic2 .tag{right:auto;left:-34px}
/* hero: headline on top, teachers both sides, buttons stacked in the middle */
.ggb .hero3{padding:26px 0 6px;text-align:center}
.ggb .hero3 h1{font-size:34px;margin:6px 0 8px}
.ggb .hero3 .lead{font-size:17px}
.ggb .trio{display:grid;grid-template-columns:260px minmax(0,500px);justify-content:center;gap:70px;align-items:end;margin-top:14px}
.ggb .trio .pic{width:260px}
.ggb .trio .pic .arch{top:52px;left:-16px;right:-16px}
.ggb .mid{display:flex;flex-direction:column;align-items:stretch;gap:16px;max-width:500px;width:100%;justify-self:center;align-self:center;padding-top:0;margin-top:-24px}
.ggb .mid .tryline{margin-bottom:0}
.ggb .mid .rbtn{flex:none;padding:24px 18px;font-size:21px;letter-spacing:.3px}
.ggb .mid .consult{align-self:center;margin-top:4px}
.ggb .picL .tag{right:-10px}
.ggb .picR .tag{right:auto;left:-10px}
/* Ms. Khánh Bình: her photo is framed closer (face 39% of width vs 26% for Ms. An My) → scale to 67% so faces match,
   keep heads level, fade her waist-cut softly into the arch */
.ggb .picR{display:flex;flex-direction:column;align-items:center;justify-content:flex-end}
.ggb .picR img{width:78%}
/* courses + Ms. Khánh Bình presenting them (right) */
.ggb .cwrap{display:grid;grid-template-columns:auto 300px;justify-content:center;gap:34px;align-items:center}
/* flat horizontal course cards next to Ms. Khánh Bình */
.ggb .cmain .grid2c{max-width:none;grid-template-columns:repeat(2,300px);gap:16px}
.ggb .grid2c .card{display:grid!important;grid-template-columns:120px 1fr;grid-template-rows:auto auto;align-items:center;column-gap:14px;padding:9px!important;border-radius:18px!important}
.ggb .grid2c .card img{grid-row:1/3;width:120px;height:90px;object-fit:cover;border-radius:10px!important}
.ggb .grid2c .card h3{align-self:end;margin:0!important;font-size:17px!important;line-height:1.25}
.ggb .grid2c .card span{align-self:start;margin:5px 0 0!important;font-size:14px!important}
.ggb .grid2c{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ggb .cmain h2{white-space:nowrap}
@media(max-width:760px){.ggb .cmain h2{white-space:normal}.ggb .cmain .grid2c{grid-template-columns:1fr}}
.ggb .grid2c .card{padding:9px;border-radius:20px}.ggb .grid2c .card img{border-radius:13px}
.ggb .grid2c .card h3{font-size:14px;margin:8px 4px 1px}.ggb .grid2c .card span{font-size:12px;margin:0 4px 4px}
.ggb .grid2c{gap:12px}.ggb .grid2c .card{padding:7px;border-radius:16px}.ggb .grid2c .card img{border-radius:10px}
.ggb .picC{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:300px;margin-top:70px}
.ggb .picC img{width:100%}
.ggb .picC .tag{right:auto;left:-14px}
/* contact boxes (Elementor containers with class ggb-box) */
body.page-id-1448 .ggb-row{max-width:1092px;margin:0 auto 64px!important;gap:28px}
body.page-id-1448 .ggb-box{background:#fff;border-radius:26px;box-shadow:0 8px 24px rgba(0,0,0,.06);--padding-top:34px!important;--padding-bottom:30px!important;--padding-left:34px!important;--padding-right:34px!important;padding:34px!important}
.ggb .boxh{font-size:30px;font-weight:800;letter-spacing:-.6px;margin-bottom:6px}
.ggb .boxp{color:var(--mut);font-size:15px}
.ggb .br{border-left:4px solid var(--lime);padding:6px 0 6px 14px;margin:16px 0;line-height:1.6;font-size:15px}
.ggb .br a{color:var(--g2);font-weight:700}
body.page-id-1448 .ggb-box .wpcf7 input:not([type=submit]),body.page-id-1448 .ggb-box .wpcf7 select,body.page-id-1448 .ggb-box .wpcf7 textarea{width:100%;padding:13px 14px;border-radius:12px;border:1px solid #dfe8e2;background:#fff;font-family:"Be Vietnam Pro",sans-serif;font-size:15px}
body.page-id-1448 .ggb-box .wpcf7 select{height:50px!important;min-height:50px;line-height:1.3;-webkit-appearance:menulist;color:#14231e}
body.page-id-1448 .ggb-box .wpcf7 input[type=submit]{width:100%;background:linear-gradient(90deg,#0f4d3f,#1f7a5c);color:#fff;border:0;border-radius:12px;padding:15px;font-weight:700;font-size:16px;font-family:"Be Vietnam Pro",sans-serif;cursor:pointer}
body.page-id-1448 .ggb-box .wpcf7 p{margin:0 0 12px}
/* floating contact buttons (chat plugin) – same animation, smaller */
body.page-id-1448 .wp-elce{transform:scale(.72);transform-origin:bottom right}
/* responsive */
@media(max-width:900px){.ggb .cwrap{grid-template-columns:1fr;gap:20px}.ggb .picC{justify-self:center;order:-1;margin-top:0;width:240px}.ggb .picC .tag{left:auto;right:-10px}}
@media(max-width:1024px){.ggb .nav{display:none}.ggb .burger{display:block}.ggb .grid4{grid-template-columns:1fr 1fr}}
@media(max-width:1024px){.ggb .trio{grid-template-columns:220px minmax(0,1fr);gap:28px}.ggb .trio .pic{width:220px}}
@media(max-width:760px){.ggb .trio{grid-template-columns:1fr 1fr;gap:14px}.ggb .mid{grid-column:1/-1;order:-1;padding-top:0;max-width:none}.ggb .trio .pic{width:100%;max-width:170px;justify-self:center}.ggb .pic .tag{font-size:11px;padding:6px 10px;right:-6px!important;left:auto!important;bottom:12px}.ggb .hero3 h1{font-size:27px}.ggb .mid .consult{align-self:center;font-size:12.5px;padding:10px 14px;white-space:nowrap}.ggb .trio .pic .arch{left:-6px;right:-6px}}
@media(max-width:760px){
 .ggb .lock small{display:none}.ggb .lsp{font-size:9px;padding:0 8px}.ggb .lgg{height:22px}.ggb .lidp{height:15px}.ggb .lrow{gap:8px;padding:6px 10px}
 .ggb .logo span{display:none}
 .ggb .hero{grid-template-columns:1fr;gap:26px}.ggb .hero .pic{order:2;justify-self:center}
 .ggb .rwrap{flex-direction:column}.ggb .rbtn{font-size:15px;padding:18px 16px}
 .ggb h1{font-size:30px}.ggb h2{font-size:26px}.ggb .lead{font-size:16px}
 .ggb .wcard{height:320px}.ggb .wgrid{grid-template-columns:1fr}
 body.page-id-1448 .ggb-row{flex-direction:column;margin:0 16px 48px!important}
 .ggb .wrap{padding:0 16px}}
/* phone fix 28/11 v2: each teacher sits beside what she presents */
@media(max-width:760px){
 .ggb .trio{grid-template-columns:128px minmax(0,1fr)!important;gap:12px!important;align-items:center!important;margin-top:12px}
 .ggb .trio .pic{width:128px!important;max-width:128px!important;justify-self:start;order:0}
 .ggb .trio .pic .arch{top:30px;left:-4px;right:-4px;border-radius:90px 90px 18px 18px}
 .ggb .mid{grid-column:auto!important;order:0!important;margin-top:0!important;gap:10px!important}
 .ggb .mid .tryline{font-size:12.5px;line-height:1.35}
 .ggb .mid .rbtn{font-size:14.5px!important;padding:13px 8px!important;white-space:normal!important;line-height:1.25;border-radius:14px}
 .ggb .mid .consult{white-space:normal!important;font-size:11.5px!important;padding:9px 10px!important;line-height:1.3;text-align:center}
 .ggb .pic .tag{font-size:10px!important;padding:4px 8px!important;bottom:6px!important;left:50%!important;right:auto!important;transform:translateX(-50%);white-space:nowrap}
 .ggb .cwrap{grid-template-columns:minmax(0,1fr) 140px!important;gap:6px 10px!important;align-items:center}
 .ggb .cwrap .cmain{display:contents}
 .ggb .cwrap .head{grid-column:1;grid-row:1;margin:0}
 .ggb .cwrap .head h2{font-size:23px}
 .ggb .picC{grid-column:2;grid-row:1;order:0!important;width:140px!important;margin:0!important;justify-self:end}
 .ggb .picC .arch{top:26px;left:-4px;right:-4px;border-radius:90px 90px 18px 18px}
 .ggb .cwrap .grid2c{grid-column:1/-1;grid-row:2;margin-top:10px}}
/* ===== CHRISTMAS 2026 (remove after the season: delete this block + XMAS bits) ===== */
.ggb .mid .rbtn{position:relative;overflow:visible}
.ggb .rbtn .hat{position:absolute;top:-24px;left:-16px;width:52px;height:auto;transform:rotate(-22deg);pointer-events:none;filter:drop-shadow(0 3px 4px rgba(0,0,0,.18))}
.ggb .mq2{overflow:hidden;padding:2px 0 4px;margin:0 0 2px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)}
.ggb .mq2__t{display:flex;width:max-content;align-items:center;gap:10px;animation:ggmq2 34s linear infinite;white-space:nowrap}
.ggb .mq2 span{font-size:14px;font-weight:700;color:#c62828;letter-spacing:.3px}
.ggb .mq2 span.v{color:#1b7a3a}
.ggb .mq2 i{font-style:normal;color:#9fc4e8;margin:0 14px;font-size:13px}
@keyframes ggmq2{from{transform:translateX(calc(-50% - 5px))}to{transform:translateX(0)}}
#gg-snow{position:fixed;inset:0;pointer-events:none;z-index:9990;overflow:hidden}
#gg-snow i{position:absolute;top:-30px;color:#fff;font-style:normal;line-height:1;text-shadow:0 0 2px #4f86c0,0 0 7px rgba(60,120,190,.65);animation:ggfall linear infinite}
@keyframes ggfall{0%{transform:translate(0,0) rotate(0)}50%{transform:translate(28px,55vh) rotate(180deg)}100%{transform:translate(-10px,110vh) rotate(360deg)}}
.ggb .rbtn.toeic .hat{left:auto;right:-16px;transform:rotate(22deg)}
/* Christmas Eve header */
html{overflow-x:clip}
.ggb .hdr{position:relative;isolation:isolate;padding:16px 0 22px;margin-bottom:12px}
.ggb .hsky{position:absolute;top:0;bottom:0;left:calc(50% - 50vw);width:100vw;z-index:-1;overflow:hidden;pointer-events:none;
 background:radial-gradient(1.5px 1.5px at 12% 30%,#fff9 50%,transparent),radial-gradient(1px 1px at 33% 18%,#fff8 50%,transparent),radial-gradient(1.5px 1.5px at 58% 26%,#fff7 50%,transparent),radial-gradient(1px 1px at 81% 14%,#fff9 50%,transparent),radial-gradient(1px 1px at 92% 40%,#fff7 50%,transparent),linear-gradient(180deg,#06122a 0%,#0d2547 65%,#173a63 100%)}
.ggb .hsky::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:12px;background:radial-gradient(28px 9px at 30px 12px,#f4f9ff 98%,transparent) 0 0/60px 12px repeat-x,linear-gradient(#0000 70%,#f4f9ff 70%)}
.ggb .hsky i{position:absolute;top:-14px;color:#fff;font-style:normal;line-height:1;text-shadow:0 0 4px rgba(255,255,255,.7);animation:gghsnow linear infinite}
@keyframes gghsnow{0%{transform:translate(0,0)}50%{transform:translate(12px,70px)}100%{transform:translate(-4px,150px)}}
.ggb .hdr .logo{background:#fff;padding:5px 16px 5px 6px;border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.25)}
.ggb .hdr .logo span{color:var(--g)}
.ggb .hdr .nav a{color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.4)}.ggb .hdr .nav a:hover{color:#ffd76a}
.ggb .hdr .lock small{color:#d8e4f5}
.ggb .hdr .burger{color:#fff}
@media (prefers-reduced-motion:reduce){.ggb .hsky i{animation:none;display:none}}
@media (prefers-reduced-motion:reduce){.ggb .mq2__t{animation:none}#gg-snow{display:none}}
/* SANTA SLEIGH 2026 */
.ggb .hsky .santa{position:absolute;top:8px;left:0;width:230px;height:67px;pointer-events:none;animation:ggsanta 16s linear infinite,ggbob 2.4s ease-in-out infinite;filter:drop-shadow(0 0 8px rgba(255,230,160,.35))}
.ggb .hsky .santa img{width:100%;height:100%;display:block}
@keyframes ggsanta{0%{transform:translateX(-260px)}100%{transform:translateX(100vw)}}
@keyframes ggbob{50%{margin-top:7px}}
@media (max-width:760px){.ggb .hsky .santa{width:160px;height:47px;top:4px}}
@media (prefers-reduced-motion:reduce){.ggb .hsky .santa{animation:none;left:58%}}
@media (max-width:760px){.ggb .rbtn .hat{width:36px;top:-17px;left:-11px}.ggb .mq2 span{font-size:12.5px}}
</style>
"""

msgs = [("Chào mừng bạn đến với GG Academy", "Welcome to GG Academy"), ("Luyện thi IELTS &amp; TOEIC - Đà Nẵng", "IELTS &amp; TOEIC prep - Da Nang"),
        ("GG Academy - Đối tác Bạc của IDP IELTS", "GG Academy - IDP IELTS Silver Partner"), ("Thực hành Reading miễn phí", "Free Reading practice")]
one = "".join(f'<span class="vi">{a}</span><span class="en">{b}</span><b></b>' for a, b in msgs)
NAV = [("Trang chủ", SITE), ("Về GG", SITE + "ve-gg/"), ("Khóa học", SITE + "khoa-hoc/"), ("Góc học viên", SITE + "goc-hoc-vien/"), ("Liên hệ", SITE + "lien-he/"), ("Kiến thức Quan trọng", SITE + "kien-thuc-quan-trong/")]
HAT = ('<svg class="hat" viewBox="0 0 64 56" aria-hidden="true">'
       '<path d="M8 44 C14 22 28 6 46 8 C56 9 60 18 58 30 C54 24 48 22 44 26 C38 32 40 40 40 44 Z" fill="#d62828"/>'
       '<path d="M46 8 C52 9 57 14 58 22 C54 18 50 17 46 18 Z" fill="#a51d1d" opacity=".55"/>'
       '<rect x="3" y="40" width="44" height="12" rx="6" fill="#fff" stroke="#e3e3e3"/>'
       '<circle cx="56" cy="32" r="6.5" fill="#fff" stroke="#e3e3e3"/></svg>')
xm = '<span>Merry Christmas</span><i>❄</i><span class="v">Giáng Sinh An Lành!</span><i>❄</i>'
XMAS_MQ = f'<div class="mq2" aria-hidden="true"><div class="mq2__t">{xm*4}{xm*4}</div></div>'
SNOW_JS = """<script>(function(){if(document.getElementById('gg-snow')||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var n=innerWidth<760?10:18,b=document.createElement('div');b.id='gg-snow';b.setAttribute('aria-hidden','true');
for(var i=0;i<n;i++){var f=document.createElement('i');f.textContent='\u2744';var z=11+Math.random()*10;
f.style.cssText='left:'+(Math.random()*100)+'%;font-size:'+z+'px;opacity:'+(.75+Math.random()*.25)+';animation-duration:'+(11+Math.random()*10)+'s;animation-delay:-'+(Math.random()*20)+'s';b.appendChild(f);}
document.body.appendChild(b);
(function(){var h=document.querySelector('.ggb .hsky');if(!h||h.querySelector('.santa'))return;var s=document.createElement('div');s.className='santa';s.setAttribute('aria-hidden','true');s.innerHTML='<img alt="" width="230" height="67" src="https://ggacademy.edu.vn/wp-content/uploads/2026/12/christmas-santa-sleigh.webp">';h.appendChild(s);})();
var h=document.querySelector('.ggb .hsky');if(h){for(var j=0;j<(innerWidth<760?16:34);j++){var e=document.createElement('i');e.textContent='\u2744';
e.style.cssText='left:'+(Math.random()*100)+'%;font-size:'+(7+Math.random()*7)+'px;opacity:'+(.6+Math.random()*.4)+';animation-duration:'+(5+Math.random()*5)+'s;animation-delay:-'+(Math.random()*10)+'s';h.appendChild(e);}}
})();</script>"""
nav = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV)

TOP = CSS + f"""
<div class="ggb"><div class="wrap">
  <div class="hdr"><div class="hsky" aria-hidden="true"></div>
    <a class="logo" href="{SITE}"><img src="{LOGO}" alt="GG Academy"><span>GG Academy</span></a>
    <nav class="nav">{nav}</nav>
    <div class="lock">
      <small>GG Academy tự hào là Đối tác Bạc của IDP IELTS</small>
      <div class="lrow"><img class="lgg" src="{LOGO}" alt="GG Academy"><span class="lsp">PROUD<br>SILVER PARTNER</span><img class="lidp" src="{IDP}" alt="IDP IELTS"></div>
    </div>
    <button class="burger" aria-label="Menu" onclick="this.closest('.ggb').querySelector('.mnav').classList.toggle('open')">☰</button>
  </div>
  <nav class="mnav">{nav}</nav>
  <div class="mq" aria-hidden="true"><div class="mq__t">{one}{one}</div></div>
  {XMAS_MQ}
  <div class="hero3">
    <h1>Chuyên gia đào tạo <em>IELTS &amp; TOEIC</em> <span style="white-space:nowrap">– Đà Nẵng</span></h1>
    <p class="lead">Học đúng lộ trình, tiến bộ thấy rõ sau từng bài kiểm tra.</p>
    <div class="trio">
      <div class="pic picL"><div class="arch"></div><img src="{TEACHER}" alt="Ms. An My – giáo viên IELTS 8.0 tại GG Academy" width="300" height="417"><span class="tag">Ms. An My · <b>IELTS 8.0</b></span></div>
      <div class="mid">
        <p class="tryline">Thực hành Reading miễn phí – làm bài ngay:</p>
        <a class="rbtn ielts" href="{IELTS_R}" target="_blank" rel="noopener">{HAT}Thực hành IELTS Reading</a>
        <a class="rbtn toeic" href="{TOEIC_R}" target="_blank" rel="noopener">{HAT}Thực hành TOEIC Reading</a>
        <a class="rbtn vocab" href="{SITE}vocabulary/">{HAT}Học từ vựng theo chủ đề</a>
        <a class="consult" href="#dang-ky">Đăng ký tư vấn &amp; kiểm tra trình độ miễn phí →</a>
      </div>
      {wotd.HTML}
    </div>
  </div>
</div></div>
"""

courses = [("IELTS", "ielts", "khoa-ielts-gg-academy-v3"), ("TOEIC", "toeic", "khoa-toeic-gg-academy-v3"),
           ("Tiếng Anh nền tảng", "tieng-anh-nen-tang", "khoa-tieng-anh-nen-tang-gg-academy"), ("Tiếng Anh giao tiếp", "tieng-anh-giao-tiep", "khoa-tieng-anh-giao-tiep-gg-academy")]
cards = "".join(f'<a class="card" href="{SITE}{slug}/"><img src="{UP}2026/11/{img}-768x573.webp" alt="Khóa {t} tại GG Academy" loading="lazy"><h3>{t}</h3><span>Xem khóa học →</span></a>' for t, slug, img in courses)
U7 = UP + "2026/07/"
why = [("01", "Giáo án chuyên biệt", "Nội dung học được xây dựng bài bản, bám sát mục tiêu IELTS, TOEIC và khả năng thực tế của học viên.", "10995F46-490A-4D1B-89E8-346C0A941183-768x432.jpg"),
       ("02", "Lộ trình học cá nhân hóa", "Mỗi học viên được định hướng lộ trình phù hợp với trình độ và mục tiêu, tối ưu thời gian và hiệu quả.", "Anh-lop-hoc-5-768x576.jpg"),
       ("03", "Giáo viên chuyên môn cao", "Đội ngũ giáo viên giàu kinh nghiệm, tận tâm đồng hành và hỗ trợ học viên trong suốt quá trình học.", "678372019_122177615342827053_8410014727153738113_n-768x512.jpg"),
       ("04", "Kiểm tra &amp; đánh giá định kỳ", "Tiến độ được theo dõi thường xuyên qua các bài kiểm tra và báo cáo kết quả rõ ràng.", "642363058_122169156638827053_8735848188789493176_n-768x523.jpg")]
wcards = "".join(f'<div class="wcard"><img src="{U7}{img}" alt="{t} – GG Academy" loading="lazy"><div class="wtx"><span class="wn">{n}</span><h3>{t}</h3><p>{d}</p></div></div>' for n, t, d, img in why)
_old_gal = ([
    "534836973_10233881429089740_5324093498214870339_n-768x645.jpg", "checkin-2-768x389.jpg", "651758060_122171275502827053_8445200270663743335_n-768x644.jpg",
    "643312759_122169156656827053_4748725800670468690_n-768x453.jpg", "606039464_122160754472827053_8052536866158104758_n-768x428.jpg"])

GAL_JS = """<script>(function(){
var box=document.querySelector('.ggb .galbox'); if(!box) return;
var rows=[].slice.call(box.querySelectorAll('.flow')), dir=[1,-1], speed=0.45, hold=0;
function half(r){return r.scrollWidth/2;}
function init(){rows.forEach(function(r,i){ if(dir[i]<0) r.scrollLeft=half(r); });}
function wrap(r){var h=half(r); if(r.scrollLeft>=h) r.scrollLeft-=h; else if(r.scrollLeft<=0) r.scrollLeft+=h;}
var acc=[0,0];
function tick(){ if(Date.now()>hold){ rows.forEach(function(r,i){ acc[i]+=speed*dir[i]; var st=Math.trunc(acc[i]); if(st){ r.scrollLeft+=st; acc[i]-=st; wrap(r);} }); } }
box.addEventListener('mouseenter',function(){hold=Infinity}); box.addEventListener('mouseleave',function(){hold=Date.now()+600});
box.addEventListener('touchstart',function(){hold=Date.now()+4000},{passive:true});
function jump(n){ hold=Date.now()+3500; rows.forEach(function(r,i){ r.scrollBy({left:n*360*(i?-1:1),behavior:'smooth'}); setTimeout(function(){wrap(r)},600); }); }
box.querySelector('.gprev').onclick=function(){jump(-1)}; box.querySelector('.gnext').onclick=function(){jump(1)};
if(matchMedia('(prefers-reduced-motion: reduce)').matches) speed=0;
var started=0; function start(){ if(started) return; started=1; init(); setInterval(tick,16); }
if(document.readyState==='complete') start(); else window.addEventListener('load',start); setTimeout(start,2500);
})();</script>"""

_m = json.load(open("/Users/nhan/bin/ggweb/gallery_moments.json"))
def _row(items):
    one = "".join(f'<img src="{x["url"]}" alt="Khoảnh khắc tại GG Academy" width="{x["w"]}" height="{x["h"]}" loading="lazy">' for x in items)
    return one + one  # twice for a seamless loop
gal = f'<div class="flow"><div class="ft ft1">{_row(_m[0::2])}</div></div><div class="flow"><div class="ft ft2">{_row(_m[1::2])}</div></div>'

MID = f"""
<div class="ggb">
 <div class="sec" style="padding-top:14px"><div class="wrap cwrap">
  <div class="cmain">
   <div class="head"><small>KHÓA HỌC</small><h2>Chọn khóa học phù hợp với bạn</h2></div>
   <div class="grid2c">{cards}</div>
  </div>
  <div class="pic picC"><div class="arch"></div><img src="{TEACHER2}" alt="Ms. Khánh Bình – giáo viên IELTS 8.0 tại GG Academy" width="300" height="285"><span class="tag">Ms. Khánh Bình · <b>IELTS 8.0</b></span></div>
 </div></div>
 <div class="sec" style="padding-top:8px"><div class="wrap">
  <div class="head"><small>VÌ SAO CHỌN GG</small><h2>Lý do nên học tiếng Anh tại GG Academy</h2></div>
  <div class="grid4 wgrid">{wcards}</div>
 </div></div>
 <div class="sec" style="padding-top:8px"><div class="wrap">
  <div class="head"><small>GÓC HỌC VIÊN</small><h2>Khoảnh khắc GG</h2></div>
  <div class="galbox">{gal}<button class="gnav gprev" type="button" aria-label="Lùi"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button class="gnav gnext" type="button" aria-label="Tới"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>
 </div></div>
</div>
""" + GAL_JS



FORM_HEAD = """<div class="ggb" id="dang-ky"><p class="boxh">Tư vấn khóa học miễn phí</p><p class="boxp" style="margin-bottom:18px">Đăng ký để được kiểm tra trình độ miễn phí và chọn khóa học phù hợp với mục tiêu của bạn.</p></div>"""
ADDR = """<div class="ggb"><p class="boxh">Địa chỉ liên hệ</p>
<div class="br"><b>GG1 · Tam Kỳ</b><br>08 Hồ Xuân Hương, P. Tam Kỳ, TP. Đà Nẵng<br>📞 <a href="tel:0357297730">0357 297 730</a></div>
<div class="br"><b>GG2 · Ngũ Hành Sơn</b><br>219 Nam Kỳ Khởi Nghĩa, P. Ngũ Hành Sơn, TP. Đà Nẵng<br>📞 <a href="tel:0365667730">0365 667 730</a></div>
<div class="br"><b>Hotline</b><br><a href="tel:0984351477">0984 351 477</a></div></div>"""

TOP = TOP + "<style>" + wotd.CSS + "</style>" + wotd.js() + STICKY + LANG + SNOW_JS


# Tabs on the SAME line as logo, IDP badge and flags above phone width (17/12/2026): everything shrinks, nothing wraps.
ONE_LINE = """<style>@media(min-width:761px) and (max-width:1220px){
html body .ggb .hdr{flex-wrap:nowrap!important;gap:10px!important}
html body .ggb .hdr .nav{display:flex!important;flex:0 0 auto;gap:9px!important;font-size:13px!important}
html body .ggb .hdr .burger,html body .ggb .mnav{display:none!important}
html body .ggb .hdr .nav a[href$="/kien-thuc-quan-trong/"]{padding:6px 10px!important}
html body .ggb .hdr .logo{font-size:14px!important;gap:6px;padding:4px 10px 4px 4px}
html body .ggb .hdr .logo img{height:32px!important;width:auto!important}
html body .ggb .hdr .lock{zoom:.68!important;margin-left:auto;flex:none}
html body .ggb .hdr .gglang img,html body .ggb .hdr .gglang svg{width:26px!important;height:auto!important}}
@media(min-width:761px) and (max-width:1060px){
html body .ggb .hdr>:not(.hsky){zoom:.86}
html body .ggb .hdr .nav{gap:7px!important;font-size:12.5px!important}
html body .ggb .hdr .lock{zoom:.56!important}}
@media(min-width:761px) and (max-width:920px){html body .ggb .hdr>:not(.hsky){zoom:.76}}
@media(min-width:761px) and (max-width:860px){html body .ggb .hdr{gap:6px!important}html body .ggb .hdr>:not(.hsky){zoom:.68}}</style>"""
TOP = TOP + ONE_LINE

# Header row centred on every screen (17/12/2026).
CENTER = """<style>
html body .ggb .hdr{justify-content:center!important}
html body .ggb .hdr>:not(.hsky){margin-left:0!important;margin-right:0!important}
@media(min-width:1221px){html body .ggb .hdr{gap:32px!important}}</style>"""
TOP = TOP + CENTER

# Tapping pointer on the yellow tab, HOMEPAGE ONLY (19/12/2026).
POINTER = r"""<style>
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]{position:relative}
:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]:not(.on)::after{content:"";position:absolute;right:-9px;bottom:-12px;width:26px;height:26px;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-2 -2 28 28'%3E%3Cg transform='rotate(-28 12 12)'%3E%3Cpath d='M9 11V4.3a1.7 1.7 0 013.4 0V10l5.3 1c1.4.3 2.3 1.6 2.1 3l-.8 5.6c-.2 1.4-1.4 2.4-2.9 2.4h-5c-.9 0-1.8-.4-2.4-1.1L4.3 15.9c-.7-.9-.6-2 .2-2.6.8-.6 1.9-.5 2.6.3L9 15.6z' fill='%23fff' stroke='%23111' stroke-width='1.5' stroke-linejoin='round'/%3E%3Cpath d='M12.4 10v3.5M15 10.6v3.2M17.6 11v3' fill='none' stroke='%23111' stroke-width='1.1' stroke-linecap='round'/%3E%3C/g%3E%3C/svg%3E") center/contain no-repeat;pointer-events:none;z-index:5;animation:ggtap 1.1s ease-in-out infinite}
@keyframes ggtap{0%,100%{transform:translate(5px,6px)}50%{transform:translate(-3px,-1px)}}
@media (prefers-reduced-motion:reduce){:is(.ggb,.ggb-site,.ggs) a[href$="/kien-thuc-quan-trong/"]::after{animation:none}}
</style>"""
TOP = TOP + POINTER

def W(i, html): return {"id": i, "elType": "widget", "widgetType": "html", "isInner": False, "elements": [], "settings": {"html": html}}
def C(i, els, **st):
    base = {"content_width": "full", "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}}
    base.update(st)
    return {"id": i, "elType": "container", "isInner": False, "settings": base, "elements": els}

data = [
    C("b100001", [W("b100002", TOP)]),
    C("b100003", [W("b100004", MID)]),
    C("b100005", [
        C("b100006", [W("b100007", FORM_HEAD),
                      {"id": "b100008", "elType": "widget", "widgetType": "shortcode", "isInner": True, "elements": [],
                       "settings": {"shortcode": '[contact-form-7 id="4abd155" title="Đăng ký nhận tư vấn"]'}}],
          css_classes="ggb-box", content_width="full"),
        C("b100009", [W("b100010", ADDR)], css_classes="ggb-box", content_width="full"),
    ], flex_direction="row", css_classes="ggb-row", flex_gap={"unit": "px", "size": 28, "column": "28", "row": "28"}),
]
for d in data[2]["elements"]: d["isInner"] = True

if __name__ == "__main__":
    meta = {"_elementor_data": json.dumps(data, ensure_ascii=False),
            "ast-main-header-display": "disabled", "ast-hfb-above-header-display": "disabled",
            "ast-hfb-below-header-display": "disabled", "ast-hfb-mobile-header-display": "disabled",
            "theme-transparent-header-meta": "disabled"}
    wp.call("POST", "pages/1448", {"meta": meta})
    wp.call("DELETE", "elementor/v1/cache")
    print("pushed design B to page 1448")
