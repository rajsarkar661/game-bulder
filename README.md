# Game Builder

## এখন কী করবে

1. [game code](./game%20code/) খুলে Add file → Upload files থেকে AI Studio-এর একটি ZIP আপলোড করো। শুধু নিজের বিশ্বস্ত প্রোজেক্ট ব্যবহার করো। গোপন কী বা পাসওয়ার্ড আপলোড কোরো না।
2. [app-icon](./app-icon/) ফোল্ডারের ভিতরে **icon.png** নামে একটি বর্গাকার PNG আপলোড করো। 1024×1024 ভালো। ছবির মূল অংশ মাঝখানে রাখো। এখানে PNG থাকলে সেটিই আগে নেওয়া হবে। পুরোনো icon.png ফোল্ডারও চলবে। দুই জায়গাতেই ছবি না দিলে ডিফল্ট আইকন থাকবে।
3. [app details](./app%20details/) খুলে পেন্সিল দিয়ে তিনটি ফাইল সম্পাদনা করো। প্রতিটি পরিবর্তন Commit changes দিয়ে সেভ করো।

| ফাইল | উদাহরণ | নিয়ম |
|---|---|---|
| app name.txt | Colour Bus Rush | ফোনে এই নাম দেখাবে |
| package name.txt | com.rajsarkar.colourbusrush | নিজের আলাদা প্যাকেজ দাও। আপডেটে একই রাখো। প্রতিটি অংশ ছোট ইংরেজি অক্ষর দিয়ে শুরু করো। Java keyword এড়াও। |
| version code.txt | 1 | শুধু পূর্ণসংখ্যা ১ থেকে ২১০০০০০০০০ পর্যন্ত ইংরেজি অঙ্কে। আগের প্রকাশিত কোডের চেয়ে বড় দাও। |

4. [Build Android](https://github.com/rajsarkar661/game-bulder/actions/workflows/android.yml) → Run workflow → main → Run workflow চাপো। রান শেষ হলে Artifacts → Android থেকে test.apk পাবে। unsigned.aab Play Console-এ দিও না। 

## নতুন অ্যাপের জন্য একবার সাইনিং চালু করো

[Actions secrets](https://github.com/rajsarkar661/game-bulder/settings/secrets/actions) → New repository secret চাপো।

- Name ঘরে `SIGNING_PASSWORD` লেখো।
- Secret ঘরে পাসওয়ার্ড ম্যানেজার দিয়ে তৈরি অন্তত ২০ অক্ষরের র‍্যান্ডম ইংরেজি অক্ষর ও সংখ্যার পাসওয়ার্ড দাও। স্পেস দিও না। পাসওয়ার্ডটি নিজের কাছে নিরাপদে রেখে Add secret চাপো। চ্যাটে পাঠিও না।
- এবার বিল্ড চালাও। প্রথমবার নতুন upload.jks তৈরি হবে। GitHub Actions-কে main-এ লেখার অনুমতি থাকতে হবে। ব্যাকআপ সেভ না হলে সাইনিং থামবে।
- Artifacts → Signed-AAB থেকে signed.aab নাও। প্রথমবার [এনক্রিপ্ট করা ব্যাকআপ](./signing-backup/upload.jks.enc) ডাউনলোড করে আলাদা নিরাপদ জায়গায় রাখো। রিপোতে শুধু এনক্রিপ্ট করা কপি থাকবে। পাসওয়ার্ড আর এই ফাইল দুটোই দরকার। কোনোটাই বদলাবে না বা মুছবে না। এই রিপোর সব নতুন বিল্ড একই কী ব্যবহার করবে।
- জরুরি প্রয়োজনে OpenSSL দিয়ে নিজের কম্পিউটারে ব্যাকআপ খোলো। নিচের কমান্ড চালিয়ে পাসওয়ার্ড দাও। alias হলো upload এবং দুই পাসওয়ার্ড একই। খোলা .jks কখনও আপলোড কোরো না।

```
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -in upload.jks.enc -out upload.jks
```

## আগে প্রকাশিত অ্যাপ

আগের নিবন্ধিত কী ব্যবহার করো। নতুন কী দিয়ে পুরোনো অ্যাপ আপডেট কোরো না। আগে থেকে KEYSTORE_BASE64, STORE_PASSWORD, KEY_ALIAS ও KEY_PASSWORD সেট করা থাকলে সেগুলোই অগ্রাধিকার পাবে। কোনো secret না থাকলে শুধু টেস্ট APK ও unsigned AAB পাবে।

## সমস্যা হলে

Actions-এর লাল ধাপ খুলে প্রথম error দেখো। package.json থাকলে npm run build থেকে dist, build অথবা out ফোল্ডারে index.html তৈরি হতে হবে। একটিমাত্র ওয়েব প্রোজেক্ট রাখো। প্যাকেজ ছাড়া সাধারণ HTML হলে index.html-এর পাশে প্রয়োজনীয় ফাইল রাখো। ব্রাউজারে চলা ফাইলগুলোই Android অ্যাপে যায়। সার্ভার, গোপন Gemini API key, Firebase native config বা AdMob নিজে থেকে যুক্ত হয় না। প্রকাশের আগে ফোনে পরীক্ষা করো।
