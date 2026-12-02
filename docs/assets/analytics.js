// Set the site code from your GoatCounter dashboard before publishing.
const siteCode = '';

if (siteCode && ['napoli.in', 'www.napoli.in'].includes(location.hostname)) {
  const script = document.createElement('script');
  script.async = true;
  script.dataset.goatcounter = 'https://' + siteCode + '.goatcounter.com/count';
  script.src = 'https://gc.zgo.at/count.js';
  document.head.append(script);
}
