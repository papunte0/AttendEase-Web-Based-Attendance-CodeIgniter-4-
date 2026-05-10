import math

class CentroidTracker:
    def __init__(self, max_distance=60, max_missing=10):
        self.max_distance = max_distance
        self.max_missing = max_missing

        self.next_id = 1
        self.objects = {}        # id -> (cx, cy)
        self.missing = {}        # id -> missing frames count

    def _dist(self, a, b):
        return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

    def update(self, boxes):
        # boxes: list of (x,y,w,h)
        centroids = []
        for (x, y, w, h) in boxes:
            centroids.append((x + w/2, y + h/2))

        # no detections
        if len(centroids) == 0:
            # mark all as missing
            for obj_id in list(self.objects.keys()):
                self.missing[obj_id] += 1
                if self.missing[obj_id] > self.max_missing:
                    del self.objects[obj_id]
                    del self.missing[obj_id]
            return self.objects

        # if no existing objects, register all
        if len(self.objects) == 0:
            for c in centroids:
                self.objects[self.next_id] = c
                self.missing[self.next_id] = 0
                self.next_id += 1
            return self.objects

        # match new centroids to existing objects
        used_new = set()
        new_objects = {}

        for obj_id, old_c in self.objects.items():
            best_j = None
            best_d = 1e9
            for j, new_c in enumerate(centroids):
                if j in used_new:
                    continue
                d = self._dist(old_c, new_c)
                if d < best_d:
                    best_d = d
                    best_j = j

            if best_j is not None and best_d <= self.max_distance:
                # matched
                new_objects[obj_id] = centroids[best_j]
                self.missing[obj_id] = 0
                used_new.add(best_j)
            else:
                # not matched
                self.missing[obj_id] += 1
                if self.missing[obj_id] <= self.max_missing:
                    new_objects[obj_id] = old_c
                else:
                    del self.missing[obj_id]

        # register unmatched new centroids
        for j, c in enumerate(centroids):
            if j not in used_new:
                new_objects[self.next_id] = c
                self.missing[self.next_id] = 0
                self.next_id += 1

        self.objects = new_objects
        return self.objects