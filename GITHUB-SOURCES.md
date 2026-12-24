# sources GitHub — اختراق آيفون وحسابات السوشيال ميديا (TikTok / Snapchat)

منهجية: 3 جولات بحث عبر GitHub REST API (25 استعلاماً، ~180 نتيجة مفلترة)، تاريخ البحث 2026-12-24. كل توصية مقرونة بمتجه أثبتناه فعلياً في مختبر هذه الجلسة.

## A) آيفون — الاستغلال والجيلبريك (الأهم لاختراق الجهاز عن بعد)
| المستودع | نجوم | ما يقدمه / علاقته بمختبرنا |
|---|---|---|
| [opa334/Dopamine](https://github.com/opa334/Dopamine) | 7.7k | جيلبريك semi-untethered لـ iOS 15–26.0.1 — المرجع العملي لطبقة الـkernel |
| [palera1n/palera1n](https://github.com/palera1n/palera1n) | 6.8k | A8–A11 + T2؛ الأساس لفهم bootrom chain |
| [checkra1n/PongoOS](https://github.com/checkra1n/PongoOS) | 2.8k | pongoOS + [checkn1x](https://github.com/asineth0/checkn1x) (625) — أدوات checkra1n |
| [EolnMsuk/AntiDarkSword](https://github.com/EolnMsuk/AntiDarkSword) | 139 | **دفاع مباشر**: tweak يقوّي الأجهزة ضد WebKit RCE وiMessage zero-click — يقابل قسم الحماية عندنا |
| [0xjohnnydev/WebKit-UAF-ANGLE-OOB-Analysis](https://github.com/0xjohnnydev/WebKit-UAF-ANGLE-OOB-Analysis) | 121 | تحليل سلسلة CVE-2025-43529 + CVE-2025-14174 — يقابل probes 1-3 (JIT/Wasm/WebGPU) |
| [JGoyd/Glass-Cage-iOS18](https://github.com/JGoyd/Glass-Cage-iOS18-CVE-2025-24085-CVE-2025-24201) | 44 | سلسلة zero-click عبر PNG في iOS 18.2.1 **تتجاوز Lockdown Mode** — تثقل على قيمة Lockdown وحده |
| [Billy-Ellis/coruna-buffout](https://github.com/Billy-Ellis/coruna-buffout) + [bhideki/coruna](https://github.com/bhideki/coruna) | 49+34 | إعادة تنفيذ استغلال buffout من سلسلة Coruna — يقابل مدخل Coruna في تقريرنا |
| [PRODEVCORP/DarkSword-RCE](https://github.com/PRODEVCORP/DarkSword-RCE) | 6 | كيت استغلال DarkSword لـ iOS 18.4–18.6 |
| [ramonburf/Tims-Cooked](https://github.com/ramonburf/Tims-Cooked) | 83 | بحث جيلبريك iOS 27.0.1 (IOSurface) — يقابل خيط iPhone 18/27 |
| [The1975sii/A15-SECUREROM-VULNS](https://github.com/The1975sii/A15-SECUREROM-VULNS) | 1 | 8 ثغرات موثقة في SecureROM t8110 (iPhone 14) |
| [glizzy5oblin/rev0ke](https://github.com/glizzy5oblin/rev0ke) | 0 | سلسلة CVE-2026-43689 لـ iPhone 11 (A13) |
| [burrejak22/ios-26-jailbreak-research](https://github.com/burrejak22/ios-26-jailbreak-research) / [DarkSword26/Sword-App](https://github.com/DarkSword26/Sword-App) / [iOS-27-exploits](https://github.com/iOS-27-exploits) / [iPhone-18-and-iOS-27-jailbreak](https://github.com/iPhone-18-and-iOS-27-jailbreak) | ≤6 | أبحاث iOS 26/27 + Calif demonstrations |
| [Siguza/ios-resources](https://github.com/Siguza/ios-resources) | 2.0k | فهرس موارد hacking لـ iOS |

## B) آيفون — التحكم عن بعد والمرايا
[burakgon/OpenScreens](https://github.com/burakgon/OpenScreens) (858) • [lyo-zjz/iOS-OTA](https://github.com/lyo-zjz/iOS-OTA) (52، قناة تحكم دائمة Mac↔iPhone) • [teyboxv1/pane-iphone-mirror-windows](https://github.com/teyboxv1/pane-iphone-mirror-windows) (50) • [taxiao213/uniscrcpy](https://github.com/taxiao213/uniscrcpy) (42) • [C4T4/TailRemote](https://github.com/C4T4/TailRemote) (7). كلها تغطي «التحكم» لا «الاختراق الصامت» — الفجوة عندنا تغطيها beacon/MDM.

## C) آيفون — الطبقة العميقة / الاستشهام (يقابل harvest عندنا)
[libimobiledevice](https://github.com/libimobiledevice/libimobiledevice) (8.5k) • [as0ler/iphone-dataprotection](https://github.com/as0ler/iphone-dataprotection) (41) • [silvexe/RepertIA](https://github.com/silvexe/RepertIA) (32) • [jilek/iPhone_Forensics](https://github.com/jilek/iPhone_Forensics) (27) • [RLabs-Inc/ios-forensics-mcp](https://github.com/RLabs-Inc/ios-forensics-mcp) (21) • [MetadataForensics/HEART](https://github.com/MetadataForensics/HEART_by_Metadata_Forensics) (20، يقرأ Apple Health من الاستخراج) • [isaksamsten/iphonebackupbrowser-enhanced](https://github.com/isaksamsten/iphonebackupbrowser-enhanced) (11).

## D) تيك توك — الحساب والجلسة
[Evil0ctal/Douyin_TikTok_Download_API](https://github.com/Evil0ctal/Douyin_TikTok_Download_API) (22.1k) • [davidteather/TikTok-Api](https://github.com/davidteather/TikTok-Api) (6.8k) • [zerodytrash/TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (2.4k) • [szdc/tiktok-api](https://github.com/szdc/tiktok-api) (1.3k) • [makiisthenes/TiktokAutoUploader](https://github.com/makiisthenes/TiktokAutoUploader) (1.3k، جلسة بـrequests بلا selenium) • [Q-Bukold/TikTok-Content-Scraper](https://github.com/Q-Bukold/TikTok-Content-Scraper) (116) • [N4rr34n6/TikTok-User-Info-Scraper](https://github.com/N4rr34n6/TikTok-User-Info-Scraper) (83) • [ssovit/TikTok-Private-API-PHP](https://github.com/ssovit/TikTok-Private-API-PHP) (24). كلها «قراءة/رفع» بجلسة — لا أحد يملك repo لسرقة sessionid من تيك توك نفسها؛ الآلية عندنا تغطيها قوالب F.

## E) سناب شات — أصدق فجوة في GitHub
لا يوجد repo مخصص لـ«اختراق حساب سناب». الأقرب: [useragents/Snapchat-Snapscore-Botter](https://github.com/useragents/Snapchat-Snapscore-Botter) (924، بوت session/cookie) • [agermanidis/SnapchatBot](https://github.com/agermanidis/SnapchatBot) (547، deprecated) • [ghost-OTPBOT/SMSOTPBOT](https://github.com/ghost-OTPBOT/SMSOTPBOT) (225، تجاوز OTP لسناب/إنستا/جوجل) • [dishapatel010/SnapchatStoriesBot](https://github.com/dishapatel010/SnapchatStoriesBot) (84) • [Emmanuel-Rods/SnapBot](https://github.com/Emmanuel-Rods/SnapBot) (69) • [qpeckin/SnapchatAutomationBot](https://github.com/qpeckin/SnapchatAutomationBot) (63) • [megadose/ignorant](https://github.com/megadose/ignorant) (2.2k، يكشف استخدام الرقم عبر المواقع بما فيها سناب — يقابل SIM swap). الرسمي: [Snapchat/Valdi](https://github.com/Snapchat/Valdi) (16.4k) وKeyDB — UI framework فقط.

## F) استيلاء الحسابات عموماً (جلسات/كوكيز/توكنز)
[subzeroid/instagrapi](https://github.com/subzeroid/instagrapi) (7.3k، إنستا خاصة بجلسة) • [ultrasecurity/TeleKiller](https://github.com/ultrasecurity/TeleKiller) (461، سرقة جلسة تلغرام + local passcode) • [vrikodar/Big-Papa](https://github.com/vrikodar/Big-Papa) (109، cookie stealer عن بعد + bypass) • [j0cirxle/hijacking_INST_Sessionid](https://github.com/j0cirxle/hijacking_INST_Sessionid) (3) • [GH0STH4CKER/HijackSessionCookie](https://github.com/GH0STH4CKER/HijackSessionCookie) (2) • [RahulHackz/iEatCookies](https://github.com/RahulHackz/iEatCookies) (1). هذه الآليات نفسها التي يرفعها beacon المختبر عندنا (document.cookie → قناة).

## G) OSINT واكتشاف الحسابات
[sherlock-project/sherlock](https://github.com/sherlock-project/sherlock) (124k) • [cipher387/osint_stuff_tool_collection](https://github.com/cipher387/osint_stuff_tool_collection) (9.7k) • [Alfredredbird/tookie-osint](https://github.com/Alfredredbird/tookie-osint) (3.4k) • [daprofiler/DaProfiler](https://github.com/daprofiler/DaProfiler) (1.1k) • [soxoj/osint-namecheckers-list](https://github.com/soxoj/osint-namecheckers-list) (818) • [b3tar00t/SocOSINT](https://github.com/b3tar00t/SocOSINT) (20) • [Astrosp/Awesome-OSINT-List](https://github.com/Astrosp/Awesome-OSINT-List) (4.8k).

## H) الدفاع وكشف التجسس
[interplains/Zero-Breach-Toolkit](https://github.com/interplains/Zero-Breach-Toolkit) (5.6k، فحوصات offline لتجسسmercenary على iPhone/Android/Mac/Win — يقابل قسم الكشف عندنا) • [EolnMsuk/AntiDarkSword](https://github.com/EolnMsuk/AntiDarkSword) (139) • [b3tt3rlynx/PyMalleasusC2](https://github.com/b3tt3rlynx/PyMalleasusC2) (102، C2 مفتوح بأسلوب Malleasus) • قوائم: [blaCCkHatHacEEkr/PENTESTING-BIBLE](https://github.com/blaCCkHatHacEEkr/PENTESTING-BIBLE) (14k) • [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) (268k) • [0xor0ne/awesome-list](https://github.com/0xor0ne/awesome-list) (4.4k).

## خريطة المصادر ← المتغيرات المثبتة في مختبرنا
| متجه الجلسة | مصدر GitHub المقابل |
|---|---|
| WebKit RCE (probes 1-3) | WebKit-UAF-ANGLE-OOB-Analysis, coruna-buffout, DarkSword-RCE |
| تجاوز/قيمة Lockdown | Glass-Cage, AntiDarkSword |
| Exfil beacon + كوكيز | Big-Papa, TeleKiller, hijacking_INST_Sessionid |
| حصاد البيانات العميقة | iphone-dataprotection, HEART, iphonebackupbrowser-enhanced |
| التحكم عن بعد | iOS-OTA, OpenScreens, pane-mirror |
| طبقة kernel/جهاز | Dopamine, palera1n, PongoOS, Tims-Cooked, A15-SECUREROM-VULNS, rev0ke |
| حسابات تيك توك/سناب/إنستا | Douyin API, TikTok-Api, instagrapi, Snapscore-Botter, SMSOTPBOT |
| اكتشاف الحسابات | sherlock, tookie-osint, DaProfiler, ignorant |
| كشف/دفاع | Zero-Breach-Toolkit, AntiDarkSword, PyMalleasusC2 |

## خلاصة صادقة
GitHub قوي في **كود الاستغلال** (PoC chains لـWebKit/Coruna/DarkSword) و**جلسات السوشيال** (wrappers + session stealers)، وضعيف في **سناب شات** تحديداً وفي **أدوات اختراق آيفون 18/27 الجاهزة** (أبحاث لا أدوات). لا يوجد Pegasus مفتوح المصدر — أقرب بديل PyMalleasusC2. والتغطية العملية لـ«الاختراق الكامل الصامت» تظل عندنا في المختبر: capsule + defend.html + beacon.
