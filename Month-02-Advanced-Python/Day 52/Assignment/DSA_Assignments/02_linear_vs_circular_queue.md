# Why use a Circular Queue?

In a simple linear array queue, deleted front positions can remain unused. When the rear reaches the last array position, insertion may stop even if earlier positions are empty.

A circular queue wraps the rear to the beginning and reuses available positions. This avoids wasted array space in a fixed-size queue.
