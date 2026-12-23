// Wireless Remote for the Antenna Switch - ESP32-C3 firmware
// https://github.com/W5TSU/Remote-Antenna-Switch   License: CC BY-SA 4.0
//
// Board: "ESP32C3 Dev Module" with "USB CDC On Boot: Enabled".
// No extra libraries are needed. See ../../BUILD.md for how to program it.

#include <ESPmDNS.h>
#include <Preferences.h>
#include <Update.h>
#include <WebServer.h>
#include <WiFi.h>

#include "pages.h"
#include "selector.h"

static const char VERSION[] = "1.0";
static const char HOSTNAME[] = "antenna-switch";      // http://antenna-switch.local
static const char SETUP_PASSWORD[] = "antennaswitch";  // for the setup network only

// Pins, from the schematic. Index 0 is not used.
static const int RELAY_PIN[7] = {-1, 4, 5, 6, 7, 10, 3};
static const int PIN_WIFI_LED = 1;
static const int PIN_VSENSE = 0;
static const int PIN_BOOT = 9;

static const float VSENSE_RATIO = (100.0 + 18.0) / 18.0;  // R12 and R13
static const float MIN_VOLTS = 9.5;                       // the relays need 8.4 V
static const unsigned long RESET_HOLD_MS = 5000;

static Selector selector;
static WebServer server(80);
static Preferences prefs;
static String controlKey;
static bool setupMode = false;
static bool updateOk = false;
static String updateError;

static void writeRelay(int antenna, bool on) { digitalWrite(RELAY_PIN[antenna], on ? HIGH : LOW); }
static void waitMs(unsigned ms) { delay(ms); }

static float supplyVolts() {
  uint32_t sum = 0;
  for (int i = 0; i < 16; i++) sum += analogReadMilliVolts(PIN_VSENSE);
  return sum / 16 / 1000.0 * VSENSE_RATIO;
}

// ---- Replies ----

static void sendJson(int code, const String &body) {
  server.sendHeader("Cache-Control", "no-store");
  server.send(code, "application/json", body);
}

static void sendError(int code, const char *text) { sendJson(code, String("{\"error\":\"") + text + "\"}"); }

static void sendStatus() {
  String s = "{\"antenna\":" + String(selector.current()) + ",\"antennas\":" + String(selector.count()) +
             ",\"volts\":" + String(supplyVolts(), 1) + ",\"wifi_dbm\":" + String(WiFi.RSSI()) +
             ",\"uptime_s\":" + String(millis() / 1000) + ",\"version\":\"" + VERSION + "\"}";
  sendJson(200, s);
}

static void sendPage(const char *body) {
  server.sendHeader("Cache-Control", "no-store");
  server.setContentLength(CONTENT_LENGTH_UNKNOWN);
  server.send(200, "text/html", "");
  server.sendContent_P(STYLE);
  server.sendContent_P(body);
  server.sendContent("");
}

// Every change needs the control key in an X-Key header. Other web sites cannot send
// that header, so a page you visit cannot switch your antennas.
static bool keyOk() { return controlKey.length() >= 8 && server.header("X-Key") == controlKey; }

static bool requireKey() {
  if (keyOk()) return true;
  delay(300);  // slows down guessing
  sendError(401, "Wrong or missing control key");
  return false;
}

// ---- Normal mode ----

static void handleSelect() {
  if (!requireKey()) return;
  String a = server.arg("antenna");
  if (a.length() != 1 || !isDigit(a[0]) || !selector.valid(a[0] - '0')) {
    sendError(400, "No such antenna");
    return;
  }
  int antenna = a[0] - '0';
  if (antenna > 0 && supplyVolts() < MIN_VOLTS) {
    sendError(503, "Supply voltage is too low");
    return;
  }
  selector.select(antenna);
  Serial.printf("Antenna %d\n", antenna);
  sendStatus();
}

// The new firmware arrives in pieces. Nothing is written unless the key is right and no
// antenna is selected, because the restart afterwards opens every relay.
static void handleUpdateData() {
  HTTPUpload &up = server.upload();
  if (up.status == UPLOAD_FILE_START) {
    updateOk = false;
    updateError = "";
    if (!keyOk()) updateError = "Wrong or missing control key";
    else if (selector.current() != 0) updateError = "Turn the antenna off first";
    else if (!Update.begin(UPDATE_SIZE_UNKNOWN)) updateError = "Not enough room";
  } else if (up.status == UPLOAD_FILE_WRITE && !updateError.length()) {
    if (Update.write(up.buf, up.currentSize) != up.currentSize) updateError = "Could not save the update";
  } else if (up.status == UPLOAD_FILE_END && !updateError.length()) {
    if (Update.end(true)) updateOk = true;
    else updateError = "That is not a firmware file for this board";
  } else if (up.status == UPLOAD_FILE_ABORTED) {
    updateError = "Upload was interrupted";
  }
  if (updateError.length() && Update.isRunning()) Update.abort();
}

