package com.cafe.sim;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import com.chaquo.python.*;
import com.chaquo.python.android.AndroidPlatform;

public class MainActivity extends Activity {
  private PyObject py;
  private WebView web;
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    if (!Python.isStarted()) Python.start(new AndroidPlatform(this));
    py = Python.getInstance().getModule("bridge");
    web = new WebView(this);
    web.getSettings().setJavaScriptEnabled(true);
    web.setWebChromeClient(new WebChromeClient());
    web.addJavascriptInterface(this, "Game");
    web.setFitsSystemWindows(true);
    setContentView(web);
    web.loadUrl("file:///android_asset/index.html");
  }
  @JavascriptInterface public String init() { return py.callAttr("init", getFilesDir().getPath()).toString(); }
  @JavascriptInterface public String call(String c, String a) { return py.callAttr("call", c, a).toString(); }
  @Override protected void onPause() { super.onPause(); web.onPause(); web.pauseTimers(); py.callAttr("save"); }
  @Override protected void onResume() { super.onResume(); web.onResume(); web.resumeTimers(); }
}
