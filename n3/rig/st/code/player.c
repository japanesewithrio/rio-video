// Canvas2D op-stream player on cairo. Reads text ops on stdin.
#include <cairo.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXC 512
#define MAXG 8192
static cairo_surface_t *surf[MAXC];
static cairo_t *cr[MAXC];
static int cw[MAXC], ch[MAXC];
static cairo_pattern_t *grad[MAXG];
static int cur = 0;

static double rd(char **p) { return strtod(*p, p); }
static int ri(char **p) { return (int)strtol(*p, p, 10); }

static cairo_operator_t opmap(int o) {
  switch (o) { case 1: return CAIRO_OPERATOR_DEST_OUT; case 2: return CAIRO_OPERATOR_ADD;
    case 3: return CAIRO_OPERATOR_DEST_IN; case 4: return CAIRO_OPERATOR_SOURCE; case 5: return CAIRO_OPERATOR_MULTIPLY;
    case 6: return CAIRO_OPERATOR_SCREEN; default: return CAIRO_OPERATOR_OVER; }
}
// style: kind (0 color r g b a | 1 grad id) ; returns alpha multiplier handled
static int setstyle(cairo_t *c, char **p, double *ga, int *op) {
  int kind = ri(p); int isgrad = 0;
  if (kind == 0) { double r = rd(p), g = rd(p), b = rd(p), a = rd(p); *ga = rd(p); *op = ri(p);
    cairo_set_source_rgba(c, r / 255., g / 255., b / 255., a * *ga); *ga = 1; }
  else { int id = ri(p); *ga = rd(p); *op = ri(p); cairo_set_source(c, grad[id]); isgrad = 1; }
  cairo_set_operator(c, opmap(*op));
  return isgrad;
}
static void dofill(cairo_t *c, char **p) {
  double ga; int op;
  if (ga = 1, 1) {}
  // need alpha before set_source for group handling
  char *save = *p; int kind = ri(p); (void)kind; *p = save;
  // peek alpha: parse fully
  char *q = *p; int k = ri(&q); double a2;
  if (k == 0) { rd(&q); rd(&q); rd(&q); rd(&q); a2 = rd(&q); } else { ri(&q); a2 = rd(&q); }
  if (k == 1 && a2 < 0.999) {
    cairo_push_group(c);
    setstyle(c, p, &ga, &op); cairo_set_operator(c, CAIRO_OPERATOR_OVER);
    cairo_fill_preserve(c);
    cairo_pop_group_to_source(c); cairo_set_operator(c, opmap(op)); cairo_paint_with_alpha(c, a2);
  } else { setstyle(c, p, &ga, &op); cairo_fill_preserve(c); }
}
static void dostroke(cairo_t *c, char **p) {
  double lw = rd(p); int cap = ri(p), join = ri(p);
  cairo_set_line_width(c, lw); cairo_set_line_cap(c, cap); cairo_set_line_join(c, join);
  char *q = *p; int k = ri(&q); double a2;
  if (k == 0) { rd(&q); rd(&q); rd(&q); rd(&q); a2 = rd(&q); } else { ri(&q); a2 = rd(&q); }
  double ga; int op;
  if (k == 1 && a2 < 0.999) {
    cairo_push_group(c); setstyle(c, p, &ga, &op); cairo_set_operator(c, CAIRO_OPERATOR_OVER); cairo_stroke_preserve(c);
    cairo_pop_group_to_source(c); cairo_set_operator(c, opmap(op)); cairo_paint_with_alpha(c, a2);
  } else { setstyle(c, p, &ga, &op); cairo_stroke_preserve(c); }
}

