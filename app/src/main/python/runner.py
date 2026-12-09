import contextlib
import io
import traceback

def run(source):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            exec(compile(source, '<script>', 'exec'), {'__name__': '__main__'})
        except BaseException:
            traceback.print_exc()
    return out.getvalue()
