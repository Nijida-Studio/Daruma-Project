#include <glib.h>
#include <glib-object.h>
#include <gio/gio.h>
#include <string.h>
static gboolean dispatch(gpointer data) {
  gboolean *seen = data;
  *seen = TRUE;
  return G_SOURCE_REMOVE;
}
int main(void) {
  gboolean seen = FALSE;
  g_assert_cmpuint(glib_major_version, ==, 2);
  g_assert_cmpuint(glib_minor_version, ==, 90);
  g_assert_cmpuint(glib_micro_version, ==, 3);
  GMainContext *context = g_main_context_new();
  GSource *source = g_idle_source_new();
  g_source_set_callback(source, dispatch, &seen, NULL);
  g_source_attach(source, context);
  g_assert_true(g_main_context_iteration(context, FALSE));
  g_assert_true(seen);
  g_source_unref(source);
  g_main_context_unref(context);
  GObject *obj = g_object_new(G_TYPE_OBJECT, NULL);
  g_assert_true(G_IS_OBJECT(obj));
  g_object_unref(obj);
  const gchar bytes[] = "daruma-glib-2.90.3";
  GOutputStream *out = g_memory_output_stream_new_resizable();
  GError *error = NULL;
  gsize written = 0;
  g_assert_true(g_output_stream_write_all(out, bytes, sizeof(bytes), &written, NULL, &error));
  g_assert_no_error(error);
  g_assert_cmpuint(written, ==, sizeof(bytes));
  g_assert_true(g_output_stream_close(out, NULL, &error));
  g_assert_no_error(error);
  GBytes *result = g_memory_output_stream_steal_as_bytes(G_MEMORY_OUTPUT_STREAM(out));
  gsize len = 0;
  const void *buf = g_bytes_get_data(result, &len);
  g_assert_cmpuint(len, ==, sizeof(bytes));
  g_assert_cmpmem(buf, len, bytes, sizeof(bytes));
  g_bytes_unref(result);
  g_object_unref(out);
  g_print("GLib native consumer OK: context dispatch, GObject, GIO stream; version %u.%u.%u\n", glib_major_version, glib_minor_version, glib_micro_version);
  return 0;
}