int main(void) {
  size_t cap = 1 << 20; char *line = malloc(cap);
  while (1) {
    ssize_t n = getline(&line, &cap, stdin); if (n <= 0) break;
    char *p = line + 1; char o = line[0]; cairo_t *c = cr[cur];
    switch (o) {
      case 'N': { int id = ri(&p), w = ri(&p), h = ri(&p);
        if (cr[id]) { cairo_destroy(cr[id]); cairo_surface_destroy(surf[id]); }
        surf[id] = cairo_image_surface_create(CAIRO_FORMAT_ARGB32, w, h); cr[id] = cairo_create(surf[id]); cw[id] = w; ch[id] = h; break; }
      case 'T': cur = ri(&p); break;
      case 'M': { cairo_matrix_t m; m.xx = rd(&p); m.yx = rd(&p); m.xy = rd(&p); m.yy = rd(&p); m.x0 = rd(&p); m.y0 = rd(&p); cairo_set_matrix(c, &m); break; }
      case 'b': cairo_new_path(c); break;
      case 'm': { double x = rd(&p), y = rd(&p); cairo_move_to(c, x, y); break; }
      case 'l': { double x = rd(&p), y = rd(&p); if (cairo_has_current_point(c)) cairo_line_to(c, x, y); else cairo_move_to(c, x, y); break; }
      case 'c': { double a = rd(&p), b = rd(&p), d = rd(&p), e = rd(&p), x = rd(&p), y = rd(&p); if (!cairo_has_current_point(c)) cairo_move_to(c, a, b); cairo_curve_to(c, a, b, d, e, x, y); break; }
      case 'q': { double qx = rd(&p), qy = rd(&p), x = rd(&p), y = rd(&p); double x0, y0;
        if (!cairo_has_current_point(c)) cairo_move_to(c, qx, qy);
        cairo_get_current_point(c, &x0, &y0);
        cairo_curve_to(c, x0 + 2. / 3 * (qx - x0), y0 + 2. / 3 * (qy - y0), x + 2. / 3 * (qx - x), y + 2. / 3 * (qy - y), x, y); break; }
      case 'z': cairo_close_path(c); break;
      case 'a': { double x = rd(&p), y = rd(&p), r = rd(&p), a0 = rd(&p), a1 = rd(&p); int ccw = ri(&p);
        if (!ccw && a1 - a0 >= 2 * M_PI) a1 = a0 + 2 * M_PI; if (ccw && a0 - a1 >= 2 * M_PI) a1 = a0 - 2 * M_PI;
        if (ccw) cairo_arc_negative(c, x, y, r, a0, a1); else cairo_arc(c, x, y, r, a0, a1); break; }
      case 'e': { double x = rd(&p), y = rd(&p), rx = rd(&p), ry = rd(&p), rot = rd(&p), a0 = rd(&p), a1 = rd(&p); int ccw = ri(&p);
        if (!ccw && a1 - a0 >= 2 * M_PI) a1 = a0 + 2 * M_PI; if (ccw && a0 - a1 >= 2 * M_PI) a1 = a0 - 2 * M_PI;
        cairo_matrix_t sv; cairo_get_matrix(c, &sv); cairo_translate(c, x, y); cairo_rotate(c, rot); cairo_scale(c, rx, ry);
        if (ccw) cairo_arc_negative(c, 0, 0, 1, a0, a1); else cairo_arc(c, 0, 0, 1, a0, a1); cairo_set_matrix(c, &sv); break; }
      case 'r': { double x = rd(&p), y = rd(&p), w = rd(&p), h = rd(&p); cairo_rectangle(c, x, y, w, h); break; }
      case 'f': dofill(c, &p); break;
      case 's': dostroke(c, &p); break;
      case 'R': { double x = rd(&p), y = rd(&p), w = rd(&p), h = rd(&p); cairo_path_t *sp = cairo_copy_path(c); cairo_new_path(c);
        cairo_rectangle(c, x, y, w, h); dofill(c, &p); cairo_new_path(c); cairo_append_path(c, sp); cairo_path_destroy(sp); break; }
      case 'X': { double x = rd(&p), y = rd(&p), w = rd(&p), h = rd(&p); cairo_path_t *sp = cairo_copy_path(c); cairo_new_path(c);
        cairo_rectangle(c, x, y, w, h); dostroke(c, &p); cairo_new_path(c); cairo_append_path(c, sp); cairo_path_destroy(sp); break; }
      case 'K': { double x = rd(&p), y = rd(&p), w = rd(&p), h = rd(&p); cairo_path_t *sp = cairo_copy_path(c); cairo_new_path(c);
        cairo_save(c); cairo_rectangle(c, x, y, w, h); cairo_set_operator(c, CAIRO_OPERATOR_CLEAR); cairo_fill(c); cairo_restore(c);
        cairo_append_path(c, sp); cairo_path_destroy(sp); break; }
      case 'C': cairo_clip_preserve(c); break;
      case '(': cairo_save(c); break;
      case ')': cairo_restore(c); break;
      case 'G': { int id = ri(&p); double x0 = rd(&p), y0 = rd(&p), x1 = rd(&p), y1 = rd(&p); if (grad[id]) cairo_pattern_destroy(grad[id]); grad[id] = cairo_pattern_create_linear(x0, y0, x1, y1); break; }
      case 'H': { int id = ri(&p); double x0 = rd(&p), y0 = rd(&p), r0 = rd(&p), x1 = rd(&p), y1 = rd(&p), r1 = rd(&p); if (grad[id]) cairo_pattern_destroy(grad[id]); grad[id] = cairo_pattern_create_radial(x0, y0, r0, x1, y1, r1); break; }
      case 'S': { int id = ri(&p); double off = rd(&p), r = rd(&p), g = rd(&p), b = rd(&p), a = rd(&p); cairo_pattern_add_color_stop_rgba(grad[id], off, r / 255., g / 255., b / 255., a); break; }
      case 'D': { int id = ri(&p); double sx = rd(&p), sy = rd(&p), sw = rd(&p), sh = rd(&p), dx = rd(&p), dy = rd(&p), dw = rd(&p), dh = rd(&p), ga = rd(&p); int op = ri(&p);
        cairo_surface_flush(surf[id]);
        cairo_path_t *sp = cairo_copy_path(c); cairo_new_path(c);
        cairo_save(c); cairo_rectangle(c, dx, dy, dw, dh); cairo_clip(c);
        cairo_translate(c, dx, dy); cairo_scale(c, dw / sw, dh / sh); cairo_translate(c, -sx, -sy);
        cairo_set_source_surface(c, surf[id], 0, 0);
        cairo_pattern_set_extend(cairo_get_source(c), CAIRO_EXTEND_PAD);
        cairo_set_operator(c, opmap(op)); cairo_paint_with_alpha(c, ga); cairo_restore(c);
        cairo_append_path(c, sp); cairo_path_destroy(sp); break; }
      case 'W': { int id = ri(&p); while (*p == ' ') p++; char *e = strchr(p, '\n'); if (e) *e = 0; cairo_surface_flush(surf[id]); cairo_surface_write_to_png(surf[id], p); break; }
      case 'O': { int id = ri(&p); cairo_surface_flush(surf[id]); unsigned char *d = cairo_image_surface_get_data(surf[id]); int st = cairo_image_surface_get_stride(surf[id]);
        for (int y = 0; y < ch[id]; y++) fwrite(d + y * st, 4, cw[id], stdout); fflush(stdout); break; }
      default: break;
    }
  }
  return 0;
}
