// Tests the relay logic on a PC:
//   g++ -Wall -Wextra -o /tmp/test_selector test_selector.cpp && /tmp/test_selector
#include <cstdio>
#include <cstdlib>

#include "../wireless-remote/selector.h"

static bool out[7];
static unsigned now_ms, off_since;

static int closed() {
  int n = 0;
  for (int i = 1; i <= 6; i++) n += out[i];
  return n;
}

#define CHECK(x) do { if (!(x)) { printf("FAILED line %d: %s\n", __LINE__, #x); exit(1); } } while (0)

static void write(int a, bool on) {
  CHECK(a >= 1 && a <= 6);
  if (on) {
    CHECK(closed() == 0);                                  // never two at once
    CHECK(now_ms - off_since >= Selector::kSettleMs);      // the old relay has had time to open
  } else if (out[a]) {
    off_since = now_ms;
  }
  out[a] = on;
}
static void wait(unsigned ms) { now_ms += ms; }

int main() {
  for (int i = 1; i <= 6; i++) out[i] = true;  // worst case: outputs start on
  Selector s;
  s.begin(write, wait, 6);
  CHECK(closed() == 0 && s.current() == 0);

  for (int a = 0; a <= 6; a++)  // every change from every antenna to every other
    for (int b = 0; b <= 6; b++) {
      CHECK(s.select(a));
      CHECK(s.select(b));
      CHECK(s.current() == b && closed() == (b ? 1 : 0) && (b == 0 || out[b]));
    }

  CHECK(s.select(2));
  CHECK(!s.select(7) && !s.select(-1));
  CHECK(s.current() == 2 && out[2]);  // a bad number changes nothing

  unsigned t = now_ms;
  CHECK(s.select(2) && now_ms == t && out[2]);  // choosing the same antenna does not click the relay

  s.select(0);
  s.setCount(3);
  CHECK(s.select(3) && !s.select(4) && s.current() == 3);
  s.setCount(99);
  CHECK(s.count() == 3);
  puts("All relay logic tests passed");
}
