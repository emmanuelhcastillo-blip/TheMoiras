package com.castle.themoiras;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** TheMoiras — Cloto hila en vivo: puente de búsqueda real (GDELT + DuckDuckGo),
 *  degradable sin red. La medición y el registro viven en la interfaz. */
public class MainActivity extends Activity {
    private WebView web;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        web.setWebViewClient(new WebViewClient());
        web.addJavascriptInterface(new Puente(), "Hilo");
        web.setBackgroundColor(0xFF0B0906);
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }

    @Override public void onBackPressed() {
        if (web.canGoBack()) web.goBack(); else super.onBackPressed();
    }

    public class Puente {
        /** Búsqueda en vivo asíncrona; responde vía window.__hilo(id, json). */
        @JavascriptInterface
        public void buscar(final String consulta, final String id) {
            new Thread(() -> {
                JSONArray out = new JSONArray();
                String aviso = "";
                try { gdelt(consulta, out); } catch (Exception e) { aviso += "GDELT:" + e.getClass().getSimpleName() + " "; }
                try { duck(consulta, out); } catch (Exception e) { aviso += "DDG:" + e.getClass().getSimpleName(); }
                final String payload = out.toString();
                final String av = aviso;
                runOnUiThread(() -> web.evaluateJavascript(
                    "window.__hilo&&window.__hilo(" + JSONObject.quote(id) + "," + payload + "," + JSONObject.quote(av) + ")", null));
            }).start();
        }

        private String get(String url) throws Exception {
            HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
            c.setConnectTimeout(7000); c.setReadTimeout(9000);
            c.setRequestProperty("User-Agent", "TheMoiras/0.2 (forecasting research)");
            StringBuilder sb = new StringBuilder();
            try (BufferedReader r = new BufferedReader(new InputStreamReader(c.getInputStream(), StandardCharsets.UTF_8))) {
                String l; while ((l = r.readLine()) != null) sb.append(l).append('\n');
            }
            return sb.toString();
        }

        private void gdelt(String q, JSONArray out) throws Exception {
            String url = "https://api.gdeltproject.org/api/v2/doc/doc?query="
                + URLEncoder.encode(q, "UTF-8")
                + "&mode=artlist&maxrecords=12&format=json&sort=datedesc&timespan=7d";
            JSONObject j = new JSONObject(get(url));
            JSONArray arts = j.optJSONArray("articles");
            if (arts == null) return;
            for (int i = 0; i < arts.length() && out.length() < 12; i++) {
                JSONObject a = arts.getJSONObject(i);
                JSONObject o = new JSONObject();
                o.put("texto", a.optString("title"));
                o.put("fuente", "GDELT · " + a.optString("domain"));
                o.put("fecha", a.optString("seendate"));
                o.put("url", a.optString("url"));
                if (o.getString("texto").length() > 12) out.put(o);
            }
        }

        private void duck(String q, JSONArray out) throws Exception {
            String html = get("https://html.duckduckgo.com/html/?q=" + URLEncoder.encode(q, "UTF-8"));
            Matcher t = Pattern.compile("class=\"result__a\"[^>]*>(.*?)</a>", Pattern.DOTALL).matcher(html);
            Matcher r = Pattern.compile("class=\"result__snippet\"[^>]*>(.*?)</a>", Pattern.DOTALL).matcher(html);
            int n = 0;
            while (t.find() && r.find() && n < 6) {
                JSONObject o = new JSONObject();
                o.put("texto", limpia(t.group(1)) + " — " + limpia(r.group(1)));
                o.put("fuente", "web · DuckDuckGo");
                o.put("fecha", "");
                o.put("url", "");
                out.put(o); n++;
            }
        }

        private String limpia(String s) {
            return s.replaceAll("<[^>]+>", "").replace("&amp;", "&").replace("&quot;", "\"")
                    .replace("&#x27;", "'").trim();
        }
    }
}
