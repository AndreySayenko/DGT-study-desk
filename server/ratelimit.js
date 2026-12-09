'use strict';
// Counts attempts per key (an IP address, or email + IP) in fixed time windows, in memory. The server is
// one process, so memory is enough; a restart forgets the counts, which only ever lets someone in sooner.
class Limiter {
  constructor(max, windowMs) {
    this.max = max;
    this.windowMs = windowMs;
    this.hits = new Map();
  }
  // Milliseconds until `key` may try again; 0 when it may try now.
  wait(key, now = Date.now()) {
    const h = this.hits.get(key);
    if (!h || h.reset <= now) return 0;
    return h.count >= this.max ? h.reset - now : 0;
  }
  // Count an attempt. Callers count before the slow work (hashing), so parallel requests can't all slip
  // through before the first one is counted.
  hit(key, now = Date.now()) {
    let h = this.hits.get(key);
    if (!h || h.reset <= now) {
      if (this.hits.size >= 100000) this.sweep(now);
      h = { count: 0, reset: now + this.windowMs };
      this.hits.set(key, h);
    }
    h.count++;
  }
  // Take back one attempt (it turned out to be a successful sign-in).
  undo(key) {
    const h = this.hits.get(key);
    if (h && h.count > 0) h.count--;
  }
  clear(key) { this.hits.delete(key); }
  sweep(now = Date.now()) {
    for (const [k, h] of this.hits) if (h.reset <= now) this.hits.delete(k);
  }
}

module.exports = { Limiter };
