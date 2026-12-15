# Static site served by nginx (Coolify: Build Pack = Dockerfile, port 80).
# IndexNow key file (be1d871ef90f463a879e254e787991f8.txt) is the key Bing Webmaster Tools generated.
# Only site files go into the image: each COPY below names them. Repo files
# (Dockerfile, nginx.conf, tools/, docs/, supabase/, .work/, *.md, *.py) stay out.
FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html site.css site.js consent.js robots.txt llms.txt sitemap.xml BingSiteAuth.xml be1d871ef90f463a879e254e787991f8.txt /usr/share/nginx/html/
COPY *.png *.jpg /usr/share/nginx/html/
COPY space-echo-re-201-panel /usr/share/nginx/html/space-echo-re-201-panel
COPY chorus-echo-re-301-panel /usr/share/nginx/html/chorus-echo-re-301-panel
COPY mpc2000xl-enclosure /usr/share/nginx/html/mpc2000xl-enclosure
COPY makers /usr/share/nginx/html/makers
COPY parts /usr/share/nginx/html/parts
COPY waitlist /usr/share/nginx/html/waitlist
COPY privacy /usr/share/nginx/html/privacy
# Fail the build if anything that is not a site file slipped in.
RUN cd /usr/share/nginx/html && rm -f 50x.html \
 && bad=$(find . -type f ! \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.png' -o -name '*.jpg' -o -name '*.xml' -o -name 'robots.txt' -o -name 'llms.txt' -o -name 'be1d871ef90f463a879e254e787991f8.txt' \)) \
 && if [ -n "$bad" ]; then echo "Unexpected files in image: $bad"; exit 1; fi
EXPOSE 80
