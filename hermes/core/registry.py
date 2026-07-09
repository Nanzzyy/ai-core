import sys
import time
from typing import Protocol, Dict

class HermesPlugin(Protocol):
    name: str
    version: str
    description: str
    status: str
    mode: str
    def execute(self, args: list[str]) -> None: ...
    def ping(self) -> int: ...

class PluginRegistry:
    def __init__(self):
        self._plugins: Dict[str, HermesPlugin] = {}

    def register(self, plugin: HermesPlugin) -> None:
        self._plugins[plugin.name] = plugin

    def dispatch(self, argv: list[str]) -> None:
        if len(argv) < 2:
            self._show_core_help()
            return

        context = argv[1]
        plugin_args = argv[2:]

        if context == "plugins":
            self._show_capability_matrix()
            return
        elif context == "doctor":
            self._run_diagnostic_doctor()
            return
        elif context == "report":
            self._run_global_report()
            return
        elif context == "snapshot":
            self._run_snapshot_capture()
            return
        elif context == "diff":
            self._run_historical_diff(plugin_args)
            return
        elif context == "watch":
            self._run_active_watch()
            return

        plugin = self._plugins.get(context)
        if not plugin or plugin.status == "Blocked":
            print(f"Plugin status error or unknown context: '{context}'")
            sys.exit(1)

        plugin.execute(plugin_args)

    def _show_core_help(self) -> None:
        print("Hermes Home Infrastructure Orchestrator. Usage: hermes <plugin/command> [args]")
        print("\nGlobal Commands:")
        print("  plugins       - Lihat matriks kemampuan kapabilitas")
        print("  doctor        - Jalankan diagnosis introspeksi internal")
        print("  report        - Hasilkan laporan komprehensif performa lintas provider")
        print("  snapshot      - Rekam kondisi infrastruktur saat ini")
        print("  diff [YYYY]   - Hitung pergeseran state (drift) dari tanggal historis")
        print("  watch         - Inspeksi sirkuit aktif dan picu alarm jika terjadi insiden")

    def _show_capability_matrix(self) -> None:
        print("Hermes Home Infrastructure Orchestrator — Capability Matrix")
        print("-" * 75)
        for plugin in self._plugins.values():
            print(f"{plugin.name:<15} {plugin.version:<10} {plugin.status:<15} {plugin.mode:<12}")

    def _run_diagnostic_doctor(self) -> None:
        print("Hermes Doctor 🩺 — Launching Homelab Infrastructure Diagnostics")
        print("=" * 75)
        for name, plugin in self._plugins.items():
            if plugin.status == "Blocked":
                print(f"{name:<15} {'BLOCKED':<15} ⏸ {plugin.description}")
                continue
            print(f"{name:<15}", end="", flush=True)
            try:
                latency = plugin.ping() if hasattr(plugin, 'ping') else 0
                print(f" {'ONLINE':<15} ✓ Connected successfully ({latency} ms)")
            except Exception as e:
                print(f" {'OFFLINE':<15} ✗ Error: {str(e).split('\n')[0][:35]}")
        print("=" * 75)

    def _run_global_report(self) -> None:
        from core.automation import AutomationEngine
        engine = AutomationEngine(self)
        print("Infrastructure Report")
        print("=====================")
        report = engine.collect_global_health()
        for name, status in report.items():
            if name in self._plugins and self._plugins[name].status == "Blocked":
                continue
            state = status.get("state", "unknown")
            icon = "✓" if state in ["online", "ready"] else "✗"
            latency = status.get("latency_ms", 0)
            latency_str = f" (Latency {latency} ms)" if latency > 0 else ""
            print(f"\n{name.capitalize()}")
            print(f"{icon} {state.capitalize()}{latency_str}")
        score = engine.calculate_infrastructure_score(report)
        print("\n=====================")
        print(f"Overall Score: {score}/100")

    def _run_snapshot_capture(self) -> None:
        from core.automation import AutomationEngine
        engine = AutomationEngine(self)
        print("Hermes Snapshot Engine 📸 — Freezing Infrastructure State...")
        try:
            filepath = engine.take_snapshot()
            print(f"[SUCCESS] Snapshot berhasil diamankan! Location: {filepath}")
        except Exception as e:
            print(f"[CRASH] Gagal: {str(e)}")

    def _run_historical_diff(self, args: list[str]) -> None:
        if not args:
            print("Usage: hermes diff [YYYY-MM-DD]")
            return
        target_date = args[0]
        from core.automation import AutomationEngine
        engine = AutomationEngine(self)
        print(f"Hermes State Diff Engine 🔍 — Comparing Today vs {target_date}")
        print("=" * 75)
        try:
            diffs, curr_score, prev_score = engine.compare_snapshots(target_date)
            print(f"Score Shift: {prev_score}/100 -> {curr_score}/100")
            print("-" * 75)
            if not diffs:
                print("✓ No infrastructure state drift detected. Clean consistency.")
                print("=" * 75)
                return
            for name, change in diffs.items():
                fr = change["from"].upper()
                to = change["to"].upper()
                sign = "++ [RECOVERED]" if fr in ["OFFLINE", "UNKNOWN"] and to in ["ONLINE", "READY"] else ("-- [DEGRADED]" if fr in ["ONLINE", "READY"] and to == "OFFLINE" else "== [SHIFTED]")
                print(f"{sign} {name:<12} : {fr} -> {to}")
            print("=" * 75)
        except Exception as e: print(f"✗ Gagal: {str(e)}")

    def _run_active_watch(self) -> None:
        """Eksekutor sistem monitoring aktif terpusat."""
        from core.automation import AutomationEngine
        engine = AutomationEngine(self)
        print("Hermes Watcher Engine 🚨 — Inspecting Circuit Inter-nodes...")
        print("=" * 75)
        try:
            incidents = engine.watch_and_alert()
            if not incidents:
                print("✓ All active systems monitored with nominal metrics. No triggers.")
            else:
                print(f"🚨 ALARM MICU: {len(incidents)} Insiden Kritis Terdeteksi!")
                for incident in incidents:
                    print(f"  -> {incident}")
            print("=" * 75)
        except Exception as e:
            print(f"✗ Watcher Engine Failure: {str(e)}")
