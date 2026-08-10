# BP-17.3 — The My Weird Prompts Blueprint
# Chapter 17
#
# Excerpted from: modal_app/stages/progress.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    def _run(self):
        import psycopg2
        while not self._stop.wait(self.interval):
            try:
                # ...
                conn = psycopg2.connect(postgres_url, connect_timeout=10)
                try:
                    cur = conn.cursor()
                    cur.execute(
                        "UPDATE jobs SET progress_updated_at = NOW() "
                        "WHERE job_id = %s AND status = 'running'",
                        (self.job_id,),
                    )
                    conn.commit()
                    print(
                        f"  [Heartbeat] Pinged watchdog for {self.job_id}")
                finally:
                    conn.close()
            except Exception as e:
                print(f"  [Heartbeat] Failed (non-fatal): {e}")