static void handleUpdateDone() {
  if (!requireKey()) return;
  if (!updateOk) {
    sendError(400, updateError.length() ? updateError.c_str() : "No file was sent");
    return;
  }
  updateOk = false;
  sendJson(200, "{\"ok\":true}");
  delay(500);
  ESP.restart();
}

static void startNormalMode(const String &ssid, const String &pass) {
  WiFi.mode(WIFI_STA);
  WiFi.setHostname(HOSTNAME);
  WiFi.setAutoReconnect(true);
  WiFi.begin(ssid.c_str(), pass.c_str());

  static const char *headers[] = {"X-Key"};
  server.collectHeaders(headers, 1);
  server.on("/", HTTP_GET, [] { sendPage(MAIN_PAGE); });
  server.on("/api/status", HTTP_GET, sendStatus);
  server.on("/api/select", HTTP_POST, handleSelect);
  server.on("/api/update", HTTP_POST, handleUpdateDone, handleUpdateData);
}

// ---- Setup mode: the board makes its own WiFi network ----

static void handleSetup() {
  String ssid = server.arg("ssid"), pass = server.arg("pass"), key = server.arg("key");
  bool passOk = pass.length() == 0 || (pass.length() >= 8 && pass.length() <= 63);
  if (ssid.length() < 1 || ssid.length() > 32 || !passOk || key.length() < 8 || key.length() > 32) {
    server.send(400, "text/plain", "Please go back and check each box. Passwords and the key need at least 8 characters.");
    return;
  }
  for (char c : key) {
    if (c < 33 || c > 126) {
      server.send(400, "text/plain", "Please go back. The control key can only use plain letters, numbers and symbols, with no spaces.");
      return;
    }
  }
  prefs.putString("pass", pass);
  prefs.putString("key", key);
  prefs.putInt("count", server.arg("count") == "6" ? 6 : 3);
  prefs.putString("ssid", ssid);  // last, because this marks setup as finished
  server.send(200, "text/plain", "Saved. The switch is restarting. Go back to your normal WiFi and open http://antenna-switch.local");
  delay(1000);
  ESP.restart();
}

static void startSetupMode() {
  setupMode = true;
  WiFi.mode(WIFI_AP);
  WiFi.softAP("AntennaSwitch-Setup", SETUP_PASSWORD);
  server.on("/", HTTP_GET, [] { sendPage(SETUP_PAGE); });
  server.on("/setup", HTTP_POST, handleSetup);
  Serial.println("Setup mode: join WiFi AntennaSwitch-Setup, then open http://192.168.4.1");
}

// ---- Background jobs ----

// Holding BOOT for 5 seconds erases the settings.
static void checkResetButton() {
  static unsigned long since = 0;
  if (digitalRead(PIN_BOOT) == HIGH) {
    since = 0;
  } else if (since == 0) {
    since = millis() | 1;
  } else if (millis() - since > RESET_HOLD_MS) {
    Serial.println("Settings erased");
    selector.select(0);
    prefs.clear();
    ESP.restart();
  }
}

// Fast blink: setup mode. Slow blink: looking for WiFi. Steady: connected.
static void updateLed(bool connected) {
  bool on = setupMode ? (millis() / 150) % 2 : connected ? true : (millis() / 700) % 2;
  digitalWrite(PIN_WIFI_LED, on ? HIGH : LOW);
}

void setup() {
  // Relays off before anything else.
  for (int i = 1; i <= Selector::kMax; i++) {
    digitalWrite(RELAY_PIN[i], LOW);
    pinMode(RELAY_PIN[i], OUTPUT);
  }
  selector.begin(writeRelay, waitMs, 3);
  pinMode(PIN_WIFI_LED, OUTPUT);
  pinMode(PIN_BOOT, INPUT_PULLUP);
  Serial.begin(115200);

  prefs.begin("antenna", false);
  selector.setCount(prefs.getInt("count", 3));
  controlKey = prefs.getString("key", "");
  String ssid = prefs.getString("ssid", "");
  if (ssid.length()) startNormalMode(ssid, prefs.getString("pass", ""));
  else startSetupMode();
  server.onNotFound([] { sendError(404, "Not found"); });
  server.begin();
}

void loop() {
  static bool wasConnected = false;
  bool connected = !setupMode && WiFi.status() == WL_CONNECTED;
  if (connected && !wasConnected) {
    Serial.printf("Connected: http://%s\n", WiFi.localIP().toString().c_str());
    MDNS.end();
    if (MDNS.begin(HOSTNAME)) MDNS.addService("http", "tcp", 80);
  }
  // If WiFi drops out, the selected antenna stays selected. Opening a relay while the
  // radio may be transmitting would be worse.
  wasConnected = connected;
  server.handleClient();
  checkResetButton();
  updateLed(connected);
  delay(2);
}
