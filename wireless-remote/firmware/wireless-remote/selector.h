// Relay selection logic. No Arduino code in here, so it can be tested on a PC
// (see ../test/test_selector.cpp).
#pragma once

class Selector {
 public:
  static const int kMax = 6;
  static const unsigned kSettleMs = 50;  // relays need about 6 ms to release and 8 ms to close

  // write(antenna, on) drives one relay output. wait(ms) blocks.
  typedef void (*WriteFn)(int antenna, bool on);
  typedef void (*WaitFn)(unsigned ms);

  void begin(WriteFn write, WaitFn wait, int count) {
    write_ = write;
    wait_ = wait;
    setCount(count);
    allOff();
  }

  // Number of antennas in use: 3 or 6.
  void setCount(int count) { count_ = (count == 6) ? 6 : 3; }

  bool valid(int antenna) const { return antenna >= 0 && antenna <= count_; }

  // 0 selects nothing. Returns false, and changes nothing, if the number is not valid.
  // Always opens every relay and waits before closing one, so two antennas are never joined.
  bool select(int antenna) {
    if (!valid(antenna)) return false;
    if (antenna == current_) return true;
    allOff();
    wait_(kSettleMs);
    if (antenna > 0) {
      write_(antenna, true);
      wait_(kSettleMs);
    }
    current_ = antenna;
    return true;
  }

  int current() const { return current_; }
  int count() const { return count_; }

 private:
  void allOff() {
    for (int i = 1; i <= kMax; i++) write_(i, false);
    current_ = 0;
  }

  WriteFn write_ = nullptr;
  WaitFn wait_ = nullptr;
  int count_ = 3;
  int current_ = 0;
};
